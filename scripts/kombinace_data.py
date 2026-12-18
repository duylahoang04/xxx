"""Příprava dat a rysů pro hromadný test kombinací (knihovna/v6-kombinace.md).

Vstup: data/raw/futures (1m klines BTCUSDT perp), data/raw/metrics (5m OI), data/raw/funding.
Výstup: data/rysy.npz (minutová pole) – vše počítané jen z minulosti (žádný pohled do budoucnosti).

Definice (ODHAD tam, kde zdroj neříká přesně):
- Obchodní den = 18:00 New York (D-1) .. 18:00 New York (D) (jako CME Globex). VWAP, CVD, profil se resetují v 18:00 NY.
- Delta svíčky = taker buy quote volume - taker sell quote volume (Binance kline sloupec 10).
- Profil dne: objem každé 1m svíčky do koše podle typické ceny (H+L+C)/3, koš = 0,1 % ceny otevření dne.
  POC = koš s největším objemem, Value Area 70 % rozšiřováním od POC (CBOT Market Profile), LVN = nejslabší koš uvnitř VA.
- IB = první hodina NY akcií 9:30-10:30 NY; platí od 10:30.
- ATR = ATR14 z 5min svíček, posunutý (známý až po uzavření 5min svíčky).
"""
import io, zipfile, sys
from pathlib import Path
import numpy as np
import pandas as pd

KOREN = Path(__file__).resolve().parent.parent
D = KOREN / "data"


def nacti_klines():
    cache = D / "btc_1m_futures_full.parquet"
    if cache.exists():
        return pd.read_parquet(cache)
    dily = []
    for p in sorted((D / "raw" / "futures").glob("BTCUSDT-1m-*.zip")):
        with zipfile.ZipFile(p) as z:
            raw = z.read(z.namelist()[0]).decode()
        if raw.startswith("open_time"):
            raw = raw.split("\n", 1)[1]
        d = pd.read_csv(io.StringIO(raw), header=None, usecols=[0, 1, 2, 3, 4, 7, 10])
        d.columns = ["t", "o", "h", "l", "c", "qv", "tbq"]
        dily.append(d)
    df = pd.concat(dily).drop_duplicates("t").sort_values("t")
    df.index = pd.to_datetime(df.pop("t"), unit="ms", utc=True)
    df.to_parquet(cache)
    return df


def nacti_oi():
    dily = []
    for p in sorted((D / "raw" / "metrics").glob("*.zip")):
        with zipfile.ZipFile(p) as z:
            d = pd.read_csv(z.open(z.namelist()[0]), usecols=["create_time", "sum_open_interest_value"])
        dily.append(d)
    m = pd.concat(dily)
    m.index = pd.to_datetime(m.pop("create_time"), utc=True)
    m = m[~m.index.duplicated()].sort_index()["sum_open_interest_value"].astype(float)
    return m


def nacti_funding():
    dily = []
    for p in sorted((D / "raw" / "funding").glob("*.zip")):
        with zipfile.ZipFile(p) as z:
            raw = z.read(z.namelist()[0]).decode()
        if raw.startswith("calc_time"):
            raw = raw.split("\n", 1)[1]
        d = pd.read_csv(io.StringIO(raw), header=None, usecols=[0, 2])
        dily.append(d)
    f = pd.concat(dily)
    f.index = pd.to_datetime(f[0] // 1000 * 1000, unit="ms", utc=True)
    return f[2].astype(float).sort_index()


def profil_dne(h, l, c, v, otevreni):
    koš = otevreni * 0.001
    tp = (h + l + c) / 3
    k = np.floor(tp / koš).astype(np.int64)
    k0 = k.min()
    obj = np.bincount(k - k0, weights=v)
    poc = int(np.argmax(obj))
    celk = obj.sum(); lo = hi = poc; s = obj[poc]
    while s < 0.7 * celk and (lo > 0 or hi < len(obj) - 1):
        a = obj[lo - 1] if lo > 0 else -1
        b = obj[hi + 1] if hi < len(obj) - 1 else -1
        if b >= a: hi += 1; s += b
        else: lo -= 1; s += a
    cena = lambda i: (k0 + i + 0.5) * koš
    if hi - lo >= 2:
        vnitrek = obj[lo + 1:hi]
        lvn = cena(lo + 1 + int(np.argmin(vnitrek)))
    else:
        lvn = np.nan
    return cena(poc), cena(hi) + koš / 2, cena(lo) - koš / 2, lvn


def main():
    df = nacti_klines()
    plny = pd.date_range(df.index[0], df.index[-1], freq="1min")
    print("svíček", len(df), "chybí", len(plny.difference(df.index)))
    df = df.reindex(plny)
    df["c"] = df["c"].ffill()
    for k in ["o", "h", "l"]:
        df[k] = df[k].fillna(df["c"])
    df[["qv", "tbq"]] = df[["qv", "tbq"]].fillna(0)
    n = len(df)
    ny = df.index.tz_convert("America/New_York")
    ny_min = (ny.hour * 60 + ny.minute).values.astype(np.int32)
    # obchodní den: posun o +6 h -> 18:00 NY se stane půlnocí
    tden = (ny + pd.Timedelta(hours=6)).normalize()
    den_kod, den_uniq = pd.factorize(tden)
    o, h, l, c = (df[k].values.astype(np.float64) for k in "ohlc")
    qv = df["qv"].values; tbq = df["tbq"].values
    delta = 2 * tbq - qv
    tp = (h + l + c) / 3

    g = pd.Series(den_kod)
    cv = pd.Series(qv).groupby(g).cumsum().values
    cpv = pd.Series(qv * tp).groupby(g).cumsum().values
    cp2v = pd.Series(qv * tp * tp).groupby(g).cumsum().values
    vwap = np.where(cv > 0, cpv / np.maximum(cv, 1e-9), c)
    sd = np.sqrt(np.maximum(np.where(cv > 0, cp2v / np.maximum(cv, 1e-9) - vwap ** 2, 0), 0))
    cvd = pd.Series(delta).groupby(g).cumsum().values
    # týdenní anchored VWAP (od neděle 18:00 NY = pondělí 00:00 posunutého času)
    tyden = (ny + pd.Timedelta(hours=6)).tz_localize(None).to_period("W-SUN")
    wk, _ = pd.factorize(tyden)
    gw = pd.Series(wk)
    wcv = pd.Series(qv).groupby(gw).cumsum().values
    wvwap = np.where(wcv > 0, pd.Series(qv * tp).groupby(gw).cumsum().values / np.maximum(wcv, 1e-9), c)

    # denní profil, high/low, IB
    ndn = len(den_uniq)
    poc = np.full(ndn, np.nan); vah = poc.copy(); val = poc.copy(); lvn = poc.copy()
    dh = poc.copy(); dl = poc.copy()
    ibh_d = poc.copy(); ibl_d = poc.copy()
    hranice = np.flatnonzero(np.diff(den_kod)) + 1
    starty = np.r_[0, hranice]; konce = np.r_[hranice, n]
    for d, (a, b) in enumerate(zip(starty, konce)):
        if b - a < 600: continue
        poc[d], vah[d], val[d], lvn[d] = profil_dne(h[a:b], l[a:b], c[a:b], qv[a:b], o[a])
        dh[d] = h[a:b].max(); dl[d] = l[a:b].min()
        m = (ny_min[a:b] >= 570) & (ny_min[a:b] < 630)
        if m.sum() > 30:
            ibh_d[d] = h[a:b][m].max(); ibl_d[d] = l[a:b][m].min()
    pred = lambda arr: np.r_[np.nan, arr[:-1]][den_kod]  # hodnota předchozího dne
    L = {}
    # pásma VWAP z předchozí minuty (aby úroveň nezahrnovala svíčku, na které se testuje dotyk)
    sh1 = lambda x: np.r_[np.nan, x[:-1]]
    L["L1"] = [sh1(vwap + sd), sh1(vwap - sd)]
    L["L2"] = [sh1(vwap + 2 * sd), sh1(vwap - 2 * sd)]
    L["L3"] = [pred(poc)]
    L["L4"] = [pred(vah), pred(val)]
    L["L7"] = [sh1(wvwap)]
    L["L8"] = [pred(dh), pred(dl)]
    L["L9"] = [pred(lvn)]
    pc = np.r_[c[0], c[:-1]]
    L["L10"] = [np.ceil(pc / 1000) * 1000, np.floor(pc / 1000) * 1000]
    po10 = ny_min >= 630
    L["L6"] = [np.where(po10 & (ny_min < 18 * 60), ibh_d[den_kod], np.nan),
               np.where(po10 & (ny_min < 18 * 60), ibl_d[den_kod], np.nan)]
    # naked POC posledních 5 dní: POC dne D-lag, dokud se ho cena nedotkne
    nak = [None] * 5
    # přesný výpočet dotyku: pro každý den d a lag spočítej, zda den k (d-lag<k<d) zasáhl POC dne d-lag
    for lag in range(1, 6):
        p = np.r_[[np.nan] * lag, poc[:-lag]]
        dot = np.zeros(ndn, bool)
        for j in range(1, lag):  # den d-j
            hj = np.r_[[np.nan] * j, dh[:-j]]; lj = np.r_[[np.nan] * j, dl[:-j]]
            dot |= (lj <= p) & (p <= hj)
        lv = np.where(dot[den_kod], np.nan, p[den_kod])
        # dotyk během dnešního dne (do předchozí minuty)
        zasah = (l <= lv) & (lv <= h)
        zas_cum = pd.Series(zasah.astype(np.int8)).groupby(g).cumsum().values
        zas_pred = zas_cum - zasah  # do i-1
        nak[lag - 1] = np.where(zas_pred > 0, np.nan, lv)
    L["L5"] = nak

    # ATR14 na 5 min, posunutý
    d5 = df[["h", "l", "c"]].resample("5min").agg({"h": "max", "l": "min", "c": "last"})
    tr = np.maximum(d5["h"] - d5["l"], np.maximum((d5["h"] - d5["c"].shift()).abs(), (d5["l"] - d5["c"].shift()).abs()))
    atr5 = tr.rolling(14).mean().shift(1).reindex(df.index, method="ffill").values

    # rolling průměry (posunuté o 1 minutu)
    sh = lambda x: np.r_[np.nan, x[:-1]]
    avgv30 = sh(pd.Series(qv).rolling(30).mean().values)
    rng = h - l
    avgr30 = sh(pd.Series(rng).rolling(30).mean().values)
    ratio = np.where(qv > 0, delta / np.maximum(qv, 1e-9), 0)
    rr = pd.Series(ratio).rolling(1440)
    zratio = (ratio - sh(rr.mean().values)) / sh(rr.std().values)
    low30 = pd.Series(l).rolling(30).min().values   # včetně i
    high30 = pd.Series(h).rolling(30).max().values
    cvdmin30p = sh(pd.Series(cvd).rolling(30).min().values)  # do i-1
    cvdmax30p = sh(pd.Series(cvd).rolling(30).max().values)

    # OI: změna za 5 min, k minutě (hodnota známá v čase create_time)
    oi = nacti_oi()
    oi5 = oi.reindex(df.index, method="ffill")
    oichg5 = (oi5 / oi5.shift(5) - 1).values

    # denní režimy (UTC den, z předchozího dne)
    dd = df["c"].resample("1D").last()
    ma50 = dd.rolling(50).mean()
    nad_ma = (dd > ma50).shift(1)
    pod_ma = (dd < ma50).shift(1)
    fu = nacti_funding()
    fu_d = fu.resample("1D").mean()
    fu7 = fu_d.rolling(7).mean()
    fu_neut = (fu7.abs() <= 0.0001).shift(1)
    fz = (fu7 - fu7.rolling(365, min_periods=90).mean()) / fu7.rolling(365, min_periods=90).std()
    fu_hot = (fz > 2).shift(1)
    oi_d = oi.resample("1D").last()
    oich = oi_d.pct_change()
    oz = (oich - oich.rolling(90, min_periods=30).mean()) / oich.rolling(90, min_periods=30).std()
    oi_flush = (oz < -2).shift(1); oi_build = (oz > 2).shift(1)
    utc_den = df.index.normalize()
    mapuj = lambda s: s.reindex(utc_den).fillna(False).values.astype(bool)
    R = {"R0": np.ones(n, bool), "R5": mapuj(fu_neut), "R6": mapuj(fu_hot), "R7": mapuj(oi_flush),
         "R8": mapuj(oi_build), "R9": mapuj(nad_ma), "R10": mapuj(pod_ma),
         "R11": np.asarray(df.index.dayofweek < 5)}
    # R13/R14 vnitrodenní podle IB
    ibh = ibh_d[den_kod]; ibl = ibl_d[den_kod]; ibw = ibh - ibl
    R["R13"] = po10 & (ny_min < 18 * 60) & ((pc > ibh + ibw) | (pc < ibl - ibw))
    # rovnováha: 10:30-12:00 uvnitř IB, platí od 12:00
    venku = (h > ibh) | (l < ibl)
    vm = venku & (ny_min >= 630) & (ny_min < 720)
    vcum = pd.Series(vm.astype(np.int8)).groupby(g).cumsum().values
    R["R14"] = (ny_min >= 720) & (ny_min < 18 * 60) & (vcum == 0) & ~np.isnan(ibw)

    C = {"C1": np.ones(n, bool), "C2": (ny_min >= 570) & (ny_min < 720),
         "C3": (ny_min >= 180) & (ny_min < 570), "C4": (ny_min >= 1080) | (ny_min < 180)}
    mq = ny_min % 15
    C["C5"] = ~((mq >= 13) | (mq <= 2))

    ulož = dict(o=o, h=h, l=l, c=c, qv=qv, delta=delta, cvd=cvd, vwap=vwap, atr5=atr5, avgv30=avgv30,
                avgr30=avgr30, zratio=zratio, low30=low30, high30=high30, cvdmin30p=cvdmin30p,
                cvdmax30p=cvdmax30p, oichg5=oichg5, den=den_kod.astype(np.int32),
                t=df.index.values.astype("datetime64[m]").astype(np.int64))
    for k, v in L.items():
        for j, arr in enumerate(v):
            ulož[f"{k}_{j}"] = arr
    for k, v in {**R, **C}.items():
        ulož[k] = v
    np.savez(D / "rysy.npz", **ulož)
    print("hotovo", n, "minut,", ndn, "dní")


if __name__ == "__main__":
    main()
