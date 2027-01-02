---
tags: [strategie-agent]
zapnuto: false
---
# S14f na QQQ

Stejná pravidla jako [[agenti/strategie/S14f|S14f]], jen ceny ETF na Nasdaq 100. Na QQQ tahle verze testem neprošla, ber ji jen jako sledování. Náklad je přepočtený ve stejném poměru k ceně (ODHAD).

Pravidla a výsledky: [[Mapa/Strategie/S14f|S14f]]. Velikost je plán „Střed“ ([[docs/risk-plan-challenge|plán rizika]]), pátek, svátky a Fed podle [[docs/ftmo-soulad-s14f|souladu s FTMO]].

```json
{
  "trh": "QQQ",
  "casy": ["10:00", "10:30", "11:00", "11:30", "12:00", "12:30", "13:00", "13:30", "14:00", "14:30", "15:00", "15:30"],
  "nakup": ["cena > pasmo_horni", "cena > vwap"],
  "prodej": ["cena < pasmo_dolni", "cena < vwap"],
  "jinak": "zavri",
  "konec": "16:00",
  "pasmo_dni": 14,
  "velikost": {"typ": "volatilita", "cil_denni": 0.02, "dni": 14, "max_paka": 4, "nasobek": 0.8564},
  "max_skok_pct": 3,
  "naklad_bodu": 0.023,
  "bez_vstupu_pred_volnem": ["15:00", "15:30"],
  "fomc_zavri": ["13:30", "14:00"]
}
```

Limity ztráty jsou v [[agenti/nastaveni/Riziko|Riziku]]. Poloviční velikost těsně před cílem challenge agent nehlídá.
