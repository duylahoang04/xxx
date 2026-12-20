"""S13 dle docs/strategie-s13-prereg.md. Holdout (>= 2025-12-01) se nečte. Použití: python3 scripts/test_s13_seance.py"""
import json, numpy as np, pandas as pd
RNG = np.random.default_rng(13); NAK = 1.6e-4
d = pd.read_parquet("/mnt/project-files/data/s12/s12_znama_es_zn.parquet")
r = d.pivot(index="date", columns="trh", values="r").dropna(); dat = pd.DatetimeIndex(r.index)
rE, rB = r.ES.values, r.ZN.values; n = len(r)
mes = dat.to_period("M"); posl = np.r_[mes[1:] != mes[:-1], True]; prvni = np.r_[True, mes[1:] != mes[:-1]]
okon = pd.Series(1, index=dat).groupby(mes).cumcount(ascending=False).values
def drift(reset):
    w = np.empty(n); x = .6
    for t in range(n):
        x = x * (1 + rE[t]) / (x * (1 + rE[t]) + (1 - x) * (1 + rB[t])); w[t] = x
        if reset(t, x): x = .6
    return w - .6
cal = drift(lambda t, x: posl[t]); thr = np.mean([drift(lambda t, x, dl=dl: abs(x - .6) >= dl - 1e-12) for dl in np.arange(0, .02501, .001)], axis=0)
w = (np.clip(-thr / .015, -1, 1) + np.where(okon <= 4, -np.sign(cal), 0)) / 2
for t in range(5, n):
    if prvni[t]: w[t - 1] = np.sign(cal[t - 5])
W = pd.Series(w, index=dat)
h = pd.read_parquet("/mnt/project-files/data/s12f/es_zn_1h.parquet"); h = h[h.symbol == "ES.v.0"]
h.index = h.index.tz_convert("America/New_York"); h = h[h.index < "2025-12-01"]
h["den"] = h.index.normalize().tz_localize(None); hr = h.index.hour
a = h[hr == 10].groupby("den").agg(o=("open", "first"), id1=("instrument_id", "first"))
b = h[(hr >= 10) & (hr <= 15)].groupby("den").agg(hi=("high", "max"), lo=("low", "min"), id2=("instrument_id", "nunique"))
c = h[hr == 15].groupby("den").agg(c=("close", "last"))
S = a.join(b).join(c).dropna(); S = S[S.id2 == 1]
S["r"] = S.c / S.o - 1; S["mae_l"] = S.lo / S.o - 1; S["mae_s"] = S.hi / S.o - 1
def bt(wser, nas=1.0, vol=0.10, strop=3.0):
    x = S.copy(); x["w"] = wser.reindex(x.index.union(wser.index)).ffill().shift(1).reindex(x.index)  # váha z UTC close t−1
    x = x.dropna(); u = x.w * x.r
    L = (vol / (u.rolling(60).std().shift(1) * np.sqrt(252))).clip(upper=strop / x.w.abs().clip(lower=1e-9)).fillna(0)
    N = (L * x.w).clip(-strop, strop)
    x["ci"] = N * x.r - nas * NAK * N.abs(); x["N"] = N
    x["mae"] = np.where(N > 0, N * x.mae_l, N * x.mae_s) - nas * NAK * N.abs()
    return x.iloc[61:]
sh = lambda s: float(s.mean() / s.std() * np.sqrt(252)) if s.std() > 0 else 0.0
H = bt(W); v = {}
v["sharpe_cele"] = sh(H.ci); v["sharpe_2020_25"] = sh(H.ci[H.index >= "2020"]); v["sharpe_2010_19"] = sh(H.ci[H.index < "2020"])
v["sharpe_po_03_2023"] = sh(H.ci[H.index >= "2023-03-18"])
lo = H.r * H.N.abs().mean()                                  # long-only ve stejném okně
X = np.column_stack([np.ones(len(H)), lo]); bb = np.linalg.lstsq(X, H.ci, rcond=None)[0]; e = H.ci - X @ bb
se = np.sqrt(np.diag(np.linalg.inv(X.T @ X)) * e.var()); v["alfa_t"] = float(bb[0] / se[0]); v["long_only_sharpe"] = sh(H.r)
v["obraceny"] = sh(bt(-W).ci); v["posun5"] = sh(bt(W.shift(5).fillna(0)).ci); v["zpozdeni"] = sh(bt(W.shift(1).fillna(0)).ci)
v["naklady2x"] = sh(bt(W, nas=2).ci)
m = H.ci.groupby(H.index.to_period("M")).sum(); v["bez_nejl_mesice"] = sh(H.ci[H.index.to_period("M") != m.idxmax()])
v["rocne_pct"] = float(H.ci.mean() * 252 * 100); v["vol_pct"] = float(H.ci.std() * np.sqrt(252) * 100)
def mc(ci, mae, okno=252, cest=20000, blok=20):
    nd = len(ci); E = np.ones(cest); mx = np.ones(cest); st = np.zeros(cest, int); best = np.zeros(cest); zac = RNG.integers(0, nd - blok, cest)
    for t in range(okno):
        if t % blok == 0 and t: zac = RNG.integers(0, nd - blok, cest)
        i = zac + t % blok; b = st == 0; lim = np.minimum(mx - 0.03, 1.0)
        padl = b & (E * (1 + mae[i]) <= lim); st[padl] = -1; b = st == 0
        p = E * ci[i]; E = np.where(b, E + p, E); best = np.where(b, np.maximum(best, p), best); mx = np.where(b, np.maximum(mx, E), mx)
        ok = b & (E >= 1.06) & (best <= 0.4 * (E - 1)); st[ok] = 1
    return float((st == 1).mean())
ci, mae = H.ci.values, H.mae.values
v["ftmo_strategie"] = mc(ci, mae); v["ftmo_nula"] = mc(ci - ci.mean(), mae - ci.mean())
K = {"1": v["sharpe_cele"] >= .4 and v["sharpe_2020_25"] >= .3, "2": v["alfa_t"] >= 2, "3": v["obraceny"] < 0 and v["posun5"] < v["sharpe_cele"] / 2,
     "4": v["zpozdeni"] > 0, "5": v["naklady2x"] > .2, "6": v["bez_nejl_mesice"] >= .3, "7": v["ftmo_strategie"] >= v["ftmo_nula"] + .10}
v["kriteria"] = K; v["splneno"] = f"{sum(K.values())}/7"
print(json.dumps({k: (round(x, 3) if isinstance(x, float) else x) for k, x in v.items()}, ensure_ascii=False))
json.dump(v, open("vysledky/s13_souhrn.json", "w"), ensure_ascii=False, indent=1, default=bool)
