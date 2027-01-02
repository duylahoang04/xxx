# S14f na zamčeném roce 12/2025–11/2026 (21. 12. 2026) – verdikt: POTVRZENO (3/3)

Prereg `docs/strategie-s14f-holdout-prereg.md` (zámek f5ef8d7, Duy 10:39), skript `scripts/test_s14f_holdout.py`, čísla `vysledky/s14f_holdout.json`.
Jednorázové otevření; pravidla beze změny. Kontrola: stejný kód dává OOS 2019–11/2025 = 1,326 (= docs/test-s14f.md) ✓.

| | Hodnota |
|---|---|
| Dní / dní s obchodem | 241 / 135 |
| **Čistý Sharpe** | **1,19** (90% interval −0,17 až 2,29) |
| 2× náklady | 1,11 |
| NQ koupit a držet | Sharpe 0,28, +3,8 % |
| Předpověď předem | 0,3–1,0 → vyšlo lépe |

FTMO velikost s R1+R2 (jedna cesta = anekdota):

| Denní vol | Výnos za rok | Max. propad | Nejhorší den | Zásahy R1 | Challenge od 1. 12. 2025 |
|---|---|---|---|---|---|
| 0,50 % | +7,5 % | −4,1 % | −1,25 % | 0 | fáze 1 nedokončena (+6,4 %) |
| 0,75 % | +11,4 % | −6,2 % | −1,52 % | 3 | fáze 1 nedokončena (+6,6 %, R2 polovina po lednu) |

Měsíce (plná velikost ze studie): leden 2026 −7,1 % (nejhorší), říjen +6,1 %; 7 z 12 měsíců kladných.

## Co to znamená
- Strategie se na roce, který nikdo neviděl, **nerozbila**: Sharpe 1,19 ≈ OOS 1,33, výrazně nad trhem (0,28).
- Jeden rok má chybu ±1 (interval sahá pod nulu) → je to kontrola, ne důkaz. DSR celé historie se tím nemění.
- Pro FTMO: za tento rok by challenge při 0,5–0,75 % vol **neprošla ani neporušila** (fáze 1 na +6–7 %), což sedí s odhadem
  „medián 18–21 měsíců“. Holdout je teď použitý; další čistá data = jen paper trading.

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/S14f|S14f]]
- **Témata:** [[Mapa/Pojmy/Holdout|Holdout]] · [[Mapa/Pojmy/FTMO a challenge|FTMO a challenge]]
- **Zmiňuje:** [[docs/strategie-s14f-holdout-prereg|S14f – jednorázový test na zamčeném roce 12/2025–11/2026…]] · [[docs/test-s14f|Test S14f: S14 s opraveným vstupem podle studie (21. 12. 2026)]]
- **Zmiňuje ji:** [[runs/S20-soud/1-obhajce|S20-soud: 1-obhajce]] · [[runs/S20-soud/podklady|S20-soud: podklady]]
<!-- /souvisi -->
