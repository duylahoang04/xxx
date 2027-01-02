"""1-Step proti 2-Step (FTMO 100k) plánem „Střed“. Nezávislý přepočet řádku 51 v docs/slepa-mista.md. python3 scripts/jednofaze_1step.py
Pravidla zapsaná předem (ftmo.com/en/trading-objectives, ověřeno 25. 12. 2026), nic se neladí:
2-Step Swing: +10 %, pak +6 %, dno 90 % pevné, aspoň 4 obchodní dny. 1-Step: +10 %, dno = nejvyšší denní závěr − 10 %, nejlepší den ≤ 50 % zisku.
Obě: denní limit 3 %. Náš plán: denní pohyb 0,75 %, denní stop 1,5 %, 2 % před cílem polovina. Vzorek: bloky 20 dnů z hotové řady S14f, Sharpe posunutý."""
import numpy as np, pandas as pd
T = pd.read_csv("vysledky/tym_dny.csv", index_col=0, parse_dates=True)[["S14f", "S14f nejhorší"]]
CEST = 20000


def cesty(x, sharpe, dnu, g):
    r = x.iloc[:, 0].to_numpy(); w = np.minimum(x.iloc[:, 1].to_numpy(), r); sd = r.std(ddof=1)
    p = r.mean() / sd - sharpe / 252**.5
    zac = g.integers(0, len(r) - 19, (CEST, dnu // 20 + 1)); i = (zac[:, :, None] + np.arange(20)).reshape(CEST, -1)[:, :dnu]
    return (r / sd - p)[i], np.minimum(w / sd - p, r / sd - p)[i], (r != 0)[i]


def pokusy(r, w, akt, jedna, pokusu, konzist=True):
    n = len(r); E = np.ones(n); hi = np.ones(n); best = np.zeros(n); dny = np.zeros(n); faze = np.ones(n); pok = np.ones(n); den = np.zeros(n)
    for t in range(r.shape[1]):
        ziv = (den == 0) & (pok <= pokusu); cil = np.where(faze == 1, .10, .06)
        v = .0075 * np.where(E >= 1 + cil - .02, .5, 1); a, m = r[:, t] * v, w[:, t] * v
        stop = m <= -.015; a = np.where(stop, -.0152, a); m = np.where(stop, -.0152, m)
        dno = hi - .1 if jedna else .9
        pad = ziv & (E + m <= dno); ok = ziv & ~pad
        E = np.where(ok, E + a, E); hi = np.maximum(hi, E); best = np.where(ok, np.maximum(best, a), best); dny += ok & akt[:, t]
        hot = ok & (E >= 1 + cil) & ((best <= .5 * (E - 1)) | (not konzist) if jedna else dny >= 4)
        konec = hot & (jedna | (faze == 2)); den[konec] = t + 1; faze[hot & ~konec] = 2; pok[pad] += 1; faze[pad] = 1
        z = (hot & ~konec) | pad; E[z] = 1; hi[z] = 1; best[z] = 0; dny[z] = 0
    return den


if __name__ == "__main__":
    for nm, x in (("2010-19", T[:"2019"]), ("2020-26", T["2020":])):
        for s in (.86, .5, 0.):
            r, w, akt = cesty(x, s, 756, np.random.default_rng(7)); o = []
            for jm, args in (("2-Step", (False, 1)), ("1-Step", (True, 1)), ("1-Step bez pravidla nejlepšího dne", (True, 1, False)), ("2-Step 2 pokusy", (False, 2)), ("1-Step 2 pokusy", (True, 2))):
                d = pokusy(r, w, akt, *args); o.append(f"{jm}: rok {100*((d > 0) & (d <= 252)).mean():.0f} %, 3 roky {100*(d > 0).mean():.0f} %")
            print(nm, s, " | ".join(o))
