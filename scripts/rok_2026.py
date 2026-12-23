"""Přehled S14f za rok 2026 po měsících (přehrání, ne nový test): pravidla FTMO, náklad 0,975 bodu/stranu, velikosti jako paper.
Leden–listopad Databento, prosinec Yahoo (archiv paperu). Výstup: vysledky/rok_2026.json."""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
K = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(K / "paper"), str(K / "scripts")]
import s14_papir as P
S, fs = P.s14, P.fs
A = S.matice(S.nacti())
Y = P.matice_dnu(P.bez_rolovani(pd.read_parquet(P.ARCHIV)))
kal = pd.read_csv(K / "config/kalendar_historie.csv")
zpr = kal.groupby(pd.to_datetime(kal.datum).dt.date).typ.agg(lambda s: sorted(set(s))).to_dict()
k0, kc = P._KONF["k_ftmo"], P.CH_K_DRIV  # tehdejší plán 1,25 % a −2 %
CASY = [f"{t // 60 + 6}:{t % 60:02d}" for t in S.DEC]


def den(i, dny, O, H, L, C, V, CR, dret, KON=None):
    if KON is not None and (KON[i][0] != KON[i - 1][1] or KON[i - 1][0] != KON[i - 1][1]):
        return None
    rel = np.abs(C[i - 14:i] / O[i - 14:i, :1] - 1).mean(0)
    sd = np.std(dret[i - 14:i], ddof=1); lev = min(4.0, .02 / sd); pc = C[i - 1, -1]
    d = pd.Timestamp(dny[i]).date()
    g, n, w, m, ob = fs.den_obchody_den(d, O[i], H[i], L[i], C[i], V[i], CR[i], rel, pc, 0, 0.0)
    r = dict(d=str(d), n=m, bp=n * 1e4, hr=g * 1e4, lev=lev, ob=[dict(s=int(p), bp=round(x * 1e4, 1)) for p, _, x in ob],
             trh=round((C[i, -1] / pc - 1) * 100, 2), rth=round((C[i, -1] / O[i, 0] - 1) * 100, 2), z=zpr.get(d, []))
    r["a"] = max(-1.5, 100 * k0 * lev * n) if k0 * lev * w > -.015 else -1.5
    e = kc * lev; r["r1"] = bool(e * w <= -.02)
    r["c"] = 100 * (-.02 - e * (P.NAKLAD_TICKY + 1) * .25 / C[i, -1]) if r["r1"] else 100 * e * n
    r["w"] = 100 * max(e * w, -.0202)
    r["nl"], r["wl"] = 100 * lev * n, 100 * lev * w  # bez násobku velikosti a bez stopu, pro scripts/challenge_2026.py
    return r


dny, O, H, L, C, V, CR, KON = A
ret = np.r_[np.nan, C[1:, -1] / C[:-1, -1] - 1]
out, vynech = [], []
for i in range(len(dny)):
    if dny[i] >= pd.Timestamp("2026-01-01"):
        r = den(i, dny, O, H, L, C, V, CR, ret, KON)
        (out if r else vynech).append(r or str(dny[i].date()))
yd, yO, yH, yL, yC, yV = Y
yr = np.r_[np.nan, yC[1:, -1] / yC[:-1, -1] - 1]
print("Yahoo dny", [str(x.date()) for x in yd]); print("Yahoo pohyb close->open", np.round((yO[1:, 0] / yC[:-1, -1] - 1) * 100, 2))
# spojená řada: historie z Databento do 30. 11., pak Yahoo; pohyb close→close vždy uvnitř jednoho zdroje
z = [j for j in range(1, len(yd)) if yd[j] > dny[-1]]
o = list(range(len(dny) - 20, len(dny)))
cat = lambda a, b: np.concatenate([a[o], b[z]])
dd = list(dny[o]) + list(yd[z]); cC = cat(C, yC); cO = cat(O, yO); r_ = np.r_[ret[o], yr[z]]
for q, j in enumerate(z):
    i = 20 + q; cc = cC.copy(); cc[i - 1, -1] = yC[j - 1, -1]  # včerejší zavírací cena ze stejného zdroje
    r = den(i, dd, cO, cat(H, yH), cat(L, yL), cc, cat(V, yV), cC, r_)
    out.append(r)
p = pd.read_csv(P.DENIK_DNY).set_index("den")
for r in out:
    if r["d"] in p.index:
        print("paper", r["d"], round(r["c"], 3), p.ucet_CH_pct[r["d"]], round(r["bp"], 2), p.ciste_bp[r["d"]])
D = pd.DataFrame(out); D["m"] = D.d.str[:7]
for a in "ac":
    eq = (1 + D[a] / 100).cumprod(); dd_ = eq / np.maximum(eq.cummax(), 1) - 1
    print(a, "rok", round((eq.iloc[-1] - 1) * 100, 2), "max propad", round(dd_.min() * 100, 2), "od startu min", round((eq.min() - 1) * 100, 2), "Sharpe", round(D[a].mean() / D[a].std() * 252 ** .5, 2), "vol", D[a].std())
g = D.groupby("m"); print(pd.DataFrame(dict(dni=g.size(), obch=g.n.sum(), paper=g.a.apply(lambda x: ((1 + x / 100).prod() - 1) * 100), ch=g.c.apply(lambda x: ((1 + x / 100).prod() - 1) * 100), nej=g.c.max(), hor=g.c.min(), r1=g.r1.sum())).round(2).to_string())
print("vynecháno", vynech)
mesice = {}
allc = pd.Series(np.r_[C[dny >= "2025-12-01", -1]], index=dny[dny >= "2025-12-01"])
for m, x in D.groupby("m"):
    mesice[m] = round(((1 + x.trh / 100).prod() - 1) * 100, 1)
stare = json.loads((K / "vysledky/rok_2026.json").read_text())
json.dump(dict(dny=out, trh=mesice, vynechano=vynech, ndx=stare.get("ndx")), open(K / "vysledky/rok_2026.json", "w"), ensure_ascii=False)
