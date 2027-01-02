# Vlna 2 – A: Predikce z order flow (5 studií)
Hloubka: 2508.06788, 2112.13213, 2505.17388, 1512.03492 celé doslova; 2507.22712 část doslova, sekce 4–7 jen výtah.

## Anantha, Jain, Maiti (2025) – Order-Flow Filtration (arXiv 2507.22712)
BANKNIFTY futures, 3 dny 2023. Korelace imbalance a výnosu ≈ 0,01 (max |ρ| ≈ 0,03, R² < 0,1 %). Jen „rodičovské" filtrování příkazů posiluje vazbu. Bez nákladů, bez strategie. → nepoužitelné jako signál.

## Takahashi (2025) – Returns and OFI: intraday + makro zprávy (arXiv 2508.06788)
ES futures 2008–2013, 1 s, SVAR. Dopad OFI na cenu se **vstřebá do 1 sekundy**. Při makro zprávách (9:00 CT) dopad roste; tenká kniha dopad zesiluje (koef. 0,553).
→ Pravidlo: **kolem plánovaných makro zpráv stáhnout limitní příkazy / nevstupovat.**

## Cont, Cucuringu, Zhang (2023) – Cross-impact of OFI (arXiv 2112.13213)
Top 100 akcií S&P 2017–2019. Současný R² 64–84 %, ale **předpověď na 1 min má záporný out-of-sample R²** (−0,1 až −0,37). Zisk strategie bez nákladů, jednotky nejasné. → OFI vysvětluje současný pohyb, ne budoucí. Přenosné: OFI z více úrovní knihy (PCA).

## Hu, Zhang (2025) – OFI na CSI 300 futures (arXiv 2505.17388)
1 rok ticků. R² max 2 %, na 30 min 0,005 %. Mimo vzorek zisk ~¼ ve vzorku, hrubý. Robustní jen do ~2 min. → ne; metoda (mřížka okno × horizont) přenosná.

## Gould, Bonart (2015) – Queue imbalance (arXiv 1512.03492)
Nasdaq 2014, 10 akcií. Imbalance na nejlepší ceně předpovídá **další tick**: AUC 0,75–0,81 (velký tick), 0,58–0,64 (malý tick). P(nahoru | I≈1) 0,8–0,9. Jen jeden krok, bez nákladů.
→ **Použít pro časování limitních vstupů**: nestavět se limitem proti silné imbalanci (potvrzuje Lipton 2013, adverse selection).

## Závěr A
Order flow předpovídá jen sekundy až 1–2 min a po nákladech nevydělá. Užitek: časování vstupu limitem + vyhnout se zprávám.

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/Order flow|Order flow]] · [[Mapa/Pojmy/Náklady a skluz|Náklady a skluz]] · [[Mapa/Pojmy/Zprávy a události|Zprávy a události]]
- **Zmiňuje ji:** [[knihovna/kvant/README|Kvantová znalostní báze („mozek“ – mikrostruktura, HFT,…]]
<!-- /souvisi -->
