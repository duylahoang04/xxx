# Audit S14d po testu (auditor-backtestu, 21. 12. 2026)

Verdikt: čísla jsou důvěryhodná, nic nemění verdikt. Kód beze změny od zámku a461546. Přepočet vlastním skriptem na datech do 2025-11-28.

| Bod | Stav | Důkaz |
|---|---|---|
| 1 Shoda s předregistrací a 8 úpravami soudu | OK, drobnosti níže | test_s14d.py:126–176 |
| 2 Základ = S14 | OK | rozdíl 4e-16 na 3697 dnech; IS 0,245, OOS 1,207 |
| 3 D drží do 15:59, max 1 obchod/den | OK | 2202 obchodů končí 15:59; 50 náhodných dnů nezávislou smyčkou: 0 neshod |
| 4 A2 konstanta c | OK | c = 1,07214, poměr expozice IS = 1,000, strop 4× se nedotkne |
| 5 Look-ahead | prošel | σ, páka, ref. cena z minulých dnů; VWAP do minuty signálu; vstup na open další minuty; prahy a k z IS; holdout nenačten |
| 6 Náklady | OK | 1,5 ticku/strana z neupravené ceny; zátěž CFD +3 ticky |
| 7 FTMO MC, nejhorší den | OK | D −2,32 %, základ −1,79 % |
| 8 Klíčová čísla | souhlasí | D OOS 0,797 / IS 0,157; A2 OOS 1,334 / IS 0,661 |

Drobnosti (nemění verdikt):
- FTMO MC u D s vlastním k (0,33), ne s k základu; D nemá verdikt.
- `k8` uložené jako text "True" (kosmetika).
- MC počítá denní limit 3 % z kapitálu na začátku dne; ověřit proti pravidlům FTMO (`docs/ftmo-pravidla-2step-swing.md`).
- DSR s rozptylem 1/T (ODHAD, označeno v kódu).
- Tvrzení soudu „Sharpe nezávisí na velikosti“ platí jen pro konstantu c; násobky podle síly dne Sharpe mění (IS +0,42). Zlepšení je uvnitř vzorku (prahy z IS).

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/S14d|S14d]]
- **Témata:** [[Mapa/Pojmy/FTMO a challenge|FTMO a challenge]]
- **Stejný soud:** [[runs/S14d-soud/1-obhajce|S14d-soud: 1-obhajce]] · [[runs/S14d-soud/1-zalobce|S14d-soud: 1-zalobce]] · [[runs/S14d-soud/byk|S14d-soud: byk]] · [[runs/S14d-soud/dablu-advokat|S14d-soud: dablu-advokat]] · [[runs/S14d-soud/podklady|S14d-soud: podklady]] · [[runs/S14d-soud/verdikt|S14d-soud: verdikt]]
- **Zmiňuje:** [[docs/ftmo-pravidla-2step-swing|FTMO 2-Step Swing: oficiální pravidla (ověřeno 18. 12. 2026, 22:55…]]
- **Zmiňuje ji:** [[docs/test-s14d|Test S14d: bez stopu (D) a opravená velikost podle síly dne (A2) —…]]
<!-- /souvisi -->
