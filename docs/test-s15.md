# Test S15: IBS a Turnaround Tuesday na NQ (Instagram @danielbuilds.ai) – obě NEPROŠLY

Předregistrace `docs/strategie-s15-prereg.md` (commit efdee9b), kód `scripts/test_s15_ibs_tt.py`, výsledky `vysledky/s15_vysledky.json`.
NQ 1m 2010-06..2025-11 jako náhrada za S&P 500 (IBS) a DAX (TT, jen informativně). Holdout neotevřen.
Náklady futures 1,5 ticku/stranu; CFD + swap long 8,5 %/rok (ODHAD z S12). Výnos na 1× nominál.

| | IBS IS | **IBS OOS** | TT IS | **TT OOS** |
|---|---|---|---|---|
| obchodů | 264 | 247 | 132 | 104 |
| win | 69 % | 64 % | 65 % | 63 % |
| bp/obchod hrubě | 31 | 34 | 45 | 55 |
| čas v trhu | 34 % | 39 % | 13 % | 12 % |
| Sharpe čistě (futures) | 1,06 | **0,93** (t 2,4) | 0,99 | **0,98** (t 2,5) |
| Sharpe CFD se swapem | 0,85 | 0,78 | 0,94 | 0,94 |
| ročně čistě (1× nominál) | 9,4 % | 12,7 % | 6,8 % | 8,6 % |

OOS: buy & hold NQ Sharpe 0,99. Ziskové roky: IBS 14 z 16, TT 15 z 16.

| Kritérium | IBS | TT |
|---|---|---|
| 1 Sharpe ≥ 0,5, t ≥ 2 | ✅ | ✅ |
| 2 CFD se swapem > 0 | ✅ | ✅ |
| 3 alfa proti NQ t ≥ 2 | ❌ beta 0,33, alfa 5 %/rok, t 1,2 | ❌ beta 0,14, alfa 5,3 %/rok, t 1,7 |
| 4 obě poloviny > 0 | ✅ | ✅ |
| 5 permutace načasování p < 0,05 | ❌ p 0,055 | ✅ p 0,002 |
| 6 DSR ≥ 0,95 (N 109) | ❌ 0,44 | ❌ 0,49 |
| 7 FTMO 6 m +10 p. b. | ❌ 0,6 % vs 0,1 % | ❌ 0,2 % vs 0,02 % |
| **Celkem** | **3/7** | **4/7** |

## Co to znamená
- Čísla z Instagramu jsou **věrohodná** (úspěšnost ~62 % sedí, skoro každý rok ziskový), na NQ se to zopakovalo.
- IBS je ale hlavně **sázka na růst akcií** (long-only, 39 % času v trhu): Sharpe stejný jako prosté držení NQ, alfa neprůkazná.
- TT má lepší načasování (permutace p 0,002), ale výnos je malý (~9 % ročně na 1× nominál, jen 12 % času v trhu)
  a druhá půlka OOS slabší. Pro FTMO (10 % + 6 % za 6 měsíců při denním limitu 3 %) je to málo: úspěšnost ~0 %.
- Obě dávají smysl jen jako **doplněk** do portfolia (malá korelace se S14 intradenním momentem, ODHAD; neověřeno).

Netestováno (chybí data, Databento klíč v prostředí není): Channel Breakout zlato (175 h), Daily Range Breakout USD/JPY, TT na DAX.
Odhad ceny: zlato + jen 6J hodinová data 2016–2026 z Databento ~1–3 USD (ODHAD, přesně get_cost); DAX (Eurex) zjistit.

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/S15|S15]]
- **Témata:** [[Mapa/Pojmy/Návrat k průměru|Návrat k průměru]] · [[Mapa/Pojmy/DAX|DAX]] · [[Mapa/Pojmy/Swap a držení přes noc|Swap a držení přes noc]]
- **Zmiňuje:** [[docs/strategie-s15-prereg|S15 předregistrace: Instagram @danielbuilds.ai – IBS a „Turnaround…]]
- **Zmiňuje ji:** [[knihovna/neoverene/REGISTR|Registr neověřených zdrojů]] · [[knihovna/vyzkum/2026-12-22-doplnek-interni|Doplněk k S14f – téma INTERNÍ (co už v projektu leží a co bylo…]]
<!-- /souvisi -->
