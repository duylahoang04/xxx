"""Podklady pro vizuální report strategie Twin Continuation (N23): roky, měsíce, dny a obchody roku 2026, srovnání s S14f. Přehrání viděných dat, ne nový test: nic se nevybírá, N se nemění.
Riziko „Střed“: denní vol 0,75 % (měřeno 2020–11/2026), denní stop −1,5 % po minutách. Seance 17:00–16:00 Chicago začíná o půlnoci v Praze, tedy stejný den jako u FTMO. Prosinec 2026 je z Yahoo.
  python3 scripts/report_twin.py -> vysledky/report_twin.json, vysledky/report_twin_svicky.json"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
K = Path(__file__).resolve().parent.parent; sys.path[:0] = [str(K / "scripts"), str(K / "paper")]
import report_2026 as Q, test_n23 as N, twin_papir as W  # noqa: E402
T, VOL, KONEC = Q.T, Q.VOL, Q.KONEC
SEST = {"Twin": {"kopie": 1.}, "Twin malý stop": {"maly_stop": 1.}, "S14f": {"S14f": 1.}, "S14f + Twin": {"S14f": .75, "maly_stop": .25}}
OBD = {"2010–2017": ("2010-07", "2017"), "2018–2026": ("2018", "2026"), "2026": ("2026", "2026")}


def cesta(X, O, D):
    """Účet jedné verze po minutách seance (0 = 17:00 Chicago): nejhorší okamžik a závěr. V minutě průlomu se bere závěr, minimum mohlo být před vstupem."""
    U = np.zeros((len(D), 1440), np.float32); g = {d: i for i, d in enumerate(D)}; _, h, l, c = X.a; sm = (X.m - 1020) % 1440
    for a in O.itertuples():
        d, i, j = g[a.den], int(a.i), int(a.j); u = a.paka / a.vstup; n = N.BP * a.paka; z = l[i:j] if a.smer > 0 else h[i:j]; z = z.copy()
        if len(z) and not a.mo: z[0] = c[i]
        p = pd.Series(a.smer * (z - a.vstup) * u - n, sm[i:j]).reindex(range(sm[i], sm[j] + 1)).ffill().values.copy() if len(z) else np.zeros(1); p[-1] = a.pct / 100; U[d, sm[i]:sm[j] + 1] += p; U[d, sm[j] + 1:] += a.pct / 100
    return U


def serie_ztrat(x):
    n = m = 0
    for v in x: n = n + 1 if v < 0 else 0; m = max(m, n)
    return m


def main():
    Q.data_s_prosincem(); N.NQ = Q.S.DATA; X = N.Data(N.nacti()); D = X.D.index[(X.vol > 0) & (X.D.index <= KONEC)]; O = {v: W.obchody(X, s) for v, s in W.VERZE.items()}; O = {v: t[t.den.isin(D)].reset_index(drop=True) for v, t in O.items()}
    U = {v: cesta(X, t, D) for v, t in O.items()}
    for v, t in O.items(): assert np.allclose(U[v][:, -1], t.groupby("den").pct.sum().reindex(D).fillna(0) / 100, atol=1e-6)
    A = Q.N.data(do=str(KONEC.date())); t, _, _ = T.s14f(A); G = Q.S.matice(Q.S.nacti()); g = {d: i for i, d in enumerate(G[0])}; ix = [g.get(d, 0) for d in A["D"]]; u = T.cesta(t, G[2][ix], G[3][ix], G[4][ix], len(A["D"])); so, u26 = Q.s14f_paper(A); r26 = A["D"] >= "2026"; u = np.where(r26[None, :, None], u26, u); so = np.concatenate([t[A["D"][t[:, 0].astype(int)] < pd.Timestamp("2026")], so])
    p = pd.DataFrame(np.minimum(u[0], u[1]), A["D"]).reindex(D).fillna(0).values; e = pd.Series(u[2][:, -1], A["D"]).reindex(D).fillna(0).values.astype(np.float32); U["S14f"] = np.zeros((len(D), 1440), np.float32); U["S14f"][:, 930:1320] = p; U["S14f"][:, 1319:] = e[:, None]
    so = pd.DataFrame(dict(den=A["D"][so[:, 0].astype(int)], smer=so[:, 1], vstup=so[:, 2], body=so[:, 5], i=so[:, 3], j=so[:, 4], pct=(so[:, 5] - so[:, 7]) * so[:, 6] * 100)); O["S14f"] = so[so.den.isin(D)].reset_index(drop=True)
    od = np.asarray((D >= "2020") & (D < "2026-12")); sd = {k: float(z[od, -1].std()) for k, z in U.items()}; print("dnů", len(D), "bez násobku Sharpe", {k: [N.sh(pd.Series(z[:, -1], D)[a:b]) for a, b in OBD.values()] for k, z in U.items()})
    o = dict(dny=[str(d.date()) for d in D[D >= "2026"]], zacatek=str(D[0].date()), ucty={}); mes = pd.period_range("2010-07", "2026-12", freq="M"); vs = {}
    for n, w in SEST.items():
        q = sum(U[k][:, -1].astype(float) * v / sd[k] for k, v in w.items())[od].std(); w = {k: v / sd[k] / q * VOL for k, v in w.items()}; s = sum(U[k] * np.float32(v) for k, v in w.items()); d = s[:, -1].astype(float); m = np.minimum(s.min(1), 0).astype(float); x, z = Q.stopni(d, m); x = pd.Series(x, D); z = pd.Series(z, D); vs[n] = x
        ob = pd.concat([O[k].assign(model=k, u=O[k].pct * v) for k, v in w.items()]).sort_values(["den", "i"]); a = dict(nasobek={k: round(v, 3) for k, v in w.items()}, mesice={str(k): round(float(v) * 100, 2) for k, v in x.groupby(x.index.to_period("M")).sum().reindex(mes).fillna(0).items()}, obd={}, roky={})
        for k, (b, c) in {**OBD, **{str(y): (str(y), str(y)) for y in range(2010, 2027)}}.items():
            y = x[b:c]; t = ob[(ob.den >= y.index[0]) & (ob.den <= y.index[-1])]; zi, zt = t.u[t.u > 0], t.u[t.u <= 0]; let = len(y) / 252; sm = y.groupby(y.index.to_period("M")).sum(); sy = np.sort(y.values)[::-1]
            r = dict(rocne=round(float(y.mean() * 25200), 1), soucet=round(float(y.sum() * 100), 1), sharpe=N.sh(y), propad=round(T.dd(y.values) * 100, 1), obchodu=len(t), obchodu_mes=round(len(t) / let / 12, 1), uspesnost=round(len(zi) / max(1, len(t)) * 100, 1), zisk=round(float(zi.mean()) * 1000), ztrata=round(float(zt.mean()) * 1000), rr=round(float(zi.mean() / -zt.mean()), 2), pf=round(float(zi.sum() / -zt.sum()), 2), serie=serie_ztrat(t.u.values), nejlepsi=round(float(y.max()) * 100, 2), nejhorsi=round(float(y.min()) * 100, 2), stopu=int(z[y.index].sum()), mesicu_plus=int((sm > 0).sum()), mesicu=len(sm), mes_nej=round(float(sm.max() * 100), 1), mes_hor=round(float(sm.min() * 100), 1), dnu_plus=int((y > 0).sum()), dnu_minus=int((y < 0).sum()), dnu_nic=int((y == 0).sum()))
            if k in OBD and k != "2026": r["bez_nej"] = {str(b_): round(float((sy.sum() - sy[:round(b_ * let)].sum()) / let * 100), 1) for b_ in (1, 3, 5, 10)}
            a["obd" if k in OBD else "roky"][k] = r
        # challenge od prvního dne každého měsíce, nejvýš rok; stop i velikost jako v plánu „Střed“
        dn, mn = d, m; st = [int(np.flatnonzero(D.to_period("M") == k)[0]) for k in mes if (D.to_period("M") == k).any()]; ch = {}
        for i in st: q_ = Q.challenge(D[:min(len(D), i + 252)], dn, mn, i); ch[str(D[i].to_period("M"))] = [q_[0], q_[1], str(q_[2].date()), round(q_[3], 1), q_[4] and str(q_[4].date()), round(q_[5], 1)]
        pln = [k for k, i in zip(ch, st) if i + 252 <= len(D)]; a["challenge"] = {k: v for k, v in ch.items() if k >= "2026"}; a["challenge_rok"] = {f: {s_: sum(ch[k][0] == s_ for k in pln if lo <= k <= hi) for s_ in ("prošla", "padla", "běží")} for f, lo, hi in (("2010–2017", "2010", "2017-12"), ("2018–2025", "2018", "2025-12"))}
        y = x["2026":]; a["den"] = np.round(y.values * 100, 3).tolist(); a["stop"] = np.flatnonzero(z["2026":]).tolist(); k = x.resample("W").sum().cumsum() * 100; a["krivka"] = np.round(k.values, 1).tolist(); o["tydny"] = [str(b.date()) for b in k.index]
        o["ucty"][n] = a; print(n, a["nasobek"], {k: {j: v[j] for j in ("rocne", "sharpe", "propad", "uspesnost", "rr", "pf", "serie", "obchodu_mes", "stopu", "mesicu_plus", "mesicu")} | v.get("bez_nej", {}) for k, v in a["obd"].items()}, a["challenge_rok"], "\n   roky", {k: v["soucet"] for k, v in a["roky"].items()}, a["mesice"]["2026-01"], a["stop"])
    V = pd.DataFrame(vs); o["korelace"] = {k: round(float(V[k]["2018":].corr(V["S14f"]["2018":])), 2) for k in ("Twin", "Twin malý stop")}; o["casti"] = {}
    for v in W.VERZE:
        t = O[v]; o["casti"][v] = {k: {c: [len(y := t[(t.mo == f) & (t.den >= a) & (t.den <= b + "-12-31")]), round(float((y.pct > 0).mean() * 100), 1), round(float(y.ciste_bp.mean()), 1)] for c, f in (("průlom", 0), ("ranní", 1))} for k, (a, b) in OBD.items()}
    # obchody 2026 a svíčky 15 min, ceny přepočtené na skutečný kontrakt
    ko = X.x.c_raw.values / X.a[3]; ya = pd.read_parquet(Q.P.ARCHIV).c.reindex(X.x.index).values; ko = np.where((X.ses >= '2026-12-01') & np.isfinite(ya), ya / X.a[3], ko); o["obchody"] = {}; dz = {d: n for n, d in enumerate(D[D >= "2026"])}
    fak = pd.Series(ko, X.ses).groupby(level=0).last(); ko = fak.reindex(X.ses).values  # jeden násobek na den, jinak přechod kontraktu udělá skok uprostřed grafu
    for v, uc in (("kopie", "Twin"), ("maly_stop", "Twin malý stop")):
        b = o["ucty"][uc]["nasobek"][v]; t = O[v][O[v].den >= "2026"]
        o["obchody"][v] = [[dz[a.den], int(a.smer), int(a.mo), round(float(a.vstup * ko[a.i]), 2), round(float(a.vystup * ko[a.i]), 2), int((X.m[a.i] - 1020) % 1440), int((X.m[a.j] - 1020) % 1440), a.proc, round(float(a.pct * b), 3), round(float(a.vstup * ko[a.i] + a.smer * 2 * X.at[a.i] * ko[a.i]), 1) if not a.mo else None, round(float((a.vstup - a.smer * W.VERZE[v] * X.at[a.i]) * ko[a.i] if not a.mo else a.vstup * (1 - a.smer * .0025) * ko[a.i]), 1)] for a in t.itertuples()]
    b = o["ucty"]["S14f"]["nasobek"]["S14f"]; t = O["S14f"][O["S14f"].den >= "2026"]; o["obchody"]["S14f"] = [[dz[a.den], int(a.smer), 2, round(float(a.vstup * fak[a.den]), 2), round(float((a.vstup + a.smer * a.body) * fak[a.den]), 2), int(a.i) + 930, int(a.j) + 930, "", round(float(a.pct * b), 3), None, None] for a in t.itertuples()]
    y = X.x[X.ses >= "2026-01-01"]; se = X.ses[X.ses >= "2026-01-01"]; mm = X.m[X.ses >= "2026-01-01"]; q = ((mm - 1020) % 1440) // 15; f = ko[X.ses >= "2026-01-01"]; z = pd.DataFrame({k: y[k].values * f for k in "ohlc"} | dict(s=se, q=q)); c = z.groupby(["s", "q"]).agg(o=("o", "first"), h=("h", "max"), l=("l", "min"), c=("c", "last")).round().astype(int); R = []
    for d in D[D >= "2026"]: v = c.loc[d]; R.append(dict(d=str(d.date()), q=v.index.tolist(), o=v.o.tolist(), h=v.h.tolist(), l=v.l.tolist(), c=v.c.tolist()))
    r = X.D[X.D.index >= "2026"]; o["trh"] = [round(float((r.c[d] / r.o[d] - 1) * 100), 2) for d in D[D >= "2026"]]
    (K / "vysledky/report_twin.json").write_text(json.dumps(o, ensure_ascii=False)); (K / "vysledky/report_twin_svicky.json").write_text("[\n" + ",\n".join(json.dumps(x, separators=(",", ":")) for x in R) + "\n]\n")


if __name__ == "__main__": main()
