# Test „Hull Suite Strategy“ (TradingView, InSilico) na BTC denních svíčkách (16. 12. 2026)

Kód `scripts/test_hull_suite.py`, čísla `vysledky/hull_suite.csv` a `vysledky/hull_suite_mc.json`.

## Verdikt
**Hull55 jen long (Duyovo nastavení) v letech 2021–23 prodělával a v 2024–26 vydělal. Prostý MA50 cross je ve všech obdobích
stejně dobrý nebo lepší.** Hull tedy nepřidává nic navíc proti obyčejnému trendovému filtru. Pro prop challenge při páce 1×
je šance na projití HyroTrader 2-Step **~17 %**, protože pohyby BTC větší než 5 % za den porušují denní limit.

## Pravidla
- HMA(n) = WMA(2·WMA(close, n/2) − WMA(close, n), round(√n)). Zelená: HMA[t] > HMA[t−2]. Signál na close (UTC den), obchod na open dalšího dne.
- A = jen long (zelená long, červená flat), B = long/short. Páka 1×, celý kapitál.
- Náklady: taker 0,055 % + 1 bp skluz na každou stranu, funding perpu podle skutečných 8h sazeb (2021: 30,6 % ročně, 2024: 12,0 %).
- Perp = Binance BTCUSDT perp (2021-01 až 2026-11). Spot = Binance BTCUSDT spot 1d od 2017-08, bez fundingu. Short na spotu je jen teoretický.
- Na perpu se první 2 měsíce 2021 nepočítají (rozběh indikátoru), proto se IS perp a spot trochu liší.

## Perp (to, co se obchoduje u prop firmy)
| Strategie | Období | Obchodů | Win % | Ø obchod % | CAGR % | Sharpe | Max DD % | PF | V pozici % |
|---|---|---|---|---|---|---|---|---|---|
| Hull55-A | IS 2021-23 | 28 | 28,57 | -1,61 | -22,48 | -0,44 | 77,95 | 0,75 | 47,31 |
| Hull55-A | OOS 2024-11/26 | 24 | 37,50 | 2,89 | 17,93 | 0,68 | 34,72 | 2,05 | 49,53 |
| Hull55-A bez nákladů | IS 2021-23 | 28 | 28,57 | -0,78 | -16,22 | -0,24 | 74,11 | 0,87 | 47,31 |
| Hull55-A bez nákladů | OOS 2024-11/26 | 24 | 41,67 | 3,57 | 24,15 | 0,85 | 33,11 | 2,37 | 49,53 |
| Hull55-B | IS 2021-23 | 57 | 26,32 | -2,87 | -52,95 | -0,83 | 93,42 | 0,56 | 99,91 |
| Hull55-B | OOS 2024-11/26 | 49 | 30,61 | 1,71 | 16,95 | 0,57 | 53,24 | 1,48 | 100,00 |
| Hull55-B bez nákladů | IS 2021-23 | 57 | 26,32 | -2,64 | -52,36 | -0,81 | 93,39 | 0,59 | 99,91 |
| Hull55-B bez nákladů | OOS 2024-11/26 | 49 | 32,65 | 1,97 | 20,94 | 0,64 | 52,58 | 1,56 | 100,00 |
| MA50-A | IS 2021-23 | 28 | 21,43 | 1,25 | 3,70 | 0,29 | 59,29 | 1,34 | 45,57 |
| MA50-A | OOS 2024-11/26 | 34 | 23,53 | 2,55 | 24,32 | 0,83 | 28,50 | 2,47 | 55,08 |
| MA50-B | IS 2021-23 | 56 | 23,21 | 0,06 | -17,14 | 0,04 | 73,28 | 1,01 | 99,91 |
| MA50-B | OOS 2024-11/26 | 68 | 19,12 | 1,62 | 31,09 | 0,81 | 42,54 | 1,86 | 100,00 |
| Buy&Hold | IS 2021-23 | 1 | 0,00 | -4,63 | -1,57 | 0,30 | 78,93 | 0,00 | 100,00 |
| Buy&Hold | OOS 2024-11/26 | 1 | 100,00 | 15,89 | 5,19 | 0,34 | 54,58 | ∞ | 100,00 |

„Bez nákladů“ = jak to ukazuje TradingView (bez poplatků, skluzu a fundingu). V OOS je rozdíl −6,2 p.b. CAGR za rok.

## Spot, dlouhé období 2018–11/2026
| Strategie | Období | Obchodů | Win % | Ø obchod % | CAGR % | Sharpe | Max DD % | PF | V pozici % |
|---|---|---|---|---|---|---|---|---|---|
| Hull55-A | dlouhé 2018-11/26 | 75 | 38,67 | 4,42 | 26,91 | 0,77 | 74,71 | 2,06 | 51,58 |
| Hull55-A bez nákladů | dlouhé 2018-11/26 | 75 | 38,67 | 4,49 | 28,30 | 0,80 | 74,04 | 2,09 | 51,58 |
| Hull55-B | dlouhé 2018-11/26 | 151 | 33,77 | 1,60 | 8,57 | 0,45 | 88,08 | 1,34 | 100,00 |
| Hull55-B bez nákladů | dlouhé 2018-11/26 | 151 | 33,77 | 1,73 | 10,97 | 0,48 | 87,28 | 1,37 | 100,00 |
| MA50-A | dlouhé 2018-11/26 | 89 | 22,47 | 7,93 | 44,50 | 1,08 | 58,98 | 3,94 | 51,46 |
| MA50-B | dlouhé 2018-11/26 | 178 | 20,22 | 4,00 | 40,40 | 0,85 | 71,48 | 2,45 | 100,00 |
| Buy&Hold | dlouhé 2018-11/26 | 1 | 100,00 | 337,55 | 18,01 | 0,58 | 81,18 | ∞ | 100,00 |

## Citlivost délky (jen robustnost, ne výběr nejlepší)
Perp, OOS 2024–11/2026, varianta A:
| Strategie | Období | Obchodů | Win % | Ø obchod % | CAGR % | Sharpe | Max DD % | PF | V pozici % |
|---|---|---|---|---|---|---|---|---|---|
| Hull20-A | OOS 2024-11/26 | 53 | 39,62 | 0,27 | -0,39 | 0,14 | 40,95 | 1,11 | 50,47 |
| Hull35-A | OOS 2024-11/26 | 35 | 40,00 | 1,75 | 14,13 | 0,57 | 29,08 | 1,68 | 50,56 |
| Hull55-A | OOS 2024-11/26 | 24 | 37,50 | 2,89 | 17,93 | 0,68 | 34,72 | 2,05 | 49,53 |
| Hull89-A | OOS 2024-11/26 | 14 | 50,00 | 7,42 | 29,84 | 0,96 | 33,80 | 2,97 | 53,10 |
| Hull144-A | OOS 2024-11/26 | 13 | 30,77 | 4,01 | 11,68 | 0,50 | 37,90 | 1,81 | 50,94 |
| Hull200-A | OOS 2024-11/26 | 8 | 37,50 | 7,14 | 13,71 | 0,56 | 36,79 | 2,24 | 50,85 |

Spot 2018–11/2026, varianta A:
| Strategie | Období | Obchodů | Win % | Ø obchod % | CAGR % | Sharpe | Max DD % | PF | V pozici % |
|---|---|---|---|---|---|---|---|---|---|
| Hull20-A | dlouhé 2018-11/26 | 170 | 36,47 | 1,33 | 10,86 | 0,45 | 72,20 | 1,41 | 52,41 |
| Hull35-A | dlouhé 2018-11/26 | 107 | 40,19 | 3,08 | 25,15 | 0,74 | 60,95 | 1,87 | 52,07 |
| Hull55-A | dlouhé 2018-11/26 | 75 | 38,67 | 4,42 | 26,91 | 0,77 | 74,71 | 2,06 | 51,58 |
| Hull89-A | dlouhé 2018-11/26 | 45 | 42,22 | 12,93 | 44,35 | 1,06 | 62,80 | 3,62 | 53,27 |
| Hull144-A | dlouhé 2018-11/26 | 34 | 35,29 | 15,64 | 26,81 | 0,77 | 63,68 | 3,47 | 51,09 |
| Hull200-A | dlouhé 2018-11/26 | 26 | 30,77 | 22,64 | 27,05 | 0,77 | 60,09 | 3,66 | 51,55 |

Delší délky vypadají lépe, ale mají jen 8–45 obchodů. Vybrat nejlepší délku podle této tabulky by bylo přeučení.

## Šance na projití HyroTrader 2-Step (Monte Carlo 100 000 cest, dny z OOS perp, páka 1×)
| Strategie | Fáze 1 (10 %) | Obě fáze | Medián dní na fázi 1 |
|---|---|---|---|
| Hull55-A | 32,80 % | 16,86 % | 25 |
| Hull55-B | 31,85 % | 16,17 % | 12 |
| MA50-A | 36,66 % | 20,12 % | 23 |
| Buy & Hold | 26,28 % | 11,79 % | 11 |
Pozor: bootstrap dnů nezachovává trendy (ODHAD). Hlavní důvod neúspěchu je denní limit 5 %. Menší páka by limit chránila,
ale cíl 10 % by trval déle.

## Co to znamená
1. Hull Suite je trendový filtr, stejně jako MA50. Na BTC funguje podobně a hlavně v býčích letech.
2. TradingView bez nákladů nadhodnocuje výsledek o 1–6 p.b. CAGR ročně, u perpu hlavně kvůli fundingu.
3. Pro prop firmu je potřeba řídit velikost pozice (žebříček propadu, menší páka). Tím se dostáváme k doporučenému testu
   „denní trend + žebříček propadu“.
