# Jak často má S14f kontrolovat trh (2. 1. 2027)

Duy se zeptal, jestli robot nekontroluje trh málo. Dnes se rozhoduje po 30 minutách, 10:00 až 15:30 New York. Skript `scripts/mapa_casu_s14f.py`, čísla `vysledky/s14f_casy.json`.

**Závěr: častější rozhodování po nákladech škodí, S14f zůstává na 30 minutách.** Je to jen popis už viděných dat. Nic se z něj nevybírá, proto se N nemění (599).

## Vstup i výstup po k minutách (náklady FTMO, stop −1,5 %, velikost „Střed“)
| Kontrola po | Obchodů za rok 2019+ | Sharpe 2010–18 | Sharpe 2019–11/2026 | Ročně 2019+ | Sharpe 2019+ bez nákladů |
|---|---|---|---|---|---|
| 1 min | 835 | −0,05 | −0,18 | −2,2 % | 1,31 |
| 2 min | 619 | 0,38 | 0,18 | 2,3 % | 1,28 |
| 3 min | 517 | 0,40 | 0,32 | 3,9 % | 1,27 |
| 5 min | 413 | 0,63 | 0,46 | 5,6 % | 1,28 |
| 10 min | 314 | 0,96 | 0,66 | 8,0 % | 1,20 |
| 15 min | 269 | 1,10 | 0,68 | 8,2 % | 1,19 |
| 20 min | 241 | 1,07 | 0,51 | 6,0 % | 0,96 |
| **30 min** | **209** | **1,03** | **0,97** | **11,4 %** | **1,37** |
| 60 min | 155 | 1,06 | 0,97 | 11,1 % | 1,27 |

Bez nákladů je častá kontrola stejně dobrá, ne lepší. Cena kolem hranice pásma kmitá, robot by pořád vstupoval a zavíral a zisk by snědl spread.

## Vstup po 30 minutách, zavírat se smí častěji
Sharpe 2019+: po 1 min 0,92, po 5 min 0,87, po 15 min 0,93, po 30 min 0,97. Rozdíly jsou v šumu, rychlejší zavírání nepomáhá ani výrazně neškodí.

## Slabina, kterou mapa ukázala
Když se 30minutová kontrola posune o 10 nebo 20 minut (10:10, 10:40… / 10:20, 10:50…), Sharpe 2019+ klesne z 0,97 na 0,59 a 0,52 (2010–18: 0,80 a 0,85). Část výsledku tedy může být štěstí na přesné časy. Druhé vysvětlení je, že v celou a v půl obchoduje víc lidí. Nerozhodnuto, pro opatrný odhad počítat s nižším číslem.

## Kontroly
- 30 minut od 10:00 se rovná testu S14x bez cíle, největší rozdíl 0,0.
- Dřívější test S32 (V7 po 15 min, V8 po 60 min) na 7 cizích trzích také neprošel (`docs/test-s32.md`).
- Zákaz vstupu před volnem a v den Fedu platí u všech frekvencí ve stejných úsecích dne.

<!-- souvisi -->
---
## Souvisí
- **Patří k:** [[Mapa/Strategie/S14f|S14f]] · [[docs/zabij-s14f|Pokus zabít S14f na NQ (21. 12. 2026) – diagnostika, žádný výběr…]]
- **Zmiňuje:** [[docs/test-s32|Test S32: S14f s velikostí podle síly dne a směru noci (22. 12. 2026)]]
<!-- /souvisi -->
