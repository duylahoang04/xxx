"""Hýbe se Nasdaq po Trumpových příspěvcích, které hlídač označí? Popis, ne strategie (nic se neobchoduje, do N se nepočítá).
Použití: python3 scripts/hlidac_osob_mereni.py <složka s uloženými RSS z trumpstruth.org>. Výsledek: docs/hlidac-osob.md"""
import glob, sys, numpy as np, pandas as pd
sys.path.insert(0, "scripts"); import hlidac_osob as H
H_ = 30  # minut po příspěvku, zvoleno předem

m = pd.read_parquet("/mnt/project-files/data/nq_1m_2010-2026_adj.parquet")
c = m["c"].copy(); c.index = pd.to_datetime(c.index, utc=True); c = c["2024-12":"2025-08"].tz_convert("America/New_York")
c = c.resample("1min").last().ffill(limit=5)
r = pd.DataFrame({"po": (c.shift(-H_) / c - 1).abs() * 1e4, "pred": (c / c.shift(H_) - 1).abs() * 1e4})
r = r[(r.index.hour * 60 + r.index.minute).isin(range(570, 931)) & (r.index.dayofweek < 5)]
tab = {k: r[k].groupby([r.index.date, r.index.hour * 60 + r.index.minute]).last().unstack() for k in r}
norma = {k: t.rolling(21, center=True, min_periods=10).median() for k, t in tab.items()}  # obvyklý pohyb ve stejnou minutu v okolních dnech

vse = {}
for f in glob.glob(sys.argv[1] + "/*.xml"):
    x = open(f, "rb").read()
    for z in H.cti("Trump", x, "vse"): vse[z["odkaz"]] = z | {"d": bool(H.tema(z["text"]))}
z = pd.DataFrame(vse.values()); t = pd.to_datetime(z.cas, utc=True).dt.tz_convert("America/New_York"); z["den"], z["min"] = t.dt.date, t.dt.hour * 60 + t.dt.minute + 1
z = z[z["min"].between(570, 930) & (t.dt.dayofweek < 5)].copy()
for k in tab: z[k] = [tab[k].at[d, n] / norma[k].at[d, n] if d in tab[k].index and norma[k].at[d, n] > 0 else np.nan for d, n in zip(z.den, z["min"])]
z["abs"] = [tab["po"].at[d, n] if d in tab["po"].index else np.nan for d, n in zip(z.den, z["min"])]
z = z.dropna(subset=["po", "pred"]); rng = np.random.default_rng(0)
for jm, q in (("vše", z), ("bez dubna 2025", z[[d.month != 4 for d in z.den]])):
    a, b = q[q.d], q[~q.d]; dny = q.den.unique(); g = {d: x for d, x in q.groupby("den")}; bs = []
    for _ in range(2000):
        w = pd.concat([g[d] for d in rng.choice(dny, len(dny))]); bs.append(w[w.d].po.mean() - w[~w.d].po.mean())
    print(f"{jm}: označené n={len(a)} dní={a.den.nunique()} pohyb po/obvyklý průměr {a.po.mean():.2f} medián {a.po.median():.2f}, před {a.pred.mean():.2f} | ostatní n={len(b)} po {b.po.mean():.2f} medián {b.po.median():.2f} před {b.pred.mean():.2f}"
          f" | rozdíl po {a.po.mean() - b.po.mean():+.2f}, 95 % {np.percentile(bs, 2.5):+.2f} až {np.percentile(bs, 97.5):+.2f}")
print("podíl označených s pohybem > 2x obvyklý:", (z[z.d].po > 2).mean().round(3), "ostatní:", (z[~z.d].po > 2).mean().round(3))
for _, x in z[z.d].nlargest(6, "abs").iterrows(): print(f"{x['cas']:%Y-%m-%d %H:%M} UTC {x['abs'] / 100:.1f} % ({x.po:.1f}x) {x.text[:110]}")
