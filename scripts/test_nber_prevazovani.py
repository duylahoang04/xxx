"""Replikace NBER w33554 (Harvey, Mazzoleni, Melone 2025) na ES+ZN, Databento denní 2010-06..2025-11.
Poslední rok (od 2025-12-01) ZAMČENÝ. Karta: knihovna/karticky/nber-w33554-prevazovani.md. Parametry ze studie, nic neladěno.
Použití: python3 scripts/test_nber_prevazovani.py [cesta k s9_upravene.parquet]"""
import sys, numpy as np, pandas as pd
CESTA = sys.argv[1] if len(sys.argv) > 1 else "/mnt/project-files/data/s9/s9_upravene.parquet"
NAKLAD_NOHA = 1.0e-4          # ODHAD 1 bp na nohu za jednotku změny váhy (futures ES/ZN, spread + poplatky)
d = pd.read_parquet(CESTA)
p = d[d.trh.isin(["ES", "ZN"])].pivot(index="date", columns="trh", values="r").dropna()
p.index = pd.to_datetime(p.index); p = p[p.index < "2025-12-01"]
rE, rB = p.ES.values, p.ZN.values
n = len(p); mes = p.index.to_period("M")
posl = np.r_[mes[1:] != mes[:-1], True]                 # poslední obchodní den měsíce
od_konce = pd.Series(1, index=p.index).groupby(mes).cumcount(ascending=False).values
prvni = np.r_[True, mes[1:] != mes[:-1]]

def drift(reset):
    w = np.empty(n); x = 0.6
    for t in range(n):
        x = x * (1 + rE[t]) / (x * (1 + rE[t]) + (1 - x) * (1 + rB[t]))
        w[t] = x
        if reset(t, x): x = 0.6
    return w - 0.6
cal = drift(lambda t, x: posl[t])
thr = np.mean([drift(lambda t, x, dl=dl: abs(x - 0.6) >= dl - 1e-12) for dl in np.arange(0, 0.02501, 0.001)], axis=0)
wk4 = (od_konce <= 4).astype(float)
mom = pd.Series(rE - rB).rolling(20).sum().values       # kontrola momenta (ODHAD okna)
XA = rE - rB
y = XA[1:]; X = np.column_stack([np.ones(n - 1), thr[:-1], cal[:-1] * wk4[:-1], np.nan_to_num(mom[:-1])])

def ols_nw(y, X, L=5):
    b = np.linalg.lstsq(X, y, rcond=None)[0]; e = y - X @ b
    XtXi = np.linalg.inv(X.T @ X); S = (X * e[:, None]).T @ (X * e[:, None])
    for l in range(1, L + 1):
        G = (X[l:] * e[l:, None]).T @ (X[:-l] * e[:-l, None]); S += (1 - l / (L + 1)) * (G + G.T)
    return b, b / np.sqrt(np.diag(XtXi @ S @ XtXi))
datum = p.index[1:]
print(f"Dní {n}, {p.index[0].date()}–{p.index[-1].date()}")
print("Regrese XA(t+1) ~ Threshold + Calendar×týden4 + momentum (studie 1997–2023: −0,414 t3,6 / −0,303 t3,7)")
for nm, m in [("2010-06–2023-03 (v době studie)", datum < "2023-03-18"), ("2023-03–2025-11 (po studii)", datum >= "2023-03-18"),
              ("2010–2019", datum < "2020"), ("2020–2025-11", datum >= "2020"), ("celé", datum > "1900")]:
    b, t = ols_nw(y[m], X[m])
    print(f"  {nm:32} n={m.sum():4}  Thr {b[1]:+.3f} (t {t[1]:+.2f})  Cal×wk4 {b[2]:+.3f} (t {t[2]:+.2f})")

# Strategie podle s. 37–39: váha na den t+1 = průměr(−Thr/1,5 %, sign(−Cal) v týdnu 4); 1. den měsíce = sign(Cal z dne −4)
wt = np.clip(-thr / 0.015, -1, 1)
wc = np.where(wk4 == 1, -np.sign(cal), 0.0)
w = (wt + wc) / 2
for t in range(n):
    if prvni[t] and t >= 5: w[t - 1] = np.sign(cal[t - 5])      # pozice držená v den t (1. den měsíce)
poz = w[:-1]                                                    # pozice pro výnos dne t+1
def vyhodnot(vynos, poz, nohy):
    hr = poz * vynos
    nak = np.abs(np.diff(np.r_[0, poz])) * NAKLAD_NOHA * nohy
    ci = hr - nak
    s = pd.DataFrame({"hr": hr, "ci": ci}, index=datum)
    return s
print("\nStrategie (vol neškálovaná), Sharpe ročně: hrubě / čistě (náklad ODHAD 1 bp/noha)")
for nm, vyn, nohy in [("ES − ZN (studie)", XA[1:], 2), ("jen ES (když FTMO nemá dluhopis)", rE[1:], 1)]:
    s = vyhodnot(vyn, poz, nohy)
    for per, m in [("2010–19", s.index < "2020"), ("2020–25", s.index >= "2020"), ("po studii 2023-03+", s.index >= "2023-03-18"), ("celé", s.index > "1900")]:
        x = s[m]; sh = lambda c: c.mean() / c.std() * np.sqrt(252)
        print(f"  {nm:32} {per:18} hrubě {sh(x.hr):+.2f}  čistě {sh(x.ci):+.2f}  ročně čistě {x.ci.mean()*252*100:+.1f} %  vol {x.ci.std()*np.sqrt(252)*100:.1f} %")
s = vyhodnot(XA[1:], poz, 2)
bez = ~(((s.index >= "2008-01-01") & (s.index < "2010-01-01")) | ((s.index >= "2020-03-01") & (s.index < "2020-04-01")))
print(f"  ES−ZN bez 3/2020: čistě {s.ci[bez].mean()/s.ci[bez].std()*np.sqrt(252):+.2f}")
print(f"  Korelace čistých výnosů s ES: {np.corrcoef(s.ci, rE[1:])[0,1]:+.2f}; průměrná |váha| {np.abs(poz).mean():.2f}, obrat/den {np.abs(np.diff(poz)).mean():.2f}")
