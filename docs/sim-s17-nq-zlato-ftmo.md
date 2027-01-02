# Simulace S17: S14 (pásmo šumu) na NQ + zlato, 1 mil. USD ve FTMO účtech

**Jen simulace, žádný nový verdikt.** Pravidla S14 beze změny, zlato GC se stejnou logikou (seance COMEX 8:20–13:30 ET, rozhodování 9:00–13:00, ODHAD volby oken).
Období 2020-01-02 až 2025-11-26, 1518 dní (holdout 12/2025–11/2026 zamčený, Duy 20. 12.). Náklady 1,5 ticku na stranu, data Databento (GC 1m 9,03 USD).
Kód `scripts/sim_s17_nq_zlato_ftmo.py` (20 s), čísla `vysledky/s17_sim_ftmo.json`. Účty: 10 × 100k obchoduje totéž, zisk se měsíčně vybírá.

Korelace denních výsledků NQ/zlato -0.009. Samostatně plná velikost: NQ Sharpe 1.45, zlato 0.41. Obchody NQ 1321 (výhra 42.0 %), zlato 1168 (38.4 %). 2× náklady: Sharpe 0.91.

| (na 1 000 000 USD) | opatrná (0,25×) | střední (0,45×) | agresivní (0,7×) | plná (1×) |
|---|---|---|---|---|
| výnos/rok % | 3.23 | 5.85 | 9.16 | 13.18 |
| měsíc průměr USD | 2 717 | 4 882 | 7 578 | 10 799 |
| měsíc nejhorší USD | -8 803 | -15 821 | -24 563 | -35 008 |
| měsíc nejlepší USD | 19 420 | 35 071 | 54 778 | 78 635 |
| zelené měsíce | 49/71 | 49/71 | 49/71 | 49/71 |
| ztrátový den průměr USD | -931 | -1 677 | -2 608 | -3 726 |
| nejhorší den USD | -5 680 | -10 225 | -15 905 | -22 722 |
| max. propad USD | 19 298 | 34 551 | 53 387 | 75 653 |
| max. propad % | 1.93 | 3.46 | 5.34 | 7.57 |
| nejdelší propad (obch. dny) | 109 | 109 | 109 | 109 |
| zelené dny % | 34.8 | 34.8 | 34.8 | 34.8 |
| pády účtu (3 %/10 %) | 0 | 0 | 0 | 0 |
| FTMO challenge 6 mesicu | 0.0 % (bez výhody 0.0 %) | 0.0 % (bez výhody 0.0 %) | 0.7 % (bez výhody 0.1 %) | 7.6 % (bez výhody 0.8 %) |
| FTMO challenge 1 rok | 0.0 % (bez výhody 0.0 %) | 0.8 % (bez výhody 0.0 %) | 16.3 % (bez výhody 0.9 %) | 43.1 % (bez výhody 5.6 %) |
| FTMO challenge bez limitu 5let | 61.1 % (bez výhody 0.1 %) | 96.8 % (bez výhody 6.6 %) | 99.1 % (bez výhody 20.8 %) | 96.4 % (bez výhody 27.9 %) |
| roky USD | 2020: 28 860, 2021: 11 335, 2022: 36 031, 2023: 56 899, 2024: 37 286, 2025: 24 814 | 2020: 52 068, 2021: 20 098, 2022: 65 411, 2023: 104 284, 2024: 67 667, 2025: 44 667 | 2020: 81 206, 2021: 30 657, 2022: 102 824, 2023: 165 912, 2024: 106 321, 2025: 69 468 | 2020: 116 323, 2021: 42 729, 2022: 148 717, 2023: 243 486, 2024: 153 681, 2025: 99 175 |

Sharpe 1,35 (t 3,3) u všech velikostí. Pozor: 1,35 je pod laťkou náhody projektu (~1,6 při ~112 pokusech, S14b) a zlato samo je slabé (0,41).
FTMO limit: max. 400 000 USD na obchodníka/strategii (https://ftmo.com/en/faq/how-many-accounts-can-i-have/), podíl na zisku až 90 %. 1 mil. ve FTMO tedy nejde, jen 400k (= 40 % čísel výše).

## Měsíce (agresivní 0,7×, USD na 1 mil.)

2020-01 -428 · 2020-02 22 059 · 2020-03 22 402 · 2020-04 124 · 2020-05 -9 625 · 2020-06 8 228
2020-07 -14 229 · 2020-08 16 465 · 2020-09 25 736 · 2020-10 11 308 · 2020-11 7 205 · 2020-12 -9 899
2021-01 28 834 · 2021-02 -18 224 · 2021-03 5 616 · 2021-04 14 306 · 2021-05 -2 866 · 2021-06 12 299
2021-07 1 056 · 2021-08 -8 891 · 2021-09 6 959 · 2021-10 -18 084 · 2021-11 -3 090 · 2021-12 13 376
2022-01 17 681 · 2022-02 -3 271 · 2022-03 -8 682 · 2022-04 12 772 · 2022-05 3 669 · 2022-06 17 627
2022-07 21 780 · 2022-08 -13 470 · 2022-09 2 608 · 2022-10 10 830 · 2022-11 14 420 · 2022-12 23 102
2023-01 5 558 · 2023-02 11 404 · 2023-03 39 313 · 2023-04 13 476 · 2023-05 12 772 · 2023-06 16 431
2023-07 6 151 · 2023-08 28 159 · 2023-09 474 · 2023-10 -15 769 · 2023-11 14 224 · 2023-12 23 351
2024-01 -6 379 · 2024-02 -3 109 · 2024-03 22 197 · 2024-04 2 034 · 2024-05 771 · 2024-06 20 857
2024-07 17 575 · 2024-08 -24 563 · 2024-09 23 346 · 2024-10 11 183 · 2024-11 7 897 · 2024-12 31 009
2025-01 -7 278 · 2025-02 2 104 · 2025-03 17 329 · 2025-04 43 297 · 2025-05 -3 404 · 2025-06 -17 333
2025-07 -11 406 · 2025-08 4 293 · 2025-09 -10 645 · 2025-10 54 778 · 2025-11 -1 747

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/S17|S17]]
- **Témata:** [[Mapa/Pojmy/FTMO a challenge|FTMO a challenge]] · [[Mapa/Pojmy/Zlato|Zlato]] · [[Mapa/Pojmy/Nasdaq|Nasdaq]]
- **Zmiňuje ji:** [[docs/strategie-s19-prereg|S19 předregistrace: S14 na zlatě – test na nových datech 2010–2019…]] · [[runs/S18-soud/podklady|S18-soud: podklady]] · [[runs/S19-soud/podklady|S19-soud: podklady]]
<!-- /souvisi -->
