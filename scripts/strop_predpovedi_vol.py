"""Strop: o kolik by S14f zlepšila DOKONALÁ předpověď výkyvů? Diagnostika pro soud nad Kronosem, žádná obchodovatelná varianta.
HAR se měří jen na 2010-2018 (ladicí zóna). Všechny řady srovnány na stejnou volatilitu dní, Sharpe na velikosti celku nezávisí."""
import sys, os, numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import test_s14f as F, kronos_volatilita as K
S = F.S; S.OOS_END = pd.Timestamp("2026-11-30")
d, _ = S.beh(S.matice(S.nacti()), naklad_x=2.6)  # 0,975 b/stranu jako v paperu
t = K.dny(K.nacti()); t["har"] = K.har(t)
z = d.join(t[["rv", "har"]], how="inner").dropna()
v = {"σ14 (dnes)": z.sd, "log-HAR + noc": np.exp(z.har / 2), "HAR, 10 % cesty k dokonalé": np.exp((.9 * z.har + .1 * z.rv) / 2), "dokonalá": np.exp(z.rv / 2)}
for a, b in (("2012", "2018"), ("2019", "2026")):
    y = z[a:b]; print(f"\n{a}-{b}: {len(y)} dní")
    s0 = None
    for n, s in v.items():
        if a == "2019" and "HAR" in n: continue
        w = s[a:b]; lev = (.02 / w) * (.02 / y.sd).clip(upper=4).mean() / (.02 / w).mean(); r = lev.clip(upper=4) * y.ciste
        s0 = r if s0 is None else s0; g = np.random.default_rng(1); D = []
        for _ in range(2000):
            i = np.concatenate([np.arange(k, k + 20) % len(r) for k in g.integers(0, len(r), len(r) // 20 + 1)])[:len(r)]
            D.append(S.sharpe(r.values[i]) - S.sharpe(s0.values[i]))
        eq = (1 + r).cumprod()
        print(f"{n:28} Sharpe {S.sharpe(r):.2f}  rozdíl 90% interval {np.round(np.percentile(D, [5, 95]), 2)}  propad při stejné vol {((1 + r / r.std() * .01).cumprod().pipe(lambda e: e / e.cummax() - 1)).min():.1%}")

# Šance projít FTMO do roka (na žádost obou stran soudu): stejné dny a stejná náhoda pro obě řady
from challenge_do_roka import mc
y = z["2019":]; n = len(y); dna = (y.n > 0).values.astype(np.int64)
P = {}
for jm in ("σ14 (dnes)", "dokonalá"):
    s = v[jm]["2019":]; l = 1 / s.values; r = l * y.ciste.values; P[jm] = (r, np.minimum(l * y.worst.values, r))
def sance(i, c=None, paths=20000):
    o = []
    for r, w in P.values():
        r, w = r[i], w[i]; k = r.std(); r, w = r / k, w / k
        if c is not None: p = r.mean() - c / 252 ** .5; r, w = r - p, w - p
        o.append(np.array(mc(r, w, dna[i], .0125, .0075, paths, 1, True, False, .02)[:2]) * 100)
    return np.array(o)
g = np.random.default_rng(2)
for c in (None, .8):
    a = sance(np.arange(n), c); R = np.array([np.diff(sance(np.concatenate([np.arange(k, k + 20) % n for k in g.integers(0, n, n // 20 + 1)])[:n], c, 4000), axis=0)[0] for _ in range(200)])
    print(f"\nSharpe {'změřený' if c is None else 'srovnaný na 0,8'}: 1. pokus σ14 {a[0,0]:.1f} %, dokonalá {a[1,0]:.1f} %, rozdíl 90% {np.percentile(R[:,0],[5,95]).round(1)}; do roka s opakováním {a[0,1]:.1f} % a {a[1,1]:.1f} %, rozdíl 90% {np.percentile(R[:,1],[5,95]).round(1)}")
