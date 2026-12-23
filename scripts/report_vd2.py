"""Podklady pro vizuální report VD2 (S14f samotná a s botem, 6/2025–11/2026). Přehrání hotového testu, nic se nevybírá, N se nemění.
Riziko „Střed“: denní vol 0,75 % (měřeno 2020–11/2026), denní stop −1,5 % po minutách. Účty s botem jsou zvětšené na stejné kolísání jako S14f.
  python3 scripts/report_vd2.py odpovedi.jsonl zpravy.jsonl -> vysledky/report_vd2.json, vysledky/report_vd2_svicky.json (svíčky necommitovat, licence dat)"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
K = Path(__file__).resolve().parent.parent; sys.path[:0] = [str(K / "scripts"), str(K / "paper")]
import report_2026 as Q, test_n23 as N, test_velky_den as V, test_velky_den_s14f as B  # noqa: E402
from report_twin import serie_ztrat  # noqa: E402
T = Q.T; OD, DO = B.OD, B.DO


def main():
    A = Q.N.data(do=DO); t, _, _ = T.s14f(A); G = Q.S.matice(Q.S.nacti()); g = {d: i for i, d in enumerate(G[0])}; ix = [g.get(d, 0) for d in A["D"]]; u = T.cesta(t, G[2][ix], G[3][ix], G[4][ix], len(A["D"])); D = A["D"]
    d = pd.Series(u[2][:, -1].astype(float), D); n = pd.Series(np.minimum(np.minimum(u[0], u[1]).min(1), 0).astype(float), D); w = Q.VOL / d["2020":DO].std(); d, n = d[OD:DO] * w, n[OD:DO] * w
    r = B.s14f()[OD:DO]; print("shoda s testem", len(d), len(r), round(float(d.corr(r.reindex(d.index))), 4), "násobek", round(float(w), 3))
    x = pd.read_csv("/mnt/project-files/data/velky_den/dny.csv", index_col=0, parse_dates=True, keep_default_na=False); bez = {j["den"] for l in open(sys.argv[2]) if (j := json.loads(l))["chybi"] == 5}
    ai = pd.Series({pd.Timestamp(j["den"]): j["p"] for l in open(sys.argv[1]) if (j := json.loads(l))["p"] is not None and j["den"] not in bez}); h = x["2012":"2025-05-31"]; num = pd.Series(V.lr(V.cisla(h), h.velky.values)(V.cisla(x)), x.index)["2024-08-01":]
    o = dict(dny=[str(q.date()) for q in d.index], trh=[None if pd.isna(q) else round(float(q) * 100, 2) for q in (x.c / x.o - 1).reindex(d.index)], ucty={}, sance={}, obchody=[[] for _ in d.index]); L = {q: i for i, q in enumerate(d.index)}
    fak = {q: float(G[6][g[q], 0] / G[4][g[q], 0]) for q in d.index if q in g}; sv = []
    for q in d.index:
        if q not in g: sv.append(None); continue
        O_, H_, L_, C_ = (G[k][g[q]] * fak[q] for k in (1, 2, 3, 4)); b = range(0, 390, 15); sv.append([[round(float(z)) for z in v] for v in ([O_[i] for i in b], [H_[i:i + 15].max() for i in b], [L_[i:i + 15].min() for i in b], [C_[i:i + 15][-1] for i in b])])
    (K / "vysledky/report_vd2_svicky.json").write_text("[\n" + ",\n".join(json.dumps(z, separators=(",", ":")) for z in sv) + "\n]\n")
    for a in t:
        q = D[int(a[0])]
        if q in L: o["obchody"][L[q]].append([int(a[1]), int(a[3]), int(a[4]), round(float((a[5] - a[7]) * a[6] * w * 100), 3), round(float(a[2] * fak[q]), 1), round(float((a[2] + a[1] * a[5]) * fak[q]), 1)])
    for jm, p in (("S14f", None), ("S14f + AI", ai), ("S14f + čísla", num)):
        m = pd.Series(1., d.index) if p is None else B.nasobek(p).reindex(d.index).fillna(1.); k = float(d.std() / (d * m).std()); y, z = Q.stopni((d * m * k).values, (n * m * k).values); y = pd.Series(y, d.index); e = y.cumsum(); let = len(y) / 252; s = np.sort(y.values)[::-1]; me = y.groupby(y.index.to_period("M")).sum()
        ob = np.array([b[3] * m.iloc[i] * k for i, q in enumerate(o["obchody"]) for b in q]); zi, zt = ob[ob > 0], ob[ob <= 0]; ch = {}
        for f in me.index:
            i = int(np.flatnonzero(d.index.to_period("M") == f)[0]); c = Q.challenge(d.index[:min(len(d), i + 252)], (d * m * k).values, (n * m * k).values, i); ch[str(f)] = [c[0], c[1], str(c[2].date()), round(c[3], 1)]
        o["ucty"][jm] = dict(den=np.round(y.values * 100, 3).tolist(), nas=np.round(m * k, 3).tolist(), pul=(m < 1).astype(int).tolist(), stop=np.flatnonzero(z).tolist(), mesice={str(f): round(float(v) * 100, 2) for f, v in me.items()}, challenge=ch, soucet=round(float(y.sum() * 100), 1), rocne=round(float(y.mean() * 25200), 1), sharpe=N.sh(y), propad=round(T.dd(y.values) * 100, 1), uspesnost=round(len(zi) / len(ob) * 100, 1), rr=round(float(zi.mean() / -zt.mean()), 2), serie=serie_ztrat(ob), obchodu=len(ob), nejlepsi=round(float(y.max() * 100), 2), nejhorsi=round(float(y.min() * 100), 2), mes_plus=int((me > 0).sum()), mesicu=len(me), bez_nej={str(b): round(float((y.sum() - s[:b].sum()) * 100), 1) for b in (1, 3, 5, 10)}, r26=round(float(y["2026":].sum() * 100), 1))
        if p is not None: o["sance"][jm] = [None if pd.isna(q) else round(float(q) * 100) for q in p.reindex(d.index)]
        print(jm, {q: v for q, v in o["ucty"][jm].items() if q not in ("den", "nas", "pul")})
    # kolik velkých dnů opravdu přišlo podle toho, jakou šanci bot dával (pětiny)
    o["petiny"] = {}
    for jm, p in (("S14f + AI", ai), ("S14f + čísla", num)):
        p = p[(p.index >= OD) & p.index.isin(ai.index)]; y = x.velky.reindex(p.index).astype(float); q = pd.qcut(p.rank(method="first"), 5, labels=False); o["petiny"][jm] = [[round(float(p[q == i].mean() * 100), 1), round(float(y[q == i].mean() * 100), 1), int((q == i).sum())] for i in range(5)]
    print(o["petiny"]); (K / "vysledky/report_vd2.json").write_text(json.dumps(o, ensure_ascii=False) + "\n")


if __name__ == "__main__": main()
