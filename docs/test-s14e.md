# Test S14e: risk pravidla jako pojistka na S14 (21. 12. 2026)
Předregistrace `docs/strategie-s14e-prereg.md` (zámek fbbed14), soud `runs/S14e-soud/verdikt.md`, kód `scripts/test_s14e.py`,
čísla `vysledky/s14e_vysledky.json`, audit `runs/S14e-soud/audit-po-testu.md`. Test pojistky, ne výhody. Holdout zavřený.
Pravidla: R1 denní stop −1,5 %, R2 riziko na ½ při propadu ≥ 3 % od maxima, R3 pauza při −5 % od startu. Velikost k na 0,40 % denní vol IS.

| | OOS 2019–11/2025 základ | OOS se sadou | IS 2010–2018 základ | IS se sadou |
|---|---|---|---|---|
| Challenge: projití do 12 m | 3,0 % | 3,0 % | 2,5 % | 2,2 % |
| Challenge: porušení limitu | 0,05 % | 0 % | 8,6 % | 0 % (pauza 21,5 %) |
| Financovaný účet 12 m: ztráta účtu | 0,05 % | 0,001 % | 8,9 % | 0,46 % |
| Financovaný účet: průměrný výnos | +7,0 % | +6,4 % | +1,4 % | +1,4 % |
| Sharpe (R1) | 1,207 | 1,225 | 0,245 | 0,250 |
| Nejhorší den | −1,79 % | −1,51 % | −2,76 % | −1,55 % |
| Dny se zásahem R1 | | 4 | | 4 |

Kritéria 1–5 i poloviny OOS splněna, ale základ nemá v OOS historii žádný den pod −3 % → verdikt **DOPLNIT DŮKAZ** (úprava soudu 4).
Skutečný důkaz je v IS (horší období): ztráta financovaného účtu 8,9 % → 0,5 %, výnos skoro beze změny.
Po pravidlech: R2 nese většinu efektu (IS ztráta účtu 8,9 → 0,9 %); R1 zasáhl jen 8× za 16 let, ořízne nejhorší den;
R3 v challenge mění porušení na pauzy (pauza = neprojití) → v challenge ho nepoužívat, jen na financovaném účtu.

**Rozhodnutí (návrh):** R1 + R2 do paper tradingu a do pravidel pro Free Trial; R3 jen pro financovaný účet. Na projití challenge to
nic nemění (3 % je pod laťkou náhody) — ta závisí na síle strategie, ne na pojistce.

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/S14e|S14e]]
- **Témata:** [[Mapa/Pojmy/FTMO a challenge|FTMO a challenge]]
- **Zmiňuje:** [[docs/strategie-s14e-prereg|S14e předregistrace: risk pravidla (překryv) na S14 (21. 12. 2026)]] · [[runs/S14e-soud/verdikt|S14e-soud: verdikt]] · [[runs/S14e-soud/audit-po-testu|S14e-soud: audit-po-testu]]
- **Zmiňuje ji:** [[docs/risk-management|Risk management projektu (21. 12. 2026, návrh v1)]] · [[paper/README|Paper trading S14 (bod 4 a 5 plánu, 21. 12. 2026)]] · [[runs/S18-soud/podklady|S18-soud: podklady]] · [[runs/S19-soud/podklady|S19-soud: podklady]]
<!-- /souvisi -->
