"""Šance projít FTMO 2-Step do půl roku (126 obchodních dní) podle Sharpe, velikosti a počtu pokusů. Tvar dnů ze S14f, průměr přepsaný na zadaný Sharpe.
Fáze 10 % a 6 %, ztráta nejvýš 10 % statická, denní stop −2 % + skluz 0,1 %, polovina velikosti na posledních 2 %, min. 4 dny na fázi, 3 dny pauza po fázi. Vše ODHAD.
python3 scripts/s50_pul_roku.py"""
import numpy as np, pandas as pd, json
from numba import njit, prange
from pathlib import Path
K = Path(__file__).resolve().parent.parent; d_ = pd.read_csv(K / 'vysledky/s32_dny.csv', index_col=0)['2019':]; sd = d_.s14f.std(); z = ((d_.s14f - d_.s14f.mean()) / sd).values; zw = (d_.s14f_w / sd).values      # zw = nejhorší bod dne, stop se počítá ze skutečného průběhu


@njit
def cesta(z, zw, mu, v1, v2, dni, opak, seed):
    np.random.seed(seed); n = len(z); u = 0.; f = 1; d = 0; pauza = 0; pk = 1; i = 0
    for t in range(dni):
        if t % 20 == 0: i = np.random.randint(0, n)
        if pauza > 0: pauza -= 1; continue
        c = .10 if f == 1 else .06; v = v1 if f == 1 else v2
        if c - u <= .02: v = v / 2
        j = (i + t % 20) % n; r = -.021 if zw[j] * v <= -.02 else (z[j] + mu) * v; u += r; d += 1
        if u <= -.10:
            if not opak: return 0, pk
            u = 0.; f = 1; d = 0; pauza = 3; pk += 1
        elif u >= c and d >= 4:
            if f == 2: return 1, pk
            f = 2; u = 0.; d = 0; pauza = 3
    return 0, pk


@njit(parallel=True)
def sim(z, zw, sr, v1, v2, dni, opak, N, st):
    ok = np.zeros(N); pok = np.zeros(N)
    for p in prange(N): ok[p], pok[p] = cesta(z, zw, sr / np.sqrt(252), v1, v2, dni, opak, st + p)
    return ok.mean(), pok.mean()


if __name__ == "__main__":
    V = [.0075, .0100, .0125, .0150, .0175, .02, .025]; out = {}
    for sr in (0., .8, 1.07, 1.23, 1.5, 2.):
        for op in (False, True):
            R = [(round(100 * sim(z, zw, sr, v, w, 126, op, 8000, 7)[0], 1), v, w, round(sim(z, zw, sr, v, w, 126, op, 8000, 7)[1], 2)) for v in V for w in V if .6 * v <= w <= v]; b = max(R); z0 = [r for r in R if r[1] == .0125 and r[2] == .01][0]; out[f"{sr}|{'opak' if op else '1 pokus'}"] = dict(dnes=z0[0], nej=b)
            print(sr, "s opakovanim" if op else "jeden pokus", "dnesni pravidla", z0[0], "| nejlepsi velikost", b, flush=True)
    (K / "vysledky/s50_pul_roku.json").write_text(json.dumps(out, ensure_ascii=False, indent=1))
