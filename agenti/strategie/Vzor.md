---
tags: [strategie-agent]
zapnuto: false
---
# Vzor: průraz první půlhodiny

Jen ukázka zápisu, ne ověřená strategie. Zkopíruj poznámku, přejmenuj ji, uprav pravidla a nahoře zaškrtni `zapnuto`.

```json
{
  "trh": "QQQ",
  "casy": ["10:00", "10:30", "11:00", "11:30", "12:00"],
  "nakup": ["cena > max_prvnich_30"],
  "prodej": ["cena < min_prvnich_30"],
  "jinak": "drz",
  "konec": "16:00",
  "stop_pct": 0.5,
  "cil_pct": 1.0,
  "velikost": {"typ": "pevna", "paka": 1},
  "naklad_bodu": 0.02
}
```
