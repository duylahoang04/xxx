# Soud: „efficiency ratio + logistická regrese“ na NQ (zdroj: video, 8 snímků od Duye 20. 12. 2026)

## Co zdroj tvrdí (přepsáno ze snímků)
- ER = |C_n − C_1| / Σ|ΔC| za seanci NQ (5m svíčky). Příklad 2024-04-04: 460,2 / 2055,8 = 0,22. „Efficient“ = horní čtvrtina posledních 252 seancí (práh uveden 0,077 – nesedí s 0,22 jako horní čtvrtinou? nejasné).
- p = σ(b + Σ w_i z_i), logistická regrese, 15 vstupů (realizovaná vol, dnešní ER, 20d ER, variance ratio, false-breakout rate, vzdálenost od MA50, dny chopu v řadě, 5/10/20d ER, včerejší ER, ER před 2 dny, změna vol, podíl chopu 5/10 d). Prahy 0,457 / 0,560 → 3 třídy (inefficient / neutral / efficient) na příští seanci.
- Neznámá „strategie“ (nepopsaná) 2020-07-30..2026-06-26, 829 obchodů: bez modelu Sharpe 1,42, PF 1,379, DD 28 259 USD; s modelem Sharpe 1,43, PF 1,481, DD 23 734 USD.
- „384 seancí, které model neviděl“ 2025–2026: Sharpe 0,87 → 1,24, PF 1,212 → 1,395, zisk 38 101 → 46 672 USD.
- Bez nákladů? neuvedeno. Velikost kontraktů neuvedena. Žádný odkaz na studii, kód ani data.

## Původ vzorců
- ER = Kaufman, P. J., *Smarter Trading* (1995) / *Trading Systems and Methods* – kniha, používá ho KAMA. Online neověřeno [Z PAMĚTI].
- Variance ratio = Lo & MacKinlay (1988), Review of Financial Studies; varianty Chow & Denning 1993 (J. Econometrics, doi 10.1016/0304-4076(93)90051-6, OpenAlex).
- Logistická regrese = standardní statistika. Data NQ: zdroj neuveden (ODHAD: Databento/TradingView).

## Naše rychlá kontrola [D] (scripts/er_nq_kontrola.py; NQ 1m → 5m RTH 9:30–16:00 ET, 2010-06..2025-11, dny s rolováním vynechány, holdout nečten)
- 3 543 seancí. Autokorelace ER: lag 1 = −0,07, lag 5 = 0,00 → ER je skoro nepředvídatelný, slabě se vrací (efektivní den → zítra spíš chop, jako jeho záporná váha „today's efficiency“).
- Logistická regrese 12 z jeho 15 vstupů, cíl ER zítra > medián 252 d, trénink 2010–19, test 2020–11/2025: AUC IS 0,564, **OOS 0,529** (0,5 = náhoda).
- OOS horní vs dolní třetina predikce: ER zítra 0,136 vs 0,126; |pohyb| zítra 107 vs 77 bp (hlavně vyšší volatilita).
- Jeho vlastní celé období: model zlepšil Sharpe jen o +0,01 (1,42 → 1,43). Zlepšení 0,87 → 1,24 je na ~1,5 roku (SE Sharpe ≈ 0,8).
- Projekt: N = 141 pokusů; FTMO 2-Step Swing / Futures (denní limit 3 %, futures bez přenocování). Holdout 12/2025+ zamčen – jeho OOS období 2025–26 se s ním překrývá, nesmíme ho použít.

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/Nasdaq|Nasdaq]] · [[Mapa/Pojmy/Holdout|Holdout]]
- **Stejný soud:** [[runs/ER-zdroj/1-obhajce|ER-zdroj: 1-obhajce]] · [[runs/ER-zdroj/1-zalobce|ER-zdroj: 1-zalobce]] · [[runs/ER-zdroj/verdikt|ER-zdroj: verdikt]]
- **Zmiňuje ji:** [[runs/ER-zdroj/1-obhajce|ER-zdroj: 1-obhajce]] · [[runs/ER-zdroj/1-zalobce|ER-zdroj: 1-zalobce]] · [[runs/ER-zdroj/verdikt|ER-zdroj: verdikt]]
<!-- /souvisi -->
