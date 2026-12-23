"""Pokus zabít S43 (diagnostika hotového výsledku na viděných datech 2019–11/2026, nic se nevybírá, N se nemění)."""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
K = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(K / "scripts"))
import test_s43 as T  # noqa: E402
sh = T.sh; V = T.dny("2019-01-01", "2026-11-30"); t = T.beh(V, .3, .25, True); A = T.BODY / t.nbody.where(t.nbody > 0); c = t.hrube - t.nbody; o = {"základ": sh(c)}
for b in (2, 5, 10): o[f"stop o {b} b horší"] = sh(c - (t.konec == 1) * (b / A).fillna(0))
for k in (3, 4, 6): o[f"náklady {k}×"] = sh(t.hrube - k * t.nbody)
W = []  # vstup za nejhorší cenu minuty 9:35, stop a cíl od této ceny
for D, op, h, l, cl, mm, a, z, j, cena in V:
    q = op.copy(); q[j] = h[j] if z > 0 else l[j]; W.append((D, q, h, l, cl, mm, a, z, j, cena))
w = T.beh(W, .3, .25, True); o["vstup za nejhorší cenu minuty"] = sh(w.hrube - w.nbody)
for m in (5, 10): w = T.beh(T.dny("2019-01-01", "2026-11-30", m), .3, .25, True); o[f"vstup o {m} minut později"] = sh(w.hrube - w.nbody)
for k in (10, 20): o[f"bez {k} nejlepších dnů"] = sh(c.drop(c.nlargest(k).index))
o["jen long"] = sh(c.where(t.smer > 0, 0)); o["jen short"] = sh(c.where(t.smer < 0, 0))
z = pd.Series([v[7] for v in V], index=c.index).abs(); e = t[t.smer != 0]; rng = np.random.default_rng(1)
# náhodný směr ve stejných dnech: kolik náhodných směrů dopadne aspoň tak dobře
o1 = t.copy(); inv = T.beh([(D, op, h, l, cl, mm, a, -s, j, cena) for D, op, h, l, cl, mm, a, s, j, cena in V], .3, .25, True); ci = inv.hrube - inv.nbody
o["opačný směr"] = sh(ci); R = [sh(np.where(rng.random(len(c)) < .5, c, ci)) for _ in range(5000)]; o["náhodný směr: podíl lepších"] = round(float(np.mean(np.array(R) >= o["základ"])), 4)
# náhodné dny: stejný počet dnů vybraný náhodně z neupraveného pravidla (přidal filtr něco?)
u = T.beh(V, 0., .25, True); cu = (u.hrube - u.nbody).values; R = []
for _ in range(5000):
    x = np.zeros(len(cu)); i = rng.choice(len(cu), len(e), replace=False); x[i] = cu[i]; R.append(sh(x))
o["náhodný výběr dnů: podíl lepších"] = round(float(np.mean(np.array(R) >= o["základ"])), 4); o["bodů na 1 R (medián 2026)"] = round(float((A["2026":] * .25).median()), 1)
(K / "vysledky/s43_zabij.json").write_text(json.dumps(o, ensure_ascii=False, indent=1)); print(json.dumps(o, ensure_ascii=False, indent=1))
