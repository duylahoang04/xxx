"""Jak nastavit velikost, aby FTMO 2-Step co nejspíš vyšla (Duy 23. 12. 2026 12:04). Mění se jen velikost sázky, signály ne.
Zapsáno před výpočtem:
  Cíl výběru: co nejvyšší šance projít do 24 měsíců s nejvýš 2 pokusy (rozpočet ~1 080 EUR), vážený průměr přes Sharpe 0 / 0,5 / 0,86 / 1,1 / 1,3
  (15 / 25 / 30 / 20 / 10 %, docs/pravidla-rizika-s30.md). Při rozdílu do 1 p. b. vyhrává jednodušší pravidlo a pak menší velikost.
  Výběr jen na tvaru dnů S14f 2010–2019. Ověření na 2020–11/2026 a na skutečném pořadí dnů (začátek každý měsíc).
  python3 scripts/risk_challenge.py -> vysledky/risk_challenge.json"""
import itertools, json, sys
from pathlib import Path
import numpy as np, pandas as pd
from numba import njit
K = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(K / "scripts"))
SMES = ((0., .15), (.5, .25), (.86, .30), (1.1, .20), (1.3, .10))
STARY = (.0125, .0075, 0, 0, .02); S30 = (.0125, .01, 1, 0, .02)  # dosavadní plány: před S30 a docs/pravidla-rizika-s30.md
# pravidlo = (velikost fáze 1, fáze 2, brzda před cílem ano/ne, tvar, denní stop). Tvar: 0 stálá, 1 podle vzdálenosti k podlaze −10 %, 2 polovina pod −4 %


@njit
def krok(E, f, v1, v2, brzda, tvar):
    v = v1 if f == 0 else v2
    if tvar == 1: v *= min(max((E - .9) / .1, .25), 1.5)
    if tvar == 2 and E < .96: v *= .5
    if brzda and E >= (1.08 if f == 0 else 1.04): v *= .5
    return v


@njit
def pokus(r, w, i, poradi, zbyva, v1, v2, brzda, tvar, stop, skluz):
    """Jeden pokus. poradi=True: skutečné pořadí dnů od i; jinak bloky 20 dnů. Vrací (stav 1 prošel / 0 padl / 2 došel čas, dnů, nejnižší stav účtu)."""
    E = 1.; f = 0; n = 0; mi = 1.; nd = len(r); j = i; blok = 0
    for d in range(1, zbyva + 1):
        if not poradi:
            if blok == 0: j = np.random.randint(0, nd - 20); blok = 20
            blok -= 1
        elif j >= nd: return 2, d, mi
        v = krok(E, f, v1, v2, brzda, tvar); s = min(stop, max(E - .9 - .005, .001)) if E < .925 else stop; a, m = r[j] * v, w[j] * v; n += r[j] != 0; j += 1
        if m <= -s: a = m = -s - skluz
        if E * m <= -.03 or E + E * m <= .9: return 0, d, .9
        E *= 1 + a; mi = min(mi, E)
        if E >= (1.10 if f == 0 else 1.06) and n >= 4:
            if f: return 1, d, mi
            f = 1; E = 1.; n = 0
    return 2, zbyva, mi


@njit
def mc(r, w, v1, v2, brzda, tvar, stop, skluz, dnu, pokusu, cest, seed):
    """Vrací pro každou cestu: den, kdy prošla (0 = neprošla), a počet pokusů."""
    np.random.seed(seed); O = np.zeros((cest, 2))
    for c in range(cest):
        d = 0
        for p in range(pokusu):
            O[c, 1] = p + 1; s, x, _ = pokus(r, w, 0, False, dnu - d, v1, v2, brzda, tvar, stop, skluz); d += x
            if s == 1: O[c, 0] = d
            if s != 0 or d >= dnu: break
    return O


def posun(r, w, sharpe):
    """Tvar dnů beze změny, průměr posunutý na zadaný roční Sharpe; výsledek v jednotkách denní volatility."""
    s = r.std(ddof=1); r, w = r / s, np.minimum(w, r) / s; p = r.mean() - sharpe / 252 ** .5; return r - p, np.minimum(w - p, r - p)


def sance(r, w, pr, dnu=504, pokusu=2, cest=4000, skluz=.0002):
    """Šance po jednotlivých Sharpe a vážený průměr."""
    o = [float((mc(*posun(r, w, s), *pr, skluz, dnu, pokusu, cest, 7)[:, 0] > 0).mean()) for s, _ in SMES]; return o, float(np.dot(o, [v for _, v in SMES]))


def popis(r, w, pr, cest=20000):
    o = {}
    for s in (None, .86, .5, 0.):
        q = posun(r, w, r.mean() / r.std(ddof=1) * 252 ** .5 if s is None else s); e = {}
        x = mc(*q, *pr, .0002, 756, 1, cest, 11); y = mc(*q, *pr, .0002, 504, 2, cest, 12); t = np.sort(x[x[:, 0] > 0, 0])
        e["jeden_pokus_pct"] = round(float((x[:, 0] > 0).mean()) * 100, 1); e["median_mesicu"] = round(float(np.median(t)) / 21, 1); e["devet_z_deseti_do_mesicu"] = round(float(np.quantile(t, .9)) / 21, 1)
        e["do_12m_2_pokusy_pct"] = round(float(((y[:, 0] > 0) & (y[:, 0] <= 252)).mean()) * 100, 1); e["do_24m_2_pokusy_pct"] = round(float((y[:, 0] > 0).mean()) * 100, 1); e["pokusu_prumer"] = round(float(y[:, 1].mean()), 2); o["historie" if s is None else str(s)] = e
    z = mc(*posun(r, w, .86), *pr, .005, 504, 2, cest, 12); o["skluz stopu 0,5 % (Sharpe 0,86, do 24 m)"] = round(float((z[:, 0] > 0).mean()) * 100, 1); return o


def zacatky(r, w, t, pr, od, do, dnu=504):
    """Skutečné pořadí dnů, jeden pokus od prvního obchodního dne každého měsíce, který má před sebou 2 roky dat."""
    p = t.index.to_period("M"); i = [k for k in range(len(p)) if (k == 0 or p[k] != p[k - 1]) and k + dnu <= len(p) and od <= p[k].year <= do]; s = r["2020":].std(ddof=1) if hasattr(r, "loc") else 1; a, b = r.values / s, np.minimum(w.values, r.values) / s
    x = [pokus(a, b, k, True, dnu, *pr, .0002) for k in i]; return dict(zacatku=len(x), proslo=sum(q[0] == 1 for q in x), padlo=sum(q[0] == 0 for q in x), median_mesicu=round(float(np.median([q[1] for q in x if q[0] == 1])) / 21, 1))


def main():
    import test_tym as T
    X = T.N.data(); D = X["D"]; U = T.modely(X, ["S14f"] + T.VADER + ["S43"]); od = np.asarray(D >= pd.Timestamp("2020")); sd = {k: float(U[k][2][od, -1].std()) for k in U}; M = {}
    for nm, s in (("S14f", ["S14f"]), ("S14f + S43", ["S14f", "S43"]), ("Tým B", T.B)): d, m, *_ = T.ucet(U, {k: 1 / sd[k] / len(s) for k in s}); M[nm] = pd.Series(d, D), pd.Series(m, D)
    r, w = M["S14f"]; a = (r[:"2019"].values, w[:"2019"].values); b = (r["2020":].values, w["2020":].values); G = []
    for v, k, br, tv, st in itertools.product((.004, .005, .00625, .0075, .00875, .01, .0125, .015), (.75, 1.), (0, 1), (0, 1, 2), (.015, .02)):
        pr = (v, v * k, br, tv, st); s, p = sance(*a, pr); G.append((p, pr, s))
    G.sort(key=lambda g: -g[0]); naj = G[0][0]; blizko = [g for g in G if g[0] >= naj - .01]; slozitost = lambda pr: (pr[2] > 0) + (pr[3] > 0) + (pr[0] != pr[1])
    vit = min(blizko, key=lambda g: (slozitost(g[1]), g[1][0], g[1][4] != .02)); o = dict(verzi=len(G), nejlepsi=[dict(sance=round(g[0] * 100, 1), pravidlo=g[1], podle_sharpe=[round(z * 100, 1) for z in g[2]]) for g in G[:12]], blizko=len(blizko), vitez=vit[1], vitez_sance=round(vit[0] * 100, 1))
    o["velikost"] = {str(v * 100): dict(zip(("vyber_2010_19", "overeni_2020_26"), (round(sance(*q, (v, v, vit[1][2], vit[1][3], vit[1][4]), cest=20000)[1] * 100, 1) for q in (a, b)))) for v in (.003, .004, .005, .00625, .0075, .00875, .01, .0125, .015)}
    PL = {"starý plán": STARY, "plán S30": S30, "vítěz": vit[1]}; o["plany"] = {}
    for nm, (x, y) in M.items():
        for pn, pr in PL.items():
            o["plany"][f"{nm} | {pn}"] = dict(pravidlo=pr, smes_2010_19=round(sance(x[:"2019"].values, y[:"2019"].values, pr, cest=20000)[1] * 100, 1), smes_2020_26=round(sance(x["2020":].values, y["2020":].values, pr, cest=20000)[1] * 100, 1), **popis(x["2020":].values, y["2020":].values, pr),
                                               skutecne_2020=zacatky(x, y, x, pr, 2020, 2026), skutecne_2010=zacatky(x, y, x, pr, 2010, 2019))
    (K / "vysledky/risk_challenge.json").write_text(json.dumps(o, ensure_ascii=False, indent=1)); print(json.dumps(o, ensure_ascii=False))


if __name__ == "__main__": main()
