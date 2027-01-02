# Test S32: S14f s velikostí podle síly dne a směru noci (22. 12. 2026)

Prereg `docs/strategie-s32-prereg.md` (zámek 807104a), výběr `docs/vyvoj-s32-plan.md` (zámek aabbace), skripty `scripts/s32_vyvoj.py`, `scripts/test_s32.py`, výsledky `vysledky/s32_*`. Spuštěno jednou.

**Závěr: S32 je ve většině měření lepší než S14f, ale zamčený test neprošla (3 ze 6). Základ zůstává S14f, S32 běží jako stín v paperu. Nic se nepřelaďuje.**

## 1. Výběr na 7 cizích trzích (Nasdaq od 2019 nikdo neotevřel)
Základ: Sharpe koše 0,76. Prošly 2 z 8 variant.
| Varianta | Koš | p | Lepších trhů | NQ do 2018 (základ 1,13) | |
|---|---|---|---|---|---|
| V1 výstup až na VWAP | 0,67 | 0,88 | 2/7 | 0,99 | ne |
| **V2 síla dne** | **1,02** | **0,0005** | 6/7 | 1,32 | **ano** |
| V3 po poklesu víc | 0,84 | 0,21 | 4/7 | 1,33 | ne |
| V4 po úzkém dni víc | 0,77 | 0,41 | 3/7 | 1,18 | ne |
| V5 živé první půlhodiny víc | 0,81 | 0,23 | 2/7 | 1,11 | ne |
| **V6 směr noci** | **0,90** | **0,044** | 5/7 | 1,54 | **ano** |
| V7 kontrola po 15 min | 0,91 | 0,051 | 4/7 | 1,22 | ne |
| V8 kontrola po 60 min | 0,84 | 0,26 | 5/7 | 1,14 | ne |
| V2 + V6 s ořezem 0,5–1,5 (S32) | 1,02 | 0,002 | 6/7 | 1,51 | ano |

## 2. Zamčený test na Nasdaqu 2019–11/2026
| Kritérium | S14f | S32 | |
|---|---|---|---|
| 1. Sharpe, rozdíl ≥ 0,05 a p < 0,10 | 1,23 | **1,36** (+0,14, p 0,14) | **ne** (p) |
| 2. Poloviny 2019–22 / 2023–26 | 1,06 / 1,39 | 1,16 / 1,59 | ano |
| 3. Po zveřejnění studie (6/2024+) | 0,99 | 1,16 | ano |
| 4. 2× náklady / náklady v bodech | 1,03 / 1,02 | 1,18 / 1,18 | ano |
| 5. Max. propad při stejné vol | 19,7 % | 20,7 % | **ne** |
| 6. Challenge do roka po srážce | 63,4 % | 62,4 % | **ne** |

Další čísla od 2019: ztrátové měsíce 36,8 → 33,7 %, zpoždění 1 / 5 minut 1,17 / 1,04 (S14f 1,05 / 0,94), bez 10 nejlepších dnů 0,92 (0,77). Celé 12/2010–11/2026: 1,19 → 1,43. DSR 0,76, N = 212.
Horší roky: 2019 (0,46 → 0,24) a hlavně **2025 (0,30 → −0,59)**. S32 sází víc na silné dny, a když se silný den otočí, ztratí víc.

## 3. Proč challenge nevyšla líp
Při stejném Sharpe projde S32 asi o 3 p. b. méně často než S14f (při 0,86: 61,0 proti 63,4 %). Má soustředěnější zisk (šikmost 2,7 proti 2,4) a denní stop −2 % jí pomůže méně. Po přísné srážce (0,86 → 0,93) to zlepšení sní.
Bez srážky projde S32 v 79,3 %, S14f v 74,1 %. Skutečnost bude nejspíš mezi tím.

## 4. Kontroly
- Přepis od nuly v čistém pandas (jiná logika, bez motoru): Sharpe 1,228 a 1,364, největší denní rozdíl 1e-15.
- Testy `tests/test_s32.py`: bez násobku je to přesně S14f, změna budoucnosti nemění minulost, násobek ručně sedí.
- Síla testu: čekaný rozdíl 0,13 má směrodatnou chybu asi 0,13. Osm let jednoho trhu na jasné ano nestačí, i když efekt existuje. Nejsilnější důkaz je proto 7 cizích trhů, ne Nasdaq.

## 5. DAX navíc (jen informace)
S32 + DAX 1,35, S32 sama 1,36. DAX ani s novou velikostí nepřidává (od 2019 0,30). S32 + S27 za 2019–2025 1,52 proti 1,33 samotné S32; S27 ale sama testem neprošla.

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/S32|S32]]
- **Témata:** [[Mapa/Pojmy/Nasdaq|Nasdaq]] · [[Mapa/Pojmy/DAX|DAX]] · [[Mapa/Pojmy/FTMO a challenge|FTMO a challenge]]
- **Zmiňuje:** [[docs/strategie-s32-prereg|S32 předregistrace: S14f s velikostí podle síly dne a směru noci…]] · [[docs/vyvoj-s32-plan|Plán vývoje S32: jak zlepšit S14f, aniž bychom ladili na Nasdaqu…]]
- **Zmiňuje ji:** [[docs/mapa-casu-s14f|Jak často má S14f kontrolovat trh (2. 1. 2027)]] · [[knihovna/vyzkum/2026-12-22-doplnek-matematika|Doplněk k S14f: co musí umět a jak ho spravedlivě testovat…]] · [[knihovna/vyzkum/2026-12-22-doplnek-oponent|Doplněk k S14f – téma OPONENT (útok + řešení mimo zajeté koleje) –…]] · [[runs/KRONOS-soud/podklady|KRONOS-soud: podklady]]
<!-- /souvisi -->
