"""Spojení S30 (Nasdaq + DAX) a S32 (S14f s velikostí podle síly dne) na jednom účtu. Jen přehled z už spočítaných denních řad, nic se neladí ani netestuje.
Váha 50:50 při stejné volatilitě (1/N, bez hledání vah). Velikost 1 % denní vol podle let do 2018, denní stop −2 % jako report_s30.py.
Nejhorší bod dne ve spojení = součet nejhorších bodů obou modelů (přísnější než skutečnost)."""
import json
from pathlib import Path
import numpy as np, pandas as pd
V = Path(__file__).resolve().parent.parent / "vysledky"
n = lambda f: pd.read_csv(V / f, index_col=0, parse_dates=True)
a = pd.concat([n("s31_dny.csv"), n("s30_dny_holdout.csv")]); b = n("s32_dny.csv")
i = a.index.union(b.index); a = a.reindex(i); b = b.reindex(i)
for d in (a, b):
    d[["r", "w"]] = d[["r", "w"]].fillna(0.0)
b["s14f"] = b.s14f.fillna(0.0); b["s14f_w"] = b.s14f_w.fillna(0.0)
IS = i <= "2018-12-31"
# S30 má navíc dny, kdy obchoduje jen DAX. Ročně se proto počítá podle kalendáře, ne „252 dní“; cíl je všude stejná ROČNÍ vol (1 % × √252).
let = lambda x: (x.index[-1] - x.index[0]).days / 365.25
rv = lambda x: x.std() * (len(x) / let(x)) ** .5
M = {"S14f": (b.s14f, b.s14f_w), "S30": (a.r, a.w), "S32": (b.r, b.w)}
M = {k: (r / rv(r[IS]), w / rv(r[IS])) for k, (r, w) in M.items()}
M["S30 + S32"] = tuple((M["S30"][j] + M["S32"][j]) / 2 for j in (0, 1))
sh = lambda x: float(x.sum() / let(x) / rv(x))
out, R = {}, {}
for k, (r, w) in M.items():
    s = .01 * 252 ** .5 / rv(r[IS]); hit = s * w <= -.02; x = (s * r).where(~hit, -.0202); R[k] = x
    for ob, z in (("2019–11/2026", x["2019":]), ("2010–2018", x[:"2018"]), ("po studii 6/2024+", x["2024-06":])):
        e = (1 + z).cumprod(); m = z.groupby([z.index.year, z.index.month]).apply(lambda q: (1 + q).prod() - 1)
        out.setdefault(ob, {})[k] = dict(sharpe=round(sh(z), 2), rocne=round((e.iloc[-1] ** (1 / let(z)) - 1) * 100, 1), propad=round((e / np.maximum(e.cummax(), 1) - 1).min() * 100, 1), ztr_mesice=round((m < 0).mean() * 100), rocni_vol=round(rv(z) * 100, 1))
R = pd.DataFrame(R); rok = R.groupby(R.index.year).apply(lambda q: ((1 + q).prod() - 1) * 100).round(1)
kor = R["2019":].corr().round(2)
# rozdíl Sharpe spojení − S32 a − S14f: bootstrap bloků 20 dní, 2019+
z = R["2019":].values; g = np.random.default_rng(1); T = len(z); c = list(R.columns); B = []
for _ in range(5000):
    j = (g.integers(0, T, T // 20 + 1)[:, None] + np.arange(20)).ravel()[:T] % T; q = z[j]; B.append(q.mean(0) / q.std(0) * 252 ** .5)
B = np.array(B); p = {k: round(float((B[:, 3] <= B[:, c.index(k)]).mean()), 2) for k in ("S14f", "S30", "S32")}
for ob in out: print(ob); print(pd.DataFrame(out[ob]).T.to_string())
print(rok.to_string()); print(kor.to_string()); print("p že spojení není lepší než", p)
(V / "spojeni_s30_s32.json").write_text(json.dumps(dict(prehled=out, roky=rok.T.to_dict(), korelace=kor.to_dict(), p=p), ensure_ascii=False, indent=1, default=float))
