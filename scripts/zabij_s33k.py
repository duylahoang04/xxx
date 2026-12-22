"""Pokus o zabití kandidáta S33 K (trend + likvidace + nové mince), 1/2024–11/2026. Jen kontroly, nic se nevybírá.
python scripts/zabij_s33k.py <složka dat>"""
import sys
import numpy as np, pandas as pd
from krypto_strategie import *
from krypto_vesmir import je_krypto

sl = sys.argv[1]; SK = dict(T=.421, L=1.277, N=.187); OD, DO = "2024-01-01", "2026-11-29"
O, Q, F = nacti(sl); U = vesmir(O, Q); X = {z: likvidace_priprav(sl, U, OD, "2026-11-30", okna=(4,), zpoz=z) for z in (1, 2)}
L = lambda z=1, n=16e-4: likvidace_denne(likvidace_udalosti(X[z]), OD, "2026-11-30", naklady=n)
T, N = trend(O, Q, F)[OD:DO], novacci(O, Q, F)[OD:DO]
K = lambda t=T, l=None, n=N: SK["T"] * t + SK["L"] * (L() if l is None else l) + SK["N"] * n


def radek(jm, g):
    c = g.cumsum(); p = lambda a, b: f"{sharpe(g[a:b]):5.2f}"
    print(f"{jm:44s} vše {sharpe(g):5.2f} | 2024 {p('2024','2024')} | 1–11/25 {p('2025-01','2025-11')} | 12/25–11/26 {p('2025-12','2026-11')} | propad {100*(c-c.cummax()).min():6.1f} %")


z = K(); radek("K základ", z)
for j, g in dict(T=T, L=L(), N=N).items(): radek(f"  jen {j}", g)
radek("bez N (T+L)", K(n=0 * N)); radek("bez L", K(l=0 * N)); radek("bez T", K(t=0 * T))
radek("trend o den později, likvidace o 5 min později", K(trend(O, Q, F, zpozdeni=1)[OD:DO], L(2)))
radek("skluz 3× (T 0,03, L 0,09, N 0,15 % na stranu)", K(trend(O, Q, F, slip=3e-4)[OD:DO], L(1, 28e-4), novacci(O, Q, F, slip=15e-4)[OD:DO]))
for k in (5, 10): q = z.copy(); q[q.nlargest(k).index] = 0; radek(f"bez {k} nejlepších dnů", q)
p = O.apply(lambda x: x.first_valid_index()); s = [c for c in je_krypto(O) if c != "BTCUSDT"]; R = (O.shift(-1) / O - 1 - F)
vek = pd.DataFrame({c: (O.index - p[c]).days for c in s}, index=O.index); M = (vek >= 180) & R[s].notna() & (Q[s].shift(1) > 5e6)
w = M.div(M.sum(axis=1).clip(lower=10), axis=0); a = -(w * R[s].fillna(0)).sum(axis=1) + w.sum(axis=1) * R.BTCUSDT.fillna(0) - w.diff().abs().sum(axis=1) * 1e-3
radek("jen short VŠECH starších mincí proti BTC", a[OD:DO]); radek("  totéž 2020-07 až 2023", a["2020-07":"2023"]) if 0 else print("  totéž po letech od 2020:", a["2020-07":DO].groupby(a["2020-07":DO].index.year).apply(sharpe).round(2).to_dict())
radek("N bez zajištění BTC → co dělá BTC", R.BTCUSDT[OD:DO])
rng = np.random.default_rng(1); v = z.values; n = len(v); b = np.array([sharpe(v[(rng.integers(0, n, n // 20 + 1)[:, None] + np.arange(20)).ravel()[:n] % n]) for _ in range(5000)])
print("90% interval Sharpe K 2024–11/2026:", np.quantile(b, [.05, .95]).round(2), " podíl ≤ 0:", (b <= 0).mean())
print("měsíce K v %:", (100 * z.groupby(z.index.tz_localize(None).to_period("M")).sum()).round(1).to_dict())
z.to_csv("vysledky/s33k_denne_2024_2026.csv")
