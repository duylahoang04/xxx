"""Rok 2026 po dnech: S14f, 5 strategií Vader, společný účet a S43 s rizikem „Střed“ (0,75 % denní vol, stop −1,5 %). Přehrání, ne nový test: nic se nevybírá, N se nemění.
Leden–listopad Databento, prosinec Yahoo (archiv paperu). Modely a váhy = scripts/test_tym.py (docs/test-tym.md), S14f s pravidly paperu (pátky, Fed).
  python3 scripts/report_2026.py -> vysledky/report_2026.json"""
import json, sys, tempfile
from pathlib import Path
import numpy as np, pandas as pd
K = Path(__file__).resolve().parent.parent; sys.path[:0] = [str(K / "scripts"), str(K / "paper")]
import report_papir as R, test_tym as T  # noqa: E402
P, N, Z, S, M0 = R.P, T.N, T.Z, T.F.S, T.M0
VOL, STOP, SKLUZ, TYDEN, KONEC = .0075, .015, .0002, .04, pd.Timestamp("2026-12-22")
SESTAVY = {"S14f": ["S14f"], "5× Vader": T.VADER, "S14f + Vader": T.A, "S14f + Vader + S43": T.B}


def data_s_prosincem(hranice="2026-11-30 18:00"):
    """Databento do seance 30. 11., pak Yahoo přepočtené na stejnou cenovou úroveň. Zapíše dočasný soubor a přesměruje na něj načítání."""
    a = pd.read_parquet(Z.DATA / Z.TRHY["nq_1m"][0]); a = a.set_index("ts_event") if "ts_event" in a else a; r = pd.Timestamp(hranice, tz=P.NY).tz_convert("UTC")
    y = P.bez_rolovani(pd.read_parquet(P.ARCHIV)); sp = a.index.intersection(y.index); q = (a.c_raw[sp] / y.c[sp]); k = float(q.median()); y = y[y.index >= r].copy(); y[list("ohlc")] *= k
    b = y.assign(c_raw=y.c, kontrakt=a.kontrakt.iloc[-1]); a0 = a[a.index < r]; f = float((a0.c / a0.c_raw).iloc[-1]); b[list("ohlc")] *= f
    b["rth"] = False; x = pd.concat([a0, b[a.columns]]); x.index.name = "ts_event"; x.rth = x.rth.astype(bool); x.kontrakt = x.kontrakt.astype(a.kontrakt.dtype); s = Path(tempfile.mkdtemp()) / "nq.parquet"; x.to_parquet(s)
    print("Yahoo × %.5f, rozptyl poměru %.1e" % (k, q.std())); Z.TRHY["nq_1m"] = (str(s), Z.TRHY["nq_1m"][1]); S.DATA = str(s); puv = S.nacti
    def nacti(): S.OOS_END = KONEC; return puv()  # s14f() si konec nastavuje samo na 30. 11.
    S.nacti = nacti


def s14f_paper(X):
    """S14f z 2026 přesně jako paper: bez vstupů v pátek pozdě, bez pozice kolem Fedu. Velikost = páka S14f, bez násobku."""
    G = S.matice(S.nacti()); d, _ = S.beh(G); g = {x: i for i, x in enumerate(G[0])}; o = []
    for n, D in enumerate(X["D"]):
        if D.year < 2026 or D not in d.index: continue
        i = g[D]; O, H, L, C, V, CR = (G[k][i] for k in range(1, 7)); sig = np.abs(G[4] / G[1][:, :1] - 1)[i - 14:i].mean(0); zak, flat = P.fs.zakaz_dne(D.date())
        for t in R.obchody_s14f(O, H, L, C, V, sig, G[4][i - 1, -1], zak, flat)[0]: o.append((n, t["smer"], t["vstup"], t["i"], t["i2"], t["smer"] * (t["vystup"] - t["vstup"]), d.lev[D] / t["vstup"], 1.95 * t["vstup"] / CR[t["i"]]))
    ix = [g.get(x, 0) for x in X["D"]]; o = np.array(o, float); return o, T.cesta(o, G[2][ix], G[3][ix], G[4][ix], len(X["D"]))


def vse(X):
    """Účet po minutách a obchody (den, směr, výsledek v jednotkách modelu) pro S14f, všech 15 strategií Vader a S43."""
    M = X["M"]; o, h, l, c = (M[k][:, M0:M0 + 390].copy() for k in range(4)); ND = len(X["D"]); nak = np.where(X["D"] < pd.Timestamp("2020"), N.BP * X["cena"], N.FTMO); V = json.loads((K / "vysledky/n20_otisk.json").read_text())["nejblizsi"]; U, O = {}, {}
    for jm in V:
        t = N.spust(X, jm, V[jm][0][4]); i = t[:, 0].astype(int); j = t[:, 5].astype(int) - M0; t = np.c_[i, t[:, 1], M[0][i, np.minimum(j + M0, 1379)], j, t[:, 6] - M0, t[:, 3], 1 / t[:, 2], nak[i]]; O[jm] = t
        if j.min() >= 0: U[jm] = T.cesta(t, l, h, c, ND)
        else: U[jm] = np.zeros((4, ND, 390), np.float32); U[jm][:3] = np.bincount(i, (t[:, 5] - t[:, 7]) * t[:, 6], ND)[None, :, None]  # obchoduje i v noci: jen denní výsledek, stop dne se nepočítá po minutách
    zn = pd.read_csv(K / "vysledky/s43_dny.csv", usecols=["den"], parse_dates=["den"]).den; zn = set(zn)  # dny přechodu kontraktu test S43 vynechával
    r = []; den = {v[0]: v for v in T.T.dny("2010-06-01", str(KONEC.date()))}
    for i, D in enumerate(X["D"]):
        if D in den and (D in zn or D >= pd.Timestamp("2026-12")) and abs(den[D][7]) >= .3: a = den[D][6]; s = 1. if den[D][7] > 0 else -1.; x, k = T._s43(o[i], h[i], l[i], a, s); r.append((i, s, o[i, 5], 5, k, x, 1 / a, N.BP * o[i, 5] if D < pd.Timestamp("2020") else N.FTMO))
    O["S43"] = np.array(r, float); U["S43"] = T.cesta(O["S43"], l, h, c, ND); t, _, _ = T.s14f(X); G = S.matice(S.nacti()); g = {d: i for i, d in enumerate(G[0])}; ix = [g.get(d, 0) for d in X["D"]]; U["S14f"] = T.cesta(t, G[2][ix], G[3][ix], G[4][ix], ND); return U, O


def stopni(d, m):
    """Denní stop celého účtu: zasáhne-li ho nejhorší okamžik, zavře se vše a den končí na −1,52 %."""
    z = m <= -STOP; return np.where(z, -STOP - SKLUZ, d), z


def challenge(D, r, w, i):
    """Jeden pokus od dne i: cíle 10 a 6 %, polovina do 2 % od cíle, stop −1,5 %, týden konec na −4 %, −10 % konec. Vrací (stav, fáze, den konce, účet v %, konec 1. fáze, nejníž)."""
    E = 1.; f = 0; n = 0; f1 = None; mi = 1.; t = None; ty = 0.
    for j in range(i, len(D)):
        c = (1.10, 1.06)[f]; k = .5 if c - E <= .02 else 1.
        if D[j].isocalendar()[:2] != t: t = D[j].isocalendar()[:2]; ty = 0.
        if ty <= -TYDEN: continue
        a, _ = stopni(r[j] * k, w[j] * k); a = float(a); n += r[j] != 0; E += a; ty += a; mi = min(mi, E)
        if E <= .9: return "padla", f + 1, D[j], (E - 1) * 100, f1, (mi - 1) * 100
        if E >= c and n >= 4:
            if f: return "prošla", 2, D[j], (E - 1) * 100, f1, (mi - 1) * 100
            f1 = D[j]; f = 1; E = 1.; n = 0
    return "běží", f + 1, D[-1], (E - 1) * 100, f1, (mi - 1) * 100


def main():
    data_s_prosincem(); X = N.data(do=str(KONEC.date())); D = X["D"]; U, O = vse(X); od = np.asarray((D >= "2020") & (D < "2026-12")); r26 = np.flatnonzero(D >= "2026"); sd = {k: float(U[k][2][od, -1].std()) for k in U}
    # kontrola proti dřívějším výsledkům
    s = pd.read_csv(K / "vysledky/n20_dny.csv", index_col=0, parse_dates=True); q = pd.read_csv(K / "vysledky/s43_dny.csv", index_col=0, parse_dates=True); s["S43"] = pd.concat([q.cbp[:"2019"], q.cist["2020":]]).reindex(s.index).fillna(0)
    for k in U:
        a = pd.Series(U[k][2][:, -1], D).reindex(s.index)["2020":]; ko = float(np.corrcoef(a.fillna(0), s[k]["2020":])[0, 1]); assert ko > .999, (k, ko)
    sest = {**SESTAVY, **{k: [k] for k in U if k != "S14f"}}; qv = {n: T.ucet(U, {k: 1 / sd[k] / len(v) for k in v})[0][od].std() for n, v in sest.items()}
    O["S14f"], u = s14f_paper(X); U["S14f"] = np.where((D >= "2026")[None, :, None], u, U["S14f"]); vah = lambda n, k: VOL / sd[k] / len(sest[n]) / qv[n]
    j = {z["d"]: z for z in json.loads((K / "vysledky/rok_2026.json").read_text())["dny"]}; a = [(D[i], U["S14f"][2][i, -1] * 100, j[str(D[i].date())]["nl"]) for i in r26 if str(D[i].date()) in j]; ne = [z for z in a if abs(z[1] - z[2]) > .02]; print("S14f proti rok_2026.json: dnů", len(a), "nesedí", ne)
    out = dict(dny=[str(D[i].date()) for i in r26], trh=[round(float(j[str(D[i].date())]["rth"]), 2) if str(D[i].date()) in j else round(float((X["zav"][i] / X["cena"][i] - 1) * 100), 2) for i in r26], zpravy=[j.get(str(D[i].date()), {}).get("z", []) for i in r26], sestavy={}); start = [next(k for k in range(len(r26)) if D[r26[k]].month == m) for m in range(1, 13)]
    for n, v in sest.items():
        d, m, net, gr = T.ucet(U, {k: vah(n, k) for k in v}); d, m = d[r26], np.minimum(m, d)[r26]; x, z = stopni(d, m); e = 1 + np.cumsum(x)
        P_ = {k: np.round(U[k][2][r26, -1] * vah(n, k) * 100, 3).tolist() for k in v}; ob = {k: [[int(t[1]) for t in O[k] if int(t[0]) == i] for i in r26] for k in v}; ch = [challenge(D[r26], d, m, i) for i in start]
        o = dict(modely=v, den=np.round(x * 100, 3).tolist(), nej=np.round(np.maximum(m, -STOP - SKLUZ) * 100, 3).tolist(), stop=np.flatnonzero(z).tolist(), casti=P_, obchody=ob, rok=round(float(x.sum()) * 100, 2), propad=round(T.dd(x) * 100, 2), sharpe=round(float(x.mean() / x.std() * 252 ** .5), 2), vol=round(float(x.std()) * 100, 2), bez_stopu=round(float(d.sum()) * 100, 2), nejniz=round(float(min(e.min() - 1, 0)) * 100, 2), max_paka=round(float(net[r26].max()), 1),
                 mesice=[round(float(x[D[r26].month == k].sum()) * 100, 2) for k in range(1, 13)], challenge=[dict(stav=c[0], faze=c[1], den=str(c[2].date()), ucet=round(c[3], 1), faze1=c[4] and str(c[4].date()), nejniz=round(c[5], 1)) for c in ch])
        out["sestavy"][n] = o; print(f"{n:22s} rok {o['rok']:6.1f} propad {o['propad']:6.1f} Sharpe {o['sharpe']:5.2f} vol {o['vol']} stopů {len(o['stop'])} bez stopu {o['bez_stopu']:6.1f} páka {o['max_paka']} | " + " ".join(f"{z:5.1f}" for z in o["mesice"]) + " | " + ch[0][0] + f" f{ch[0][1]} {ch[0][3]:.1f} {ch[0][4] and ch[0][4].date()} nejníž {ch[0][5]:.1f}")
    (K / "vysledky/report_2026.json").write_text(json.dumps(out, ensure_ascii=False))


if __name__ == "__main__":
    main()
