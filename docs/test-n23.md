# N23: „Twin Continuation“ z TikToku @matfinaps (23. 12. 2026)
Zadání Duy 23. 12. 2026 18:28: ověřit [video](https://vm.tiktok.com/ZN8qJDMps/) a okopírovat strategii, jestli to jde. Plán zamčený předem `docs/test-n23-prereg.md` (6bda271),
doplněk `docs/test-n23-trhy-prereg.md` (0c5a12a), kód `scripts/test_n23.py`, čísla `vysledky/n23.json`.

## Verdikt: okopírovat šla, testem NEPROŠLA (1 z 5). N 533 → 562
Od roku 2018, odkdy autor výsledky ukazuje, je silná i po nákladech FTMO. V letech 2010–2017, které neukazuje, prodělává.

| Kopie po nákladech FTMO | 2010–2017 | 2018–11/2026 | z toho 2023+ |
|---|---|---|---|
| Sharpe | **−0,26** | **1,58** | 2,20 |
| Sharpe s 2× náklady | −0,46 | 1,41 | 2,01 |
| Průměr na obchod | −0,95 bp | +7,86 bp | +8,79 bp |
| Úspěšnost | 59,8 % | 61,0 % | 63,2 % |
| 1 kontrakt NQ celkem | −41 244 USD | +306 398 USD | |
| Jen průlom swingu, Sharpe | −0,54 | 1,20 | 2,38 |
| Jen ranní momentum, Sharpe | 0,58 | 1,15 | 0,76 |

Podmínky: starší roky ne; od 2018 ano; přidá k S14f ne (−0,38 v letech 2010–17, +0,42 od 2018, p 0,38, korelace 0,34); okolí ne (střední Sharpe 24 nastavení −0,14 a 1,35, ve starších letech nejlepší 0,05);
strážce ne (DSR 0,52).

## Pravidla (Chicago, začátek minuty)
1. **Průlom swingu.** 15min svíčky, vrchol nebo dno vyšší (nižší) než 78 svíček před ním i po něm. Vstup příkazem přesně na hladině, každá platí jednou, 17:00–15:00. Cíl 2 × ATR(14), stop 8 × ATR (odhad, v jeho měsíci se nikdy nespustil), konec 15:45.
2. **Ranní momentum.** V 9:00, 9:10 a 9:20 cena o 0,6 % nad vyšším z (otevření, včerejší závěr) nebo pod nižším z nich. Stop 0,25 %, konec 14:50. Je to skoro naše S14f, jen s jedním vstupem ráno.

## Jak věrná je kopie
Všech 13 obchodů z videa (21. 9.–22. 10. 2026) sedí na minutu a směr, cena nejvýš o 2,5 bodu jinak, žádný navíc. Za 2018–10/2026 máme 1 253 obchodů proti 1 078, zisk 334 732 proti 386 075 USD, úspěšnost 61,5 proti 68,7 %.
Chybí nám nějaký filtr, který v obraze vidět není. V letech 2010–2017 by musel z mínusu udělat plus u všech 24 vyzkoušených nastavení.

## Tvrzení autora
| Tvrzení | Zjištění |
|---|---|
| +386 075 USD, 1 078 obchodů, úspěšnost 68,7 % | věrohodný backtest, kopie dává podobná čísla |
| Náklady | **nejsou započtené**, každý obchod vychází přesně na tick. Se sazbou FTMO by to bylo asi −42 000 USD (ODHAD: 1 078 × 39 USD), strategii to nezabije |
| Začátek 2018 | o starších letech nic neříká, a právě tam to nefunguje |
| Tři studie | existují, ale jeho pravidla netestují: Osler 2001 měří měny, Baltussen a kol. 2021 posledních 30 minut |
| Živý výsledek | ukazuje certifikát výplaty FTMO 9 852,89 USD a účet u prop firmy, kde běží víc strategií najednou. Výsledek samotné Twin Continuation na živém účtu jsme v titulcích 426 videí nenašli; prodává k ní přístup |

Známka **B**: ukázal kód, obchody i tabulku a dají se zopakovat. Chybí náklady, starší roky a živý výsledek této strategie.

## FTMO
1 kontrakt NQ je na účet 100 000 USD moc: 48 dnů od roku 2018 pod −3 000 USD, nejhorší −9 943 USD, jeho vlastní největší ztráta −11 700 USD na jednom obchodu. Při velikosti „Střed“ (0,75 % denně) žádný den pod −3 % nebyl.

## Funguje průlom i jinde? (popis, bez nákladů)
| 2018–11/2025 | Obchodů | Průměr na obchod | t |
|---|---|---|---|
| S&P 500 | 823 | 4,8 bp | 3,1 |
| Russell | 851 | 3,8 bp | 1,7 |
| Dow | 863 | 1,4 bp | 0,9 |

Zamčená podmínka (aspoň 2 ze 3 s t ≥ 2) splněná není. Všude je to ale plus, na S&P i v letech 2010–2017 (2,6 bp, t 1,9). Úplná náhoda to tedy asi není, jen je efekt slabší, než ukazuje Nasdaq. Indexy se hýbou spolu, nejsou to tři nezávislé důkazy.

## Co test neříká
- Nasdaq do 11/2026 je celý viděný. Při luštění jsme zkoušeli asi 550 nastavení podle podobnosti s jeho křivkou, hrubé zisky 2018+ jsme přitom viděli.
- Čisté jsou jen dny od 1. 12. 2026. Po zveřejnění (26. 10.–30. 11.) kopie udělala 16 obchodů a +3,68 %, to je málo na závěr.
- Vstup přesně na hladině je optimistický. Příkaz stop v rychlém trhu dostane horší cenu, částečně to kryje řádek s 2× náklady.

## Co si z toho vzít
- Neobchodovat. Ladit filtr, aby seděly starší roky, by bylo přeučení.
- Průlom swingu přes noc je první nápad z TikToku, který po nákladech od 2018 vydrží a není kopií S14f. Rozhodnout můžou jen nové dny, tedy sledování nanečisto vedle S14f. O tom rozhoduje Duy.

## Úpravy (Duy 18:52, „jak bys ji upravil, aby byla profitabilní?“)
Plán zamčený předem `docs/test-n23-upravy-prereg.md`, kód `scripts/test_n23_upravy.py`, čísla `vysledky/n23_upravy.json`. Upravoval se jen průlom swingu, po nákladech FTMO, Sharpe:

| Úprava | Nasdaq 2010–17 | Nasdaq 2018+ | S&P 2010–17 | S&P 2018+ |
|---|---|---|---|---|
| původní (cíl 2 × ATR, stop 8 × ATR) | −0,54 | 1,20 | 0,04 | 0,66 |
| A jen volatilní období | −0,53 | 0,79 | 0,15 | 0,64 |
| B jen ve směru trendu | −0,73 | 1,01 | −0,11 | 0,55 |
| C jen americká seance | −0,84 | 0,68 | −0,34 | 0,12 |
| D bez cíle, stop 4 × ATR | −0,07 | 0,97 | 0,22 | 0,61 |
| **E stop 2 × ATR jako cíl** | **0,12** | **1,11** | **0,30** | **0,73** |
| F bez cíle, stop 2 × ATR | 0,38 | 0,81 | 0,33 | 0,71 |

**Neprošla žádná** (podmínka: Nasdaq ≥ 0,5 a ≥ 1,0, na S&P lepší v obou obdobích). Nejlepší je E: jen zmenší stop, na S&P pomůže v obou obdobích a na Nasdaqu z minusu udělá zhruba nulu. Při dvojnásobných nákladech je ale ve starších letech pořád v minusu.
Filtry (A, B, C) nepomohly. Původní stop 8 × ATR dělá vysokou úspěšnost, ale velké ztráty, a to byla hlavní slabina ve starších letech.
Jako doplněk S14f se čtvrtinou rizika: s E Sharpe 0,64 (2010–17) a 1,53 (2018+), samotná S14f 0,67 a 1,35. Tedy dříve nic, od 2018 malý přínos.

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/N23|N23]]
- **Témata:** [[Mapa/Pojmy/Stop-loss|Stop-loss]] · [[Mapa/Pojmy/Nasdaq|Nasdaq]] · [[Mapa/Pojmy/Průraz|Průraz]]
- **Zmiňuje:** [[docs/test-n23-prereg|N23: předregistrace testu „Twin Continuation“ z TikToku (23. 12.…]] · [[docs/test-n23-trhy-prereg|N23, doplněk: průlom swingu na jiných indexech (23. 12. 2026, po…]] · [[docs/test-n23-upravy-prereg|N23U: předregistrace pěti úprav průlomu swingu (23. 12. 2026, před…]]
- **Zmiňuje ji:** [[docs/twin-stin|Stín „Twin“: sledování nanečisto vedle S14f (zamčeno 23. 12. 2026)]] · [[knihovna/neoverene/REGISTR|Registr neověřených zdrojů]] · [[paper/README|Paper trading S14 (bod 4 a 5 plánu, 21. 12. 2026)]]
<!-- /souvisi -->
