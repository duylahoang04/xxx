# Test S14: intradenní momentum „pásmo šumu“ na NQ – NEPROŠLA (6 z 8), ale nejlepší výsledek projektu

Předregistrace `docs/strategie-s14-prereg.md` (commit 860a14b, zamčeno před během), kód `scripts/test_s14_noise_area.py`
(běh 19 s), výsledky `vysledky/s14_vysledky.json`, dny `vysledky/s14_dny.csv`, obchody `vysledky/s14_obchody.csv`.
Data NQ 1m RTH 2010-06..2025-11 (dny rolování vynechány), holdout 2025-12..2026-11 **neotevřen**.
Náklady 1,5 ticku/stranu; zátěže 2× náklady a CFD (+3 ticky na výstupu). Velikost podle studie: cíl 2 % denní vol, páka max. 4×.

## Výsledky
| | obchodů | win | bp/obchod hrubě | bp/obchod čistě | Sharpe hrubě | Sharpe čistě | t | roční výnos | max. propad |
|---|---|---|---|---|---|---|---|---|---|
| IS 2010–18 | 1 918 | 35,4 % | 3,3 | 1,2 | 1,04 | 0,25 | 0,7 | 2,7 % | 36 % |
| **OOS 2019–11/2025** | 1 555 | 40,5 % | 5,0 | 4,4 | 1,39 | **1,21** | **3,1** | 17,6 % | 15 % |
| OOS 1. půlka | 787 | 39,0 % | 4,3 | 3,6 | 1,10 | 0,87 | 1,6 | 12,0 % | 11 % |
| OOS 2. půlka | 768 | 42,1 % | 5,8 | 5,3 | 1,69 | 1,56 | 2,8 | 23,6 % | 15 % |
| po zveřejnění studie (06/2024+) | 358 dnů | | | | | 1,12 | | | |

Roky (čistý Sharpe): 2019 −0,18, 2020 1,13, 2021 0,75, 2022 2,03, 2023 2,56, 2024 1,96, 2025 0,56. IS roky kolísají kolem nuly (2010 −4,4; 2018 2,5).

| Kritérium | Výsledek | |
|---|---|---|
| 1 OOS Sharpe ≥ 1, t ≥ 2 | 1,21, t 3,1 | ✅ |
| 2 2× náklady / CFD > 0 | 1,02 / 1,02 | ✅ |
| 3 obě poloviny OOS > 0 | 0,87 / 1,56 | ✅ |
| 4 slábnutí (hrubě OOS ≥ 50 % IS) | 1,39 vs 1,04 | ✅ |
| 5 zpoždění 1 / 5 min > 0 | 1,03 / 0,88 | ✅ |
| 6 permutace směru p < 0,05 | p = 0,0008 | ✅ |
| 7 DSR ≥ 0,95 (N = 107) | 0,73 (laťka náhody Sharpe 0,99) | ❌ |
| 8 FTMO 6 měs. ≥ +10 p. b. | 0 % vs 0 % | ❌ |

## Co to znamená
- **Poprvé v projektu** strategie po nákladech vydělává mimo vzorek, přežije 2× náklady, zpoždění a permutaci směru.
  Velikost hrubého zisku (5 bp/obchod) je 8× vyšší než náklad futures (0,6 bp), takže náklady ji nezabijí (na rozdíl od S10/S11).
- **Proč přesto NEPROŠLA:** (7) Sharpe 1,21 je jen o málo nad tím, co by při ~107 pokusech projektu dala náhoda (0,99).
  (8) FTMO velikost z předregistrace (cíl 0,5 % denní vol) dala skutečnou denní vol jen 0,23 %, tj. ~4 % ročně: 10 % + 6 % za 6 měsíců
  nejde. Bez časového limitu (FTMO Swing žádný nemá) by challenge prošla v 85 % simulací vs 1 % bez výhody (5 let, informativně).
- **Varování:** IS 2010–2018 je čistě jen 0,25 (t 0,7). Výhoda je silná hlavně 2020–2024, takže může jít o režim (volatilní trendující Nasdaq),
  podobně jako u ORB v S10. Studie (SPY 2007–2024) se s naším OOS překrývá, opravdu nová data jsou jen 06/2024+ (Sharpe 1,12) a holdout.
- Pravidla se nepřelaďují. Holdout zůstává zamčený (otevírá se jen při 8/8).

Doporučení: neopouštět, ale **nová předregistrace S14b** (soud předem): stejná pravidla, jen velikost pro FTMO bez 6měsíčního okna
nebo s vyšší cílovou vol, + ES (šíře, druhý trh = silnější důkaz proti náhodě) a nezávislý audit kódu (look-ahead). Až pak holdout.

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/S14|S14]]
- **Témata:** [[Mapa/Pojmy/SP500|SP500]] · [[Mapa/Pojmy/Náklady a skluz|Náklady a skluz]] · [[Mapa/Pojmy/Holdout|Holdout]]
- **Zmiňuje:** [[docs/strategie-s14-prereg|S14 předregistrace: intradenní momentum „pásmo šumu“ na NQ…]]
- **Zmiňuje ji:** [[docs/audit-nezavisly-2026-12-21|Nezávislý audit projektu (21. 12. 2026 večer, jiný model než autor)]] · [[docs/strategie-s14b-prereg|S14b předregistrace: „pásmo šumu“ na NQ + ES, velikost pro FTMO…]] · [[docs/strategie-s14c-prereg|S14c předregistrace: S14 + velikost podle síly dne, dny zpráv,…]] · [[runs/ER-zdroj/1-obhajce|ER-zdroj: 1-obhajce]] · [[runs/ER-zdroj/1-zalobce|ER-zdroj: 1-zalobce]]
<!-- /souvisi -->
