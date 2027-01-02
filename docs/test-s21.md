# Test S21: S14f s potvrzením ES (21. 12. 2026) – verdikt: NEPROŠLO, S14f beze změny

Prereg `docs/strategie-s21-prereg.md` (zámek eae2bcb, soud `runs/S21-soud/`), skript `scripts/test_s21.py`, čísla `vysledky/s21_vysledky.json`.
Kontrola: S14f stejným kódem 2019–11/2025 = 1,337 ✓. Strážce N = 127, DSR 0,70 → NEPROŠLO.

| Sharpe | S21 (s ES) | S14f |
|---|---|---|
| 2010–2018 | **0,75** | 0,46 |
| 2019–11/2025 | 1,21 | **1,34** |
| 2019–2022 | 1,37 | 1,21 |
| 2023–11/2025 | 1,01 | **1,50** |
| 2× náklady (celé) | 0,51 | 0,35 |
| Challenge do roka (kandidát) | 61,7 % | **69,5 %** |

Filtr vyřadil 30 % rozhodnutí s pozicí (0,65 vs 0,85 obchodu/den). Bootstrap p 0,23.

## Co to znamená
Potvrzení S&P pomáhalo ve starších letech (méně falešných průlomů, levnější při vyšších nákladech), ale v posledních 3 letech ubralo
nejlepší dny Nasdaqu (tech rally, kdy S&P zaostával). Celkově nepomáhá a sníží šanci na challenge. Kritéria 1, 2, 4 ✗.
Další filtry (VIX, dluhopisy, jen) se podle soudu nezkouší – každý je další pokus a laťka náhody už je Sharpe ~1,0.

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/S21|S21]]
- **Témata:** [[Mapa/Pojmy/SP500|SP500]] · [[Mapa/Pojmy/FTMO a challenge|FTMO a challenge]] · [[Mapa/Pojmy/Náklady a skluz|Náklady a skluz]]
- **Zmiňuje:** [[docs/strategie-s21-prereg|S21 předregistrace: S14f s potvrzením S&P 500 (ES) – filtr bez…]]
<!-- /souvisi -->
