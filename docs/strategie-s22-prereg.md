# S22 předregistrace: S14f (opravený vstup) na zlatě GC (21. 12. 2026)

Duy 21. 12. 11:40: „nezkoušeli jsme nejprofitabilnější strategii na zlatě?“ S19 (zlato, NEPROŠLO −0,02) běžela se starou logikou S14
(chyba vstupu, opravená v S14f: na NQ IS 0,24→0,46). S22 = **S19 se stejnými pravidly, jen se vstupem S14f** (cílová pozice). 0 nových
parametrů; okna zlata a náklady beze změny z S19 (seance COMEX 8:20–13:30 ET, rozhodování 9:00–13:00 po 30 min, 1,5 ticku 0,10 USD/stranu,
páka min(4, 2 %/σ_d14), dny rolování vyřazeny). Soud: přebírají se povinné úpravy S19 (`runs/S19-soud/verdikt.md`); nový soud se
nekoná, protože se mění jen oprava chyby (stejně jako S14 → S14f).

## Data a strážce
GC 2010-06 až 11/2025 už viděno (S17, S19) → nejlepší verdikt **KANDIDÁT**. **12/2025–11/2026 nikdy nečteno** → holdout, otevře se jednou,
jen když projdou k1–4. N = 128.

## Kritéria (2010-06 až 2025-11; poloviny 2010-06–2017-12 / 2018–2025-11)
1. Čistý Sharpe ≥ 0,3 a obě poloviny > 0.
2. 2× náklady: Sharpe > 0.
3. Korelace s S14f NQ (t, t−1, t+1) < 0,2.
4. Stacionární bootstrap p < 0,05.
Holdout (jen když 1–4): Sharpe > 0.

## Zdroj peněz
Jako S14/S19: trend dne, chyba lidí, ODHAD, protistrana neznámá.

## Předpověď předem
Lepší než S19 (oprava vstupu), ale pod 0,3 → neprojde; hrubý Sharpe ~0,8.
