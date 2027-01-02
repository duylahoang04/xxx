"""Podklady pro report cíle zisku na S14f. python3 scripts/report_s14x.py SLOŽKA -> data.json. Spustit po test_s14x.py a mapa_s14x.py. Cíle dopočítá stránka z obchodů bez cíle."""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
K = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(K / "scripts"))
import test_s14x as X  # noqa: E402
(d, t) = pd.read_pickle("/tmp/s14x.pkl")["bez"]; J = json.loads((K / "vysledky/s14x.json").read_text()); M = json.loads((K / "vysledky/s14x_mapa.json").read_text()); D = X.S.matice(X.S.nacti()); ix = {x: i for i, x in enumerate(D[0])}
dny = d.loc["2026"].index; gi = {x: n for n, x in enumerate(d.index)}; fak = {x: D[6][ix[x]][-1] / D[4][ix[x]][-1] for x in dny}; DUV = ["signál", "konec", "stop"]; n0 = gi[dny[0]]
o = dict(dny=[str(x.date()) for x in d.index], n0=n0, svicky=[], ob=[], kroky={}, vysledek=J["vysledek"], ftmo=J["ftmo"], mapa={s: {k: [v[q]["sharpe"] for q in ("2010–2018", "2019–2026")] for k, v in z.items()} for s, z in M.items()})
for x in dny:
    i = ix[x]; f = fak[x]; R = lambda q, fn: np.round(fn(D[q][i].reshape(26, 15)) * f).astype(int).tolist()
    o["svicky"].append([R(1, lambda a: a[:, 0]), R(2, lambda a: a.max(1)), R(3, lambda a: a.min(1)), R(4, lambda a: a[:, -1])])
for a in t.itertuples():
    nakl = a.smer * (a.vystup / a.vstup - 1) - a.g; f = fak.get(a.den, 1); n = len(o["ob"])
    o["ob"].append([gi[a.den], a.smer, a.i, a.j, round(a.vstup * f), round(a.vystup * f), DUV.index(a.duvod), round(a.g * 1e7), round((a.nej - X.S.TICK / a.vstup) * 1e7), round(a.L, 4), round(nakl * 1e7)])
    if a.den in fak:  # kdy obchod poprvé dosáhl které úrovně, kvůli bodu výstupu na svíčkách
        i = ix[a.den]; e = a.j if a.duvod != "konec" else 390; z = D[2][i, a.i:e] if a.smer > 0 else D[3][i, a.i:e]; u = np.maximum.accumulate((z / a.vstup - 1) * a.smer) - X.S.TICK / a.vstup
        o["kroky"][n] = [[int(a.i + m), round(float(u[m]) * 1e7)] for m in range(len(u)) if u[m] > 0 and (m == 0 or u[m] > u[m - 1])]
Path(sys.argv[1]).mkdir(parents=True, exist_ok=True); p = Path(sys.argv[1]) / "data.json"; p.write_text(json.dumps(o, ensure_ascii=False, separators=(",", ":"))); print(p.stat().st_size // 1000, "kB,", len(o["ob"]), "obchodů")
