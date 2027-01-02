# Verdikt soudce S14d (před testem, 21. 12. 2026) – upravit a testovat, jistota 80 %
Rozhodující bod vyhrál žalobce: A2 s pevným k mění jen c, Sharpe/DSR na velikosti nezávisí (kromě stropu 4×) → A2 skoro jistě zopakuje DSR ~0,80 (ODHAD).
Povinné úpravy:
1. D bez verdiktu prošla/neprošla; předpověď předem: OOS Sharpe < 1,21 a nejhorší den hlubší než základ; hlásit oboustranně.
2. D porovnat i se základem „jen první obchod dne“ (se stopem).
3. Velikost D: zapsat, které k rozhoduje, hlásit obě (k základu i vlastní k).
4. FTMO pro A2 při denní vol 0,40 % (k přeladěné), hlásit podíl obchodů na stropu 4×.
5. Předem zapsat: A2 nejspíš selže na DSR; pravidlo 8 jen kontrola.
6. Holdout jen při splnění 1–8 + Sharpe A2 > základ a ≥ 0,5; po otevření nic neladit.
7. DSR i pro N = 200; výsledky 06/2024–11/2025 pro D i A2.
8. Žádné další varianty na těchto datech; zámek commitem; audit znovu spočítá základ.
Zdroj peněz: D slabý (jen odpověď na otázku, živě nikdy bez pevné denní pojistky 3 %); A2 přijatelná hypotéza (nucený účastník, IS +5,7 vs −2,0 bp), počítat se slábnutím.

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/S14d|S14d]]
- **Témata:** [[Mapa/Pojmy/Deflated Sharpe|Deflated Sharpe]]
- **Stejný soud:** [[runs/S14d-soud/1-obhajce|S14d-soud: 1-obhajce]] · [[runs/S14d-soud/1-zalobce|S14d-soud: 1-zalobce]] · [[runs/S14d-soud/audit-po-testu|S14d-soud: audit-po-testu]] · [[runs/S14d-soud/byk|S14d-soud: byk]] · [[runs/S14d-soud/dablu-advokat|S14d-soud: dablu-advokat]] · [[runs/S14d-soud/podklady|S14d-soud: podklady]]
- **Zmiňuje ji:** [[docs/strategie-s14d-prereg|S14d předregistrace: D = S14 bez posuvného stopu, A2 = varianta A s…]] · [[docs/test-s14d|Test S14d: bez stopu (D) a opravená velikost podle síly dne (A2) —…]]
<!-- /souvisi -->
