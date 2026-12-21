# S21 předregistrace: S14f s potvrzením S&P 500 (ES) – filtr bez nového parametru (21. 12. 2026)

Duy 21. 12. 2026 11:09–11:10: „je nějaký trh, co koreluje s Nasdaqem, nepomohlo by to při rozhodování? udělej vše, aby strategie byla zisková“.
Postup: soud → zámek → test přes strážce dat → audit. **Všechna data NQ i ES 2010–11/2025 už jsou viděná → nejlepší možný verdikt KANDIDÁT**
(potvrdit v paperu). ES data máme (S14b), 0 Kč.

## Pravidlo (0 nových parametrů)
S14f na NQ beze změny (`scripts/test_s14f.py`), stejná pravidla spočítaná i na ES (vlastní σ 14 dní, hranice, VWAP).
V každé rozhodovací minutě (10:00–15:30 po 30 min): cílová pozice NQ = cíl S14f na NQ, **jen když ES má stejný cíl**, jinak plochá.
Velikost, náklady (1,5 ticku NQ/stranu), vyřazení rolů (NQ i ES) beze změny. Obchoduje se jen NQ.

## Zdroj peněz
Jako S14f (chyba lidí / trend dne, ODHAD; protistrana neznámá). Hypotéza filtru: když se pohne celý trh (NQ i ES), je to širší tok
peněz, ne šum jednoho indexu → průlom vydrží častěji. Riziko: ES s NQ koreluje ~0,9, filtr skoro nic nevyřadí, nebo vyřadí dobré dny.

## Kritéria (porovnání se S14f na stejných dnech)
1. Sharpe S21 − S14f ≥ +0,10 v 2010–2018, v 2019–11/2025 **i** v polovinách 2019–2022 a 2023–11/2025.
2. Párový stacionární bootstrap (bloky 20) **p < 0,05** na celém období.
3. 2× náklady: S21 ≥ S14f.
4. Šance projít challenge do roka (fáze 1 1,25 % / fáze 2 0,75 % vol, stop −2 %, bootstrap 2019–11/2025) ≥ S14f + 10 p. b.
0. Filtr vyřadí < 10 % rozhodnutí s pozicí → „bez efektu“, konec. Všechna kritéria musí platit zároveň.
Informace: hrubý Sharpe, počet obchodů. Soud: `runs/S21-soud/verdikt.md`.
Strážce: N = 127. Když 0–4 platí → KANDIDÁT (paper jako stín). Jinak S14f beze změny.

## Předpověď předem
Filtr vyřadí málo (~10–20 % rozhodnutí), Sharpe podobný S14f (±0,1) → neprojde.
