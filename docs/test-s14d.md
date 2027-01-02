# Test S14d: bez stopu (D) a opravená velikost podle síly dne (A2) — 21. 12. 2026

Předregistrace: `docs/strategie-s14d-prereg.md` (zámek a461546), soud před testem `runs/S14d-soud/verdikt.md` (8 povinných úprav).
Kód `scripts/test_s14d.py`, čísla `vysledky/s14d_vysledky.json`. Data IS 2010–2018, OOS 2019–11/2025, holdout zamčený (nenačten).

| | Základ S14 | D bez stopu | A2 |
|---|---|---|---|
| Sharpe IS | 0,245 | 0,157 | 0,661 (p 0,0002) |
| Sharpe OOS | 1,207 | 0,797 | 1,334 |
| Po zveřejnění (≥ 6/2024) | 1,124 | 1,591 | 1,089 |
| Úspěšnost / výhra:ztráta | 40,5 % / 1,86 | 56,9 % / 0,93 | |
| Nejhorší den účtu | −1,79 % | −2,32 % | −2,87 % |
| Max. propad OOS | 6,3 % | 13,7 % | 8,9 % |
| FTMO projití do 12 m | 3,0 % | 2,1 % | 10,6 % (potřeba ≥ 13 %) |
| DSR N=150 | | 0,27 | 0,80 (potřeba 0,95) |
| Verdikt | | horší (předpověď splněna) | NEPROŠLA 6/8 (k5, k6) |

Informativně: základ „jen první obchod dne“ IS 0,80, OOS 1,06 → opakované vstupy po stopu škodí na IS.

**Audit po testu** (`runs/S14d-soud/audit-po-testu.md`): čísla sedí, look-ahead nenalezen, nic nemění verdikt.
**Býk** (`byk.md`) vs. **Ďáblův advokát** (`dablu-advokat.md`): shoda, že A2 neprošla a holdout zůstává zavřený. Spor: zda je stop
zdrojem výhody (Býk: OOS 1,21 vs. 0,80, max DD poloviční) nebo jen omezuje opakované vstupy (Ďábel: druhá půlka OOS stejná, po zveřejnění D lepší).

**Rozhodnutí:** stop (trailing přes VWAP/pásmo) zůstává jako pojistka (poloviční propad). A2 nejde na holdout; varianta A běží dál jen
jako stín v paper tradingu. Další otevřená otázka (bez testu): omezit počet vstupů za den — zapsat jako hypotézu, nezkoušet na stejných datech.

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/S14d|S14d]]
- **Témata:** [[Mapa/Pojmy/Stop-loss|Stop-loss]] · [[Mapa/Pojmy/Holdout|Holdout]] · [[Mapa/Pojmy/Propad účtu|Propad účtu]]
- **Zmiňuje:** [[docs/strategie-s14d-prereg|S14d předregistrace: D = S14 bez posuvného stopu, A2 = varianta A s…]] · [[runs/S14d-soud/verdikt|S14d-soud: verdikt]] · [[runs/S14d-soud/audit-po-testu|S14d-soud: audit-po-testu]] · [[runs/S14d-soud/byk|S14d-soud: byk]] · [[runs/S14d-soud/dablu-advokat|S14d-soud: dablu-advokat]]
- **Zmiňuje ji:** [[runs/S14e-soud/podklady|S14e-soud: podklady]]
<!-- /souvisi -->
