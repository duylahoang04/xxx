"""S13 v2 dle docs/strategie-s13v2-prereg.md (verdikt runs/S13v2/verdikt.md). Holdout (>= 2025-12-01 NY) se nečte.
Použití: python3 scripts/test_s13v2.py   (zapisuje vysledky/s13v2_souhrn.json)"""
import json, itertools, numpy as np, pandas as pd
from math import sqrt, e as EULER
from statistics import NormalDist as ND
RNG = np.random.default_rng(1302); KONEC = "2025-12-01"
# ---- signál S12 beze změny (zkopírováno z scripts/test_s13_seance.py) ----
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
# ---- okna (vstup = open svíčky v hodinu a, výstup = close svíčky v hodinu b; ET) ----
OKNA = {"1": (10, 15), "2": (9, 15), "3": (10, 14), "4": (9, 14)}
# náklad za den (vstup+výstup) na 1× nominál: max(podlaha, body/cena) – body = 2 ticky skluz + poplatek (ODHAD 5 USD RT)
NAKL = {"ES": (1.6e-4, 0.5 + 5 / 50), "NQ": (2.0e-4, 0.5 + 5 / 20)}
def denni(px, o, hcol, lcol, c, idc, cena):
    hr = px.index.hour; px = px.assign(den=px.index.normalize().tz_localize(None), hr=hr); out = {}
    for k, (a, b) in OKNA.items():
        x = px[(px.hr >= a) & (px.hr <= b)].groupby("den").agg(o=(o, "first"), c=(c, "last"), hi=(hcol, "max"), lo=(lcol, "min"),
                                                                  id=(idc, "nunique"), h0=("hr", "min"), h1=("hr", "max"), P=(cena, "last"))
        x = x[(x.id == 1) & (x.h0 == a) & (x.h1 == b)]
        out[k] = pd.DataFrame({"r": x.c / x.o - 1, "mae_l": x.lo / x.o - 1, "mae_s": x.hi / x.o - 1, "P": x.P})
    return out
h = pd.read_parquet("/mnt/project-files/data/s12f/es_zn_1h.parquet"); h = h[h.symbol == "ES.v.0"]
h.index = h.index.tz_convert("America/New_York"); h = h[h.index < KONEC]
ES = denni(h, "open", "high", "low", "close", "instrument_id", "close")
q = pd.read_parquet("/mnt/project-files/data/nq_1m_2010-2026_adj.parquet", columns=["o", "h", "l", "c", "c_raw", "kontrakt"])
q.index = q.index.tz_convert("America/New_York"); q = q[q.index < KONEC]
NQ = denni(q, "o", "h", "l", "c", "kontrakt", "c_raw"); del q
def bt(S, wser, trh, nas=1.0, vol=0.10, strop=3.0):
    x = S.copy(); x["w"] = wser.reindex(x.index.union(wser.index)).ffill().shift(1).reindex(x.index)  # váha z UTC close t−1
    x = x.dropna(); u = x.w * x.r
    L = (vol / (u.rolling(60).std().shift(1) * np.sqrt(252))).clip(upper=strop / x.w.abs().clip(lower=1e-9)).fillna(0)
    N = (L * x.w).clip(-strop, strop); pod, body = NAKL[trh]; nk = np.maximum(pod, body / x.P)
    x["hr"] = N * x.r; x["ci"] = N * x.r - nas * nk * N.abs(); x["N"] = N
    x["mae"] = np.where(N > 0, N * x.mae_l, N * x.mae_s) - nas * nk * N.abs()
    return x.iloc[61:]
sh = lambda s: float(s.mean() / s.std() * np.sqrt(252)) if len(s) > 2 and s.std() > 0 else 0.0
v = {"naklad_bp_prumer": {}}
BE = {k: bt(S, W, "ES") for k, S in ES.items()}; BN = {k: bt(S, W, "NQ") for k, S in NQ.items()}
for k in OKNA: v["naklad_bp_prumer"][f"E{k}"] = round(float(((BE[k].hr - BE[k].ci) / BE[k].N.abs().replace(0, np.nan)).mean() * 1e4), 2)
IS = lambda s: s[(s.index < "2017-01-01")]
v["IS"] = {f"E{k}": {"hruby": round(sh(IS(B.hr)), 3), "cisty": round(sh(IS(B.ci)), 3), "dni": int(len(IS(B)))} for k, B in BE.items()}
best_is = max(OKNA, key=lambda k: sh(IS(BE[k].ci)))
K = {"K0": sh(IS(BE[best_is].hr)) >= 0.5 and sh(IS(BE[best_is].ci)) >= 0.3}; v["K0_okno"] = f"E{best_is}"
def wf(BB, volba):
    return pd.concat([BB[volba[Y]][(BB[volba[Y]].index >= f"{Y}-01-01") & (BB[volba[Y]].index < f"{Y + 1}-01-01")] for Y in volba])
if not K["K0"]:
    v["stop"] = "K0 neprošla → WF se nespouští, S13 uzavřena (stop pravidlo)"
else:
    volba = {Y: max(OKNA, key=lambda k: sh(BE[k].ci[BE[k].index < f"{Y}-01-01"])) for Y in range(2017, 2026)}
    v["wf_volba"] = {Y: f"E{k}" for Y, k in volba.items()}
    H = wf(BE, volba); c = H.ci
    v["oos_cisty"] = sh(c); v["oos_hruby"] = sh(H.hr); v["oos_2017_19"] = sh(c[c.index < "2020"]); v["oos_2020_25"] = sh(c[c.index >= "2020"])
    v["rocne_pct"] = float(c.mean() * 252 * 100); v["vol_pct"] = float(c.std() * np.sqrt(252) * 100)
    K["K1"] = v["oos_cisty"] >= .5 and v["oos_2017_19"] > 0 and v["oos_2020_25"] >= .3
    lo = H.r * H.N.abs().mean(); X = np.column_stack([np.ones(len(H)), lo]); bb = np.linalg.lstsq(X, c, rcond=None)[0]; e = c - X @ bb
    se = np.sqrt(np.diag(np.linalg.inv(X.T @ X)) * e.var()); v["alfa_t"] = float(bb[0] / se[0]); v["long_only_sharpe"] = sh(H.r); K["K2"] = v["alfa_t"] >= 2
    # PBO / CSCV, 16 bloků, E1–E4
    M = pd.concat({k: BE[k].ci for k in OKNA}, axis=1).dropna(); bl = np.array_split(np.arange(len(M)), 16); lg = []
    for comb in itertools.combinations(range(16), 8):
        i1 = np.concatenate([bl[j] for j in comb]); i2 = np.concatenate([bl[j] for j in range(16) if j not in comb])
        s1 = M.iloc[i1].mean() / M.iloc[i1].std(); s2 = M.iloc[i2].mean() / M.iloc[i2].std()
        om = s2.rank()[s1.idxmax()] / (len(OKNA) + 1); lg.append(np.log(om / (1 - om)))
    v["pbo"] = float((np.array(lg) <= 0).mean()); K["K3"] = v["pbo"] <= .30
    # DSR (vzorec z scripts/test_s12_prevazovani.py), N = 141
    def dsr(c, Nt):
        T = len(c); srd = c.mean() / c.std(); sk = float(((c - c.mean()) ** 3).mean() / c.std() ** 3); ku = float(((c - c.mean()) ** 4).mean() / c.std() ** 4)
        g = 0.5772156649; sr0 = sqrt((1 + srd ** 2 / 2) / T) * ((1 - g) * ND().inv_cdf(1 - 1 / Nt) + g * ND().inv_cdf(1 - 1 / (Nt * EULER)))
        return ND().cdf((srd - sr0) * sqrt(T - 1) / sqrt(1 - sk * srd + (ku - 1) / 4 * srd ** 2)), sr0 * sqrt(252)
    v["dsr_N141"], v["sr0_N141"] = dsr(c, 141); K["K4"] = v["dsr_N141"] >= .5
    A = pd.concat({**{f"E{k}": BE[k].ci for k in OKNA}, **{f"N{k}": BN[k].ci for k in OKNA}}, axis=1).dropna().corr().values
    rho = float(A[np.triu_indices(8, 1)].mean()); v["rho_prumer"] = rho; v["N_eff_nove"] = rho + (1 - rho) * 8
    v["dsr_Neff"] = dsr(c, 133 + v["N_eff_nove"])[0]
    def var(wser, nas=1.0): return sh(wf({k: bt(S, wser, "ES", nas) for k, S in ES.items()}, volba).ci)
    v["obraceny"] = var(-W); v["posun5"] = var(W.shift(5).fillna(0)); v["zpozdeni"] = var(W.shift(1).fillna(0))
    K["K5"] = v["obraceny"] < 0 and v["posun5"] < v["oos_cisty"] / 2 and v["zpozdeni"] > 0
    v["naklady2x"] = var(W, 2.0); m = c.groupby(c.index.to_period("M")).sum(); v["bez_nejl_mesice"] = sh(c[c.index.to_period("M") != m.idxmax()])
    v["roky_pct"] = {str(k): round(float(x * 100), 2) for k, x in c.groupby(c.index.year).sum().items()}
    K["K6"] = v["naklady2x"] >= .3 and v["bez_nejl_mesice"] >= .4 and min(v["roky_pct"].values()) >= -6
    def mc(ci, mae, okno=252, cest=20000, blok=20):
        nd = len(ci); E = np.ones(cest); mx = np.ones(cest); st = np.zeros(cest, int); best = np.zeros(cest); zac = RNG.integers(0, nd - blok, cest)
        for t in range(okno):
            if t % blok == 0 and t: zac = RNG.integers(0, nd - blok, cest)
            i = zac + t % blok; b = st == 0; lim = np.minimum(mx - 0.03, 1.0)
            padl = b & (E * (1 + mae[i]) <= lim); st[padl] = -1; b = st == 0
            p = E * ci[i]; E = np.where(b, E + p, E); best = np.where(b, np.maximum(best, p), best); mx = np.where(b, np.maximum(mx, E), mx)
            ok = b & (E >= 1.06) & (best <= 0.4 * (E - 1)); st[ok] = 1
        return float((st == 1).mean())
    ci, mae = c.values, H.mae.values
    v["ftmo_strategie"] = mc(ci, mae); v["ftmo_nula"] = mc(ci - ci.mean(), mae - ci.mean()); K["K7"] = v["ftmo_strategie"] >= v["ftmo_nula"] + .10
    v["nq_cisty"] = sh(wf(BN, volba).ci); K["K8"] = v["nq_cisty"] >= .3
    v["stabilita_max_let"] = int(pd.Series(volba).value_counts().max()); K["K9"] = v["stabilita_max_let"] >= 6
v["kriteria"] = {k: bool(x) for k, x in K.items()}; v["splneno"] = f"{sum(K.values())}/{len(K)} (z 10)"
v["verdikt"] = "PROŠLA" if len(K) == 10 and all(K.values()) else "NEPROŠLA → S13 uzavřena"
r3 = lambda x: round(x, 3) if isinstance(x, float) else x
print(json.dumps({k: r3(x) for k, x in v.items()}, ensure_ascii=False))
json.dump({k: r3(x) for k, x in v.items()}, open("vysledky/s13v2_souhrn.json", "w"), ensure_ascii=False, indent=1, default=str)
