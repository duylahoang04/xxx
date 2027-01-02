# Replikace NBER w33554 (převažování 60/40) na ES + ZN – 18. 12. 2026

Zdroj: karta `knihovna/karticky/nber-w33554-prevazovani.md` (Harvey, Mazzoleni, Melone 2025). Kód `scripts/test_nber_prevazovani.py`
(běh < 1 s). Data: Databento denní ES a ZN 2010-06..2025-11 (zpětně upravené, `/mnt/project-files/data/s9/`), **poslední rok
od 2025-12-01 zamčený**. Parametry přesně podle studie (δ 0–2,5 %, poslední týden, 1. den měsíce, váha Thr/1,5 %), nic neladěno.
Náklad ODHAD 1 bp na nohu za jednotku změny váhy. Nejde o plný backtest: chybí FTMO simulace, CFD swapy a zpoždění vstupu.

## Regrese (výnos ES − ZN další den na signály, Newey-West t)
| Období | Threshold | Calendar × týden 4 |
|---|---|---|
| Studie 1997–2023 | −0,414 (t 3,6) | −0,303 (t 3,7) |
| Naše 2010–03/2023 | −0,326 (t −2,0) | −0,100 (t −1,5) |
| **Po zveřejnění 03/2023–11/2025** | −0,435 (t −1,9) | +0,011 (t 0,1) |
| 2010–2019 / 2020–11/2025 | −0,13 (t −1,1) / −0,58 (t −2,4) | −0,13 (t −1,7) / −0,02 (t −0,2) |

Threshold složka drží znaménko i velikost ve všech obdobích; kalendářní složka po roce 2020 mizí.

## Strategie (váha podle studie, bez škálování volatility)
| Varianta | 2010–19 čistě | 2020–25 čistě | Po studii 03/2023+ | Celé 2010–11/2025 |
|---|---|---|---|---|
| ES − ZN | Sharpe 1,21 | 0,70 | 0,43 | **0,99** (6,9 %/rok, vol 6,9 %) |
| Jen ES (pokud FTMO nemá dluhopis) | 1,15 | 0,68 | 0,50 | 0,93 |

Bez 3/2020: 0,95. Korelace s ES +0,06 (nezávislé na trhu). Průměrná |váha| 0,27, obrat 0,21/den.

## Hodnocení (skepticky)
- **První signál v projektu s čistým Sharpe ~1 na 15 letech a nízkou korelací s trhem.** Replikuje publikovaný efekt s předem danými parametry, takže riziko přeladění je malé (nové pokusy: ~4).
- Ale: po zveřejnění slábne (0,43–0,50 na 2,7 roku, SE Sharpe ±0,6 → statisticky neprůkazné). Sharpe táhne Threshold složka, která je zčásti krátkodobý návrat XA.
- Neřešeno: vstup na close téhož dne (v praxi signál ~15 min před close nebo vstup další den), CFD swap/přirážka FTMO (S9: ~2,5 %/rok z nominálu), škálování na vol 15–20 % pro FTMO, denní limit 3 %.
- Další krok: předregistrace + `/soud` + plný test se zpožděním, CFD náklady a FTMO Monte Carlo (3 % / 10 % / 6 %). Zjistit v MT5, zda FTMO nabízí US dluhopis.

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/FTMO a challenge|FTMO a challenge]] · [[Mapa/Pojmy/SP500|SP500]] · [[Mapa/Pojmy/Korelace|Korelace]]
- **Zmiňuje:** [[knihovna/karticky/nber-w33554-prevazovani|Harvey, Mazzoleni, Melone (2025/2026) – The Unintended Consequences…]]
- **Zmiňuje ji:** [[docs/strategie-s12-prereg|S12 předregistrace (ZAMČENO po soudu 18. 12. 2026): převažování…]] · [[runs/S12-navrh/1-obhajce|S12-navrh: 1-obhajce]] · [[runs/S12-navrh/1-zalobce|S12-navrh: 1-zalobce]] · [[runs/S12-navrh/podklady|S12-navrh: podklady]]
<!-- /souvisi -->
