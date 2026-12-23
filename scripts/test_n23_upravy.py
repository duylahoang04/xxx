"""N23U: pět úprav průlomu swingu z N23, aby vydělával i v letech 2010–2017 (Duy 23. 12. 2026 18:52). Prereg docs/test-n23-upravy-prereg.md.
  python3 scripts/test_n23_upravy.py -> jeden běh na NQ a S&P, jen se zamčenou předregistrací -> vysledky/n23_upravy.json"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
K = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(K / "scripts"))
import strazce_dat as SD, test_n23 as N  # noqa: E402
P = "docs/test-n23-upravy-prereg.md"; OB = {"2010-17": ("2010", "2018"), "2018+": ("2018", "2027")}; NAKL = {"nq_1m": 1.95 / 25000, "es_1m": 1.10 / 6900}
UPRAVY = {"původní": {}, "A jen ve volatilních obdobích": dict(vol=True), "B jen ve směru trendu 200 dnů": dict(trend=True), "C jen americká seance": dict(den=True), "D nechat zisk běžet": dict(cil=1e6, stop=4.), "E stop stejně velký jako cíl": dict(stop=2.)}


def obchody(X, vol=False, trend=False, den=False, cil=2., stop=8.):
    """Jen průlom swingu. Filtry znají jen včerejšek: volatilita 20 dnů nad mediánem posledních 252 dnů, závěr nad/pod průměrem 200 dnů."""
    lh, ll = (a.copy() for a in X.hladiny(78)); at = X.at.copy(); C = X.D.c; i = lambda q: q.reindex(X.ses, method="ffill").values
    if vol: at[~(i((X.vol >= X.vol.rolling(252).median()).astype(float)) == 1)] = np.nan
    if den: at[(X.m < 510) | (X.m >= 900)] = np.nan
    if trend: t = i(np.sign(C - C.rolling(200).mean()).shift()); lh[~(t > 0)] = 1e12; ll[~(t < 0)] = -1e12
    T = pd.DataFrame(N.beh(*X.a, X.m, X.nova, np.zeros(len(X.m)), lh, ll, at, 1020, .0025, True, False, 900, cil, stop), columns=["i", "j", "smer", "mo", "e", "x"]); T["den"] = X.ses[T.i]; T["r"] = T.smer * (T.x / T.e - 1); return T


def serie(X, T, bp): return ((T.r - bp).groupby(T.den).sum().reindex(X.D.index).fillna(0) * .01 / X.vol).fillna(0)


def popis(X, T, bp):
    o = {}
    for k, (a, b) in OB.items():
        r = T.r[(T.den >= a) & (T.den < b)] - bp; j = slice(a, str(int(b) - 1)); o[k] = dict(obchodu=len(r), uspesnost_pct=round(float((r > 0).mean() * 100), 1), ciste_bp=round(float(r.mean() * 1e4), 2), t=round(float(r.mean() / r.std() * len(r) ** .5), 2), sharpe=N.sh(serie(X, T, bp)[j]), sharpe_2x=N.sh(serie(X, T, 2 * bp)[j]))
    return o


def main():
    SD.zamek(P); [SD.otevri(t, "OOS", P, "N23U") for t in NAKL]; SD.otevri("nq_1m", "HOLDOUT", P, "N23U"); SD.navrh("N23U", 12, "5 úprav průlomu swingu + spojení dvou nejlepších, NQ a ES"); o = {}; S = {}
    X = {"nq_1m": N.Data(N.nacti()), "es_1m": N.Data(N.nacti_jiny(N.JINE["es_1m"]))}; U = dict(UPRAVY); o = {t: {} for t in X}
    for n, z in UPRAVY.items():
        for t in X: T = obchody(X[t], **z); o[t][n] = popis(X[t], T, NAKL[t]); S[n, t] = serie(X[t], T, NAKL[t])
    dve = sorted((n for n in UPRAVY if n != "původní"), key=lambda n: -o["nq_1m"][n]["2010-17"]["sharpe"])[:2]; z = {**UPRAVY[dve[1]], **UPRAVY[dve[0]]}; n = "F spojení: " + " + ".join(q[0] for q in dve); U[n] = z
    for t in X: T = obchody(X[t], **z); o[t][n] = popis(X[t], T, NAKL[t]); S[n, t] = serie(X[t], T, NAKL[t])
    b = {t: o[t]["původní"] for t in X}; o["prosla"] = {n: bool(o["nq_1m"][n]["2010-17"]["sharpe"] >= .5 and o["nq_1m"][n]["2018+"]["sharpe"] >= 1 and all(o["es_1m"][n][k]["sharpe"] > b["es_1m"][k]["sharpe"] for k in OB)) for n in U if n != "původní"}
    s = pd.read_csv(K / "vysledky/s43_dny.csv", index_col=0, parse_dates=True); a = pd.concat([s.abp[:"2019"], s.a["2020":]]); o["s14f_doplnek"] = {}
    for n in U:
        x = S[n, "nq_1m"]; I = a.index.intersection(x.index); y = a[I] / a[I].std(); v = x[I] / x[I].std(); o["s14f_doplnek"][n] = {f"{int(w * 100)} %": [N.sh(((1 - w) * y + w * v)[p:str(int(q) - 1)]) for p, q in OB.values()] for w in (0, .25, .5)}
    (K / "vysledky/n23_upravy.json").write_text(json.dumps(o, ensure_ascii=False, indent=1))
    for t in X: print(t); print(pd.DataFrame({n: {f"{k} {m}": v for k, q in z.items() for m, v in q.items()} for n, z in o[t].items()}).T.to_string())
    print(o["prosla"]); print(json.dumps(o["s14f_doplnek"], ensure_ascii=False))


if __name__ == "__main__": main()
