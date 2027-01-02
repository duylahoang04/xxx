# Vlna 4 (samostudium 16. 12.): Co na BTC vydělává po nákladech a mimo vzorek?
Hloubka: Quantpedia ×2, Caseiro, Talyxion, Grayscale celé doslova; Bysik & Ślepaczuk, AdaptiveTrend, Bakker, Kemppainen ~⅓–½ doslova, výsledky z výtahu; Deprez & Frömmel jen abstrakt; Springer s11408 nedostupný.

## Hlavní fakt (černé na bílém)
**Žádný z 11 zdrojů neukazuje intraday BTC strategii, která by po nákladech, mimo vzorek a v letech 2022–2025 měla propad v limitech prop firmy.** Intraday pravidla slábnou: Bakker 2017 (5min BTC, 3 312 pravidel) – po 13 bps nákladech od 2015 žádné významné; náš test Shen 2021–2026 – ztráta.

## Nejlépe podložené (s výhradami)
| Zdroj | Co | Výsledek | Výhrada |
|---|---|---|---|
| Bysik & Ślepaczuk 2026 (arXiv 2606.00060) | XGBoost hodinově, walk-forward 27 čtvrtletí, 10 bps | Sharpe 1,09 vs B&H 0,82; MaxDD −67 %; filtr „obchoduj jen když predikce > 2× náklady" zachránil (bez něj −64 %/rok) | rozdíl Sharpe nevýznamný (CI −0,46 až 0,95) |
| Quantpedia 2024 – overnight MAX(10) | long BTC přes noc/víkend, když je na 10denním maximu | OOS 2021–2024 „přes 35 %", MaxDD −12 % | bez nákladů |
| Grayscale 2023 – 50denní MA | long když nad MA50, jinak cash | Sharpe 1,9 vs 1,3 (2012–2023) | hrubě, bez OOS |
| Quantpedia 2022 / Caseiro 2026 – 21:00–23:00 UTC long | koupit 21:00, prodat 23:00 UTC | 33 %/rok, DD −22 %; in-sample 2 504 obchodů, win 54,8 %, 0,09 %/obchod (≈9 bps > maker 4 bps) | **permutační test selhal**, bez nákladů, bez OOS |
| Talyxion 2025 – žebřík propadu | −20 % expozice při −2 %, −40 % při −4 %, vše zavřít při −6 %, den pauza | backtest MaxDD 7,8 % vs 15 % | in-sample, bez nákladů, 30 dní živě |
| Deprez & Frömmel 2024 (IREF) | 75 360 pravidel denně i intraday, výběr po nákladech s FDR | „mohou porazit B&H hlavně rizikově" | čísla nečtena (placené) |
| Kemppainen 2026 | volatility targeting (akcie) | 2022–2025 Sharpe nezlepšil | jiný trh |

## Co z toho plyne (ODHAD, k testu)
1. Hlavní edge na BTC je spíš **trend na denním horizontu** (MA50 / 10denní maximum) než intraday vzorce.
2. **Filtr nákladů**: obchodovat jen když očekávaný pohyb > 2× náklady (Bysik) – přenést do každé strategie.
3. **Žebřík propadu** (Talyxion) přesně sedí na pravidla prop firmy (denní/max ztráta) – použít jako řízení rizika.
4. **21–23 UTC long** otestovat na našich datech 2021–2026 s maker náklady a permutačním testem (předregistrace: vstup 21:00, výstup 23:00 UTC, jen maker, náklady 4 bps round-trip).

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/Bitcoin|Bitcoin]] · [[Mapa/Pojmy/Propad účtu|Propad účtu]] · [[Mapa/Pojmy/Permutační test|Permutační test]]
- **Zmiňuje ji:** [[docs/strategie-s6-denni-trend|Strategie S6 „Denní trend + Duyovo řízení rizika“, předregistrace v1]] · [[mozek/prepis-chatu|Přepis chatu Duy ↔ Claude (projekt mf-millionaire-trading)]]
<!-- /souvisi -->
