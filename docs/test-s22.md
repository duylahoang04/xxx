# Test S22: S14f (opravený vstup) na zlatě GC 2010-06–11/2025 (21. 12. 2026) – NEPROŠLO

Prereg `docs/strategie-s22-prereg.md` (zámek 190a00e), skript `scripts/test_s22.py`, čísla `vysledky/s22_vysledky.json`. Strážce N = 128, DSR 0,04.
Holdout zlata 12/2025–11/2026 se neotevřel (k1–4 neprošla).

| | S22 (S14f) | S19 (stará S14) |
|---|---|---|
| Čistý Sharpe 2010–11/2025 | 0,22 | (2010–19 −0,02, 2020–25 0,41) |
| Poloviny 2010–17 / 2018–25 | −0,01 / 0,45 | |
| Hrubý Sharpe | 0,88 | ~0,8 (ODHAD) |
| 2× náklady | −0,44 | −0,85 |
| Korelace s NQ (t, t−1, t+1) | 0,00 / 0,01 / 0,02 | 0,006 |
| Bootstrap p | 0,19 | 0,52 |
Long −0,11, short 0,38; 0,69 obchodu/den.

Oprava vstupu zlatu pomohla (+0,2), ale nestačí: výhoda zlata je malá a náklady (1,5 ticku) ji skoro celou sní. Stejný obraz jako Nikkei
(hrubě 0,95, čistě záporné). Obě by šly jen s levnějším spreadem než náš model → měření na FTMO Free Trial (XAUUSD, JP225, US100).

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/S22|S22]]
- **Témata:** [[Mapa/Pojmy/Zlato|Zlato]] · [[Mapa/Pojmy/Asijské trhy|Asijské trhy]] · [[Mapa/Pojmy/Nasdaq|Nasdaq]]
- **Zmiňuje:** [[docs/strategie-s22-prereg|S22 předregistrace: S14f (opravený vstup) na zlatě GC (21. 12. 2026)]]
<!-- /souvisi -->
