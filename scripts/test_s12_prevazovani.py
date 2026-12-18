"""S12 test podle zamčené předregistrace docs/strategie-s12-prereg.md (převažování 60/40, obchod jen US500 ~ ES).
Čte JEN známá data (holdout je v jiném souboru a nečte se). Výstup: tisk + vysledky/s12_souhrn.json.
Použití: python3 scripts/test_s12_prevazovani.py"""
import json, hashlib, pathlib, numpy as np, pandas as pd
from math import erf, sqrt, e as EULER

CESTA = "/mnt/project-files/data/s12/s12_znama_es_zn.parquet"
SHA = "c2ad929c5ffd17782139e21767c5ff7b820f2bce2bbf41a75e9228bacb32da58"
assert hashlib.sha256(open(CESTA, "rb").read()).hexdigest() == SHA, "data se změnila"
VOL, STROP, SPREAD_B, SWAP_L_PT, SWAP_S_PT, SWAP_B = 0.10, 15.0, 0.6, 1.5918, 0.1285, 0.025
RNG = np.random.default_rng(12)

d = pd.read_parquet(CESTA)
P = {k: d.pivot(index="date", columns="trh", values=k) for k in ["r", "o", "h", "l", "c", "c_raw", "roll"]}
ok = P["r"].dropna().index
r = P["r"].loc[ok]; rE, rB = r.ES.values, r.ZN.values
cA = P["c"].ES.loc[ok].values if "c" in P else None; cE = P["c_raw"].ES.loc[ok].values; hE = P["h"].ES.loc[ok].values; lE = P["l"].ES.loc[ok].values
rollE = P["roll"].ES.loc[ok].fillna(False).values.astype(bool)
dat = pd.DatetimeIndex(ok); n = len(dat)
assert dat.max() < pd.Timestamp("2025-12-01")
mes = dat.to_period("M")
posl = np.r_[mes[1:] != mes[:-1], True]
prvni = np.r_[True, mes[1:] != mes[:-1]]
od_konce = pd.Series(1, index=dat).groupby(mes).cumcount(ascending=False).values
noci = np.r_[np.diff(dat.values).astype("timedelta64[D]").astype(int), 1]   # noci od t do t+1

def drift(reset):
    w = np.empty(n); x = 0.6
    for t in range(n):
        x = x * (1 + rE[t]) / (x * (1 + rE[t]) + (1 - x) * (1 + rB[t])); w[t] = x
        if reset(t, x): x = 0.6
    return w - 0.6
cal = drift(lambda t, x: posl[t])
thr = np.mean([drift(lambda t, x, dl=dl: abs(x - 0.6) >= dl - 1e-12) for dl in np.arange(0, 0.02501, 0.001)], axis=0)
wk4 = od_konce <= 4

def vahy(slozky=("thr", "cal", "d1")):
    wt = np.clip(-thr / 0.015, -1, 1) if "thr" in slozky else np.zeros(n)
    wc = np.where(wk4, -np.sign(cal), 0.0) if "cal" in slozky else np.zeros(n)
    w = (wt + wc) / 2 if ("thr" in slozky and "cal" in slozky) else (wt if "thr" in slozky else wc / 2)
    if "d1" in slozky:
        for t in range(5, n):
            if prvni[t]: w[t - 1] = np.sign(cal[t - 5])
    return w          # w[t] = váha rozhodnutá na close t, drží se přes den t+1

def simul(w, zpozdeni=0, nasobek=1.0, vol=VOL):
    if zpozdeni: w = np.r_[np.zeros(zpozdeni), w[:-zpozdeni]]
    u = np.r_[0, w[:-1] * rE[1:]]                                    # výnos jednotkové váhy v den t
    sd = pd.Series(u).rolling(60).std().shift(1).values * np.sqrt(252)   # do dne t−1 → páka pro rozhodnutí na close t
    sd = np.r_[sd[1:], np.nan]                                        # páka na close t používá u do dne t (ne t+1)
    L = np.where(np.isfinite(sd) & (sd > 0), vol / sd, 0.0)
    N = np.clip(L * w, -STROP, STROP)                                 # nominál / equity, drží se přes t+1
    Nh = np.r_[0, N[:-1]]                                             # pozice držená během dne t
    hr = Nh * rE
    spread = np.abs(np.diff(np.r_[0, N])) * SPREAD_B / cE             # náklad při změně na close t
    spread = np.r_[0, spread[:-1]]                                    # zaúčtovat do dne t+1 spolu s výnosem
    sw_l = np.maximum(SWAP_L_PT / cE, SWAP_B / 365); sw_s = np.maximum(SWAP_S_PT / cE, SWAP_B / 365)
    swap = np.where(N > 0, N * sw_l, -N * sw_s) * noci
    swap = np.r_[0, swap[:-1]]
    ci = hr - nasobek * (spread + swap)
    cprev = np.r_[np.nan, cA[:-1]]                                    # h/l jsou zpětně upravené jako c
    mae = np.where(Nh > 0, Nh * (lE / cprev - 1), Nh * (hE / cprev - 1))
    mae = np.where(rollE | ~np.isfinite(mae), np.minimum(hr, 0), mae)
    mae = np.minimum(mae, 0) - nasobek * (spread + swap)
    return pd.DataFrame({"hr": hr, "ci": ci, "nak": nasobek * (spread + swap), "mae": mae, "N": Nh}, index=dat).iloc[61:]

def sharpe(x): x = np.asarray(x); return float(x.mean() / x.std() * np.sqrt(252)) if x.std() > 0 else 0.0
OBD = {"IS 2010–19": ("2010", "2020-01-01"), "OOS-A 2020–03/2023": ("2020-01-01", "2023-03-18"),
       "OOS-B 03/2023–11/2025": ("2023-03-18", "2025-12-01"), "po zveřejnění 03–11/2025": ("2025-03-01", "2025-12-01"),
       "2020–11/2025": ("2020-01-01", "2025-12-01"), "celé": ("2010", "2025-12-01")}
def vyrez(s, k): a, b = OBD[k]; return s[(s.index >= a) & (s.index < b)]

w = vahy(); H = simul(w)
V = {"hlavní": H, "zpoždění 1 den": simul(w, 1), "2× náklady": simul(w, nasobek=2.0),
     "jen Threshold": simul(vahy(("thr",))), "jen Calendar": simul(vahy(("cal",))), "Calendar+den1": simul(vahy(("cal", "d1")))}
vys = {"sharpe_hrube": {v: round(sharpe(s.hr), 3) for v, s in V.items()}, "sharpe": {v: {k: round(sharpe(vyrez(s.ci, k)), 3) for k in OBD} for v, s in V.items()}}
for v, x in vys["sharpe"].items(): print(f"{v:16}", "  ".join(f"{k}: {y:+.2f}" for k, y in x.items()))

c = H.ci
vys["rocne_cisty_pct"] = round(c.mean() * 252 * 100, 2); vys["vol_pct"] = round(c.std() * np.sqrt(252) * 100, 2)
akt = H.N != 0
vys["hruby_vs_naklad_bp_akt_den"] = [round(H.hr[akt].mean() * 1e4, 2), round(H.nak[akt].mean() * 1e4, 2)]
x = 0.0
for m in np.arange(1, 30, 0.25):
    if sharpe(simul(w, nasobek=m).ci) <= 0: x = m; break
vys["break_even_nasobek_nakladu"] = x
ob = vyrez(H.ci, "OOS-B 03/2023–11/2025").values; B = 20; bs = []
for _ in range(10000):
    i = RNG.integers(0, len(ob) - B, size=len(ob) // B + 1)
    bs.append(sharpe(np.concatenate([ob[j:j + B] for j in i])[:len(ob)]))
vys["oosb_bootstrap_90"] = [round(float(np.percentile(bs, 5)), 3), round(float(np.percentile(bs, 95)), 3)]

# permutace měsíčních bloků vah
mesice = [np.where(mes == m)[0] for m in mes.unique()]
sh0 = sharpe(H.ci); perm = []
for _ in range(2000):        # 2 000 (ne 10 000): každá permutace = celá simulace; p přesnost ±0,005 (ODHAD)
    poradi = RNG.permutation(len(mesice)); wp = np.zeros(n); pos = 0
    for b in poradi:
        blk = w[mesice[b]]; k = min(len(blk), n - pos); wp[pos:pos + k] = blk[:k]; pos += k
    perm.append(sharpe(simul(wp).ci))
vys["permutace_p"] = round(float((np.array(perm) >= sh0).mean()), 4)

# DSR
T = len(c); srd = c.mean() / c.std(); sk = float(((c - c.mean()) ** 3).mean() / c.std() ** 3)
ku = float(((c - c.mean()) ** 4).mean() / c.std() ** 4); Nt = 127; g = 0.5772156649
from statistics import NormalDist as ND
Vsr = (1 + srd ** 2 / 2) / T
sr0 = sqrt(Vsr) * ((1 - g) * ND().inv_cdf(1 - 1 / Nt) + g * ND().inv_cdf(1 - 1 / (Nt * EULER)))
vys["dsr"] = round(ND().cdf((srd - sr0) * sqrt(T - 1) / sqrt(1 - sk * srd + (ku - 1) / 4 * srd ** 2)), 4)
vys["sr0_rocne"] = round(sr0 * sqrt(252), 3)
roky = (1 + c).groupby(c.index.year).prod() - 1
vys["roky_pct"] = {int(k): round(v * 100, 2) for k, v in roky.items()}
vys["korelace_s_ES"] = round(float(np.corrcoef(c, rE[61:])[0, 1]), 3)
vys["paka"] = {"median": round(float(H.N.abs().median()), 2), "p95": round(float(H.N.abs().quantile(0.95)), 2),
               "pct_u_stropu": round(float((H.N.abs() >= STROP - 1e-9).mean() * 100), 2)}
rv = pd.Series(rE, index=dat).rolling(20).std().shift(1).reindex(c.index)
vys["sharpe_dle_kvartilu_vol_ES"] = [round(sharpe(c[q]), 2) for q in [rv.rank(pct=True).between(a, a + 0.25, inclusive="right") for a in (0, .25, .5, .75)]]

# FTMO MC (vektorově přes cesty)
def mc(ci, mae, akt, okno, cest=20000, blok=20):
    nd = len(ci); E = np.ones(cest); faze = np.zeros(cest, int); dny = np.zeros(cest, int)
    stav = np.zeros(cest, int)              # 0 běží, 1 prošel, −1 padl
    zac = RNG.integers(0, nd - blok, size=cest)
    for t in range(okno):
        if t % blok == 0 and t: zac = RNG.integers(0, nd - blok, size=cest)
        i = zac + t % blok; b = stav == 0
        low = E * (1 + mae[i]); start_den = E.copy()
        padl = b & ((low <= start_den - 0.03) | (low <= 0.90))
        E = np.where(b, E * (1 + ci[i]), E); dny = np.where(b & akt[i], dny + 1, dny)
        stav[padl] = -1; b = stav == 0
        cil = np.where(faze == 0, 1.10, 1.06)
        hotovo = b & (E >= cil) & (dny >= 4)
        stav[hotovo & (faze == 1)] = 1
        f0 = hotovo & (faze == 0); faze[f0] = 1; E[f0] = 1.0; dny[f0] = 0
    return float((stav == 1).mean())
vys["ftmo"] = {}
for vnm, vv in [("vol 10 %", VOL), ("vol 6 %", 0.06), ("vol 14 %", 0.14)]:
    S = H if vv == VOL else simul(w, vol=vv)
    ci, mae, ak = S.ci.values, S.mae.values, (S.N != 0).values
    nula = ci - ci.mean(); oosb = ci - ci.mean() + vyrez(S.ci, "OOS-B 03/2023–11/2025").mean()
    for okno in (126, 252):
        vys["ftmo"][f"{vnm} / {okno} d"] = {"strategie": mc(ci, mae, ak, okno), "nulova_vyhoda": mc(nula, mae - ci.mean(), ak, okno),
                                          "s_prumerem_OOSB": mc(oosb, mae - ci.mean() + vyrez(S.ci, "OOS-B 03/2023–11/2025").mean(), ak, okno)}
        print(vnm, okno, vys["ftmo"][f"{vnm} / {okno} d"])

k = vys["sharpe"]; f = vys["ftmo"]["vol 10 % / 252 d"]
krit = {
    "1 celé ≥ 0,7": k["hlavní"]["celé"] >= 0.7,
    "2 OOS-B ≥ 0,4 a bootstrap dolní ≥ −0,3 a 2020–25 ≥ 0,5": k["hlavní"]["OOS-B 03/2023–11/2025"] >= 0.4 and vys["oosb_bootstrap_90"][0] >= -0.3 and k["hlavní"]["2020–11/2025"] >= 0.5,
    "3 zpoždění > 0,3": k["zpoždění 1 den"]["celé"] > 0.3,
    "4 2× náklady ≥ 0,5": k["2× náklady"]["celé"] >= 0.5,
    "5 hrubý ≥ 3× náklad": vys["hruby_vs_naklad_bp_akt_den"][0] >= 3 * vys["hruby_vs_naklad_bp_akt_den"][1],
    "6 permutace p < 0,05": vys["permutace_p"] < 0.05,
    "7 FTMO +10 p. b. (i s OOS-B)": f["strategie"] >= f["nulova_vyhoda"] + 0.10 and f["s_prumerem_OOSB"] >= f["nulova_vyhoda"] + 0.10,
    "8 DSR ≥ 0,95": vys["dsr"] >= 0.95,
    "9 žádný rok < −6 %": min(vys["roky_pct"].values()) > -6,
    "10 Threshold-only 2020–25 ≥ 0,3": k["jen Threshold"]["2020–11/2025"] >= 0.3}
vys["kriteria"] = krit; vys["splneno"] = f"{sum(krit.values())}/10"
for a, b in krit.items(): print(("ANO " if b else "NE  ") + a)
print(json.dumps({x: vys[x] for x in vys if x not in ("sharpe", "kriteria", "ftmo")}, ensure_ascii=False))
pathlib.Path("vysledky").mkdir(exist_ok=True)
json.dump(vys, open("vysledky/s12_souhrn.json", "w"), ensure_ascii=False, indent=1, default=bool)
