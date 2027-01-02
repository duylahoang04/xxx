# Test S19: S14 na zlatě na nových datech 2010–2019 (21. 12. 2026) — NEPROŠLO
Předregistrace `docs/strategie-s19-prereg.md` (zámek e625105), soud `runs/S19-soud/verdikt.md`, kód `scripts/test_s19.py`,
čísla `vysledky/s19_vysledky.json`, audit `runs/S19-soud/audit-po-testu.md`. Data GC 2010-06..2019-10 koupena za 11,84 USD (nikdy předtím neviděna).

| Nový vzorek 2010-06..2019-10 | Zlato GC | NQ | Portfolio ½ + ½ |
|---|---|---|---|
| Čistý Sharpe | −0,02 (poloviny 0,42 / −0,48) | 0,18 | 0,13 |
| Při 2× nákladech | −0,85 | | |
| FTMO do 12 m (denní vol ~0,40 %) | 0,8 % | 2,9 % | 2,2 % |
| Bootstrap p (průměr > 0) | 0,52 | | |
Korelace GC–NQ 0,006 (diverzifikace by fungovala, kdyby zlato vydělávalo). Obchodů 1811, úspěšnost 35 %. Long −0,6 bp, short +0,1 bp; ráno −0,1, později −0,5 bp.
Posun mřížky ±30 min: −0,13 / −0,04. Pro srovnání viděná data 2020–25: zlato 0,41 (reprodukováno).

**Verdikt:** zlato NEPROŠLO (k1, k2, k5), portfolio se neposuzuje, holdout zavřený. Audit: neúspěch je skutečný, ne chyba.
**Co to znamená:** zlato 0,41 v letech 2020–25 bylo režim/štěstí, ne trvalá výhoda. Simulace S17 (NQ + zlato, FTMO 43 %) tím padá.
Hrubý zisk existuje (ODHAD Sharpe ~0,8), ale náklady ho sní; na CFD by byl ještě horší. N = 120.

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/S19|S19]]
- **Témata:** [[Mapa/Pojmy/Zlato|Zlato]] · [[Mapa/Pojmy/Nasdaq|Nasdaq]] · [[Mapa/Pojmy/FTMO a challenge|FTMO a challenge]]
- **Zmiňuje:** [[docs/strategie-s19-prereg|S19 předregistrace: S14 na zlatě – test na nových datech 2010–2019…]] · [[runs/S19-soud/verdikt|S19-soud: verdikt]] · [[runs/S19-soud/audit-po-testu|S19-soud: audit-po-testu]]
- **Zmiňuje ji:** [[runs/S20-soud/1-obhajce|S20-soud: 1-obhajce]] · [[runs/S20-soud/podklady|S20-soud: podklady]]
<!-- /souvisi -->
