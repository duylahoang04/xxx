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

## Námitky Gemini (neověřený zdroj, 18. 12. 23:15) – kontroly `scripts/kontroly_s12_gemini.py` → `vysledky/s12_kontroly_gemini.txt`
Futures bez swapu, 1 bp/noha, známá data 2010–11/2025.
| Námitka | Výsledek |
|---|---|
| Zisk stojí na pár krizových měsících | Top 5 měsíců = 33 % zisku (3/2020, 8/2011, 6/2011, 9/2020, 4/2020); bez nich Sharpe 0,75 (ES−ZN) / 0,70 (ES). Kladný Sharpe 15 z 16 let (jen 2019 −0,7). **Nepotvrzeno.** |
| Rolování vyrábí falešnou výhodu | Bez dnů rolování ES/ZN ±1 den (9 % dní): 0,89 / 0,82. **Nepotvrzeno.** |
| Front-running posouvá zisk dřív | 2010–19 zisk ve dnech −1 až −3 před koncem; 03/2023–11/2025 spíš poslední den (+16 bp, t 1,2), dny −4 až −6 kolem nuly. Posun dřív **nevidíme** (malý vzorek). |
| Look-ahead času uzávěrky | **Platí, otevřené.** Denní bar = UTC den; signál i vstup na stejném close. Zpoždění o den výhodu ruší. Ověřit jde jen s ES 1m (signál ~15 min před close). |
| CFD swap / FTMO do 6 měsíců | **Shoda s naším testem** (čistě 0,15, FTMO 5 % vs. 4 %). |
| „~12 obchodů ročně“, „9 260 pokusů“ | Fakticky chybně: Threshold část obchoduje skoro denně; DSR počítáme s efektivním N 127. |

## Den vs. noc (diagnostika zdarma, 18. 12. 23:25) – `scripts/s12_den_vs_noc_nq.py` → `vysledky/s12_den_vs_noc_nq.txt`
Váha S12 z denních ES/ZN (UTC close ≈ 19:00 ET dne t) → výnos NQ 1m (proxy za ES) v seanci 9:30–16:00 ET dne t+1.
Bez look-ahead (váha je známá ~14 h před vstupem). Náklad ODHAD 2 bp za den (vstup + výstup).
| Období | Celý den hrubě | Jen seance hrubě | Jen seance čistě | Noc hrubě |
|---|---|---|---|---|
| 2010–19 | 0,98 | 0,86 | 0,59 | 0,50 |
| 2020–11/2025 | 0,63 | 0,82 | 0,64 | −0,01 |
| 03/2023–11/2025 | 0,12 | 1,26 | 1,02 | −1,44 |
| Celé | 0,80 | 0,83 | **0,60** | 0,26 |
**Většina výhody vzniká během seance** (80 % zisku), po roce 2020 skoro celá. To je obchodovatelné na FTMO Futures (bez držení přes noc)
i na CFD bez swapu. Je to ale **nová varianta zjištěná po prohlédnutí dat** (N + 1) → potřebuje vlastní předregistraci (S13), ES místo NQ
(hodinová data ES/ZN 1,94 USD) a holdout 12/2025–11/2026 (zatím zamčený).

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/S12|S12]]
- **Témata:** [[Mapa/Pojmy/Swap a držení přes noc|Swap a držení přes noc]] · [[Mapa/Pojmy/SP500|SP500]] · [[Mapa/Pojmy/FTMO a challenge|FTMO a challenge]]
- **Zmiňuje:** [[docs/strategie-s12-prereg|S12 předregistrace (ZAMČENO po soudu 18. 12. 2026): převažování…]]
- **Zmiňuje ji:** [[docs/ftmo-futures-pravidla|FTMO Futures: pravidla důležitá pro S12 (ověřeno 18. 12. 2026,…]] · [[docs/ftmo-naklady-us100|Náklady FTMO US100.cash / US500.cash (bod 2 plánu, ověřeno 21. 12.…]] · [[docs/strategie-s13-prereg|S13 předregistrace (ZAMČENO 18. 12. 2026, bez soudu – Duy: šetřit…]] · [[runs/S13v2/1-obhajce|S13v2: 1-obhajce]] · [[runs/S13v2/1-zalobce|S13v2: 1-zalobce]]
<!-- /souvisi -->
