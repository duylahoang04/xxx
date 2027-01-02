# „Bude dnes velký den?“ dopředu: pravidla předem (23. 12. 2026)

Duy 23. 12. 2026 schválil kartou „Ano, historie i dopředu“. Zapsáno před prvním odhadem, během pokusu se nemění. Historický test starší AI má vlastní zámek (`docs/velky-den-prereg.md`).

- **Odhad:** každý celý den burzy kolem 14:43 Praha, uzávěrka 9:25 New York. AI zapíše šanci 1–99 %, že se Nasdaq mezi 9:30 a 16:00 New York pohne aspoň o 1 % kterýmkoli směrem.
- **Oddělení:** zapisuje se až po násobku pro pokus „AI rozhoduje nanečisto“ a ten už nemění. Nic se podle odhadu neobchoduje.
- **Důkaz času:** commit a push hned po zápisu (`paper/ai_velky_den.csv`). Chybějící den se nedoplňuje a do hodnocení nejde.
- **Soupeř:** číselný model z historického testu, naučený na 2012–5/2025 a dál neměněný.
- **Kdy:** první pohled po 60 dnech, závěr po 250.
- **Laťka:** AI má lepší průměrné skóre (ln pravděpodobnosti) než číselný model s Newey-West t ≥ 2 a kladně v obou polovinách. Jinak NEPROKÁZÁNO.
- **Meze:** AI se může během pokusu vyměnit za novější, výměna se zapíše do paměti projektu. Úspěch znamená dobrý odhad, ne zisk.

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/VD|VD]]
- **Témata:** [[Mapa/Pojmy/Paper trading|Paper trading]]
- **Zmiňuje:** [[docs/velky-den-prereg|VD1 „Bude dnes velký den?“: předregistrace (23. 12. 2026, zapsáno…]]
- **Zmiňuje ji:** [[docs/test-velky-den|VD1 a VD2: „Bude dnes velký den?“ a S14f s radou bota (23. 12. 2026)]]
<!-- /souvisi -->
