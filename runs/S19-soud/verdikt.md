# Verdikt soudu S19 (před testem): upravit a pak testovat, jistota 75 %
Ověřeno: korelace −0,009 a 0 pádů (sim-s17 ř. 7, 22); „FTMO 43 %“ platí jen při plné velikosti 1×; zdroj peněz na NQ/ES nepotvrzen
(konec dne 3,6 vs 3,8 bp, short 1,2 vs long 4,9; test-s14b ř. 25, 40–41); laťka náhody ~1,6 vs portfolio 1,35; síla: Sharpe 0,4 × √9,4 ≈ t 1,2.
## Povinné úpravy
1. Zdroj peněz: ODHAD „trend dne / odměna za riziko“; nucený účastník nepotvrzen. Informace pro GC: ráno vs. odpoledne, long vs. short.
2. Okna zlata zvolena po pohledu na 2020–25; posun ±1 krok jen informace.
3. Rozdělit verdikt: zlato samotné = k1, k2, k3, k5; portfolio = k4, jen když zlato prošlo. Holdout podle k1–5.
4. Audit dat před zámkem (duplicitní časy, roll, zkrácené dny, letní čas, počet dnů).
5. Informace: náklad, při kterém zisk zlata klesne na 0 (ticky); do prereg minimální odlišitelný Sharpe ≈ 0,42.
6. Kód: začátek 2010-06-06; NQ filtrovat při čtení; vypsat k a skutečnou denní vol na novém vzorku; FTMO GC samotné jen informace.
Zdroj peněz: poctivě „trend dne“, slábnutí po zveřejnění 2021.

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/S19|S19]]
- **Témata:** [[Mapa/Pojmy/Zlato|Zlato]] · [[Mapa/Pojmy/FTMO a challenge|FTMO a challenge]] · [[Mapa/Pojmy/Nasdaq|Nasdaq]]
- **Stejný soud:** [[runs/S19-soud/1-obhajce|S19-soud: 1-obhajce]] · [[runs/S19-soud/1-zalobce|S19-soud: 1-zalobce]] · [[runs/S19-soud/audit-po-testu|S19-soud: audit-po-testu]] · [[runs/S19-soud/podklady|S19-soud: podklady]]
- **Zmiňuje ji:** [[docs/strategie-s19-prereg|S19 předregistrace: S14 na zlatě – test na nových datech 2010–2019…]] · [[docs/strategie-s22-prereg|S22 předregistrace: S14f (opravený vstup) na zlatě GC (21. 12. 2026)]] · [[docs/test-s19|Test S19: S14 na zlatě na nových datech 2010–2019 (21. 12. 2026) —…]]
<!-- /souvisi -->
