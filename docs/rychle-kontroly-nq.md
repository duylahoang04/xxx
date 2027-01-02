# 4 hrubé kontroly na NQ (18. 12. 2026)

Zadání: Duy „ano“ na 4 levné přepočty z rešerše `knihovna/vyzkum/2026-12-18-prehled-5-temat.md`.
Kód: `scripts/rychle_kontroly_nq.py` (běh ~10 s). Data: NQ 1m 2010-06..2026-11 (Databento, ratio-upravené), denní close
v RTH, dny rolování vynechány, **poslední rok od 2025-12-01 zamčený (nepoužit)**. 3 854 dní. Náklad 2 bp round-trip.
Žádné ladění: každé okno dané předem. Hrubé výnosy (bez nákladů, pokud není řečeno jinak). Počet nových pokusů: 15.

| Kontrola | 2010–19 | 2020–25 | Verdikt |
|---|---|---|---|
| A Přelom měsíce (long dny −1..+3) | 25,7 bp/obchod, ale **−2,1 bp nad běžný drift 4 dnů**, t 1,28 | 24,9 bp, −0,4 nad drift, t 0,80 | **Žádná výhoda**: je to jen růst NQ, ne efekt přelomu |
| B Převažování (short po silném měsíci, long po slabém, dny −2..0) | **36,8 bp, t 2,33**, korelace −0,35 | 8,9 bp, t 0,32, korelace −0,05 | **Zmizelo po 2020** (proxy jen z NQ, bez dluhopisů) |
| B Den +1 po konci měsíce | −11,6 bp, t −1,0 | −11,2 bp, t −0,7 | Nic |
| C Návrat po dni ≤ −2σ (120 epizod), 5 dní | +21,7 bp nad drift, t 2,21 | −6,0 nad drift, t 0,48 | **Zmizelo po 2020** |
| C 1 / 3 dny | t 0,7 / 1,0 | t 1,05 / −0,6 | Nic stabilního |

**D Korelace** denních výnosů: A–B 0,00, A–C 0,16, B–C 0,06 (nízké, jak téma 1 chtělo), ale A a C jsou z velké části
jen držení NQ (korelace s NQ 0,43 a 0,50). Hrubý Sharpe celé období: A 0,35, B 0,43, C 0,35, NQ držení 0,82.

## Závěr
Ani jeden ze tří kalendářních/návratových efektů na NQ **nepřežil období 2020–2025**. Dva (B, C) byly do roku 2019
statisticky slušné (t > 2), což odpovídá vzoru „po zveřejnění zmizí“. Nic nedoporučuji testovat dál v této podobě.
Převažování by stálo za jedno ověření jen s pravým signálem (akcie vs. dluhopisy, ZN futures), až bude studie NBER w33554
přečtená celá. Efektivní počet pokusů projektu roste o ~15.

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/Nasdaq|Nasdaq]] · [[Mapa/Pojmy/Korelace|Korelace]] · [[Mapa/Pojmy/Náklady a skluz|Náklady a skluz]]
- **Zmiňuje:** [[knihovna/vyzkum/2026-12-18-prehled-5-temat|Přehled rešerše 5 témat (18. 12. 2026, 5 agentů quant-researcher,…]]
- **Zmiňuje ji:** [[docs/strategie-s12-prereg|S12 předregistrace (ZAMČENO po soudu 18. 12. 2026): převažování…]] · [[docs/strategie-s27-prereg|Předregistrace S27: obrat po dni s nízkou gammou dealerů (NQ), 22.…]] · [[journal/chyby|Deník chyb]] · [[knihovna/karticky/nber-w33554-prevazovani|Harvey, Mazzoleni, Melone (2025/2026) – The Unintended Consequences…]] · [[runs/S12-navrh/1-zalobce|S12-navrh: 1-zalobce]]
<!-- /souvisi -->
