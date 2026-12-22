"""SV2: lineární regrese slabých signálů na 4 amerických indexech, učení jen na minulých letech. Prereg docs/strategie-sv2-regrese-prereg.md.
Použití: SV1_DATA=<adresář s Yahoo JSON vč. y_%5EVIX.json> python3 scripts/test_sv2_regrese.py (spouští se jednou)"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
sys.path.insert(0, str(Path(__file__).resolve().parent))
import strazce_dat as SD, test_sv1_videa as T1
from test_sv1_videa import DATA, TR, V, sh, let, radek, challenge
SHORT = .3
vix = T1.nacti("%5EVIX").close.shift(1)

def priznaky(d):
    r = d.close.pct_change(); s = r.rolling(60).std(); v = vix.reindex(d.index).ffill(); a = 252 ** .5
    X = pd.DataFrame({"x1 obrat × VIX": -(d.close.pct_change(5) / (s * 5 ** .5)) * v / v.rolling(250).mean(), "x2 VIX − skutečná vol": (v / 100 - r.rolling(20).std() * a) / (s * a),
                      "x3 trend 12 měsíců": d.close.pct_change(250) / (s * 250 ** .5)}).clip(-4, 4)
    return X, s, (r.shift(-1) / s)

F = {t: priznaky(d) for t, d in DATA.items()}; JM = list(F["US500"][0])

def predpovedi(konst=True):
    P = {t: pd.Series(np.nan, d.index) for t, d in DATA.items()}; K = {}
    for rok in range(2000, 2027):
        A, B = [], []
        for t, (X, s, y) in F.items():
            # cíl posledního dne roku R−1 je výnos prvního dne roku R → vynechat
            z = X.assign(y=y)["1991":f"{rok-1}"].iloc[:-1].dropna(); A.append(z[JM].values); B.append(z.y.values)
        A, B = np.vstack(A), np.concatenate(B); M = np.c_[np.ones(len(A)), A] if konst else A
        b = np.linalg.lstsq(M, B, rcond=None)[0]; rms = np.sqrt(np.mean((M @ b) ** 2)); K[rok] = b
        for t, (X, s, y) in F.items():
            x = X.loc[str(rok)].values; P[t].loc[str(rok)] = (np.c_[np.ones(len(x)), x] if konst else x) @ b / rms
    return P, pd.DataFrame(K, index=(["konstanta"] if konst else []) + JM).T

def model(P, nas=1.0, zpozd=False, hrube=False):
    R = {}
    for t, d in DATA.items():
        rt, sw = (0, 0) if hrube else TR[t][1:]; s = F[t][1]
        p = (P[t].clip(-2, 2) * (.01 / s).clip(upper=3)).fillna(0); noci = pd.Series(d.index, d.index).diff().dt.days.fillna(1)
        if zpozd:
            o = d.open.where(d.open > 0, d.close); q = p.shift(1).fillna(0); q2 = p.shift(2).fillna(0)
            r = q2 * (o / d.close.shift(1) - 1) + q * (d.close / o - 1); drz, zm = q2, q.diff().abs().fillna(0)
        else:
            q = p.shift(1).fillna(0); r = q * d.close.pct_change().fillna(0); drz, zm = q, p.diff().abs().fillna(0)
        R[t] = (r - zm * rt * nas / 2 / 1e4 - (drz.clip(lower=0) * sw + (-drz).clip(lower=0) * (0 if hrube else SHORT)) * noci / 1e4)["2000":]
    return pd.DataFrame(R).mean(axis=1)

if __name__ == "__main__":
    PR = "docs/strategie-sv2-regrese-prereg.md"; od, do = SD.otevri("us_indexy_1d", "OOS", PR, "SV2")
    P, KO = predpovedi(); b = model(P); g = model(P, hrube=True); out = {}
    OK = {"2000–2009": ("2000", "2009"), "2010–11/2026": (od, do), "2019–11/2026": ("2019", do), "6/2023–11/2026": ("2023-06", do)}
    out["okna"] = {k: {**radek(b[a:z]), "hrube": round(sh(g[a:z]), 2)} for k, (a, z) in OK.items()}
    b10 = b[od:do].copy(); b10[b10.nlargest(10).index] = 0
    out["zabití"] = {"2× spread": round(sh(model(P, nas=2)[od:do]), 2), "vstup na dalším otevření": round(sh(model(P, zpozd=True)[od:do]), 2), "bez 10 nejlepších dnů": round(sh(b10), 2)}
    # R² mimo vzorek: proti průměru z učení nahrazenému nulou (přísnější je nula, předpověď je škálovaná → korelace na druhou)
    z = pd.concat([pd.DataFrame({"p": P[t][od:do], "y": F[t][2][od:do]}) for t in DATA]).dropna(); out["korelace_predpovedi_s_vynosem"] = round(float(z.p.corr(z.y)), 4)
    out["podil_long"] = round(float((z.p > 0).mean() * 100)); out["koeficienty"] = {str(r): KO.loc[r].round(4).to_dict() for r in (2000, 2010, 2019, 2026)}
    out["bez_konstanty"] = {k: round(sh(model(predpovedi(False)[0])[a:z]), 2) for k, (a, z) in OK.items()}
    s = pd.read_csv(V / "s32_dny.csv", index_col=0, parse_dates=True).s14f; i = s.index.intersection(b.index); s, q = s[i], b[i]
    s, q = s * .01 / s.std(), q * .01 / q.std(); u = s + q; u = u * .01 / u.std(); z19 = i >= "2019"
    gg = np.random.default_rng(1); D2 = np.c_[s.values, u.values]; T = len(D2); B = []
    for _ in range(5000):
        k = (gg.integers(0, T, T // 20 + 1)[:, None] + np.arange(20)).ravel()[:T] % T; w = D2[k]; m = w.mean(0) / w.std(0); B.append(m[1] - m[0])
    out["s S14f"] = dict(korelace=round(float(np.corrcoef(s, q)[0, 1]), 2), sharpe_s14f=round(sh(s), 2), sharpe_spolu=round(sh(u), 2), sharpe_s14f_2019=round(sh(s[z19]), 2), sharpe_spolu_2019=round(sh(u[z19]), 2),
        p_ze_nepomuze=round(float((np.array(B) <= 0).mean()), 3), soucet_ve_dnech_ztraty_S14f=round(float(q[s < 0].sum() * 100), 1), challenge_s14f=challenge(s), challenge_spolu=challenge(u))
    x = b[od:do]; r = DATA["US500"].close.pct_change()[x.index].fillna(0); be = np.cov(x, r)[0, 1] / r.var(); al = x - be * r
    out["alfa"] = dict(beta=round(be, 2), alfa_rocne_pct=round(al.mean() * 25200, 1), t=round(sh(al) * let(al) ** .5, 2), drzeni_sp500=round(sh(r), 2))
    o = out["okna"]; h = out["s S14f"]
    out["kriteria"] = {"1": o["2010–11/2026"]["t"] >= 2, "2": o["2019–11/2026"]["sharpe"] > 0, "3": o["6/2023–11/2026"]["sharpe"] > 0, "4": h["soucet_ve_dnech_ztraty_S14f"] > 0, "5": h["sharpe_spolu"] > h["sharpe_s14f"] and h["p_ze_nepomuze"] < .10,
        "6": min(out["zabití"].values()) > 0, "7": h["challenge_spolu"] >= h["challenge_s14f"] + 3}
    out["strazce"] = SD.zapis("SV2", "us_indexy_1d", "OOS", PR, x.values)
    print(json.dumps(out, ensure_ascii=False, indent=1, default=str)); (V / "sv2_regrese.json").write_text(json.dumps(out, ensure_ascii=False, indent=1, default=lambda v: bool(v) if isinstance(v, np.bool_) else str(v)))
