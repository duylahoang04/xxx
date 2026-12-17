# Test S6 „Denní trend + Duyovo řízení rizika“ (17. 12. 2026)

Pravidla: předregistrace `docs/strategie-s6-denni-trend.md` (commit ba7aa5a), po výsledcích beze změny.
Kód `scripts/test_s6_denni_trend.py`, čísla `vysledky/s6_varianty.csv`, `vysledky/s6_souhrn.json`, výpis `vysledky/s6_vypis.txt`.

## Verdikt
**S6 neprošla** podle předem daných kritérií. Splnila 2 z 5: Sharpe a malý propad jsou dobré (DD do 6 %),
ale strategie vydělává jen ~3,4 % ročně, není statisticky odlišitelná od náhody a **challenge HyroTrader téměř nikdy neprojde**.

Vítěz výběru na BTC 2021–23: **MA50, long i short, stop 2 × ATR20** (IS Sharpe 0,98).

| Kritérium (předem) | BTC OOS 2024–11/26 | ETH 2021–11/26 (čistý) | Splněno |
|---|---|---|---|
| Sharpe ≥ 0,5 (OOS) / > 0 (ETH) | 0,67 | 0,68 | ✅ |
| Max DD účtu ≤ 8 % | 4,71 % | 6,03 % | ✅ |
| HyroTrader 2-Step ≥ 40 % | 0,00 % | 0,00 % | ❌ |
| Deflovaný Sharpe ≥ 0,9 (N = 9) | 0,57 | 0,61 | ❌ |
| Permutační p < 0,05 | 0,10 | 0,04 | ❌ |

## Proč neprojde challenge (důležité)
1. **Pravidlo 30 dní bez uzavřeného obchodu.** Trend drží pozici týdny. V BTC 2024–26 bylo 12 mezer delších než 30 dní
   (nejdelší 77 dní). Každá taková mezera = konec účtu. Diagnostika bez tohoto pravidla (není to pokus, jen vysvětlení):
   šance na 2-Step by byla ~28 %.
2. **Malý výnos.** Při riziku 1 % na obchod a 20–25 % úspěšnosti dělá strategie ~3–5 % ročně. Cíl 10 % trvá roky.
3. Řešení (pravidelné uzavírání pozice, vyšší riziko) by byla **nová verze S6 v2 s novým testem**. Pravidlo 30 dní je
   potřeba ověřit u podpory HyroTrader (počítá se částečné uzavření?).

## Žebřík propadu (9. pokus)
Na vítězi propad nezlepšil (BTC OOS DD 4,59 % místo 4,71 %), ale snížil výnos (CAGR 2,75 % místo 3,41 %). Při tak malém
propadu se žebřík skoro nespouští. 2-Step ≈ 0 %.

## Vítěz a žebřík v číslech
| Varianta | Trh | Období | Obchodů | Win % | Ø R | Ø obchod % | CAGR % | Sharpe | Max DD % | PF | Nejhorší den % |
|---|---|---|---|---|---|---|---|---|---|---|---|
| MA50-B-2ATR | BTC | IS 2021-23 | 47 | 25,53 | 0,25 | 0,13 | 5,57 | 0,98 | 4,08 | 1,56 | -3,21 |
| MA50-B-2ATR | BTC | OOS 2024-11/26 | 62 | 20,97 | 0,42 | 0,25 | 3,41 | 0,67 | 4,71 | 2,35 | -3,42 |
| MA50-B-2ATR | ETH | IS 2021-23 | 57 | 22,81 | -0,06 | 0,02 | 2,23 | 0,37 | 5,91 | 1,08 | -3,76 |
| MA50-B-2ATR | ETH | OOS 2024-11/26 | 44 | 27,27 | 0,59 | 0,38 | 5,37 | 1,03 | 6,03 | 2,64 | -2,76 |
| MA50-B-2ATR | ETH | celé 2021-11/26 | 101 | 24,75 | 0,22 | 0,18 | 3,76 | 0,68 | 6,03 | 1,73 | -3,76 |
| MA50-B-2ATR+žebřík | BTC | IS 2021-23 | 47 | 25,53 | 0,25 | 0,10 | 5,07 | 0,94 | 4,28 | 1,44 | -3,21 |
| MA50-B-2ATR+žebřík | BTC | OOS 2024-11/26 | 62 | 20,97 | 0,42 | 0,22 | 2,75 | 0,58 | 4,59 | 2,23 | -3,42 |
| MA50-B-2ATR+žebřík | ETH | IS 2021-23 | 57 | 22,81 | -0,06 | -0,02 | 1,19 | 0,23 | 4,95 | 0,94 | -3,02 |
| MA50-B-2ATR+žebřík | ETH | OOS 2024-11/26 | 44 | 27,27 | 0,59 | 0,35 | 5,25 | 1,06 | 5,85 | 2,58 | -2,24 |
| MA50-B-2ATR+žebřík | ETH | celé 2021-11/26 | 101 | 24,75 | 0,22 | 0,14 | 3,17 | 0,65 | 5,85 | 1,62 | -3,02 |

## Všech 8 variant: výběr na BTC IS 2021–23 (seřazeno podle Sharpe)
| Varianta | Trh | Období | Obchodů | Win % | Ø R | Ø obchod % | CAGR % | Sharpe | Max DD % | PF | Nejhorší den % |
|---|---|---|---|---|---|---|---|---|---|---|---|
| MA50-B-2ATR | BTC | IS 2021-23 | 47 | 25,53 | 0,25 | 0,13 | 5,57 | 0,98 | 4,08 | 1,56 | -3,21 |
| MA50-B-2ATR+žebřík | BTC | IS 2021-23 | 47 | 25,53 | 0,25 | 0,10 | 5,07 | 0,94 | 4,28 | 1,44 | -3,21 |
| MA50-B-3ATR | BTC | IS 2021-23 | 46 | 26,09 | 0,17 | 0,08 | 3,60 | 0,94 | 3,14 | 1,48 | -2,18 |
| MA50-A-2ATR | BTC | IS 2021-23 | 29 | 20,69 | 0,11 | 0,05 | 2,23 | 0,63 | 4,76 | 1,20 | -1,65 |
| MA50-A-3ATR | BTC | IS 2021-23 | 28 | 21,43 | 0,07 | 0,02 | 1,41 | 0,58 | 3,46 | 1,14 | -1,11 |
| MAX10-A-2ATR | BTC | IS 2021-23 | 37 | 27,03 | 0,25 | 0,06 | 0,61 | 0,19 | 6,76 | 1,15 | -1,58 |
| MAX10-A-3ATR | BTC | IS 2021-23 | 36 | 27,78 | 0,17 | 0,04 | 0,40 | 0,18 | 4,58 | 1,14 | -1,07 |
| MAX10-B-2ATR | BTC | IS 2021-23 | 68 | 26,47 | 0,15 | 0,04 | 0,65 | 0,15 | 6,78 | 1,11 | -1,64 |
| MAX10-B-3ATR | BTC | IS 2021-23 | 66 | 27,27 | 0,09 | 0,02 | 0,29 | 0,10 | 4,53 | 1,07 | -1,09 |

Úplná tabulka všech období a trhů je v `vysledky/s6_varianty.csv`.

## Co jsme přesně udělali
- Data: Binance BTCUSDT a ETHUSDT perp 1m 2021-01 až 2026-11, 0 chybějících minut, funding podle skutečných 8h sazeb.
- Denní svíčky (UTC), signál na close, vstup/výstup na open dalšího dne taker 0,055 % + 1 bp, stop na minutách s 5 bp navíc.
- Velikost podle stopu, riziko 1 % → 0,5 % po ztrátě → 1 % po zisku, max 2× zůstatek. Upřesnění v hlavičce skriptu (zapsáno před výsledky).
- MC HyroTrader 2-Step: 100 000 cest, blokový bootstrap 20 dnů, denní ztráta podle vnitrodenní equity, max 10 %,
  min 4 obchodní dny, 30 dní bez uzavřeného obchodu = konec, max 730 dní na fázi.
- Deflovaný Sharpe přes 9 pokusů (rozptyl Sharpe z IS), permutace = 1 000 náhodných posunů signálů v čase.

## Co to znamená pro cíl
- Denní trend je **první strategie s kladným výsledkem po nákladech na obou trzích** (BTC i čistý ETH), s propadem do 6 %.
  To je posun proti minutovým testům. Výhoda je ale malá a statisticky slabá (ETH permutace p = 0,04, BTC 0,10).
- Pro prop challenge je potřeba vyřešit pravidlo 30 dní a nízký výnos. To patří do S6 v2 s novou předregistrací.
