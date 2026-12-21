"""Šance projít FTMO 2-Step (100k) do 12 měsíců se S14f: velikost sázky po fázích, pojistky R1+R2, opakované pokusy.
ODHAD: bootstrap bloků 20 dní z 2019–11/2026 (data už viděná → jen kandidát, potvrdit paperem). Spuštění: python3 scripts/challenge_do_roka.py"""
import json
from pathlib import Path
import numpy as np, pandas as pd
from numba import njit

K = Path(__file__).resolve().parent.parent
d = pd.read_csv(K / "vysledky/s14f_dny_2010_2026.csv", parse_dates=["den"]).set_index("den")
d = d[d.index >= "2019-01-01"]
x = (d.lev * d.ciste).values; xw = np.minimum((d.lev * d.worst).values, x); akt = (d.n > 0).values
POPLATEK = 540  # EUR za 100k 2-Step, ftmo.com promo tabulka (439 v akci), ověřeno 21. 12. 2026, vrací se s první výplatou


@njit
def mc(r, w, akt, v1, v2, paths, seed, r1, r2, r1lim=0.015, dny=252, blok=20):
    np.random.seed(seed); nd = len(r)
    ok1 = 0; okn = 0; pokusy = 0.0; poruseni = 0
    for p in range(paths):
        den = 0; prvni = True; hotovo = False
        while den < dny and not hotovo:
            pokusy += 1; faze = 0; E = 1.0; vrch = 1.0; obch = 0; konec = False
            while den < dny and not konec:
                st = np.random.randint(0, nd - blok)
                for j in range(blok):
                    i = st + j; v = v1 if faze == 0 else v2
                    k = v * (0.5 if (r2 and E <= vrch * 0.97) else 1.0)
                    a = r[i] * k; m = w[i] * k
                    if r1 and m <= -r1lim:
                        a = -r1lim - 0.0002; m = -r1lim - 0.0002
                    if E * m <= -0.03 or E * (1 + m) <= 0.90:
                        konec = True; poruseni += 1; break
                    E *= 1 + a; vrch = max(vrch, E); obch += akt[i]; den += 1
                    if E >= (1.10 if faze == 0 else 1.06) and obch >= 4:
                        if faze == 0:
                            faze = 1; E = 1.0; vrch = 1.0; obch = 0
                        else:
                            hotovo = True; konec = True; break
                    if den >= dny:
                        break
            if hotovo:
                okn += 1
                if prvni:
                    ok1 += 1
            prvni = False
    return ok1 / paths, okn / paths, pokusy / paths, poruseni / paths


def main():
    sd = x.std(); vys = []
    for sharpe_cil in (None, 1.0, 0.0):
        r = x.copy(); w = xw.copy()
        if sharpe_cil is not None:  # srážka: posun průměru tak, aby roční Sharpe = cíl (slábnutí po zveřejnění)
            pos = x.mean() - sharpe_cil * sd / np.sqrt(252); r = x - pos; w = xw - pos
        sh = r.mean() / r.std() * np.sqrt(252)
        for v1 in (0.005, 0.0075, 0.01, 0.0125, 0.015):
            for v2 in (0.005, 0.0075, 0.01):
                for nm, r1, r2, lim in (("R1+R2", True, True, 0.015), ("bez", False, False, 0.015),
                                        ("R1 1,5 %", True, False, 0.015), ("R1 2,5 %", True, False, 0.025)):
                    a = mc(r / sd, w / sd, akt.astype(np.int64), v1, v2, 20000, 1, r1, r2, lim)
                    vys.append(dict(sharpe=round(float(sh), 2), vol_f1=v1 * 100, vol_f2=v2 * 100, pojistky=nm,
                                    projde_1_pokus=round(a[0] * 100, 1), projde_do_roka_s_opakovanim=round(a[1] * 100, 1),
                                    pokusu=round(a[2], 2), poplatky_eur=round(a[2] * POPLATEK)))
    df = pd.DataFrame(vys)
    df.to_csv(K / "vysledky/challenge_do_roka.csv", index=False)
    for sh, g in df.groupby("sharpe", sort=False):
        print(f"\n=== Sharpe {sh} ===")
        print(g.sort_values("projde_do_roka_s_opakovanim", ascending=False).head(8).to_string(index=False))
        print(g[(g.vol_f1 == 0.5) & (g.vol_f2 == 0.5)].to_string(index=False))


if __name__ == "__main__":
    main()
