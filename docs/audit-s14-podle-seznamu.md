# Audit S14/S14b podle `docs/jak-backtest-lze.md` (21. 12. 2026, nezávislý agent Auditor)

**Verdikt:** výsledky S14 a S14b jsou důvěryhodné, žádný nález nemění verdikt (obě NEPROŠLY). Holdout zůstal zavřený (data oříznuta k 30. 11. 2025 NY).
Nezávislá reimplementace na 300 dnech: 0 rozdílů. Test zašumění budoucnosti: 0 rozdílů z 3 300 případů. Přepočet: S14 OOS Sharpe 1,207 (t 3,10),
S14b portfolio 1,063 (t 2,78), ES 0,755 (t 1,96), DSR 0,725 / 0,590.

| # | Bod | Stav |
|---|---|---|
| 1 | Pohled do budoucnosti | OK (vstup na open další minuty, VWAP jen do baru, zašumění budoucnosti beze změny) |
| 2 | Přeučení | OK (parametry ze studie), chybí informativní mřížka citlivosti |
| 3 | Počet pokusů N, DSR | PROBLÉM: N v dokumentech nejednotné (107/112/113 vs 127–133 v runs/S13v2); rozptyl 1/T je ODHAD |
| 4 | Náklady | NQ OK (hrubě 5,03 bp vs náklad 0,59 bp); **ES jen 1,9× náklady**; zátěž CFD = totéž co 2× náklady |
| 5 | Plnění | OK |
| 6 | Data | OK (rolování mimo seanci, časová pásma) |
| 7 | Survivorship | nepoužije se (futures) |
| 8 | Režim | PROBLÉM: IS NQ 0,25, ES −1,10; výhoda hlavně 2020–24 |
| 9 | Bez 10 nejlepších dnů | OK (0,54) |
| 10 | Holdout | OK (drobnost: NQ se ořezává až po načtení) |
| 11 | Beta | drobnost: chybí regrese s alfa t; long 4,9 bp vs short 1,2 bp |
| 12 | Velikost | OK (σ jen z minulých dní, k jen z IS) |
| 13 | FTMO limity | OK (denní 3 % z nejhorší equity dne); drobnost: CFD přirážka chybí v nejhorším bodě dne |
| 14 | Po zveřejnění | OK (vykázáno) |
| 15 | Náhoda | OK (permutace) |
| 16 | Chyba v kódu | OK |

## Opravit před dalším testem (S14c)
1. Jedna tabulka N (hrubé i efektivní) se zdroji; DSR i s rozptylem Sharpe ze skutečných pokusů.
2. Náklady v bp podle skutečného spreadu; CFD přirážka na vstupu i výstupu a i v nejhorším bodě dne.
3. Data číst rovnou s filtrem data (holdout nenačítat do paměti).
4. Regrese na long-only s alfa t; malá mřížka citlivosti (14 dní, 30 min) jen pro informaci.
5. Odstranit změnu globální proměnné `TICKY` uvnitř funkce.

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/S14|S14]]
- **Témata:** [[Mapa/Pojmy/Náklady a skluz|Náklady a skluz]] · [[Mapa/Pojmy/Deflated Sharpe|Deflated Sharpe]] · [[Mapa/Pojmy/Holdout|Holdout]]
- **Zmiňuje:** [[docs/jak-backtest-lze|Jak backtest lže: kontrolní seznam před každým testem]]
- **Zmiňuje ji:** [[docs/strategie-s14c-prereg|S14c předregistrace: S14 + velikost podle síly dne, dny zpráv,…]] · [[runs/S14c-soud/podklady|S14c-soud: podklady]]
<!-- /souvisi -->
