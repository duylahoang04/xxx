# Test S11: momentum poslední půlhodiny NQ – NEPROŠLA (0 z 9 kritérií)

Předregistrace `docs/strategie-s11-prereg.md` (commit 6dca05c, zamčena po soudu `runs/S11-navrh/`), kód
`scripts/test_s11_posledni_pulhodina.py` (běh 5 s), výsledky `vysledky/s11_vysledky.json`. Holdout neotevřen.

| Období | obchodů | hrubě bp/obchod | náklad bp | čistě bp | t | win | Sharpe (denní) |
|---|---|---|---|---|---|---|---|
| IS 2010–2018 | 1 571 | +0,39 | 2,11 | −1,72 | −3,5 | 43 % | −1,19 |
| OOS-A 2019–5/2020 | 260 | +2,31 | 0,95 | +1,36 | 0,5 | 50 % | 0,40 |
| **OOS-B 6/2020–11/2025** | 1 045 | **−0,12** | 0,50 | −0,62 | −1,0 | 49 % | −0,41 |

- Signál je na NQ prakticky nulový: β r_LH na r_ROD v IS = 0,014 (t 2,0), tj. při r_ROD 1 % předpověď ~1,4 bp
  na poslední půlhodinu – méně než náklad. Na nových datech po zveřejnění (OOS-B) hrubě dokonce záporný.
- Permutace p 0,64; zpoždění vstupu/výstupu všude záporné; 2× náklady Sharpe −0,63; DSR 0,0002.
- FTMO 6 měs.: 6,0 % vs 9,8 % bez výhody (limit 5 %), 4,6 % vs 7,6 % (limit 3 %) → horší než náhoda.
- Riziko: bez stopu nejhorší obchod −6,8 % účtu, 99. percentil MAE −3,5 % → i kdyby výhoda byla, porušilo by to denní limit FTMO.
- Pátky zahrnuté (diagnostika) nic nemění.

Proč: studie počítá bez nákladů a přes koš trhů 1974–2020; na NQ 2010–2025 je efekt po nákladech pryč a po roce 2020 i hrubě
(stejně jako Shen na BTC). Soud nad návrhem tohle riziko (slábnutí, náklady) správně označil jako hlavní.
Efektivní počet pokusů ≈ 107. Kandidát č. 1 uzavřen.

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/S11|S11]]
- **Témata:** [[Mapa/Pojmy/Náklady a skluz|Náklady a skluz]] · [[Mapa/Pojmy/Nasdaq|Nasdaq]] · [[Mapa/Pojmy/FTMO a challenge|FTMO a challenge]]
- **Zmiňuje:** [[docs/strategie-s11-prereg|S11 předregistrace (ZAMČENO po soudu 18. 12. 2026): momentum…]]
- **Zmiňuje ji:** [[docs/strategie-s12-prereg|S12 předregistrace (ZAMČENO po soudu 18. 12. 2026): převažování…]] · [[runs/S27-soud/podklady|S27-soud: podklady]]
<!-- /souvisi -->
