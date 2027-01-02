# Doplněk k S14f – téma POMALÉ PORTFOLIO (držení dny až týdny, mnoho trhů) – 2026-12-22

## 1. Závěr (3 věty)
1. **Silný kandidát: 0.** Klasické faktorové prémie na indexech, měnách a komoditách po roce 2015 zmizely už před náklady: souhrn „All Macro Multi-style“ od AQR má Sharpe **0,01** (2015–2/2026), do roku 2009 měl 0,94.
2. Swap FTMO navíc zabíjí každou dvojici indexů drženou týdny (−5 až −12 %/rok) i poměr zlato/stříbro (−9 až −15 %/rok); na měnách je snesitelný (−1,5 až −3 %/rok na pár), jenže tam po zveřejnění zmizel hrubý zisk.
3. Jediná věc, která by dnešní náklady FTMO přežila, je **denní návrat měnových párů s nízkým objemem**, ale jen pokud si drží aspoň ~52 % síly ze studie (se skluzem ~64 %). Důkaz po roce 2016 jsem nenašel, známka **D**, moje šance na úspěch 4 %.

## 2. Co jsem prošel
- 27 dotazů OpenAlex (část i arXiv), 18× WebSearch, ~15 PDF; seznam prací citujících tři klíčové studie. Žádný backtest, žádné výnosy z našich dat.
- **Čteno z části (tabulky, výsledky, závěr):** Gargano–Riddiough–Sarno 2017, Bartram a kol. 2023, Baltussen a kol. 2021, ReSolve 2026, Pandini 2026, Safari–Schmidhuber 2025, Ilmanen a kol. 2021, Chernov a kol. 2020, práce Goudvis (EUR).
- **Jen abstrakt nebo výtah vyhledávače:** Hutchinson 2022 (dvě práce), Della Corte–Riddiough 2026, Zaremba–Andreu 2018, Raza 2014. Konečná verze „Foreign Exchange Volume“ (RFS 2022) vrací 403, neobcházel jsem; čísla mám z verze 2017.
- **Přiznání:** z veřejných řad AQR jsem spočítal Sharpe po obdobích. Nejsou to naše data ani naše pravidla, ale je to pohled na výnosy; jestli se má počítat do N, ať rozhodne hlavní vlákno.

## 3. Swap FTMO (API 21.–22. 12. 2026, ceny z 21.–22. 12. z ECB a Yahoo)
Přepočet: body · 10^−digits · 365 / cena. Platí pro dnešní úroky, v historii byl swap jiný.

| Trh | long %/rok | short %/rok | poznámka |
|---|---|---|---|
| US100 / US500 / US30 / UK100 | −9,3 / −9,0 / −9,3 / −9,1 | +0,3 / +0,1 / +0,3 / +0,3 | |
| AUS200 / HK50 / US2000 | −10,2 / −8,9 / −7,0 | +0,5 / +0,3 / −1,9 | |
| GER40, FRA40, EU50, SPN35 | −7,0 až −7,1 | −0,7 | |
| JP225 / N25 (Nizozemsko) | −5,6 / **−3,5** | −2,3 / +0,4 | nejlevnější long |
| XAU / XAG | −7,6 / −10,5 | −4,3 / −1,5 | |
| USOIL / UKOIL / NATGAS | +1,2 / +10,0 / −172 | −10,3 / −48,8 / +38 | v čísle je i roll; přirážka (součet obou stran) −9 / −39 / −133 |

**Dvojice indexů (1 long + 1 short):** nejmíň platí long N25 proti AUS200, US100, US30, UK100 nebo US500 (−2,9 až −3,4 %/rok), pak long JP225 proti AUS200/US100/US30 (−5,1 až −5,3).
Long GER40 / short US500 −6,9; long US500 / short US100 −8,7; nejhůř long AUS200 / short JP225 −12,5. Týden držení běžné dvojice stojí 13–18 bp jen na swapu.

**Měny:** součet obou stran (přirážka brokera) je −1,5 až −6,3 %/rok. Nejlevnější na obě strany: EURNZD (−0,9/−0,7), NZDCAD (−0,5/−1,4), EURCAD (−0,5/−1,2), USDNOK (−1,3/−0,4), USDPLN (−0,4/−1,2).
Příbuzné měny: AUDNZD +0,6/−2,9; AUDCAD +0,8/−3,4; EURGBP −3,1/0,0; EURCHF +0,8/−5,4. Draho: franky (short až −7,4), USDMXN a USDZAR long (−5,3/−5,9).

**Šíře je menší, než vypadá:** 28 párů FTMO tvoří jen 8 měn, tedy nejvýš 7 nezávislých sázek na jeden den, ne 28.

## 4. Důkaz po roce 2015: faktorové prémie (hrubě, před náklady)
Řady [AQR Century of Factor Premia](https://www.aqr.com/Insights/Datasets/Century-of-Factor-Premia-Monthly) (do 2/2026) a [TSMOM](https://www.aqr.com/Insights/Datasets/Time-Series-Momentum-Factors-Monthly) (do 5/2026), Sharpe dopočten:

| Faktor | do 2009 | 2010–14 | **2015+** | 2020+ |
|---|---|---|---|---|
| Indexy zemí: value / momentum | 0,26 / 0,48 | −0,40 / 0,21 | **−0,07 / 0,37** | −0,12 / 0,62 |
| Měny: value / momentum / carry | 0,67 / 0,27 / 0,51 | 0,05 / 0,21 / 0,29 | **0,01 / −0,20 / 0,21** | −0,61 / 0,09 / 0,30 |
| Měny, vše dohromady | 0,76 | 0,32 | **0,02** | −0,05 |
| Komodity, vše dohromady | 0,68 | 0,72 | 0,37 | 0,40 |
| Všechna makro aktiva dohromady | 0,94 | 0,95 | **0,01** | −0,04 |
| Trend (TSMOM) indexy / měny | 0,83 / 0,78 | 0,38 / 0,42 | −0,02 / 0,10 | −0,11 / 0,01 |

Momentum zemí 2020+ vypadá nejlíp (5,7 %/rok hrubě), ale swap dvojice −5 až −9 %/rok ho celé sní. Druhá verze od AQR (VME, do 10/2026) dává za stejné období jen 0,23.
Nezávislé potvrzení:
- [Bartram a kol.](https://doi.org/10.1017/S0022109023001400): 11 měnových signálů, 56 bp/měs. ve vzorku → **19 bp po zveřejnění** hrubě; čistě nejde vyloučit nulu (p 0,26).
- [Hutchinson a kol. 2022](https://doi.org/10.1016/j.irfa.2022.102245): carry, momentum a value na měnách, Sharpe mimo vzorek +0,39 → **−0,32**. [Technická pravidla na měnách](https://doi.org/10.1016/j.ribaf.2022.101779): 0,66 → **0,06**, malé náklady nepřežijí.
- [Della Corte, Riddiough 8/2026](https://doi.org/10.1146/annurev-financial-082123-105444): na likvidních volně plovoucích měnách (= nabídka FTMO) jsou výnosy „podstatně slabší“ než na všech.
- [Zaremba, Andreu 2018](https://doi.org/10.1016/j.irfa.2018.01.007): 120 anomálií na 42 zemích, náklady jsou „převážně smrtící“.

## 5. Tabulka kandidátů
| Pravidlo | Zdroj | Kdo platí | Hrubě vs náklady FTMO | Po zveřejnění | Obchodů/rok | Klidné dny? | Skrytý ocas | Data | Známka |
|---|---|---|---|---|---|---|---|---|---|
| **K1: denní návrat měnových párů s nízkým objemem** | [Gargano, Riddiough, Sarno 2017](https://www.norges-bank.no/contentassets/619c8b75e1ed4ba691e8ad6a006855e6/21-sarno-the-value-of-volume-in-exchange-rates.pdf), později RFS 2022 | kdo potřebuje směnit hned a tlačí cenu bez informace; prémii bere ten, kdo mu ustoupí | 7,1–7,7 bp/den vs ~3,7 (ODHAD) | **neznámé**, vzorek končí 12/2016 | ~250 dní, ~1 300 párů | nevím | ano, střední (propad po nákladech 14 %) | ticky HistData zdarma | **D** |
| Totéž bez objemu | tamtéž, tab. A.2 (můj průměr košů) | stejně | ~4,3 bp/den vs ~3,7 | neznámé | ~250 dní | nevím | ano | 1m HistData | E |
| Návrat AUDNZD, NZDCAD, AUDCAD, EURGBP | [práce EUR](https://thesis.eur.nl/pub/53210/) bez nákladů; jinak jen prodejci robotů | nikdo doložený | neznámé | – | málo | – | **velký** (viz §7) | 1m zdarma | E |
| Dvojice zemí, návrat (z-skóre 21 dní) | [Pandini 2026](https://mma.prnewswire.com/media/2965868/2026_00G__StationaryButNotProfitable_ACriticalLookatPairsTrading_DavidePandini.pdf?p=pdf), ETF 2018–25 | chyba lidí (slabé) | AUS–CAN 0,51 → 0,13; NED–FRA 0,40 → 0,00, obojí bez swapu | sám je po roce 2018 | desítky | – | rozchod dvojice | ETF | E |
| Poměr zlato/stříbro | tamtéž | nikdo doložený | swap −9 až −15 %/rok | Sharpe **−0,59** (od 2020) | málo | – | ano | zdarma | E |
| Pomalá sezónnost | [ReSolve 11/2026](https://arxiv.org/abs/2611.15657), 50 futures | kalendářní toky, nedoložené | soubor 0,85 → 0,62 po nákladech futures | slabší v posledních 10 letech | denní převažování | nezávislé | ne | denní | E |

## 6. Jediný kandidát k úvaze: K1 (nedoporučuji jako prioritu)
**Co studie ukázala (31 párů, 11/2011–12/2016):** 19,5 %/rok hrubě, Sharpe 1,82; po spreadech z Dukascopy 13,1 %, Sharpe 1,14, propad 14 %. Na 24 párech bez rozvíjejících se a pevných měn 18,0 %, Sharpe 1,53 (hrubě). Páry s vysokým objemem: po nákladech −1,3 %.

**Pravidla (0 laděných parametrů, vše podle studie kromě položek ODHAD):**
- Trh: 25 párů FTMO, tedy všech 28 bez EURUSD, USDJPY, GBPUSD (ty už jsme viděli v S28).
- Každý všední den v 16:00 Londýna (17:00 Prahy): výnos za 24 h; objem = počet ticků za 24 h proti průměru 21 dní.
- Rozděl páry na třetiny podle výnosu, v každé na třetiny podle objemu. **Kup** ~3 páry s nejnižším výnosem a nízkým objemem, **prodej** ~3 s nejvyšším výnosem a nízkým objemem, stejné váhy.
- Výstup: další den v 17:00. Studie stop nemá; pro účet přidat nouzový stop celého koše −1,5 % (ODHAD, naše pravidlo R1).
- Velikost: denní kolísání 0,5 % účtu (ODHAD). Při 1× long + 1× short mělo portfolio ve studii ~11 %/rok, tedy ~0,7 % denně.

**Náklady (ODHAD):** spread IC Markets Raw + 0,3 pipu, komise 5 USD/lot → 1,4 bp na pár tam i zpět; obrat 86 % denně → 2,5 bp; swap 1,2 bp. Dohromady **3,7 bp/den**, se skluzem 0,25 bp na stranu ~4,6.

| Kolik z výhody zbylo | Čistě %/rok (24 párů) |
|---|---|
| 100 % (jako ve studii) | +8,7 (Sharpe ~0,7), se skluzem ~+6,5 |
| 52 % | 0 |
| 42 % (průměr akcií po publikaci, −58 %) | −1,8 |
| 34 % (průměr měn podle Bartrama) | −3,2 |

**Proč nevěřím:**
1. Nejlepší čistý výsledek vychází přesně v čase londýnského fixingu 16:00. Náš S28 testoval příbuzný mechanismus (zásoby dealerů kolem fixingu): 2013–19 Sharpe 1,61, 2020–26 −0,38.
2. Signál rychle stárne: po 7 hodinách zbývá polovina, po 8 hodinách zpoždění už je po nákladech ztráta.
3. Studie používá placený objem CLS. Počet ticků je náhražka: shoda ~90 % je doložená jen na 4 párech a hodinových datech ([Marney](https://c.mql5.com/forextsd/forum/145/fxvolume_tick_volume_vs_real_volume_study_1.pdf), výtah vyhledávače).
4. Pět let dat a ani jedna nezávislá replikace. Mezi pracemi, které studii citují, jsem žádnou nenašel.

**Kde testovat, kdyby se šlo dál:**
1. *Kontrola náhražky* 11/2011–12/2016 s počtem ticků. Když nevyjde hrubý Sharpe aspoň 1,0 a nízký objem lepší než vysoký, konec bez dalších variant.
2. *Zamčený test jednou* 1/2017–11/2026, se swapem podle tehdejších úroků, ne dnešních. Kříže obsahují i EURUSD, USDJPY a GBPUSD, takže zóna není úplně čistá.
3. Data: HistData ticky (stránka odpovídá, stahování nezkoušeno). Dukascopy při zkoušce vrátil chybu 429 nebo vypršel čas.

## 7. Zahozené a proč
- **Momentum, value a reversal zemí:** hrubě kolem nuly po 2015, swap −5 až −12 %/rok.
- **Relativní síla měn a měnové momentum:** Sharpe −0,20 od 2015.
- **Týdenní návrat měn:** studie na 63 měnách našla opak, týdenní *momentum* ([Raza a kol. 2014](https://doi.org/10.1016/j.jimonfin.2014.02.009), výtah); bod nuly jen 2–97 bp.
- **AUDNZD:** v roce 2026 vylétl na nejvyšší úroveň od 2013, nad 1,25 v říjnu ([Saxo](https://www.home.saxo/en-sg/content/articles/forex/audnzd-13-year-high-28102026), výtah). Kdo sázel na návrat do starého pásma, dlouho ztrácel (můj závěr; 21. 12. byl kurz 1,208 podle ECB).
- **EURCHF:** 15. 1. 2015 pád o skoro 30 % během dne, stop nepomohl ([Finance Magnates](https://www.financemagnates.com/forex/brokers/snb-crisis-anniversary-a-timeline-of-panic/), výtah). Při 1× účtu konec s limitem −10 %.
- **USDHKD v pásmu 7,75–7,85:** nucený účastník existuje (HKMA), ale jde o 1–2 obchody ročně (ODHAD) s velkou pákou a rizikem zrušení pásma. Stejný ocas jako EURCHF.
- **PCA / rezidua z faktorového modelu na měnách a indexech:** nenašel jsem studii po nákladech mimo vzorek; navíc jen ~7 nezávislých měnových sázek.
- **Trend + reversal podle síly trendu:** předpověď vysvětlí 1–5 bp rozptylu (R² do 0,05 %), autoři sami píší, že na krátkých horizontech je to pod náklady; koeficient trendu se blíží nule ([Safari, Schmidhuber](https://arxiv.org/abs/2501.16772)).
- **Pomalá sezónnost:** na měnách bez výhody (alfa 0,27 %, nevýznamná), na indexech by long nohy platily 7–10 % swapu. Oprava starší rešerše: studie má 50 trhů, ne „60+“.
- **Risk-on/off podle volatility:** potřebuje držet long indexy (swap −9 %/rok) a dluhopisy, které FTMO nemá.
- **Ropa Brent–WTI, plyn:** přirážka ve swapu 9–133 %/rok. Jen long Brent / short WTI je skoro zdarma (−0,3 %/rok), ale to je půlka strategie a důkaz po nákladech nemám.
- **Optimální měnové portfolio carry + trend + value** ([Chernov a kol.](https://www.nber.org/papers/w28260), Sharpe 1,07 za 1985–2020 hrubě): většinu nese carry (samo 0,87), které FTMO nevyplácí.
- **Pozice spekulantů (COT) na měnách:** jen název práce z roku 2026, bez čísel. Neposuzováno.

## 8. Doporučení
Pomalé portfolio na CFD účtu FTMO uzavřít. Kdyby se někdy obchodovaly futures bez swapu, komoditní faktory (0,37–0,40 hrubě) jsou jediné, co po roce 2015 zbylo, a i to je málo.

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/Tým|Tým]]
- **Témata:** [[Mapa/Pojmy/Swap a držení přes noc|Swap a držení přes noc]] · [[Mapa/Pojmy/Momentum|Momentum]] · [[Mapa/Pojmy/Asijské trhy|Asijské trhy]]
<!-- /souvisi -->
