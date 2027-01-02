# Test S40: předpověď počasí a zemní plyn (22. 12. 2026)

**Verdikt: NEPROŠLA, 4 z 6 kritérií.** Poprvé jsme testovali jinou informaci než cenu. Efekt vyšel na nových letech stejně silný jako při vývoji, ale na zamčenou laťku nestačí
a na FTMO se obchodovat nedá. Předregistrace `docs/strategie-s40-prereg.md` (zámek 6d7005b), žalobce `runs/S40-soud/`, kód `scripts/test_s40.py`, výsledky `vysledky/s40_*.json`. N = 221.

Pravidlo: když se předpověď počasí pro USA za posledních 5 dní změnila směrem k větší spotřebě (zima, horko), drž plyn, při opačné změně prodávej.

| | 2010–2019 (vývoj) | 12/2020–12/2026 (nikdo neviděl) |
|---|---|---|
| Hrubý Sharpe | 0,76 (t 2,4) | **0,75 (t 1,9)** |
| Čistý Sharpe (5 bp na stranu) | 0,50 | **0,63** |
| 2× náklady | 0,24 | 0,50 |
| Poloviny, čistě | 0,57 / 0,46 | 0,50 / 0,73 |
| O den později, čistě | 0,33 | 0,37 |
| FTMO se swapem a spreadem (ODHAD) | −0,73 | **−0,12** |

Roky v % (denní volatilita kolem 1 %): 2021 +14,4 · 2022 +4,7 · 2023 −0,9 · 2024 +26,1 · 2025 −6,9 · 2026 do 17. 12. +23,8. Největší propad −16,9 %.

| Kritérium | Výsledek |
|---|---|
| 1 čistý Sharpe ≥ 0,5 a obě poloviny kladné | ano |
| 2 hrubé t ≥ 2 | **ne (1,88)** |
| 3 kladné i při 2× nákladech | ano |
| 4 lepší než náhodně posunutý signál | ano (p 0,03) |
| 5 kladné bez 10 nejlepších dnů i bez nejlepšího roku | ano |
| 6 DSR ≥ 0,95 | **ne (0,11)** |

## Jak to číst
- Hrubý Sharpe 0,76 → 0,75. Většina našich testů se na nových letech propadla k nule, tenhle ne. Šest let je ale na efekt téhle velikosti málo, náhodu vyloučit nejde.
- Není to jen cenový trend: po odečtení 5denní hybnosti plynu zůstává hrubé t 2,2.
- **Na FTMO ne.** Swap dnes stojí asi 0,47 % za noc u nákupu a dostává se 0,11 % za noc u prodeje. Efekt trvá dny, takže se bez držení přes noc neobejde. Dával by smysl jen na vlastním futures účtu.
- Podle zamčených pravidel tím končí: žádné varianty, žádné ladění na 2020–2026, žádný paper. Nová data přibývají zdarma, takže stejné pravidlo jde kdykoli později jednou spočítat na roce 2027.
- Slabiny: vývoj stojí na zpětně přepočtených předpovědích, náklady o půlnoci UTC jsou ODHAD, vícedenní reakci nedokládá žádná studie, kterou máme.

## Chyba nalezená cestou
První výpočet na 2010–2019 ukazoval Sharpe až 1,5. Středeční běhy archivu mají dlouhou předpověď v jiné složce a bez ní chybělo 500 z 3 508 běhů. Po doplnění spadl na 0,97 a míň (`journal/chyby.md`).

## K studii „příplatek za extrémní počasí“
Monteux a kol. 2025 (NAJEF) uvádí na plynu Sharpe 1,3. Její zisk v říjnu a listopadu má i naivní řada bez jakéhokoli počasí (+2,2 a +7,9 % ročně), po správném očištění o přechod
mezi kontrakty zmizí (−0,9 a +0,7 %). Proto jsme ji netestovali.

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/S40|S40]]
- **Témata:** [[Mapa/Pojmy/FTMO a challenge|FTMO a challenge]] · [[Mapa/Pojmy/Náklady a skluz|Náklady a skluz]] · [[Mapa/Pojmy/Swap a držení přes noc|Swap a držení přes noc]]
- **Zmiňuje:** [[docs/strategie-s40-prereg|Předregistrace S40: předpověď počasí a zemní plyn, 22. 12. 2026]] · [[journal/chyby|Deník chyb]]
<!-- /souvisi -->
