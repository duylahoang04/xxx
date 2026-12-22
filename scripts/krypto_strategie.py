"""Tři nové krypto strategie na 10 největších mincích podle tehdejšího stavu trhu (docs/strategie-s33-prereg.md).
T trend, L nákup po likvidacích, N short nově uvedených mincí. Všechno vrací denní výnosy (UTC) po nákladech."""
import numpy as np, pandas as pd
from krypto_vesmir import MIMO, je_krypto, nacti, vesmir

FEE = 5e-4  # taker Binance USDT-M, základní úroveň


def sharpe(x): return float(x.mean() / x.std() * 365 ** .5)


def trend(O, Q, F, N=10, dny=(7, 14, 28), slip=1e-4, nas=1.0, zpozdeni=0):
    """Směr = průměr znamének výnosů za 7, 14 a 28 dní; velikost 2 % denní volatility na minci / N. Vstup na otevření dne."""
    U = vesmir(O, Q, N); L = np.log(O); v = L.diff().rolling(30).std(); R = O.shift(-1) / O - 1
    w = (sum(np.sign(L.diff(n)) for n in dny) / len(dny) * .02 / v / N).where(U).shift(zpozdeni).where(R.notna()).fillna(0)
    return (w * (R - F)).sum(axis=1) - w.diff().abs().sum(axis=1) * (FEE + slip) * nas


def novacci(O, Q, F, od=7, do=90, obrat=5e6, slip=5e-4, nas=1.0, od_data="2020-06-01"):
    """Short každé nové mince od 7. do 90. dne po uvedení, proti tomu stejně velký long BTC. Nejvýš 10 % na minci."""
    p = O.apply(lambda x: x.first_valid_index()); s = [c for c in je_krypto(O) if p[c] > pd.Timestamp(od_data, tz="UTC")]
    vek = pd.DataFrame({c: (O.index - p[c]).days for c in s}, index=O.index); X = (O.shift(-1) / O - 1 - F); R = X[s]
    M = (vek >= od) & (vek < do) & R.notna() & (Q[s].shift(1) > obrat); w = M.div(M.sum(axis=1).clip(lower=10), axis=0); h = w.sum(axis=1)
    return -(w * R.fillna(0)).sum(axis=1) + h * X["BTCUSDT"].fillna(0) - (w.diff().abs().sum(axis=1) * (FEE + slip) + h.diff().abs() * (FEE + 1e-4)) * nas


def likvidace_priprav(sl, U, od, do, okna=(4,), zpoz=1):
    """Pro každou minci z tehdejší top 10: hodinový pohyb v násobcích σ (7 dnů), změna otevřených pozic za hodinu a výnosy z příští svíčky."""
    f = [("t", ">=", pd.Timestamp(od, tz="UTC") - pd.Timedelta("9D")), ("t", "<", pd.Timestamp(do, tz="UTC"))]
    c5 = pd.read_parquet(f"{sl}/vesmir_5m.parquet", columns=["t", "s", "o", "c"], filters=f)
    m = pd.read_parquet(f"{sl}/vesmir_oi.parquet"); m["t"] = pd.to_datetime(m.create_time, utc=True) - pd.Timedelta("5min")
    m = {s: g.drop_duplicates("t").set_index("t").sum_open_interest for s, g in m.groupby("symbol")}; r = []
    for s, d in c5.groupby("s"):
        if s not in m: continue
        d = d.drop_duplicates("t").set_index("t").asfreq("5min"); l = np.log(d.c); q = m[s].reindex(d.index); q = np.log(q.where(q > 0))
        x = pd.DataFrame({"s": s, "z": l.diff(12) / (l.diff().rolling(2016, min_periods=1000).std() * 12 ** .5), "oi": q.diff(12),
                          **{f"v{h}": d.o.shift(-zpoz - 12 * h) / d.o.shift(-zpoz) - 1 for h in okna}}).iloc[2::3]
        v = U[s].reindex(x.index.floor("D")).fillna(False).values.astype(bool); r.append(x[v & (x.index >= pd.Timestamp(od, tz="UTC"))].dropna())
    return pd.concat(r).rename_axis("t").reset_index()


def likvidace_udalosti(x, z=4.0, oi=-0.03, h=4):
    """Hodinový pád > z σ a zároveň úbytek otevřených pozic > 3 % za tu hodinu (kontrola každých 15 minut). Nákup na otevření další 5min
    svíčky, prodej po h hodinách. Na minci nejvýš jeden obchod naráz."""
    x = x[(x.z < -z) & (x.oi < oi)].sort_values("t"); r = []; dalsi = {}
    for i, t, s in zip(x.index, x.t, x.s):
        if t >= dalsi.get(s, t): r.append(i); dalsi[s] = t + pd.Timedelta(hours=h)
    return x.loc[r].assign(hrube=lambda y: y[f"v{h}"])


def likvidace_denne(e, od, do, na_minci=0.10, naklady=16e-4):
    """10 % účtu na minci, tam i zpět 0,16 % (0,10 % poplatky + 0,06 % skluz v panice, ODHAD). Výnos patří dni vstupu."""
    x = (e.hrube - naklady) * na_minci
    return x.groupby(e.t.dt.floor("D")).sum().reindex(pd.date_range(od, do, tz="UTC", inclusive="left"), fill_value=0.0)
