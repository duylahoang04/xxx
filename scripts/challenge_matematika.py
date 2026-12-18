"""Matematika challenge FTMO 2-Step: jakou výhodu (Sharpe) strategie potřebuje, aby challenge prošla v daném čase.

Nejde o test strategie, jen o laťku odvozenou z pravidel. Model (ODHAD, zjednodušení):
- Denní výnos = Studentovo t (4 stupně volnosti, tlusté konce) škálované na denní vol σ/√252, střed μ = Sharpe × σ / 252.
- Vnitrodenní minimum = Brownův most mezi 0 a denním výnosem (přesné minimum Brownova pohybu s daným koncem).
- FTMO 2-Step (https://ftmo.com/en/trading-objectives/, ověřeno 17. 12. 2026): fáze 1 cíl +10 %, fáze 2 +5 % (nový účet),
  denní ztráta 5 % počátečního zůstatku od zůstatku na začátku dne, max. ztráta 10 % statická, min. 4 obchodní dny,
  čas neomezený. Varianta „nová pravidla od 17/12/26“: fáze 2 +6 %, denní ztráta 3 % (ověřit, zda se nás týká).
- Okno = počet obchodních dní na OBĚ fáze dohromady: 126 (≈ 6 měsíců), 252 (≈ 1 rok), 1 260 (≈ 5 let ≈ „neomezeně“).
- Každá cesta obchoduje každý den (min. 4 dny je tak splněno vždy).
Výstup: vysledky/challenge_matematika.csv a tabulka na stdout.
"""
from pathlib import Path
import numpy as np, pandas as pd

OUT = Path(__file__).resolve().parent.parent / "vysledky"; OUT.mkdir(exist_ok=True)
rng = np.random.default_rng(42)
DF = 4


def projiti(sharpe, sig_rok, okno, cil2=0.05, denni=0.05, cest=20_000):
    sd = sig_rok / np.sqrt(252); mu = sharpe * sig_rok / 252
    t_sc = np.sqrt((DF - 2) / DF)
    faze = np.zeros(cest, np.int8)          # 0 = fáze 1, 1 = fáze 2, 2 = prošel, -1 = konec
    E = np.ones(cest)
    for _ in range(okno):
        akt = (faze == 0) | (faze == 1)
        if not akt.any():
            break
        r = mu + sd * t_sc * rng.standard_t(DF, cest)
        u = rng.random(cest)
        mn = (r - np.sqrt(r * r - 2 * sd * sd * np.log(u))) / 2      # min Brownova mostu (≤ 0, ≤ r)
        Emin = E * (1 + mn)
        spadl = akt & ((Emin <= E - denni) | (Emin <= 0.90))
        E = np.where(akt, E * (1 + r), E)
        faze[spadl] = -1
        hit1 = (faze == 0) & (E >= 1.10)
        faze[hit1] = 1; E[hit1] = 1.0
        hit2 = (faze == 1) & (E >= 1 + cil2)
        faze[hit2] = 2
        spadl2 = ((faze == 0) | (faze == 1)) & (E <= 0.90)
        faze[spadl2] = -1
    return float((faze == 2).mean())


def main():
    sharpy = [0.0, 0.3, 0.5, 0.7, 1.0, 1.5, 2.0, 3.0]
    vol = [0.025, 0.05, 0.075, 0.10, 0.15, 0.20, 0.30, 0.40]
    radky = []
    for pravidla, (c2, dl) in {"FTMO 10/5, denní 5 %": (0.05, 0.05), "FTMO nová 10/6, denní 3 %": (0.06, 0.03)}.items():
        for okno in (126, 252, 1260):
            for s in sharpy:
                for v in vol:
                    radky.append(dict(pravidla=pravidla, okno_dni=okno, sharpe=s, vol_rok=v,
                                      projiti=projiti(s, v, okno, c2, dl)))
            print(pravidla, okno, "hotovo", flush=True)
    df = pd.DataFrame(radky)
    df.to_csv(OUT / "challenge_matematika.csv", index=False)
    # nejlepší vol pro každý Sharpe + šance strategie bez výhody při stejné vol
    best = df.loc[df.groupby(["pravidla", "okno_dni", "sharpe"]).projiti.idxmax()].copy()
    nula = df[df.sharpe == 0].set_index(["pravidla", "okno_dni", "vol_rok"]).projiti
    best["bez_vyhody_pri_stejne_vol"] = [nula[(p, o, v)] for p, o, v in zip(best.pravidla, best.okno_dni, best.vol_rok)]
    pd.set_option("display.width", 200)
    print(best.round(3).to_string(index=False))
    best.to_csv(OUT / "challenge_matematika_nejlepsi.csv", index=False)


if __name__ == "__main__":
    main()
