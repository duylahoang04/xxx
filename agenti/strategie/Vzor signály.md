---
tags: [strategie-agent]
zapnuto: false
---
# Vzor: obchod podle signálů

Jen ukázka zápisu, ne ověřená strategie. Bere signály ze zdroje `vzor_x`, název za `zdroj_` musí sedět s názvem poznámky ve složce `agenti/zdroje`. Na výpočet zisku potřebuje i zdroj cen stejného trhu.

```json
{
  "trh": "NQ",
  "casy": ["09:45", "10:00", "10:15", "10:30", "10:45", "11:00", "11:15", "11:30", "11:45", "12:00", "12:30", "13:00", "13:30", "14:00", "14:30", "15:00", "15:30"],
  "nakup": ["zdroj_vzor_x > 0"],
  "prodej": ["zdroj_vzor_x < 0"],
  "zavrit": ["zdroj_vzor_x == 0"],
  "jinak": "drz",
  "konec": "16:00",
  "stop_pct": 0.5,
  "velikost": {"typ": "pevna", "paka": 1},
  "naklad_bodu": 0.975
}
```
