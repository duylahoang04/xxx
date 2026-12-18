"""Test S6 „Denní trend + Duyovo řízení rizika“ přesně podle předregistrace docs/strategie-s6-denni-trend.md.

Data: Binance BTCUSDT a ETHUSDT perp 1m 2021-01..2026-11 (data.binance.vision) + funding (8h sazby).
Denní svíčky = UTC den z minut. Stop a vnitrodenní equity se kontrolují na minutách.

Implementační upřesnění (zapsaná PŘED výsledky; dokument je neurčuje přesně):
- Signál se počítá na close dne d-1, akce na open dne d (první minuta dne). Exit signálem i vstup = taker.
- V1 MA50: long stav = close > SMA50; výstup = close < SMA50. Po stopu se znovu vstupuje, pokud stav stále platí.
  Short (B) zrcadlově: close < SMA50, výstup close > SMA50. Opačný signál u B = výstup a hned vstup opačně.
- V2 MAX10: long vstup = close je nejvyšší z posledních 10 close (včetně dneška), výstup = close nejnižší z 10.
  Po stopu jen při novém signálu. Short zrcadlově.
- ATR(20) = průměr true range 20 denních svíček do d-1 (známý při vstupu). Stop pevný, neposouvá se.
- Velikost: notional = equity × riziko / (vzdálenost stopu / cena), max 2 × equity. Equity se skládá.
- Riziko: 1 %; po ztrátovém obchodu 0,5 %; po ziskovém zpět 1 %. Po 2 ztrátách po sobě se v UTC dni
  druhé ztráty nic neotvírá (na denním rámci se to projeví jen u výstupu signálem na open).
- Náklady: taker 0,055 % + 1 bp na vstupu i výstupu, u stopu navíc 5 bp; funding = notional × sazba v čase fundingu
  (long platí kladnou sazbu).
- Žebřík Talyxion (jen vítěz, 9. pokus): propad uzavřené equity od maxima ≥ 2 % → riziko × 0,8, ≥ 4 % → × 0,6,
  ≥ 6 % → po uzavření obchodu 1 den bez nových vstupů (jednou za epizodu propadu), pak dál × 0,6.
- MC HyroTrader 2-Step: blokový bootstrap 20 dnů z denních (výnos, min. vnitrodenní equity, uzavřený obchod, v pozici).
  Fáze 1 cíl +10 %, fáze 2 +5 % (nový účet). Denní ztráta: vnitrodenní equity < equity na začátku dne − 5 % počátku.
  Max ztráta: equity < 90 % počátku. Min. 4 obchodní dny (den v pozici). 30 dní bez uzavřeného obchodu = konec.
  Limit 730 dní na fázi (HyroTrader nemá časový limit).
- Permutace: signály posunuté v čase o náhodný posun (60 dní až délka - 60, kruhově), 1 000×, p = podíl se Sharpe ≥ skutečný.
"""
import io, zipfile, json, math, sys
from pathlib import Path
import numpy as np
import pandas as pd
from numba import njit
from scipy import stats

KOREN = Path(__file__).resolve().parent.parent
D = KOREN / "data"; OUT = KOREN / "vysledky"; OUT.mkdir(exist_ok=True)
TAKER, SLIP, STOPSLIP = 0.00055, 0.0001, 0.0005
rng = np.random.default_rng(2026)


def nacti(sym):
    cache = D / f"{sym.lower()}_1m_perp.parquet"
    if cache.exists():
        return pd.read_parquet(cache)
    slozka = {"BTCUSDT": D / "raw" / "futures", "ETHUSDT": D / "raw" / "eth_futures"}[sym]
    dily = []
    for p in sorted(slozka.glob(f"{sym}-1m-*.zip")):
        with zipfile.ZipFile(p) as z:
            raw = z.read(z.namelist()[0]).decode()
        if raw.startswith("open_time"):
            raw = raw.split("\n", 1)[1]
        x = pd.read_csv(io.StringIO(raw), header=None, usecols=[0, 1, 2, 3, 4])
        x.columns = ["t", "o", "h", "l", "c"]
        dily.append(x)
    df = pd.concat(dily).drop_duplicates("t").sort_values("t")
    df.index = pd.to_datetime(df.pop("t"), unit="ms", utc=True)
    plny = pd.date_range(df.index[0], df.index[-1], freq="1min")
    print(sym, "chybí minut", len(plny.difference(df.index)))
    df = df.reindex(plny); df["c"] = df["c"].ffill()
    for k in "ohl":
        df[k] = df[k].fillna(df["c"])
    df.to_parquet(cache)
    return df


def funding(sym, index):
    slozka = {"BTCUSDT": D / "raw" / "funding", "ETHUSDT": D / "raw" / "eth_funding"}[sym]
    dily = []
    for p in sorted(slozka.glob("*.zip")):
        with zipfile.ZipFile(p) as z:
            raw = z.read(z.namelist()[0]).decode()
        if raw.startswith("calc_time"):
            raw = raw.split("\n", 1)[1]
        dily.append(pd.read_csv(io.StringIO(raw), header=None, usecols=[0, 2]))
    f = pd.concat(dily)
    t = pd.to_datetime(f[0] // 60000 * 60000, unit="ms", utc=True)
    s = pd.Series(f[2].values, index=t).groupby(level=0).sum()
    return s.reindex(index).fillna(0).values


@njit(cache=False)
def simuluj(o, h, l, c, fund, dstart, n_dni, le, lx, se, sx, atr, k, jen_long, zebrik):
    eq = 1.0; peak = 1.0
    eq_close = np.zeros(n_dni); eq_min = np.zeros(n_dni); zavreno = np.zeros(n_dni, np.bool_)
    v_poz = np.zeros(n_dni, np.bool_)
    tr_pnl = np.zeros(4000); tr_R = np.zeros(4000); tr_dny = np.zeros(4000, np.int64); nt = 0
    pos = 0; qty = 0.0; P = 0.0; st = 0.0; rr0 = 0.0; eq_vstup = 0.0; cash_vstup = 0.0
    riziko = 0.01; ztraty = 0; blok_den = -1; pauza_do = -1; spusteno6 = False
    nmin = len(c)
    for d in range(n_dni):
        s = dstart[d]; e = dstart[d + 1] if d + 1 < n_dni else nmin
        eq_den0 = eq
        if d >= 1:
            p = d - 1
            # výstup signálem na open
            if pos != 0:
                ven = (pos == 1 and (lx[p] or ((not jen_long) and se[p]))) or (pos == -1 and (sx[p] or le[p]))
                if ven:
                    vyst = o[s]
                    pnl = qty * pos * (vyst - P) - qty * vyst * (TAKER + SLIP)
                    eq = cash_vstup + pnl
                    tr_pnl[nt] = eq / eq_vstup - 1; tr_R[nt] = (eq - eq_vstup) / (rr0 * eq_vstup); tr_dny[nt] = d; nt += 1
                    zavreno[d] = True
                    if eq < eq_vstup:
                        ztraty += 1; riziko = 0.005
                        if ztraty >= 2:
                            blok_den = d
                    else:
                        ztraty = 0; riziko = 0.01
                    pos = 0
                    if eq > peak:
                        peak = eq; spusteno6 = False
                    if zebrik and (not spusteno6) and 1 - eq / peak >= 0.06:
                        spusteno6 = True; pauza_do = d + 1
            # vstup
            if pos == 0 and d != blok_den and d > pauza_do and atr[p] > 0:
                smer = 0
                if le[p]:
                    smer = 1
                elif (not jen_long) and se[p]:
                    smer = -1
                if smer != 0:
                    P = o[s]
                    st = P - smer * k * atr[p]
                    sf = k * atr[p] / P
                    r = riziko
                    if zebrik:
                        ddn = 1 - eq / peak
                        if ddn >= 0.04:
                            r *= 0.6
                        elif ddn >= 0.02:
                            r *= 0.8
                    notional = min(eq * r / sf, 2.0 * eq)
                    qty = notional / P
                    rr0 = r
                    eq_vstup = eq
                    cash_vstup = eq - notional * (TAKER + SLIP)
                    eq = cash_vstup
                    pos = smer
        mn = eq
        for m in range(s, e):
            if pos == 0:
                break
            v_poz[d] = True
            if fund[m] != 0.0:
                cash_vstup -= pos * qty * o[m] * fund[m]
            zasah = (pos == 1 and l[m] <= st) or (pos == -1 and h[m] >= st)
            if zasah:
                vyst = min(st, o[m]) if pos == 1 else max(st, o[m])
                pnl = qty * pos * (vyst - P) - qty * vyst * (TAKER + SLIP + STOPSLIP)
                eq = cash_vstup + pnl
                if eq < mn:
                    mn = eq
                tr_pnl[nt] = eq / eq_vstup - 1; tr_R[nt] = (eq - eq_vstup) / (rr0 * eq_vstup); tr_dny[nt] = d; nt += 1
                zavreno[d] = True
                if eq < eq_vstup:
                    ztraty += 1; riziko = 0.005
                else:
                    ztraty = 0; riziko = 0.01
                pos = 0
                if eq > peak:
                    peak = eq; spusteno6 = False
                if zebrik and (not spusteno6) and 1 - eq / peak >= 0.06:
                    spusteno6 = True; pauza_do = d + 1
                break
            nejhorsi = l[m] if pos == 1 else h[m]
            x = cash_vstup + qty * pos * (nejhorsi - P)
            if x < mn:
                mn = x
        if pos != 0:
            eq = cash_vstup + qty * pos * (c[e - 1] - P)
        eq_close[d] = eq
        eq_min[d] = min(mn, eq, eq_den0)
    return eq_close, eq_min, zavreno, v_poz, tr_pnl[:nt], tr_R[:nt], tr_dny[:nt]


@njit(cache=False)
def mc_hyro(r, rmin, zav, vpoz, paths, blok, seed):
    np.random.seed(seed)
    nd = len(r); ok = 0; dni_f1 = np.zeros(paths)
    for p in range(paths):
        prosel = True; celkem_dni = 0
        for faze in range(2):
            cil = 1.10 if faze == 0 else 1.05
            E = 1.0; obch_dny = 0; bez = 0; den = 0; hotovo = False; selhal = False
            while den < 730 and not hotovo and not selhal:
                st = np.random.randint(0, nd - blok)
                for j in range(blok):
                    i = st + j
                    E0 = E
                    mn = E0 * (1 + rmin[i])
                    if mn <= E0 - 0.05 or mn <= 0.90:
                        selhal = True
                        break
                    E = E0 * (1 + r[i])
                    if vpoz[i] or zav[i]:
                        obch_dny += 1
                    if zav[i]:
                        bez = 0
                    else:
                        bez += 1
                    if bez > 30:
                        selhal = True
                        break
                    den += 1
                    if E >= cil and obch_dny >= 4:
                        hotovo = True
                        break
                    if den >= 730:
                        break
            if not hotovo:
                prosel = False
                break
            if faze == 0:
                dni_f1[p] = den
        if prosel:
            ok += 1
    return ok / paths, dni_f1


def priprav(sym):
    m = nacti(sym)
    fund = funding(sym, m.index)
    den = m.resample("1D").agg({"o": "first", "h": "max", "l": "min", "c": "last"})
    t_min = m.index.values.astype("datetime64[m]").astype(np.int64)
    dstart = np.searchsorted(t_min, den.index.values.astype("datetime64[m]").astype(np.int64)).astype(np.int64)
    c = den.c
    trr = np.maximum(den.h - den.l, np.maximum((den.h - c.shift()).abs(), (den.l - c.shift()).abs()))
    atr = trr.rolling(20).mean().fillna(0).values
    ma = c.rolling(50).mean()
    sig = {
        "MA50": ((c > ma).values, (c < ma).values, (c < ma).values, (c > ma).values),
        "MAX10": ((c >= c.rolling(10).max()).values, (c <= c.rolling(10).min()).values,
                  (c <= c.rolling(10).min()).values, (c >= c.rolling(10).max()).values),
    }
    arr = tuple(m[k].values.astype(np.float64) for k in "ohlc")
    return dict(m=arr, fund=fund, dstart=dstart, den=den, atr=atr, sig=sig)


def beh(dd, sname, k, jen_long, zebrik, posun=0):
    le, lx, se, sx = dd["sig"][sname]
    if posun:
        le, lx, se, sx = (np.roll(a, posun) for a in (le, lx, se, sx))
    o, h, l, c = dd["m"]
    return simuluj(o, h, l, c, dd["fund"], dd["dstart"], len(dd["den"]), le, lx, se, sx, dd["atr"], float(k), jen_long, zebrik)


def metriky(eqc, eqm, pnl, R, tr_dny, maska):
    idx = np.flatnonzero(maska)
    a, b = idx[0], idx[-1]
    e0 = eqc[a - 1] if a > 0 else 1.0
    eq = eqc[a:b + 1] / e0
    r = np.diff(np.r_[1.0, eq])
    vnitro = eqm[a:b + 1] / e0
    peak = np.maximum.accumulate(np.r_[1.0, eq])[:-1]
    mdd = float(np.max(1 - np.minimum(vnitro, eq) / np.maximum(peak, np.minimum(vnitro, eq))))
    roky = len(eq) / 365.25
    tsel = (tr_dny >= a) & (tr_dny <= b); tp = pnl[tsel]; tR = R[tsel]
    gp = tp[tp > 0].sum(); gl = -tp[tp < 0].sum()
    rmin = vnitro / np.r_[1.0, eq[:-1]] - 1
    return dict(obchodu=int(tsel.sum()), win=float((tp > 0).mean() * 100) if len(tp) else np.nan,
                prumer_R=float(tR.mean()) if len(tR) else np.nan, prumer_obchod=float(tp.mean() * 100) if len(tp) else np.nan,
                cagr=float((eq[-1] ** (1 / roky) - 1) * 100), sharpe=float(r.mean() / r.std() * math.sqrt(365)) if r.std() > 0 else 0.0,
                maxdd=mdd * 100, pf=float(gp / gl) if gl > 0 else float("inf"),
                nejhorsi_den=float(rmin.min() * 100)), r, rmin


def dsr(r, sr_var, N):
    T = len(r); sr = r.mean() / r.std()
    g3 = stats.skew(r); g4 = stats.kurtosis(r, fisher=False); em = 0.5772156649
    sr0 = math.sqrt(sr_var) * ((1 - em) * stats.norm.ppf(1 - 1 / N) + em * stats.norm.ppf(1 - 1 / (N * math.e)))
    return float(stats.norm.cdf((sr - sr0) * math.sqrt(T - 1) / math.sqrt(1 - g3 * sr + (g4 - 1) / 4 * sr * sr)))


def main():
    data = {s: priprav(s) for s in ("BTCUSDT", "ETHUSDT")}
    obd = {}
    for s, dd in data.items():
        ix = dd["den"].index
        obd[s] = {"IS 2021-23": (ix >= "2021-01-01") & (ix < "2024-01-01"), "OOS 2024-11/26": ix >= "2024-01-01",
                  "celé 2021-11/26": ix >= "2021-01-01"}
    radky = []; vys = {}
    varianty = [(sn, jl, k) for sn in ("MA50", "MAX10") for jl in (True, False) for k in (2, 3)]
    for sn, jl, k in varianty:
        jm = f"{sn}-{'A' if jl else 'B'}-{k}ATR"
        for s, dd in data.items():
            eqc, eqm, zav, vpoz, pnl, R, tdn = beh(dd, sn, k, jl, False)
            vys[(jm, s)] = (eqc, eqm, zav, vpoz, pnl, R, tdn)
            for po, mk in obd[s].items():
                m, _, _ = metriky(eqc, eqm, pnl, R, tdn, mk)
                m.update(varianta=jm, trh=s, obdobi=po); radky.append(m)
    df = pd.DataFrame(radky)
    isb = df[(df.trh == "BTCUSDT") & (df.obdobi == "IS 2021-23")].sort_values("sharpe", ascending=False)
    vitez = isb.iloc[0].varianta
    sn, ab, katr = vitez.split("-"); jl = ab == "A"; k = int(katr[0])
    # 9. pokus: žebřík na vítězi
    for s, dd in data.items():
        out = beh(dd, sn, k, jl, True)
        vys[(vitez + "+žebřík", s)] = out
        for po, mk in obd[s].items():
            m, _, _ = metriky(*out[:2], out[4], out[5], out[6], mk)
            m.update(varianta=vitez + "+žebřík", trh=s, obdobi=po); radky.append(m)
    df = pd.DataFrame(radky)
    df.to_csv(OUT / "s6_varianty.csv", index=False)
    # statistika a MC pro vítěze a vítěze + žebřík
    is9 = df[(df.trh == "BTCUSDT") & (df.obdobi == "IS 2021-23")].sharpe.values
    sr_var = float(np.var(is9 / math.sqrt(365), ddof=1))
    souhrn = dict(vitez_is=vitez, pokusu=9)
    for jm in (vitez, vitez + "+žebřík"):
        for s in ("BTCUSDT", "ETHUSDT"):
            eqc, eqm, zav, vpoz, pnl, R, tdn = vys[(jm, s)]
            klic = "OOS 2024-11/26" if s == "BTCUSDT" else "celé 2021-11/26"
            mk = obd[s][klic]
            m, r, rmin = metriky(eqc, eqm, pnl, R, tdn, mk)
            sel = np.flatnonzero(mk)
            p, dni = mc_hyro(r, rmin, zav[sel], vpoz[sel], 100_000, 20, 11)
            ds = dsr(r, sr_var, 9)
            perm = []
            if jm == vitez:
                nd = len(data[s]["den"])
                for _ in range(1000):
                    sh = int(rng.integers(60, nd - 60))
                    o2 = beh(data[s], sn, k, jl, False, sh)
                    m2, _, _ = metriky(o2[0], o2[1], o2[4], o2[5], o2[6], mk)
                    perm.append(m2["sharpe"])
                pp = float((np.array(perm) >= m["sharpe"]).mean())
            else:
                pp = None
            souhrn[f"{jm} | {s} {klic}"] = dict(**m, p_hyro_2step=p, median_dni_faze1=float(np.median(dni[dni > 0])) if (dni > 0).any() else None,
                                                  dsr=ds, p_permutace=pp)
            print(jm, s, souhrn[f"{jm} | {s} {klic}"], flush=True)
    json.dump(souhrn, open(OUT / "s6_souhrn.json", "w"), indent=1, ensure_ascii=False)
    pd.set_option("display.width", 250); pd.set_option("display.max_columns", 30)
    print(df.round(2).to_string())


if __name__ == "__main__":
    main()
