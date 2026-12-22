"""Politika velikosti sázky pro FTMO 2-Step Swing (100k) + Monte Carlo pro libovolnou řadu denních výnosů. S30, 22. 12. 2026.

Jednotky: všechno v % POČÁTEČNÍHO kapitálu. zisk = zůstatek od začátku fáze v % (−10 … +10). Velikost = cílová denní volatilita účtu v %.
Řada pro mc(): r = denní výnos strategie (jakákoli jednotka), w = nejhorší průběh dne (<= r), akt = 1 ve dnech s obchodem.
Pravidla účtu: cíl 10 % a 6 %, denní limit 3 % poč. kapitálu přes nejhorší průběh dne, podlaha −10 % staticky, min. 4 obchodní dny,
cíl se plní až na konci dne (zavřená pozice). Zdroj: https://ftmo.com/en/trading-objectives/ (22. 12. 2026).
Skluz přes denní stop: lognormální, medián 0,065 a 99. percentil 0,53 denní vol pozice = plnění na extrému minuty, změřeno na NQ 2010–2018 (01_skluz.py)."""
import numpy as np
from numba import njit

CIL = (10.0, 6.0); PODLAHA = -10.0; DENNI = -3.0; MIN_DNU = 4
POPLATEK = 540.0      # EUR, docs/challenge-do-roka.md (ftmo.com 21. 12. 2026), vrací se s první výplatou
PAUZA = 3             # obchodních dnů mezi fázemi / na nový pokus, ODHAD (ftmo.com: kontrola 1–4 pracovní dny)
KONEC_NAKUPU = 63     # nový pokus už ne, když do termínu zbývá méně (3 měsíce), ODHAD
SK_MED, SK_SIG = 0.065, 0.90
SHARPE = np.array([0.0, 0.5, 0.86, 1.1, 1.3]); VAHY = np.array([0.15, 0.25, 0.30, 0.20, 0.10])
G = 0.1               # krok mřížky zisku v %
NE = int(round(20 / G)) + 1
STOP = 2.0


# ---------------------------------------------------------------- velikost: VÝSLEDNÁ POLITIKA (doplněno po výpočtu)
FAZE1, FAZE2, FUNDED, BRZDA = 1.25, 1.00, 0.75, 2.0   # 3 velikosti + brzda před cílem; denní stop STOP = 2 % (celkem 4 čísla pro challenge)


def velikost(faze, zisk, zbyva_dni=252):
    """Cílová denní volatilita v % počátečního kapitálu. faze: 1 = challenge, 2 = verification, 3 = funded.
    zbyva_dni se záměrně NEPOUŽÍVÁ: zrychlování před vlastním termínem zvedá hlavně šanci bez výhody (07_hranice.py)."""
    if faze == 3:
        return FUNDED if zisk > -5.0 else FUNDED / 2
    v = FAZE1 if faze == 1 else FAZE2
    return v / 2 if CIL[faze - 1] - zisk <= BRZDA + 1e-9 else v


def konstanta(v1, v2):
    return lambda faze, zisk, zbyva_dni=252: v1 if faze == 1 else v2


def tabulka(fce, dny):
    """Politiku (funkci) převede na tabulku [fáze, zisk, zbývá dní] pro numba."""
    T = np.zeros((2, NE, dny + 1))
    for f in (0, 1):
        for i in range(NE):
            for z in range(dny + 1):
                T[f, i, z] = fce(f + 1, -10 + i * G, z)
    return T


# ---------------------------------------------------------------- příprava řady
def priprav(r, w, akt, sharpe=None):
    """Normuje na denní sd = 1 a posune průměr na zadaný roční Sharpe (posun jen ve dnech s obchodem = nižší hrubý zisk nebo vyšší náklad)."""
    r = np.asarray(r, float); w = np.minimum(r, 0.0) if w is None else np.minimum(np.asarray(w, float), r)   # bez w = příliš optimistické
    akt = (r != 0).astype(np.int64) if akt is None else np.asarray(akt).astype(np.int64)
    s = r.std(); z, zw = r / s, w / s
    if sharpe is not None:
        for _ in range(5):
            d = (z.mean() - sharpe / np.sqrt(252) * z.std()) / akt.mean(); z = z - d * akt; zw = zw - d * akt
        k = z.std(); z, zw = z / k, zw / k
    return z, np.minimum(np.minimum(zw, z), 0.0), akt


# ---------------------------------------------------------------- Monte Carlo challenge
@njit(cache=True)
def _mc(z, zw, akt, tab, stop, chran, cesty, dny, blok, seed, pauza, konec_nak, sk_med, sk_sig, tyd, mes, max_pok):
    np.random.seed(seed); nd = len(z)
    cas = np.full(cesty, 10 ** 6); prvni = np.zeros(cesty, np.int64); pok = np.zeros(cesty); por = np.zeros(cesty, np.int64); den_por = np.zeros(cesty, np.int64)
    for p in range(cesty):
        den = 0; i = 0; zb = 0; cil = (10.0, 6.0); n = 0; hot = False
        while not hot:
            n += 1; faze = 0; E = 0.0; ob = 0; ztr = False; tz = 0.0; mz = 0.0; tb = False; mb = False
            while den < dny:
                if zb == 0: i = np.random.randint(0, nd); zb = blok
                if den % 5 == 0: tz = 0.0; tb = False
                if den % 21 == 0: mz = 0.0; mb = False
                if E >= cil[faze]: v = 0.1                       # cíl splněn, jen dobíhají min. 4 dny
                else: v = tab[faze, int(round((E + 10.0) / 0.1)), dny - den]
                if tb or mb: v = 0.0
                s = stop
                if chran: s = min(stop, max(E + 10.0 - 0.5, 0.1))   # stop nikdy pod podlahu (rezerva 0,5 %)
                a = v * z[i]; m = v * zw[i]
                if m <= -s and v > 0:
                    m = -s - v * sk_med * np.exp(sk_sig * np.random.randn()); a = m
                den += 1; ob += akt[i]; i = (i + 1) % nd; zb -= 1
                if m <= -3.0 or E + m <= -10.0:
                    ztr = True
                    if n == 1:
                        por[p] = 1; den_por[p] = 1 if m <= -3.0 else 0
                    break
                E += a; tz += a; mz += a
                if tyd > 0 and tz <= -tyd: tb = True
                if mes > 0 and mz <= -mes: mb = True
                if E > 10.0 and faze == 1: E = 10.0
                if E >= cil[faze] and ob >= 4:
                    if faze == 0: faze = 1; E = 0.0; ob = 0; den += pauza
                    else: hot = True; break
                if E > 10.0: E = 10.0
            if hot:
                cas[p] = den
                if n == 1: prvni[p] = 1
                break
            den += pauza
            if den >= dny or dny - den < konec_nak or n >= max_pok: break
        pok[p] = n
    return cas, prvni, pok, por, den_por


def mc(r, w, akt, politika, sharpe=None, stop=STOP, chran=True, cesty=20000, dny=252, blok=20, seed=1, tyden=0.0, mesic=0.0, max_pokusu=99, pauza=PAUZA, hotova=False):
    """Šance projít OBĚ fáze do `dny` obchodních dnů (252 = 12 měsíců, 378 = 18). politika = funkce(faze, zisk, zbyva_dni) nebo hotová tabulka.
    Vrací dict v %, u hlavních čísel i standardní chybu (se_)."""
    z, zw, ak = (r, w, akt) if hotova else priprav(r, w, akt, sharpe)
    tab = politika if isinstance(politika, np.ndarray) else tabulka(politika, dny)
    cas, pr, pok, por, dp = _mc(z, zw, ak, tab, float(stop), bool(chran), int(cesty), int(dny), int(blok), int(seed), int(pauza), KONEC_NAKUPU, SK_MED, SK_SIG, float(tyden), float(mesic), int(max_pokusu))
    ok = cas <= dny; p1 = pr.mean(); pn = ok.mean()
    return dict(jeden=p1 * 100, se_jeden=np.sqrt(p1 * (1 - p1) / cesty) * 100, opak=pn * 100, se_opak=np.sqrt(pn * (1 - pn) / cesty) * 100,
                pokusu=pok.mean(), poplatky=pok.mean() * POPLATEK, poruseni1=por.mean() * 100, z_toho_denni=dp.mean() * 100,
                median_dni=float(np.median(cas[ok])) if ok.any() else np.nan)


# ---------------------------------------------------------------- Monte Carlo funded účtu
@njit(cache=True)
def _mcf(z, zw, akt, tab, stop, chran, cesty, dny, blok, seed, prah, cyklus, pauza, podil, sk_med, sk_sig):
    np.random.seed(seed); nd = len(z); vyp = np.zeros(cesty); prv = np.full(cesty, 10 ** 6); ziv = np.ones(cesty, np.int64); poc = np.zeros(cesty)
    for p in range(cesty):
        E = 0.0; den = 0; od = 0; zb = 0; i = 0
        while den < dny:
            if zb == 0: i = np.random.randint(0, nd); zb = blok
            j = min(int(round((E + 10.0) / 0.1)), tab.shape[0] - 1); v = tab[j]
            s = stop
            if chran: s = min(stop, max(E + 10.0 - 0.5, 0.1))
            a = v * z[i]; m = v * zw[i]
            if m <= -s and v > 0: m = -s - v * sk_med * np.exp(sk_sig * np.random.randn()); a = m
            den += 1; od += 1; i = (i + 1) % nd; zb -= 1
            if m <= -3.0 or E + m <= -10.0: ziv[p] = 0; break
            E += a
            if E > 0 and ((od >= cyklus and E >= prah) or den >= dny):   # výplata celého zisku, účet zpět na 100k
                vyp[p] += podil * E; poc[p] += 1
                if prv[p] > den: prv[p] = den
                E = 0.0; od = 0; den += pauza
    return vyp, prv, ziv, poc


def mc_funded(r, w, akt, politika, sharpe=None, stop=STOP, chran=True, cesty=20000, dny=252, blok=20, seed=1, prah=1.0, cyklus=10, pauza=2, podil=0.8, hotova=False):
    """Funded účet: očekávané výplaty (v % ze 100k, tj. × 1 000 USD) do ztráty účtu nebo do `dny`. politika(3, zisk, zbyva) nebo číslo.
    cyklus 10 obchodních dnů = 14 kalendářních (ftmo.com), podil 80 % (ftmo.com), pauza 2 dny na vyřízení (ODHAD), prah = min. zisk pro žádost v %."""
    z, zw, ak = (r, w, akt) if hotova else priprav(r, w, akt, sharpe)
    f = politika if callable(politika) else (lambda fa, x, zb=0: float(politika))
    tab = np.array([f(3, -10 + i * G, 252) for i in range(401)])
    vyp, prv, ziv, poc = _mcf(z, zw, ak, tab, float(stop), bool(chran), int(cesty), int(dny), int(blok), int(seed), float(prah), int(cyklus), int(pauza), float(podil), SK_MED, SK_SIG)
    return dict(vyplaty=vyp.mean(), se=vyp.std() / np.sqrt(cesty), median=float(np.median(vyp)), aspon1=(poc > 0).mean() * 100, prezije=ziv.mean() * 100, pocet=poc.mean())


def nacti_s14f(od, do):
    """Už viděné denní výsledky S14f, JEN tvar rozdělení (průměr se přepisuje parametrem sharpe)."""
    import pandas as pd
    d = pd.read_csv(__import__("pathlib").Path(__file__).resolve().parent.parent / "vysledky/s14f_dny_2010_2026.csv", parse_dates=["den"]).set_index("den")[od:do]
    r = (d.lev * d.ciste).values
    return r, np.minimum((d.lev * d.worst).values, r), (d.n > 0).values


def main():
    rng = np.random.default_rng(0); n = rng.standard_normal(50000)
    # kontrola proti teorii: bez výhody, bez termínu, bez stopu, malá sázka -> 10/20 * 10/16 = 31,25 %
    q = mc(n, n, np.ones(len(n)), konstanta(.5, .5), sharpe=0.0, stop=2.9, chran=False, dny=8000, cesty=8000, max_pokusu=1, blok=1)
    print("teorie 31,25 %, mc:", round(float(q["jeden"]), 1), "+-", round(float(q["se_jeden"]), 1))
    for z in (-4, 0, 7.9, 8, 9.5): print("fáze 1, zisk", z, "->", velikost(1, z), "% | fáze 2, zisk", min(z, 5), "->", velikost(2, min(z, 5)), "% | funded", velikost(3, z), "%")
    d = nacti_s14f("2019", "2026")
    for S in (0.0, .86): print("S14f tvar 2019+, Sharpe", S, {k: round(float(v), 1) for k, v in mc(*d, velikost, sharpe=S).items()}, {k: round(float(v), 1) for k, v in mc_funded(*d, velikost, sharpe=S, prah=2.0).items()})


if __name__ == "__main__":
    main()
