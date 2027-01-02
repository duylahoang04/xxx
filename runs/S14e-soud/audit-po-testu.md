# Audit S14e po testu (auditor-backtestu, 21. 12. 2026)
Verdikt: důvěryhodné, „DOPLNIT DŮKAZ“ se nemění. Look-ahead prošel, holdout nenačten (data do 2025-11-28).
| Bod | Stav | Důkaz |
|---|---|---|
| Kód = prereg + 6 úprav | souhlasí | k1/k4 bez R3 (test_s14e.py:115), reprodukce ř. 154, poloviny ř. 166 |
| R1 | souhlasí | nezávisle OOS 4 zásahy (2020-03-13, 2021-02-23, 2021-02-26, 2021-08-17), IS 4; nejhorší den OOS −1,51 %, IS −1,55 % |
| MC | souhlasí | vlastní MC v pythonu 5000 cest: OOS projití 3,12/3,01 %; IS porušení 8,8/8,6 %, se sadou 0/0; IS ztráta fin. účtu 8,96/8,89 %, R1+R2 0,52/0,46 %; IS pauza 22,0/21,5 % |
| Reprodukce základu | prošla | 3,005 %, −1,79 %, k 0,40105 |
| Look-ahead | prošel | lev, σ z minulých 14 dnů; vstup na open další svíčky; k z IS |
Nálezy: OOS pokles −98 % stojí na 45–51 cestách ze 100 000 → důkaz je v IS. R3 v challenge mění porušení na pauzy (IS 21,5 % pauz vs. 8,6 % porušení) a pauza = neprojití; R2 sám snižuje porušení i bez R3.
Drobné: adv zahrnuje i výstupní svíčku (opatrné); R1 s 1 tickem skluzu může v prudkém pohybu podhodnotit ztrátu.

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/S14e|S14e]]
- **Stejný soud:** [[runs/S14e-soud/1-obhajce|S14e-soud: 1-obhajce]] · [[runs/S14e-soud/1-zalobce|S14e-soud: 1-zalobce]] · [[runs/S14e-soud/podklady|S14e-soud: podklady]] · [[runs/S14e-soud/verdikt|S14e-soud: verdikt]]
- **Zmiňuje ji:** [[docs/test-s14e|Test S14e: risk pravidla jako pojistka na S14 (21. 12. 2026)]]
<!-- /souvisi -->
