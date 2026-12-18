"""S12 diagnostika zdarma: jaká část výhody vzniká během seance 9:30–16:00 ET? Váha S12 z denních ES/ZN (UTC close dne t,
≈ 19:00 ET), výnos NQ 1m (proxy za ES) v RTH dne t+1 vs. zbytek. Jen známá data (do 2025-11). Náklad ODHAD 1 bp/strana."""
import numpy as np, pandas as pd
d = pd.read_parquet("/mnt/project-files/data/s12/s12_znama_es_zn.parquet")
r = d.pivot(index="date", columns="trh", values="r").dropna(); dat = pd.DatetimeIndex(r.index)
rE, rB = r.ES.values, r.ZN.values; n = len(r)
mes = dat.to_period("M"); posl = np.r_[mes[1:] != mes[:-1], True]; prvni = np.r_[True, mes[1:] != mes[:-1]]
okon = pd.Series(1, index=dat).groupby(mes).cumcount(ascending=False).values
def drift(reset):
    w = np.empty(n); x = .6
    for t in range(n):
        x = x * (1 + rE[t]) / (x * (1 + rE[t]) + (1 - x) * (1 + rB[t])); w[t] = x
        if reset(t, x): x = .6
    return w - .6
cal = drift(lambda t, x: posl[t]); thr = np.mean([drift(lambda t, x, dl=dl: abs(x - .6) >= dl - 1e-12) for dl in np.arange(0, .02501, .001)], axis=0)
w = (np.clip(-thr / .015, -1, 1) + np.where(okon <= 4, -np.sign(cal), 0)) / 2
for t in range(5, n):
    if prvni[t]: w[t - 1] = np.sign(cal[t - 5])
W = pd.Series(w, index=dat)
q = pd.read_parquet("/mnt/project-files/data/nq_1m_2010-2026_adj.parquet", columns=["c", "kontrakt"])
q.index = q.index.tz_convert("America/New_York"); q = q[q.index < "2025-12-01"]
hm = q.index.hour * 60 + q.index.minute; q["den"] = q.index.normalize().tz_localize(None)
o = q[hm == 9 * 60 + 30].groupby("den").c.first(); c = q[hm == 15 * 60 + 59].groupby("den").c.last()
k = q.groupby("den").kontrakt.nunique()
rth = (c / o - 1).dropna(); rth = rth[k.reindex(rth.index) == 1]
cc = np.log(c).diff().dropna()          # close→close NQ (bez dne rolování by bylo lepší; ratio-upraveno)
# váha z UTC dne t platí pro RTH nejbližšího dalšího obchodního dne
Wn = W.reindex(rth.index.union(W.index)).ffill().shift(1).reindex(rth.index)
df = pd.DataFrame({"w": Wn, "rth": rth, "cc": np.exp(cc.reindex(rth.index)) - 1}).dropna()
df["noc"] = (1 + df.cc) / (1 + df.rth) - 1
sh = lambda s: s.mean() / s.std() * np.sqrt(252)
for nm, a, b in [("2010–19", "2010", "2020"), ("2020–11/2025", "2020", "2026"), ("03/2023–11/2025", "2023-03-18", "2026"), ("celé", "2010", "2026")]:
    x = df[(df.index >= a) & (df.index < b)]
    den = x.w * x.rth - np.abs(x.w) * 2e-4                         # intradenní: vstup i výstup každý den
    print(f"{nm:16} n={len(x):4}  Sharpe celý den (cc) {sh(x.w*x.cc):+.2f}  jen RTH hrubě {sh(x.w*x.rth):+.2f}  RTH čistě {sh(den):+.2f}"
          f"  noc hrubě {sh(x.w*x.noc):+.2f}  podíl RTH na zisku {(x.w*x.rth).sum()/(x.w*x.cc).sum()*100:+.0f} %")
