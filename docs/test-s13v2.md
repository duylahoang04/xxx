# Test S13 v2 – NEPROŠLA 3/10 (19. 12. 2026)

Prereg: `docs/strategie-s13v2-prereg.md` (commit 3789b67, zamčeno před během). Soud: `runs/S13v2/`. Kód: `scripts/test_s13v2.py` (15 s).
Výstup: `vysledky/s13v2_souhrn.json`. Holdout (≥ 12/2025) neotevřen.

| | Hodnota | Laťka | |
|---|---|---|---|
| K0 nejlepší IS (E2 9–16 ET) hrubý / čistý | 0,93 / 0,31 | ≥ 0,5 / ≥ 0,3 | ✓ |
| K1 čistý OOS WF 2017–11/2025 | **0,07** (2017–19 −0,01; 2020–25 0,11) | ≥ 0,5 | ✗ |
| K2 alfa t vůči long-only | 0,15 | ≥ 2 | ✗ |
| K3 PBO | 0,32 | ≤ 0,30 | ✗ |
| K4 DSR (N 141; laťka náhody SR 0,89) | 0,007 | ≥ 0,5 | ✗ |
| K5 obrácený / posun 5 d / zpoždění | −0,65 / −0,03 / −0,00 | <0 / <½ / >0 | ✗ (zpoždění) |
| K6 2× náklady / bez nejl. měsíce / nejhorší rok | −0,22 / 0,01 / −22,3 % (2021) | ≥0,3 / ≥0,4 / ≥−6 % | ✗ |
| K7 FTMO Futures MC | 16,3 % vs nula 16,0 % | +10 p. b. | ✗ |
| K8 NQ stejná okna | 0,34 | ≥ 0,3 | ✓ |
| K9 stabilita volby | E2 ve 9/9 letech | ≥ 6 | ✓ |

Co to znamená: optimalizace okna funguje (WF stabilně volí 9–16 ET, PBO jen těsně nad laťkou), ale hrubý zisk mimo
výběrové období spadl z 0,93 na 0,36 a náklad (průměr 2,6 bp/den na 1× nominál; tick byl v letech 2010–16 dražší v bp) ho sní.
Roční výnos 0,8 % při vol 11,6 %. Podle stop pravidla je **S13 uzavřena, žádná v3**. N projektu = 141.

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/S13v2|S13v2]]
- **Témata:** [[Mapa/Pojmy/Holdout|Holdout]] · [[Mapa/Pojmy/Náklady a skluz|Náklady a skluz]] · [[Mapa/Pojmy/Přeučení|Přeučení]]
- **Zmiňuje:** [[docs/strategie-s13v2-prereg|S13 v2 – předregistrace (ZAMČENO 19. 12. 2026 před během)]]
<!-- /souvisi -->
