"""Podklady pro report cíle zisku na S14f (jen popis výsledků testu S14x). python3 scripts/report_s14x.py SLOŽKA -> data.json. Spustit po scripts/test_s14x.py."""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
K = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(K / "scripts"))
import test_s14x as X  # noqa: E402
V = pd.read_pickle("/tmp/s14x.pkl"); J = json.loads((K / "vysledky/s14x.json").read_text()); D = X.S.matice(X.S.nacti()); ix = {d: i for i, d in enumerate(D[0])}
dny = V["bez"][0].loc["2026"].index; gi = {d: n for n, d in enumerate(dny)}; fak = {d: D[6][ix[d]][-1] / D[4][ix[d]][-1] for d in dny}
o = dict(dny=[str(d.date()) for d in dny], v={}, svicky=[], vysledek=J["vysledek"], ftmo=J["ftmo"])
for d in dny:
    i = ix[d]; f = fak[d]; R = lambda q, fn: np.round(fn(D[q][i].reshape(26, 15)) * f).astype(int).tolist()
    o["svicky"].append([R(1, lambda a: a[:, 0]), R(2, lambda a: a.max(1)), R(3, lambda a: a.min(1)), R(4, lambda a: a[:, -1])])
for j, (d, t) in V.items():
    w = d.r.resample("W").sum().cumsum() * 100; o["tydny"] = [str(x.date()) for x in w.index]; e = {}
    for n, s in (("2010–2018", slice(None, "2018")), ("2019–2026", slice("2019", None)), ("2026", slice("2026", None))):
        y = d.r[s]; q = t[t.den.isin(y.index)]; let = len(y) / 252; z = (q.g * q.L * 100); c = y.cumsum(); sy = np.sort(y.values)[::-1]; m = y.groupby(y.index.to_period("M")).sum(); k = r = 0
        for a in z: k = k + 1 if a < 0 else 0; r = max(r, k)
        e[n] = dict(rocne=round(float(y.mean() * 25200), 1), sharpe=round(X.sh(y), 2), propad=round(float((c - np.maximum(c.cummax(), 0)).min() * 100), 1), obchodu=len(q), usp=round(float((z > 0).mean() * 100), 1), zisk=round(float(z[z > 0].mean() * 1000)), ztrata=round(float(z[z <= 0].mean() * 1000)), rr=round(float(z[z > 0].mean() / -z[z <= 0].mean()), 2), serie=r, cil=int((q.duvod == "cíl").sum()), mplus=int((m > 0).sum()), m=len(m), bez5=round(float((sy.sum() - sy[:round(5 * let)].sum()) / let * 100), 1))
    y = t[t.den >= "2026"]
    o["v"][j] = dict(obd=e, krivka=np.round(w.values, 1).tolist(), roky=[round(float(v) * 100, 1) for v in d.r.groupby(d.index.year).sum()], den=np.round(d.r["2026":].values * 100, 2).tolist(), stop=[gi[a] for a in d.index[d.stop] if a in gi],
                     ob=[[gi[a.den], a.smer, a.i, a.j, round(a.vstup * fak[a.den]), round(a.vystup * fak[a.den]), a.duvod, round(a.g * a.L * 100, 2), round(a.L, 2)] for a in y.itertuples()])
o["roky"] = sorted({int(x.year) for x in V["bez"][0].index}); Path(sys.argv[1]).mkdir(parents=True, exist_ok=True); (Path(sys.argv[1]) / "data.json").write_text(json.dumps(o, ensure_ascii=False, separators=(",", ":")))
for j in o["v"]: print(j, {k: [v[q] for q in ("rocne", "sharpe", "usp", "rr", "serie", "cil", "bez5")] for k, v in o["v"][j]["obd"].items()})
