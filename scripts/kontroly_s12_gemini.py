"""Levné kontroly námitek Gemini k S12 (18. 12. 2026). Jen známá data (holdout v jiném souboru). Futures bez swapu,
náklad ODHAD 1 bp na nohu × |změna váhy| (jako replikace). Použití: python3 scripts/kontroly_s12_gemini.py"""
import numpy as np, pandas as pd
d = pd.read_parquet("/mnt/project-files/data/s12/s12_znama_es_zn.parquet")
r = d.pivot(index="date", columns="trh", values="r").dropna()
roll = d.pivot(index="date", columns="trh", values="roll").reindex(r.index).fillna(False).astype(bool)
dat = pd.DatetimeIndex(r.index); rE, rB = r.ES.values, r.ZN.values; n = len(r)
mes = dat.to_period("M"); posl = np.r_[mes[1:] != mes[:-1], True]; prvni = np.r_[True, mes[1:] != mes[:-1]]
okon = pd.Series(1, index=dat).groupby(mes).cumcount(ascending=False).values
def drift(reset):
    w = np.empty(n); x = 0.6
    for t in range(n):
        x = x * (1 + rE[t]) / (x * (1 + rE[t]) + (1 - x) * (1 + rB[t])); w[t] = x
        if reset(t, x): x = 0.6
    return w - 0.6
cal = drift(lambda t, x: posl[t])
thr = np.mean([drift(lambda t, x, dl=dl: abs(x - .6) >= dl - 1e-12) for dl in np.arange(0, .02501, .001)], axis=0)
w = (np.clip(-thr / .015, -1, 1) + np.where(okon <= 4, -np.sign(cal), 0)) / 2
for t in range(5, n):
    if prvni[t]: w[t - 1] = np.sign(cal[t - 5])
XA = rE - rB
def pnl(w, vyn, nohy=2):
    poz = np.r_[0, w[:-1]]; return pd.Series(poz * vyn - np.abs(np.diff(np.r_[0, poz])) * 1e-4 * nohy, index=dat)
sh = lambda s: s.mean() / s.std() * np.sqrt(252)
for nm, vyn, nh in [("ES−ZN", XA, 2), ("jen ES", rE, 1)]:
    s = pnl(w, vyn, nh); m = s.groupby(s.index.to_period("M")).sum(); top = m.sort_values(ascending=False)
    print(f"\n== {nm}: Sharpe {sh(s):.2f}, měsíců {len(m)}, kladných {(m>0).mean()*100:.0f} %")
    print(f"  podíl top 5 měsíců na celkovém zisku: {top.head(5).sum()/m.sum()*100:.0f} %  ({', '.join(str(p) for p in top.head(5).index)})")
    print(f"  bez top 5 měsíců: Sharpe {sh(s[~s.index.to_period('M').isin(top.head(5).index)]):.2f}; bez 2008–09 a 3/2020: {sh(s[~((s.index>='2020-03-01')&(s.index<'2020-04-01'))]):.2f}")
    print("  Sharpe po letech:", " ".join(f"{y}:{sh(g):+.1f}" for y, g in s.groupby(s.index.year)))
    rr = roll.ES.values | roll.ZN.values; okolo = rr | np.r_[False, rr[:-1]] | np.r_[rr[1:], False]
    print(f"  bez dnů rolování ES/ZN ±1 den ({okolo.mean()*100:.1f} % dní): Sharpe {sh(s[~okolo]):.2f}")
# front-running: výnos ES−ZN v den k (od konce měsíce) × −sign(Cal z dne −6), podle období
print("\n== Posun okna: průměr (bp) obchodu −sign(Cal) na den k (0 = poslední den měsíce, −1 = 1. den dalšího), Cal pevně z dne −6")
radky = []
for t in range(7, n - 2):
    if posl[t]:
        sig = -np.sign(cal[t - 6])
        for k in range(-1, 7):
            radky.append((dat[t], k, sig * XA[t - k] if k >= 0 else sig * XA[t + 1]))
F = pd.DataFrame(radky, columns=["konec", "k", "v"])
for a, b, nm in [("2010", "2020", "2010–19"), ("2020", "2023-03-18", "2020–03/23"), ("2023-03-18", "2026", "03/23–11/25")]:
    g = F[(F.konec >= a) & (F.konec < b)].groupby("k").v
    print(f"  {nm:12}", " ".join(f"k{k:+d}:{m*1e4:+5.1f}(t{m/(s/np.sqrt(c)):+.1f})" for k, m, s, c in zip(g.mean().index, g.mean(), g.std(), g.count())))
