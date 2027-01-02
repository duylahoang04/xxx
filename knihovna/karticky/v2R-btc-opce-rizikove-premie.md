# Vlna 2 – R: BTC opce, rizikové prémie, volatilita (5 celých + 1 jen abstrakt)
Hloubka: 2401.02049, 2410.15195v2, 2009.11007, 2608.27575, 2304.01907 celé doslova. Neo (SMU 2026) jen abstrakt – PDF nedostupné.

## Chinazzo, Jeleskovic (2024) – Forecasting BTC volatility
LedgerX 2018–2019, GARCH persistence 0,95. Bez OOS. → ne.
## Almeida, Grith, Miftachov, Wang (2024/25) – Risk Premia in the Bitcoin Market
Deribit 2017–2022: prémie za riziko varianty VRP 0,14 p.a. (IV² > realizovaná); dva režimy vysoká/nízká vol. Popisné. → pomalý kontext režimu.
## Hou, Wang, Chen, Härdle (2020, J. Fin. Econometrics) – Pricing crypto options
BTC má **kladnou** korelaci výnos–volatilita (inverzní leverage, ρ 0,41) a skoky. Do 2017. → pozor: u BTC růst ceny často = růst volatility.
## Mota Navarro, Leyvraz, Larralde (2023) – Volume at the spread BTC/USD
BTC-e 2015–16: změny objemu na nejlepší ceně se vrací ~70 s; shlukování do 15 min. Žádná vazba na cenu. → ne.
## Caruso (2026) – rBergomi kalibrace Deribit
Chyba IV 20–40 p.b. → technické; ne.
## Neo (2026, SMU disertace) – **Risk reversal předpovídá výnos BTC** (JEN ABSTRAKT)
Deribit 2021–2025: 25-delta risk reversal (calls IV − puts IV) významný (t 3,73), efekt hlavně **první den**; po 2024 slabší. Náklady neznámé.
→ **Kandidát na denní směrový filtr z opcí** (H7). Nutno přečíst PDF a otestovat. Nepočítá se do přečtených.

## Závěr R
Opce dávají hlavně režim volatility. Jediný náznak směru = risk reversal na denním horizontu (neověřeno).

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/Bitcoin|Bitcoin]] · [[Mapa/Pojmy/Volatilita|Volatilita]] · [[Mapa/Pojmy/Opce|Opce]]
<!-- /souvisi -->
