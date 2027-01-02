# Náklady FTMO US100.cash / US500.cash (bod 2 plánu, ověřeno 21. 12. 2026 0:45)

Zdroj: oficiální API FTMO https://ftmo.com/wp-json/ftmo/symbols (stejná data jako stránka https://ftmo.com/en/symbols/).

| | US100.cash | US500.cash |
|---|---|---|
| Velikost kontraktu | 1 (1 lot = 1 USD za bod) | 1 |
| Komise | **0** | **0** |
| Swap long / short (body za lot a noc) | **−646,78 / −25,86** | −169,10 / −8,10 |
| Páka Swing účet | 1:15 | 1:15 |
| Obchodní doba (UTC) | 23:05–21:50 (denní pauza 21:50–23:05) | stejně |
| Max. objem obchodu | 1 000 lotů | 1 000 lotů |

**Co z toho plyne pro S14 (intradenní, zavírá 16:00 NY = 21:00 UTC):**
- Swap neplatíme (pozice přes noc nedržíme). Komise je nulová. **Jediný náklad je spread + skluz.**
- Spread US100 API neposílá; stránka ho ukazuje živě (načítá se v prohlížeči, ne v datech). **Neznámé = ODHAD** do doby,
  než ho změříme na FTMO Free Trial / demu (bod 4: paper trading zapisuje spread při každém vstupu a výstupu).
- Do té doby v testech: základ 1,5 ticku NQ na stranu (0,375 bodu) a zátěž „CFD“ +3 ticky (0,75 bodu) na výstupu, jak v S14/S14b.
  Když naměřený spread vyjde nad 1,5 bodu na obchod, S14 přepočítat (kritérium 2× náklady > 0 to zatím pokrývá).
- Swap je v „points“ = nejmenší krok ceny (0,01). Long −646,78 points = −6,47 USD za lot a noc ≈ 9,4 % ceny ročně
  (ODHAD při ceně ~25 000; stejný přepočet dal u US500 8,5 %, viz `docs/test-s12.md`) → jakákoli strategie držící
  US100 long přes noc platí víc než futures. To potvrzuje, proč převažování (S12) na CFD neprošlo.

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/FTMO a challenge|FTMO a challenge]] · [[Mapa/Pojmy/Nasdaq|Nasdaq]] · [[Mapa/Pojmy/Swap a držení přes noc|Swap a držení přes noc]]
- **Zmiňuje:** [[docs/test-s12|S12 výsledek (18. 12. 2026): převažování 60/40 na US500 CFD –…]]
- **Zmiňuje ji:** [[docs/strategie-s18-prereg|S18 předregistrace: přelom měsíce (turn of the month) na US500 jako…]] · [[runs/S18-soud/podklady|S18-soud: podklady]]
<!-- /souvisi -->
