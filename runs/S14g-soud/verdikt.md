# Verdikt S14g (soudce, 21. 12. 2026): upravit a pak testovat (jistota 75 %)

Test stojí za to: výběr jen z minulých dat, malá mřížka (2 parametry, 9 kombinací), holdout 12/2025+ zamčený.
Díry: chybí kontrola náhodným výběrem, srovnání s pevnou S14f není férové (2019+ už viděla), kritéria 2 a 3 bez prahů.

| Bod | Vítěz | Ověřené číslo | Soubor |
|---|---|---|---|
| Po zveřejnění slabší, roky OOS kolísají | Obhájce | 0,99 vs 1,33; roky 0,26–2,45 | docs/test-s14f.md ř. 15, 26 |
| IS slabé, 3leté okno je šum | Žalobce | IS 0,46; chyba Sharpe ~0,58 (ODHAD) | test-s14f.md ř. 8 |
| Pevná S14f už 2019+ viděla | Žalobce | audit spočítal OOS 1,33 před prereg S14f | docs/audit-s14-vs-studie.md ř. 36 |
| Poctivé N | Žalobce | DSR 0,82 < 0,95; prereg jen +1 | test-s14f.md ř. 14 |
| Malá mřížka, předpověď předem | Obhájce | 9 kombinací, „o 0–0,2 horší“ | prereg ř. 8–10, 31 |

## Povinné úpravy
1. Náhodná kontrola: 1 000 běhů s náhodnou kombinací každý rok; walk-forward musí porazit pevnou i 90. percentil kontroly.
2. Kritérium 1: Sharpe WF − pevná ≥ +0,10 a p < 0,10.
3. Kritérium 2: rozdíl ≥ +0,05 v 2013–2018 i 2019–11/2025; 2019+ pevná už viděla → jen doplněk.
4. Kritérium 3: WF při 2× nákladech Sharpe ≥ 0,5 a ne horší než pevná při 2×. Hlásit počet změn výběru; změna ve > 50 % let = „šum“.
5. Vypsat počet konfigurací (9 × 13 let; rozšiřující okno jen info), DSR s N = 122 i 130 (ODHAD horní meze).

## Zdroj peněz
Na druhé straně nejspíš obchodníci, kteří v den silného pohybu reagují pozdě nebo jdou proti trendu (chyba lidí, ODHAD).
Proč nemohou přestat, nevíme → typ „chyba lidí“, počítat se slábnutím po zveřejnění (McLean & Pontiff −58 %); pokles 1,33 → 0,99
tomu odpovídá (jen 358 dní). Přelaďování zdroj nemění.

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/S14g|S14g]]
- **Témata:** [[Mapa/Pojmy/Deflated Sharpe|Deflated Sharpe]] · [[Mapa/Pojmy/Holdout|Holdout]]
- **Stejný soud:** [[runs/S14g-soud/1-obhajce|S14g-soud: 1-obhajce]] · [[runs/S14g-soud/1-zalobce|S14g-soud: 1-zalobce]] · [[runs/S14g-soud/podklady|S14g-soud: podklady]]
- **Zmiňuje:** [[docs/test-s14f|Test S14f: S14 s opraveným vstupem podle studie (21. 12. 2026)]] · [[docs/audit-s14-vs-studie|Audit S14: používáme VWAP a ostatní nástroje přesně podle studie?…]]
<!-- /souvisi -->
