# Doplněk k S14f – zdroje mimo akademii (praktici) · 22. 12. 2026

Žádný backtest, žádné prohlížení výnosů na našich datech. Moje dopočty a odhady jsou označené.

## 1. Závěr
1. **Nula kandidátů splňuje bránu** (zdroj peněz + hrubý zisk nad náklady + důkaz po zveřejnění zároveň).
2. Nejlepší neobvyklá stopa je návrat mezi bloky měn (AUD, NZD proti evropským měnám): autorův test mimo vzorek má hrubý Sharpe 0,79, ale nezveřejnil přesný signál, nepočítal náklady a nevíme, kdo platí. Známka C.
3. Sami praktici potvrzují, že krátký návrat k průměru umírá na nákladech (Carver své strategie z knihy odvolal, Concretum má hrubý Sharpe > 2 a po nákladech ztrátu).

## 2. Co jsem prošel
| Zdroj | Rozsah | Hloubka |
|---|---|---|
| Blogy (14 webů) | Concretum 89 článků, Quantpedia 821 adres, Price Action Lab 1 318, Robust Trader 793, QS Substack 691, Robot Wealth 535, QuantSeeker 253, Allocate Smartly 229, Vertox 136, algos.org 91, Build Alpha 82, Quantitativo 52, dále qoppac, Quantymacro, QuantReturns | nadpisy všech, u Concretum asi 30 článků po hranici placené části; články v tabulce celé, pokud není uvedeno jinak |
| YouTube | asi 15 hledání | **jen názvy a krátké popisky**; stránky videí a titulky vrací kontrolu proti botům, neobcházel jsem ji |
| TikTok | 2 účty (@kovaalpha 25 nejnovějších, @zscored) | jen popisky |
| Web, OpenAlex | asi 18 a 4 dotazy | výsledky hledání |
| Blog FTMO | 325 položek | nadpisy, 1 článek |

**Nepřístupné:** Reddit (r/algotrading, r/quant), Alpha Architect, web Quantified Strategies, CSSA, Medium. Better System Trader a Return Sources bez použitelného textu. Placené, čteno jen volné intro: Robot Wealth Pro, většina Concretum 2026, QuantSeeker, pravidla QS na Substacku. Instagram: nic veřejného jsem neověřil. V těchto místech mohlo něco zůstat.

## 3. Tabulka kandidátů
Náklady FTMO (spread tam a zpět, bp): US30 0,46 · GER40 0,43 · US100 0,60 · US500 0,82 · JP225 1,65 · EU50 2,20 · US2000 3,86 ([ftmo.com/en/symbols](https://ftmo.com/en/symbols/), 22. 12. 2026, převzato ze souboru `2026-12-22-doplnek-noc-a-seance.md`). Swapy: [veřejné API FTMO](https://ftmo.com/wp-json/ftmo/symbols), 22. 12. 2026.

| # | Pravidlo | Zdroj | Kdo platí | Hrubě vs. náklady FTMO | Po zveřejnění | Obchodů/rok | Klidné dny? | Skrytý ocas | Data | Zn. |
|---|---|---|---|---|---|---|---|---|---|---|
| A | Měnové bloky: skóre návratu AUD+NZD minus EUR+CHF+SEK+NOK, long silnější skóre | [Quantymacro 22. 3. 2023](https://quantymacro.substack.com/p/fx-european-commodities-mean-reversion) (celé) | **neví se**; autor má jen domněnku o tocích mezi bloky | Sharpe hrubě 0,54 (2000–15), **0,79 mimo vzorek 2016–22**; swap v průměru −0,44 bp/noc ≈ −1,6 %/rok (můj výpočet); čistě snad 0,3–0,55 (ODHAD); spread křížů neověřen | 4/2023–12/2026 nikdo nezveřejnil | otočení asi po 20 dnech, tj. asi 12 | neověřeno, na trendu NQ by závislý být neměl (ODHAD) | trvalý rozchod měn (šok SNB 2015) | HistData, zdarma | **C** |
| B | Mezi indexy koupit nejhorší noc, prodat nejlepší, držet open→close | [QuantReturns 3. 10. 2025](https://quantreturns.substack.com/p/overnight-mean-reversion) (celé) | dodavatel likvidity na openu | 10,86 bp/den hrubě, Sharpe 2,42 (2007–8/2025); náklad 4 US indexů asi 2,9 bp/den bez slippage (můj výpočet) | 2022–pol. 2024 bez zisku | asi 250 | neověřeno | propad asi 20 % (2008) | máme | **C−** |
| C | Držet long Brent kvůli kladnému swapu | API FTMO výše | platí klesající křivka futures, tedy žádný dar | long +0,0246 USD/barel za noc ≈ 11–15 %/rok při ceně 60–80 USD (cena ODHAD) | – | 1 | – | směrové riziko ropy; swap FTMO kdykoli změní | – | **E** |
| D | Nákup, když index zavře u denního minima (IBS < 0,1) | [Quantpedia 21. 12. 2026](https://quantpedia.com/buy-the-panic-skip-the-euphoria-the-internal-bar-strength-effect-thirteen-years-later-2013-2026/) (celé) | dodavatel likvidity při výprodeji | 15 ETF, long Sharpe **2,24 → 1,11** po zveřejnění (2013–26), 5,05 %/rok, propad −6,3 %, **bez nákladů**; short 1,97 → 0,38 | viz vlevo | neuvedeno | ne, platí po propadech | nákup do krize | máme | u nás **uzavřeno** |

**K bodu A.** Proti mluví i tohle: časová řada zvlášť (−0,29) a průřez měn (−0,40) prodělávaly, vyšlo až seskupení do bloků a vyřazení CAD. To je několik pokusů, i když test mimo vzorek otevřel autor jednou (t ≈ 2,1, můj výpočet). Podobný test na FX futures 2007–2024 má Sharpe jen 0,12–0,35 ([Quantpedia 25. 10. 2024](https://quantpedia.com/how-to-build-mean-reversion-strategies-in-currencies/)). Otočení po 20 dnech odpovídá pohledu zpět asi 80 dní (ODHAD), a na horizontu hodin až let převládá trend ([Safari a Schmidhuber](https://arxiv.org/abs/2501.16772), abstrakt).

**K bodu B.** Signál i vstup používají stejnou otevírací cenu. Jak to zkresluje, ukazuje GDX: noční výnos asi 30 %/rok z denních cen spadne na 8,58 % při vstupu v 9:31, ještě před poplatky ([Quantpedia](https://quantpedia.com/dangers-of-relying-on-ohlc-prices-the-case-of-overnight-drift-in-gdx-etf/)). Souhrn studie Della Corte, Kosowski a Wang uvádí u futures mnohem slabší efekt, jen hrubě ([CXO](https://www.cxoadvisory.com/technical-trading/overnightintraday-return-reversal-trading/)). Překrývá se s druhým vláknem („návrat rozdílu dvou indexů během dne“). Předávám jako radu: **vstup nejdřív 5 minut po openu, nikdy za otevírací cenu.**

## 4. Nejlepší kandidát a přesná pravidla
K testu ho **nedoporučuji**, chybí zdroj peněz. Kdyby se to změnilo, zmrazil bych toto. Je to **moje specifikace (ODHAD)**, autorův signál není veřejný, takže jeho čísla se na ni nepřenášejí:
- **Trhy:** EURAUD, EURNZD, AUDCHF, NZDCHF.
- **Vstup:** jednou týdně; skóre měny = −(výnos za 80 dní proti USD) / měsíční volatilita. Rozdíl průměrů AUD, NZD a EUR, CHF určí směr.
- **Velikost:** úměrná rozdílu skóre, cílová volatilita 0,3 % účtu denně.
- **Výstup:** změna znaménka. **Stop:** −1 % účtu na celý koš.
- **Volné parametry:** 3 (80 dní, týdenní rytmus, cílová volatilita).
- **Výběr:** HistData 2010–2022. **Jeden zamčený test:** 2023–12/2026, se spready i swapy křížů.
- **Slabina testu:** necelé 4 roky dají i při Sharpe 0,5 jen t ≈ 1, takže poctivé „ano“ skoro nemůže vyjít. Denní 6A, 6N, 6E a 6S už jsme viděli v S9 (trend), úplně neviděná data to nejsou.
- **Moje pravděpodobnost, že projde: 5–8 %.** U B asi 5 %.

## 5. Zahozené a proč
- **Týdenní návrat k průměru (Carver):** test v knize viděl do budoucnosti, opravený nemá „žádný statisticky významný výnos“; na 2–30 minutách efekt je, náklady ho sní ([4. 3. 2025](https://qoppac.blogspot.com/2025/03/very-slow-mean-reversion-and-some.html)). Skalpovací robot padl na reálném plnění stopů ([5. 5. 2025](https://qoppac.blogspot.com/2025/05/can-i-build-scalping-bot-blogpost-with.html)).
- **Pětiminutový návrat na SPY (Concretum):** hrubě 31,9 %/rok, Sharpe > 2, po nákladech ztráta ([16. 2. 2026](https://concretumgroup.com/quantip-improving-performance-with-fast-alphas-a-tactical-overlay-for-intraday-trend-trading/)). Jako časování vstupů trendu zvedl čistý Sharpe 0,87 → 0,99. Je to vylepšení plnění, ne druhá strategie.
- **Držení intradenního trendu přes noc:** SPY hrubě Sharpe 0,88 → 1,07, ale propad −34 % ([26. 3. 2026](https://concretumgroup.com/breaking-the-rules-of-intraday-trading/)).
- **ES v londýnských hodinách:** stejný model prodělává ([26. 11. 2026](https://concretumgroup.com/englishman-trading-in-new-york/), jen úvod).
- **ES + NQ + NQ jen long (Quantitativo):** Sharpe 1,57, stejný motor jako S14f, 35 % měsíců ztrátových, ES 2010–17 bez zisku ([16. 1. 2025](https://www.quantitativo.com/p/intraday-momentum-for-es-and-nq)).
- **Expirace ropy:** short USO dal od roku 2006 celkem jen +2,37 %, 12 obchodů ročně ([Quantpedia 2. 12. 2026](https://quantpedia.com/crude-oil-futures-expiration/)).
- **Páry zemí a zlato–stříbro (Pandini 2026, části PDF):** po 10 bp AUS–CAN 0,51 → 0,13, NED–FRA 0,40 → 0,00, zlato–stříbro −0,60; lepší páry FTMO nemá.
- **AUDNZD a NZDCAD (Quantified Strategies):** asi 3 obchody ročně, 1,1 %/rok, pravidla placená. Roboti na AUDCAD/NZDCAD jsou mřížky a martingale.
- **Reversal toku příkazů na SPY (Quantpedia 24. 9. 2026):** placená data, jen 5 let, nejlepší z mnoha variant.
- **Týdenní rozdíl dvou futures (QuantReturns):** Sharpe 0,92, potřebuje křivku futures, na FTMO nejde.
- **Trend + návrat od Price Action Lab:** proprietární algoritmus prodejce, nákup poklesů bez stopu, propad 23 %.
- **BTC podle seance, otočka svíčky:** FTMO krypto stojí aspoň 13 bp, pravidla placená nebo jen simulace.
- **Unger Academy (DAX) a další prodejci kurzů:** tvrzení bez pravidel a výpisů, známka D.
- **YouTube „Noise Band… +1,985 % in the Paper, −22 % After It“ (O. L. Dane):** jen název, obsah neověřen. Varování pro rodinu S14f, ne nápad.

## 6. Kdo opravdu prošel FTMO s algoritmem
**Nenašel jsem žádný ověřitelný případ s intradenním momentem**, a tedy ani to, s čím ho kombinuje. Nejblíž jsou:
- anonymní „TraderS“ na blogu prodejce platformy AlgoBuilderX (8. 7. 2025): prošel za 24 dní na zlatě a US30 se 4 typy vstupů, bez výpisu, známka D;
- René Balke (YouTube, prodává roboty): průrazy rozsahu, důkaz jen částečný;
- [blog FTMO 14. 1. 2026](https://ftmo.com/en/blog/high-rrr-across-markets-how-diversity-delivered-a-23-profit/): +23 542 USD, 115 obchodů, 34,8 % ziskových, RRR 4,05, zlato + měny + indexy + krypto; není řečeno, že jde o algoritmus;
- [Build Alpha 18. 11. 2026](https://www.buildalpha.com/prop-firm-challenge-study/) (prodejce, data ze vzorku): portfolio se Sharpe 2,23 projde nejlepší challenge v 76,9 %. Je to simulace, ne skutečný účet.

## 7. Video „The ULTIMATE Quant Model Tier List“ (HURDCdJNsgA)
Ověřeno jen to, že existuje: autor Roman Paolucci (Quant Guild), délka 1 138 s. **Které modely hodnotí a jak, se z veřejných textů zjistit nedá.** Popisek ve výsledcích hledání obsahuje jen pozvánku do jeho školy, veřejný README knihovny Quant-Guild-Library video ani žebříček neuvádí, Medium vrátilo 403, YouTube kontrolu proti botům. Nic nedomýšlím. Autor prodává školu, takže střet zájmů. Stačil by přepis vložený do chatu.

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/S33|S33]]
- **Témata:** [[Mapa/Pojmy/Swap a držení přes noc|Swap a držení přes noc]] · [[Mapa/Pojmy/SP500|SP500]] · [[Mapa/Pojmy/Návrat k průměru|Návrat k průměru]]
- **Zmiňuje:** [[knihovna/vyzkum/2026-12-22-doplnek-noc-a-seance|Doplněk k S14f – téma NOC A SEANCE (efekty podle části dne) –…]]
<!-- /souvisi -->
