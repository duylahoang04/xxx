# Test S23: větší pozice v den výsledků velkých firem (21. 12. 2026)

Prereg `docs/strategie-s23-prereg.md` (zámek 7941ae9), skript `scripts/test_s23.py`, výsledek `vysledky/s23.json`.
Vše při nákladech 2× (spread FTMO) a s pravidly FTMO (V3). 345 dnů reakce (~21 ročně od 2015).

| Kritérium | Základ S14f | S23 | Splněno |
|---|---|---|---|
| 1. Sharpe 2019–11/2026, rozdíl ≥ +0,03 | 1,11 | 1,18 (+0,07) | ano |
| 2. IS 2010–2018, rozdíl ≥ 0 | −0,18 | −0,09 | ano |
| 3. Poloviny 2019–22 / 2023–26 | 0,85 / 1,37 | 0,90 / 1,46 | ano |
| 4. Max. propad 2019+ (stejná vol) | −18,2 % | −17,4 % | ano |
| 5. FTMO do roka (MC) | 61,0 % | 63,5 % | ano |
| Strážce: DSR (N 129, laťka 0,95) | – | 0,68 | ne (stejně jako S14f 0,82) |

Verdikt: **KANDIDÁT**. Zlepšení je malé a na viděných datech, absolutní laťku náhody (DSR) nesplní ani S23, ani S14f.
Rozhodne paper: od 22. 12. 2026 stínový sloupec `ucet_S23_pct` (velikost challenge ×1,5 v den reakce).
Pravidla FTMO: obchoduje se až po zveřejnění (reakce), ne před ním; zvětšení 1,5× je menší než běžný rozptyl velikosti podle volatility.

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/S23|S23]]
- **Témata:** [[Mapa/Pojmy/FTMO a challenge|FTMO a challenge]] · [[Mapa/Pojmy/Deflated Sharpe|Deflated Sharpe]]
- **Zmiňuje:** [[docs/strategie-s23-prereg|Předregistrace S23: S14f + větší pozice v den reakce na výsledky…]]
<!-- /souvisi -->
