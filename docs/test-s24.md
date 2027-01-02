# Test S24: S14f na Dow (YM) a Russell 2000 (RTY) – NEPROŠLA (21. 12. 2026)

Prereg `docs/strategie-s24-prereg.md` (zámek c37bb9c), skript `scripts/test_s24.py`, výsledky `vysledky/s24_vysledky.json`.
Data Databento 1m (31,61 USD, Duy schválil 12:56), `/mnt/project-files/data/s24/`. Kontrola motoru: stejný kód na NQ dává OOS 1,32 (S14f 1,33) → motor sedí.

| OOS 2019–11/2025 | YM (Dow) | RTY (Russell) | NQ pro srovnání |
|---|---|---|---|
| Sharpe po nákladech | 0,04 | −0,71 | 1,33 |
| Poloviny 2019–22 / 2023–25 | 0,02 / 0,05 | −0,68 / −0,74 | |
| 2× náklady | −0,33 | −1,14 | 1,15 |
| Hrubě (bez nákladů) | 0,41 | −0,26 | |
| IS (do 2018) | −0,18 | 1,31 (jen 1,5 roku) | 0,46 |
| Bootstrap p | 0,45 | 0,97 | |
| FTMO do roka (2× náklady) | 15 % | 7 % | ~61 % |
| Korelace s S14f NQ | 0,37 | 0,35 | |

Kritéria 1–4: YM 0/4, RTY 0/4. Holdout neotevřen. Strážce: DSR ~0 (N 131).

Závěr: výhoda S14f je zatím specifická pro Nasdaq. Vysvětlení v souladu se studií (ODHAD): na Nasdaqu jsou největší pákové ETF
(TQQQ/SQQQ) a nejvíc opční aktivity → nejsilnější vynucený tok ve směru dne. Dow ho má málo, Russell se v 2019+ choval spíš vratně.
S&P (S14b) byl hrubě kladný, ale slabší. Trh pro S14f = Nasdaq; další indexy jen s jiným mechanismem.

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/S24|S24]]
- **Témata:** [[Mapa/Pojmy/Nasdaq|Nasdaq]] · [[Mapa/Pojmy/Náklady a skluz|Náklady a skluz]]
- **Zmiňuje:** [[docs/strategie-s24-prereg|Předregistrace S24: S14f na Dow (YM) a Russell 2000 (RTY) jako…]]
- **Zmiňuje ji:** [[runs/S42-soud/1-obhajce|S42-soud: 1-obhajce]] · [[runs/S42-soud/podklady|S42-soud: podklady]]
<!-- /souvisi -->
