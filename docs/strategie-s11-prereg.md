# S11 předregistrace (ZAMČENO po soudu 18. 12. 2026): momentum poslední půlhodiny NQ

Zdroj: Baltussen, Da, Lammers, Martens 2021, JFE 142 (karta `knihovna/karticky/baltussen-2021.md`): NQ β 6,36 (t 7,97),
R² OOS 3,76 %. Soud nad návrhem: `runs/S11-navrh/` (verdikt „upravit a pak testovat“, úpravy 1–11 níže zapracovány).

## Data a definice
`data/nq_1m_adj.parquet`, čas America/New_York, po–pá. Obchodní dny po–čt (pátek: FTMO zákaz ≤ 2 h před víkendovým zavřením).
Vyřazeny: rolovací dny, dny < 380 RTH minut a den po nich, den bez minut 15:29, 15:30 nebo 15:59.
- r_ROD = close 15:29 / close 15:59 předchozího platného dne − 1. Znaménko → long/short. Vstup open 15:30, výstup close 15:59.
- Výnos obchodu v bp ceny a v % equity. Velikost: notional = 1 % / σ, σ = sm. odchylka výnosu 15:30→15:59 z 60 předchozích
  platných dnů (bez dne obchodu); strop 10× equity.
- Sharpe z denní řady: pátky a vyřazené dny = 0, √252.
- Náklady: 1,5 ticku/strana z `c_raw`. Zátěže: 2× náklady; CFD = +3 ticky na výstupu.
- Období: IS 2010-06..2018-12; OOS-A 2019-01..2020-05 (překryv se studií); **OOS-B 2020-06..2025-11 (rozhodující)**;
  holdout 2025-12..2026-11 zamčený.

## Kritéria (všechna, jinak NEPROŠLA a nic se nepřelaďuje)
1. IS čistý průměr > 0, t ≥ 2.
2. OOS-B čistý průměr > 0, t ≥ 2; obě poloviny OOS-B průměr > 0; celé OOS bez 3/2020 t ≥ 2.
3. OOS-B Sharpe ≥ 1,0; při 2× nákladech > 0.
4. Hrubý průměr OOS-B ≥ 2× základní náklad (bp); se zátěží CFD čistý průměr OOS-B > 0. Uvést break-even náklad.
5. Slábnutí: hrubý průměr OOS-B ≥ 50 % hrubého průměru IS.
6. Zpoždění (Duy zadává ručně): vstup 15:31 i 15:35 → OOS-B čistý průměr > 0 a t ≥ 1; výstup 15:58 i 16:00 → průměr > 0.
7. Permutace znamének r_ROD mezi dny (OOS-B, 10 000×) p < 0,05.
8. FTMO 2-Step MC s minutovým MAE (blok 20 dní, 100 000 cest, 126 seancí): ≥ +10 p. b. nad nulovou výhodou při denním limitu 5 %;
   spočítat i při 3 % (pokud se nová pravidla potvrdí, rozhoduje 3 %). Uvést nejhorší obchod a 99. percentil MAE v % účtu.
9. DSR ≥ 0,95 s N = 107 (var. SR mezi pokusy ≈ (1 + SR²/2)/T, ODHAD).
Holdout se otevře jednou a jen po splnění 1–9; podmínka: čistý průměr > 0.

## Jen diagnostika (nevybírá se)
„Vždy long“ poslední půlhodiny; β regrese r_LH na r_ROD v IS (pásmo 6,36 ± 1,6); pátky zahrnuté. ES a gamma: data nemáme.

## Neověřeno (nutno před nákupem, ne před testem)
Tab. 5 a 7 v PDF (web studie není v povoleném síti); FTMO: denní přestávka US100 CFD a zda vstup 15:30 NY není „gap trading“
≤ 2 h před zavřením trhu na ≥ 2 h (Duy ověří v MT5 / u podpory). Prahy 2× náklad, 50 %, DSR 0,95 = volba soudce (ODHAD).
