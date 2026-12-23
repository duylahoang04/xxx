"""Tým 2: S14f, Twin průlom, S43, S27, DAX. Pravidla docs/test-tym2-prereg.md. python3 scripts/test_tym2.py -> vysledky/tym2.json, tym2_dny.csv"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
K = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(K / "scripts"))
import strazce_dat as SD  # noqa: E402
P = "docs/test-tym2-prereg.md"; OB = {"2011–2018": slice("2011", "2018"), "2019–11/2026": slice("2019", "2026-11")}
sh = lambda x: round(float(x.mean() / x.std() * 252 ** .5), 2) if x.std() > 0 else 0.
dd = lambda x: round(float((x.cumsum() - np.maximum(x.cumsum().cummax(), 0)).min()), 1)


def rady():
    c = lambda f: pd.read_csv(K / f"vysledky/{f}.csv", index_col=0, parse_dates=True); s = c("s43_dny"); s = s[~s.index.duplicated()]; m = lambda b, a: pd.concat([s[b][:"2019"], s[a]["2020":]])
    j = json.loads((K / "vysledky/s27_rok2026.json").read_text())["seznam"]; s27 = pd.concat([c("s27_dny").ciste, pd.Series({pd.Timestamp(z["vstup"]): z["vynos_pct"] / 100 for z in j})])
    R = pd.DataFrame({"S14f": m("abp", "a"), "Twin průlom": c("n23_dny").prulom, "S43": m("cbp", "cist"), "S27": s27, "DAX": pd.concat([c("s31_dny").dax, c("s30_dny_holdout").dax])})["2010-07":"2026-11-30"]
    R = R[R.index.dayofweek < 5]; z = R.S27.first_valid_index(); R = R.fillna(0.); R.loc[:z - pd.Timedelta(days=1), "S27"] = np.nan; return R


def tym(R, modely, adapt=False):
    """Denní součet; váhy platí celý měsíc a znají jen předchozí měsíce."""
    R = R[modely]; M = R.index.to_period("M"); o = pd.Series(0., R.index); v = {}
    for k in M.unique():
        i = M == k; h = R[M < k]; w = {}
        for n in modely:
            y = h[n].dropna(); y = y[y.ne(0).cummax()]
            if len(y) >= 120 and y.std() > 0 and (not adapt or y[-252:].sum() > 0): w[n] = 1 / y.std()
        if adapt and not w and len(h) >= 120: w = {"S14f": 1 / h.S14f.std()}
        if w: o[i] = sum(R[n][i] * q for n, q in w.items()) / len(w) ** .5
        v[str(k)] = list(w)
    return o, v


def mereni(x, s):
    x, s = x / x.std() * .75, s; me = x.groupby(x.index.to_period("M")).sum(); let = len(x) / 252; y = np.sort(x.values)[::-1]
    return dict(sharpe=sh(x), rocne=round(float(x.mean() * 252), 1), propad=dd(x), ztr_mesice=round(float((me < 0).mean() * 100), 1), bez5=round(float(y[round(5 * let):].sum() / let), 1), bez10=round(float(y[round(10 * let):].sum() / let), 1), roky={int(k): round(float(v), 1) for k, v in x.groupby(x.index.year).sum().items()})


def main():
    SD.zamek(P); [SD.otevri("nq_1m", z, P, "Tým 2") for z in ("OOS", "HOLDOUT")]; R = rady(); L = list(R); o = dict(korelace=R["2019":].corr().round(2).to_dict(), sam={n: {k: sh(R[n][j].dropna()) for k, j in OB.items()} for n in L})
    T = {"S14f": tym(R, ["S14f"])[0]}; T["Stejný díl"], v1 = tym(R, L); T["Přizpůsobivý"], v2 = tym(R, L, True); T = {k: x["2011":] for k, x in T.items()}; o["ucty"] = {n: {k: mereni(x[j], None) for k, j in OB.items()} for n, x in T.items()}
    rng = np.random.default_rng(7); n = len(T["S14f"]); f = lambda y: y.mean() / y.std() * 252 ** .5; B = [((rng.integers(0, n, n // 20 + 1)[:, None] + np.arange(20)).ravel()[:n]) % n for _ in range(4000)]; a = T["S14f"].values
    for k in ("Stejný díl", "Přizpůsobivý"):
        x = T[k].values; p = float(np.mean([f(x[i]) <= f(a[i]) for i in B])); u, s = o["ucty"][k], o["ucty"]["S14f"]
        o[k] = dict(p=round(p, 3), a=all(u[q]["sharpe"] >= s[q]["sharpe"] + .1 for q in OB), b=p < .05, c=all(u[q]["ztr_mesice"] < s[q]["ztr_mesice"] and u[q]["propad"] > s[q]["propad"] for q in OB), d=u["2019–11/2026"]["bez5"] > s["2019–11/2026"]["bez5"])
        o[k]["prosel"] = all(o[k][z] for z in "abcd")
    o["bez_modelu"] = {n: {k: sh(tym(R, [m for m in L if m != n])[0][j]) for k, j in OB.items()} for n in L}; o["podil_mesicu_v_adapt"] = {n: round(float(np.mean([n in v for k, v in v2.items() if k >= "2019"])), 2) for n in L}
    # mapa mezer
    x = pd.read_parquet("/mnt/project-files/data/nq_1m_2010-2026_adj.parquet", columns=["o", "h", "l", "c"]); x.index = x.index.tz_convert("America/New_York").tz_localize(None); x = x.between_time("9:30", "15:59"); g = x.groupby(x.index.normalize()); D = pd.DataFrame(dict(o=g.o.first(), h=g.h.max(), l=g.l.min(), c=g.c.last())); m = D.c / D.o - 1; r = (D.h - D.l) / D.o; zv = (r >= 1.5 * r.rolling(20).mean().shift()) & (m.abs() < r / 3)
    typ = pd.Series(np.select([zv, m.abs() < .005, m.abs() < .01, m >= .01], ["zvrat", "klid", "střední", "velký růst"], "velký pokles"), D.index); Z = (R / R["2019":].std())["2019":]; Z["Stejný díl"] = T["Stejný díl"]["2019":] / T["Stejný díl"]["2019":].std(); ty = typ.reindex(Z.index)
    o["mezery"] = {"dnu_pct": (ty.value_counts(normalize=True) * 100).round(1).to_dict(), "sd_na_den": Z.groupby(ty).mean().round(3).to_dict(), "t": (Z.groupby(ty).mean() / Z.groupby(ty).std() * Z.groupby(ty).count() ** .5).round(1).to_dict()}
    Q = pd.DataFrame({k: (y := x["2019":]) / y.std() * .75 for k, x in T.items()}); Q = Q.groupby(Q.index.to_period("M")).sum(); zt = Q[Q.S14f < 0]; o["mesice_ztraty_s14f"] = dict(pocet=len(zt), z=len(Q), s14f=round(float(zt.S14f.mean()), 2), tym=round(float(zt["Stejný díl"].mean()), 2), otocil=int((zt["Stejný díl"] > 0).sum()), pokazil=int(((Q.S14f > 0) & (Q["Stejný díl"] < 0)).sum()))
    ml = (R / R["2019":].std() * .75)["2019":].groupby(lambda i: i.to_period("M")).sum(); o["mesice_ztraty_modely"] = {n: round(float(ml.loc[zt.index, n].mean()), 2) for n in L}
    if not any(z["typ"] == "navrh" and z["strategie"] == "Tým 2" for z in SD._zaznamy()): SD.navrh("Tým 2", 2, "dvě pravidla skládání pěti modelů")
    pd.DataFrame(T).round(4).to_csv(K / "vysledky/tym2_dny.csv"); (K / "vysledky/tym2.json").write_text(json.dumps(o, ensure_ascii=False, indent=1)); print(json.dumps(o, ensure_ascii=False).replace('}, "', '},\n"'))


if __name__ == "__main__": main()
