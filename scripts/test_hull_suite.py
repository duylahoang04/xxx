"""Test „Hull Suite Strategy“ (TradingView, InSilico) na BTCUSDT denních svíčkách.

HMA(n) = WMA(2*WMA(close, n/2) - WMA(close, n), round(sqrt(n))). Zelená: HMA[t] > HMA[t-2], jinak červená.
Signál na close dne t, obchod na open dne t+1 (UTC den). Varianty: A jen long (zelená long, červená flat), B long/short.
Náklady: taker 0,055 % + 1 bp skluz na každou stranu (při změně pozice), funding perpu (skutečné 8h sazby), páka 1×.
Srovnání: buy & hold, MA50 cross (close > SMA50) se stejnými náklady, Hull bez nákladů (jako TradingView).
Data: perp = denní svíčky složené z 1m futures (2021-01..2026-11) + funding; spot 1d z data.binance.vision od 2017-08
      (delší období, bez fundingu; short na spotu je jen teoretický).
IS 2021–2023, OOS 2024–11/2026. Citlivost délky 20/35/55/89/144/200 jen pro robustnost.
"""
import io, zipfile, json
from pathlib import Path
import numpy as np
import pandas as pd
import kombinace_vyhodnoceni as KV

KOREN = Path(__file__).resolve().parent.parent
D = KOREN / "data"; OUT = KOREN / "vysledky"
NAKLAD = 0.00055 + 0.0001


def wma(x, n):
    w = np.arange(1, n + 1)
    return x.rolling(n).apply(lambda a: np.dot(a, w) / w.sum(), raw=True)


def hma(c, n):
    return wma(2 * wma(c, n // 2) - wma(c, n), int(round(np.sqrt(n))))


def perp_denni():
    m = pd.read_parquet(D / "btc_1m_futures_full.parquet")
    d = m.resample("1D").agg({"o": "first", "h": "max", "l": "min", "c": "last"})
    dily = []
    for p in sorted((D / "raw" / "funding").glob("*.zip")):
        with zipfile.ZipFile(p) as z:
            raw = z.read(z.namelist()[0]).decode()
        if raw.startswith("calc_time"):
            raw = raw.split("\n", 1)[1]
        dily.append(pd.read_csv(io.StringIO(raw), header=None, usecols=[0, 2]))
    fu = pd.concat(dily); fu.index = pd.to_datetime(fu[0], unit="ms", utc=True)
    d["fund"] = fu[2].resample("1D").sum().reindex(d.index).fillna(0)
    return d


def spot_denni():
    dily = []
    for p in sorted((D / "raw" / "spot1d").glob("*.zip")):
        with zipfile.ZipFile(p) as z:
            raw = z.read(z.namelist()[0]).decode()
        if raw.startswith("open_time"):
            raw = raw.split("\n", 1)[1]
        x = pd.read_csv(io.StringIO(raw), header=None, usecols=[0, 1, 2, 3, 4])
        x.columns = ["t", "o", "h", "l", "c"]
        x["t"] = np.where(x.t > 1e14, x.t // 1000, x.t)
        dily.append(x)
    d = pd.concat(dily).drop_duplicates("t").sort_values("t")
    d.index = pd.to_datetime(d.pop("t"), unit="ms", utc=True)
    d["fund"] = 0.0
    return d


def pozice_ze_signalu(sig_long, sig_short, typ):
    """sig v čase t (close) -> pozice během dne t+1 (open->open)."""
    p = np.where(sig_long, 1.0, -1.0 if typ == "B" else 0.0)
    if typ == "B":
        p = np.where(sig_short, -1.0, p)
    return pd.Series(p, index=sig_long.index).shift(1).fillna(0)


def backtest(d, pos, naklad=NAKLAD, s_fundingem=True):
    # výnos dne t: open(t+1)/open(t) - 1, pozice zvolená na close t-1
    r = d.o.shift(-1) / d.o - 1
    zmena = pos.diff().abs().fillna(pos.abs())
    net = pos * r - zmena * naklad - (pos * d.fund if s_fundingem else 0)
    # nejhorší vnitrodenní stav (pro denní limit prop firmy)
    vnitro = np.where(pos > 0, d.l / d.o - 1, np.where(pos < 0, -(d.h / d.o - 1), 0)) * np.abs(pos) - zmena * naklad
    return pd.DataFrame({"pos": pos, "net": net, "min": np.minimum(vnitro, net)}).dropna()


def obchody(bt):
    p = bt.pos.values; n = bt.net.values; vys = []; akt = None
    for i in range(len(p)):
        if p[i] != 0 and (i == 0 or p[i] != p[i - 1]):
            if akt is not None: vys.append(akt)
            akt = 1.0
        if p[i] == 0 and akt is not None and i > 0 and p[i - 1] != 0:
            vys.append(akt); akt = None
        if p[i] != 0:
            akt *= 1 + n[i]
    if akt is not None: vys.append(akt)
    return np.array(vys) - 1


def metriky(bt):
    n = bt.net
    eq = (1 + n).cumprod()
    roky = len(n) / 365.25
    tr = obchody(bt)
    gp = tr[tr > 0].sum(); gl = -tr[tr < 0].sum()
    return dict(obchodu=len(tr), win=(tr > 0).mean() * 100 if len(tr) else np.nan,
                prumer_obchod=tr.mean() * 100 if len(tr) else np.nan,
                cagr=(eq.iloc[-1] ** (1 / roky) - 1) * 100, sharpe=n.mean() / n.std() * np.sqrt(365),
                maxdd=(1 - eq / eq.cummax()).max() * 100, pf=gp / gl if gl > 0 else np.inf,
                v_pozici=(bt.pos != 0).mean() * 100)


def main():
    pd.set_option("display.width", 250)
    perp = perp_denni(); spot = spot_denni()
    radky = []; mc = {}
    obdobi = {"IS 2021-23": ("2021-01-01", "2023-12-31"), "OOS 2024-11/26": ("2024-01-01", "2026-11-30"),
              "celé 2021-11/26": ("2021-01-01", "2026-11-30")}
    for trh, d in (("perp", perp), ("spot", spot)):
        c = d.c
        strategie = {}
        for n_ in (20, 35, 55, 89, 144, 200):
            h = hma(c, n_); zel = h > h.shift(2); cer = ~zel & h.notna()
            zel = zel & h.notna()
            for typ in "AB":
                strategie[f"Hull{n_}-{typ}"] = pozice_ze_signalu(zel, cer, typ)
        ma = c.rolling(50).mean(); nad = (c > ma) & ma.notna(); pod = (c < ma) & ma.notna()
        for typ in "AB":
            strategie[f"MA50-{typ}"] = pozice_ze_signalu(nad, pod, typ)
        strategie["Buy&Hold"] = pd.Series(1.0, index=d.index)
        per = dict(obdobi)
        if trh == "spot":
            per["dlouhé 2018-11/26"] = ("2018-01-01", "2026-11-30")
        for jm, pos in strategie.items():
            varianty = [(jm, NAKLAD, True)]
            if jm.startswith("Hull55"):
                varianty.append((jm + " bez nákladů", 0.0, False))
            for jm2, nk, sf in varianty:
                bt_all = backtest(d, pos, nk, sf)
                for po, (a, b) in per.items():
                    bt = bt_all.loc[a:b]
                    m = metriky(bt); m.update(trh=trh, strategie=jm2, obdobi=po); radky.append(m)
                    if trh == "perp" and po.startswith("OOS") and nk > 0 and (jm.startswith("Hull55") or jm in ("MA50-A", "Buy&Hold")):
                        p1, dni = KV.challenge(bt.net.values, bt["min"].values, 0.10, 0.05, 0.10)
                        p2, _ = KV.challenge(bt.net.values, bt["min"].values, 0.05, 0.05, 0.10)
                        mc[jm2] = dict(p_2step=p1 * p2, p_faze1=p1, dni_faze1_median=dni)
    df = pd.DataFrame(radky)[["trh", "strategie", "obdobi", "obchodu", "win", "prumer_obchod", "cagr", "sharpe", "maxdd", "pf", "v_pozici"]]
    df.to_csv(OUT / "hull_suite.csv", index=False)
    json.dump(mc, open(OUT / "hull_suite_mc.json", "w"), indent=1, ensure_ascii=False)
    print(df.round(2).to_string()); print(json.dumps(mc, indent=1))


if __name__ == "__main__":
    main()
