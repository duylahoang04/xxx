# Test S8: vítěz S6 beze změny na Nasdaqu 2010–2026 (17. 12. 2026)

Předregistrace `docs/strategie-s8-prereg.md` (commit 07b76a3). Kód `scripts/test_s8_nq_trend.py`,
čísla `vysledky/s8_vysledky.csv`, `vysledky/s8_mc_ftmo.csv`, `vysledky/s8_souhrn.json`. Běh 28 s.

## Verdikt
**S8 neprošla, 0 z 6 kritérií.** Pravidla, která na BTC a ETH dala Sharpe ~0,67, dávají na 16 letech Nasdaqu **nulu**.
Výhoda S6 se na jiný trh nepřenesla. Nejpravděpodobnější vysvětlení: na kryptu šlo o náhodu krátkého vzorku
(3 roky = chyba Sharpe ±0,6) nebo o vlastnost jen kryptu.

| Kritérium (předem) | Výsledek | Splněno |
|---|---|---|
| Sharpe celé období ≥ 0,5 (CFD s přirážkou) | −0,10 | ❌ |
| Sharpe > 0 v obou polovinách | 2010–17: −0,37; 2018–26: 0,06 | ❌ |
| Max DD ≤ 8 % (riziko 1 %) | 14,89 % | ❌ |
| Permutační p < 0,05 | 0,72 (medián náhodných posunů 0,03) | ❌ |
| Deflovaný Sharpe ≥ 0,9 (N = 102) | 0,00 | ❌ |
| FTMO 2-Step do 126 seancí ≥ 40 % a +15 p. b. nad bez výhody | nejvýš 1,15 % (bez výhody 1,34 %) | ❌ |

## Čísla (riziko 1 %)
| Varianta | Období | Obchodů | Win % | Ø obchod % | CAGR % | Sharpe | Max DD % | PF |
|---|---|---|---|---|---|---|---|---|
| CFD s přirážkou 2,5 % | 2010-08..2026-11 | 235 | 20,43 | −0,04 | −0,40 | −0,10 | 14,89 | 0,84 |
| CFD s přirážkou 2,5 % | 2010–2017 | 114 | 21,05 | −0,09 | −1,10 | −0,37 | 14,66 | 0,65 |
| CFD s přirážkou 2,5 % | 2018–2026 | 121 | 19,83 | 0,01 | 0,17 | 0,06 | 6,64 | 1,02 |
| futures bez přirážky | 2010-08..2026-11 | 235 | 21,70 | −0,01 | 0,02 | 0,02 | 12,43 | 0,96 |

Pro srovnání (jen informace, není to pokus): **držet NQ celou dobu = Sharpe 0,92.**

## Monte Carlo FTMO 2-Step (100 000 cest, bloky 20 seancí)
| Riziko | Okno | Projití % | Bez výhody % | Porušení max. ztráty % |
|---|---|---|---|---|
| 0,5 % | 6 měsíců | 0,00 | 0,00 | 0,00 |
| 1 % | 6 měsíců | 0,00 | 0,00 | 0,01 |
| 2 % | 6 měsíců | 0,10 | 0,13 | 2,57 |
| 3 % | 6 měsíců | 1,15 | 1,34 | 11,67 |
| 1 % | 5 let | 1,73 | 3,03 | 19,23 |
| 3 % | 5 let | 25,69 | 30,73 | 64,09 |

Strategie je ve všech řádcích **horší než hod mincí** se stejnou volatilitou.

## Kontrola, že motor počítá správně (diagnostika, ne pokus)
Jednoduchý výpočet close-to-close bez stopů a nákladů na stejných seancích: MA50 long+short Sharpe 0,18,
jen long 0,85, držení 0,92. Motor se stopy a náklady dává 0,02 (futures), tedy stejný směr. Short strana MA50 na Nasdaqu
2010–2026 prodělává, protože index skoro pořád rostl.

## Co z toho plyne
1. **„Výhoda“ na indexu je hlavně být long.** Jen long MA50 (0,85) je skoro stejné jako prosté držení (0,92), tedy žádné
   časování navíc. Na akciových indexech je drift (prémie za riziko akcií) silnější než trendový signál.
2. Pozor na zpětný pohled: Nasdaq byl nejlepší index těchto 16 let. Dlouhodobě mají akciové indexy Sharpe spíš 0,3–0,4
   (ODHAD z literatury, neověřeno v tomto repu). Strategii „být long NQ“ proto nelze brát jako ověřenou výhodu.
3. Denní trend na jednom trhu tímto končí (podle předregistrace). Další krok je v `docs/diagnoza-backtestu.md`.
