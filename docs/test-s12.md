# S12 výsledek (18. 12. 2026): převažování 60/40 na US500 CFD – NEPROŠLA (1/10)

Předregistrace `docs/strategie-s12-prereg.md` (zamčena po soudu `runs/S12-navrh/`), kód `scripts/test_s12_prevazovani.py`
(běh 3 s), čísla `vysledky/s12_souhrn.json`. **Holdout neotevřen.**

## Hlavní čísla (cílová vol 10 %, CFD náklady)
| | Hrubý Sharpe | Čistý Sharpe |
|---|---|---|
| Celé 2010–11/2025 | **0,89** (= replikace studie) | **0,15** |
| IS 2010–19 / OOS-A / OOS-B | – | 0,19 / −0,04 / 0,26 |
| Zpoždění 1 den | 0,12 | −0,59 |
| Jen Threshold / jen Calendar / Calendar + den 1 | 0,14 / 0,51 / 0,89 | −0,43 / 0,06 / 0,28 |

- Hrubý výnos na aktivní den 4,4 bp, náklad 3,7 bp (hlavně **swap za noc**: strategie drží malou pozici skoro každý den).
  Break-even = 1,25× našich nákladů. Čistě 1,9 % ročně při vol 12,6 %. Nejhorší rok 2019 −13,3 %.
- FTMO MC (252 dní, vol 10 %): 5,1 % vs. nulová výhoda 4,1 % (+1 p. b., potřeba +10).
- DSR 0,02 (N 127, laťka náhody SR 0,66). Korelace s ES 0,02. Páka medián 0,38, nikdy u stropu.
- Splněno jen kritérium 6 (permutace).

## Proč
Efekt ze studie **existuje** (hrubý Sharpe 0,89 i na našich datech), ale je malý na den a pozice se drží přes noc téměř
neustále. Swap CFD u FTMO (odhad z ftmo.com: long ~8,5 %, short min. 2,5 % ročně z nominálu) ho sní. Na futures bez swapu
by vyšel výrazně lépe (replikace: čistě ~0,93 s 1 bp/noha), ale **FTMO CFD to není**. Zpoždění o den výhodu ruší → nutný vstup na close.

## Co dál (nové pokusy, ne přeladění S12)
1. **FTMO Futures** (na ftmo.com je samostatný produkt „Futures“): ES/MES a ZN přímo, bez swapu. Ověřit pravidla, poplatky a
   jestli jde držet přes noc; pak S12 jako futures (nový test, N+1, holdout stále zamčený).
2. Swap ověřit v MT5 Free Trial: když je skutečný swap výrazně nižší než náš odhad, výsledek se změní (break-even 1,25×).
