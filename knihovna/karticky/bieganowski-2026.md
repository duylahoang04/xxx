# Bieganowski, Ślepaczuk (2026) – Explainable Patterns in Cryptocurrency Microstructure
- **Citace:** arXiv 2602.00776v1 · **Přečteno:** ~80 % doslova, zbytek (bez tabulek) shrnutí
- **Data:** Binance Futures perpetual, kniha + obchody po 1 s, 1/2022–10/2025; BTC, LTC, ETC, ENJ, ROSE
- **Cíl:** výnos mid ceny za 3 s. Model CatBoost, walk-forward, SHAP.
- **Nejdůležitější znaky (SHAP):** nerovnováha L1, čistý order flow, VWAP prodejů vs mid, volatilita, spread. Vliv nerovnováhy je konkávní (u extrémů slábne), široký spread ho tlumí; silnější u coinů s velkým relativním tickem → **u BTC slabší**.
- **Výsledky BTC:** taker IR 0,25 vs buy-and-hold 1,87 (t-test p 0,75 → **nic**). Maker IR 5,47 (simulované plnění, p 0,11 → nevýznamné). Mix IR 3,24 (p 0,35).
- **Flash crash 10. 10. 2025:** taker vydělal, maker nabral ztrátovou long pozici („tisíce dolarů" ztráta).
- **Poplatky:** sazba neuvedena, latence nemodelována (autoři: horní odhad).
- **Bereme:** (1) na BTC je sekundový order flow edge statisticky nulový; (2) **kill switch při extrémní nerovnováze** pro maker příkazy – riziko nabírání pozice proti pádu.

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/Bitcoin|Bitcoin]] · [[Mapa/Pojmy/Order flow|Order flow]]
<!-- /souvisi -->
