# Doplněk – téma KOMODITY (2026-12-22)

## 1. Závěr
1. **Nula kandidátů k testu.** Žádné pravidlo na ropě, plynu, kovech ani plodinách nemá zisk, který by přežil náklady FTMO a zároveň byl doložený po roce zveřejnění.
2. Spready jsou teď **změřené z oficiální stránky FTMO**: ropa stojí tam i zpět 7–10 bp, stříbro 8–9 bp, platina ~33–47 bp, palladium ~64–81 bp. Intradenní vzory z ropných studií dávají hrubě 1–5 bp, tedy méně než spread.
3. Kladný swap na long UKOIL je skutečný (+9,8 %/rok), ale **není to dárek**: je to jen část poklesu ceny, který už je v křivce futures (~29 %/rok). Zhruba 19 %/rok si nechává FTMO.

## 2. Co jsem prošel
- ~30 dotazů v OpenAlex, 9 webových hledání, 3 články Quantified Strategies (QS), 1 Quantpedia.
- **Větší část textu:** Ewald a kol. 2025 (Brent, přijatý rukopis). **Části:** Rousse & Sévi (WTI a zásoby), práce o ETF na ropu/zlato/stříbro (PMC7480318), MDPI Commodities 2026, Todorov (BIS 952).
- **Jen abstrakt:** Wen a kol. 2021 i 2023, Yan-Irwin-Sanders 2016, Caminschi & Heaney 2013, Prokopczuk a kol. 2021 (hlavní text četl jiný agent, viz `…-doplnek-interni.md`). SSRN a několik univerzitních úložišť vrací 403, neobcházel jsem.
- Žádný backtest. Z cenových dat jsem počítal jen denní rozpětí (high–low) kvůli nákladům a rozdíl mezi měsíci futures kvůli swapu.

## 3. Náklady FTMO (naměřeno)
Zdroj: živý ticker na [ftmo.com/en/symbols](https://ftmo.com/en/symbols/), veřejná stránka bez přihlášení. A = 22. 12. 2026 10:49–12:15 Prahy, 46 odečtů. B = tentýž den 14:40–15:03, 23 odečtů, tedy i kolem otevření NYMEX v 15:00.
Swap z [API FTMO](https://ftmo.com/wp-json/ftmo/symbols), bp počítáno z ceny v okně A.

| Symbol | Spread A (medián) | A, bp | Spread B | B, bp | Komise tam i zpět | Swap long / short, bp za noc | Páka Swing |
|---|---|---|---|---|---|---|---|
| USOIL.cash | 0,073 (max 0,094) | **8,8** | 0,081 (max 0,085) | **9,5** | 0 | +0,3 / -2,8 | 1:15 |
| UKOIL.cash | 0,0665 (max 0,075) | **7,2** | 0,073 (max 0,076) | **7,7** | 0 | +2,7 / -13,0 | 1:15 |
| XAUUSD | 0,45 (max 0,5) | **1,3** | 0,47 (max 0,47) | **1,3** | ~0,3 bp | -2,1 / -1,2 | 1:15 |
| XAGUSD | 0,038 (max 0,053) | **9,2** | 0,034 (max 0,041) | **8,3** | ~0,3 bp | -2,9 / -0,4 | 1:15 |
| XPTUSD | 6,18 (max 7,84) | **47,3** | 4,24 (max 7,84) | **32,5** | ~0,3 bp | -3,8 / -2,8 | 1:15 |
| XPDUSD | 7,34 (max 8,89) | **81,3** | 5,79 (max 9,21) | **63,9** | ~0,3 bp | -4,7 / -2,2 | 1:15 |
| COFFEE.c | 0,34 (max 0,34) | **11,6** | 0,31 (max 0,52) | **10,7** | 0 | +0,7 / -4,4 | 1:1 |
| SOYBEAN.c | 2,04 (max 2,05) | **15,8** | 2,04 (max 2,04) | **15,9** | 0 | -2,7 / +0,3 | 1:1 |
| COCOA.c | 15,6 (max 19,4) | **27,4** | 16,4 (max 21,3) | **28,4** | 0 | -3,4 / +0,5 | 1:1 |
| WHEAT.c | 1,73 (max 2,53) | **31,6** | 2 (max 2) | **36,5** | 0 | -4,3 / +0,7 | 1:1 |

- **NATGAS, měď (XCU), HEATOIL, CORN, COTTON, SUGAR na tickeru nejsou**, spread zůstává neznámý. Zjistí se ve Free Trialu.
- propspread.com komodity kromě zlata nemá; fxverify a propfirmmatch vrací 403.
- Skluz neměřen. Večer, v noci a při zprávě EIA (16:30 Prahy ve středu) čekej spread širší (ODHAD).

**Seděl náš starý odhad?** `docs/POSTUP.md` počítal pro ropu náklad 1,96 % denního rozpětí. Skutečnost je horší:
| Trh | Medián denního rozpětí 2016–2026 / posl. 60 dní (Yahoo) | Náklad A v % rozpětí (celé období) | Starý odhad |
|---|---|---|---|
| USOIL | 301 / 377 bp | **2,9 %** (posl. 60 dní 2,3 %) | 1,96 % |
| UKOIL | 274 / 352 bp | 2,6 % | – |
| Stříbro | 130 / 161 bp (Yahoo má u stříbra mezery, ODHAD) | ~7 % | 2,04 % |
| Zlato | 121 / 214 bp | 1,3 % | 0,83 % |
| US100 pro srovnání | 157 / 242 bp | 0,4 % | 0,22 % |

Zamítnutí komodit pro S14f tedy platí, u ropy a stříbra ještě důrazněji.

## 4. Je long UKOIL opravdu „+carry“?
- **Jednotky:** 3 desetinná místa, bod = 0,001 USD. Long +24,61 bodu = +0,0246 USD/barel za noc = 2,46 USD na lot (100 barelů). Short −119,64 bodu = −11,96 USD na lot.
- **Za rok (× 365, víkendy zahrnuté; přesný den trojnásobku neověřen):** UKOIL long **+9,8 %**, short **−47 %**. USOIL long +1,2 %, short −10 %.
- **Proč to FTMO platí:** `UKOIL.cash` není future, je to dopočítaná „spotová“ cena. Ta se drží nad nejbližším kontraktem (naměřeno +0,42 USD, jen 5 společných minut) a postupně k němu klesá.
  Střed swapu = (24,61 + 119,64) / 2 = 0,072 USD za noc. Rozdíl únor–březen na Brentu je 2,15 USD, tedy ~0,074 USD za noc. **Sedí to: swap je roll z backwardace.**
- **Co si nechá FTMO:** 0,0475 USD za noc na každé straně ≈ **19 %/rok** u UKOIL, ~4,5 %/rok u USOIL. Držitel futures by dostal celý roll (~29 %/rok), my jen třetinu.
- U USOIL střed swapu (0,013 USD) odpovídá jen asi polovině rozdílu únor–březen (0,81 USD za ~33 dní). U NATGAS ukazuje swap dokonce contango, zatímco křivka leden–únor je v backwardaci (3,62 → 3,23).
  Swap se tedy zřejmě mění se zpožděním. Není to obchod: zneužití chybných cen FTMO zakazuje a číslo by se nejdřív muselo ověřit v MT5.
- **Závěr:** long UKOIL kvůli swapu je sázka, že Brent neklesne tolik, kolik čeká trh, s nevýhodou 19 %/rok. **Zahozeno.**
- Long UKOIL + short USOIL má swap ~0, ale spread 16 bp. Opačný směr stojí ~13 bp za noc.

## 5. Tabulka nápadů
| Pravidlo | Zdroj | Kdo platí | Hrubě vs. náklady FTMO | Po zveřejnění | Ročně | Klidné dny? | Skrytý ocas | Data | Známka |
|---|---|---|---|---|---|---|---|---|---|
| Long ropa 2. den po expiraci WTI (vstup zavření D+1, výstup D+2) | [QS 17. 12. 2026](https://quantifiedstrategies.substack.com/p/a-24-hour-trading-strategy-in-uso) (volné) | snad ti, kdo zavírají kontrakt před dodávkou; QS sami píšou, že příčinu neznají | 26 bp vs. ~9 | zveřejněno teď; prvních 8 let nic | 12 | nezávislé | propad 16 % | WTI 1m HistData od 2010 | **D** |
| Short přes expiraci + long den poté | [QS 18. 12. 2026](https://quantifiedstrategies.substack.com/p/a-crude-oil-trading-strategy-weakness) (volné) | totéž | 26 bp vs. ~9 + swap short 2,8 za noc | [Quantpedia](https://quantpedia.com/crude-oil-futures-expiration/): short část „v poslední době plochá“ | ~24 | nezávislé | propad 27 % | totéž | **D** |
| Short rally v medvědím trhu ropy | [QS 21. 12. 2026](https://quantifiedstrategies.substack.com/p/shorting-bear-market-rallies-in-crude) (**pravidla placená**) | neuvedeno | neuvedeno; 120 obchodů, 60 % úspěšnost, PF 2 | – | málo | ? | short squeeze | – | **E** |
| Poslední půlhodina podle první (ropa) | [Wen a kol. 2021](https://doi.org/10.1016/j.econmod.2020.03.004), čísla z [PMC7480318](https://pmc.ncbi.nlm.nih.gov/articles/PMC7480318/) | pozdní a pomalí investoři | USO ~0,8 bp (2,00 %/rok ÷ 252, 2007–7/2019) vs. ~9 | nedoloženo | 250 | ne | ne | – | **E** |
| Středa: směr 10:30–11:00 ET drž v poslední půlhodině | [Wen a kol. 2023](https://doi.org/10.5547/01956574.44.4.zwen) (abstrakt) | pomalé zpracování zásob | číslo nedostupné; půlhodina ropy sotva pokryje ~9 bp | neznámé | ~52 | nezávislé | zpráva | HistData | **D** |
| Obrat po přehnané reakci na zásoby EIA | [Rousse & Sévi 2019](https://ageconsearch.umn.edu/record/249788/files/NDL2016-070.pdf) | přehnaná reakce | ~25 bp u velkých kladných překvapení, ~15 u záporných vs. ~9 | neznámé; autoři: „není jasné, jak to robustně využít“ | ~6 kladných | nezávislé | zpráva | chybí odhady analytiků | **D** |
| Brent: short 11:00, long 17:00 Londýna | [Ewald a kol. 2025](https://doi.org/10.1080/14697688.2025.2535479) | tlak zajišťovatelů (domněnka) | 3,6 centu ≈ 5 bp vs. **6,7 centu spread** | bez testu mimo vzorek; Sharpe 0,24 už při spreadu 2 centy | 250 | nezávislé | ne | – | **E** |
| Plyn: short kolem zásob EIA (čtvrtek) | [Prokopczuk a kol. 2021](https://doi.org/10.5547/01956574.42.2.mpro) | prémie za nejistotu | ~34 bp vs. neznámý spread (GoMarkets 20–30, ODHAD) | **po 2014 ~3 %/rok** (`…-doplnek-interni.md`) | 52 | nezávislé | zimní skoky ceny | nemáme | **D** |
| Roll komoditních indexů | [Yan, Irwin, Sanders 2016](https://ageconsearch.umn.edu/record/285846) (abstrakt) | indexové fondy | výnos kolem rebalance **neodlišitelný od nuly** | účinek nedoložen | 12 | – | – | chce to spread dvou měsíců, CFD ho nemá | **E** |
| Převažování pákových ETF (USO, UCO, BOIL) | [Todorov, BIS 952](https://www.bis.org/publications/working-paper-952-passive-funds-affect-prices-evidence-most-etf-dominated-asset-classes.pdf) | držitelé pákových ETF | dopad jen na rozdíl mezi kontrakty; Sharpe 1,78 je z VIX, ne z ropy | – | 250 | ne | ano | – | **E** |
| Noc/den na ropě, zlatě, stříbře | [MDPI Commodities 2026](https://doi.org/10.3390/commodities5040026) | – | rozdíl noc–den po opravě na počet testů průkazný jen u zemědělského DBA a stříbra SLV | složení zisků se mezi obdobími mění | 250 | – | – | – | **E** |
| Zlato po fixu 15:00 Londýn | [Caminschi & Heaney 2013](https://doi.org/10.1002/fut.21636) (abstrakt) | klienti fixu | výhoda jen 4 minuty po začátku a pro informované | fix nahradila elektronická aukce; důkaz obratu poté jsem nenašel | 250 | – | – | viděno | **E** |

## 6. Kandidáti
**Žádný.** Nejblíž je expirace WTI (řádek 1), ale test nedoporučuji:
- Den byl vybraný jako nejlepší z 11. Hrubé t ≈ 1,8 (ODHAD z 248 obchodů a průměrného zisku a ztráty), to se při 11 pokusech snadno stane náhodou.
- Po spreadu zbývá ~17 bp × 12 = ~2 %/rok, Sharpe ~0,3 (ODHAD). Dvojnásobné náklady ho srazí skoro na nulu.
- QS neodečetli náklady a 69 z 249 dat expirace si dopočítali. Potvrzení na BNO, UGA, XLE a XOP není nezávislé, píšou to sami.
- Kdyby se to přesto někdy zkoušelo: pravidlo beze změny, jeden běh na USOIL. Skutečně nezávislý trh pro ověření neexistuje.

## 7. Zahozené (bez studie nebo hned na nákladech)
- **Brent–WTI spread:** dvě nohy = 16 bp a drahý swap jedním směrem; dohledané práce končí rokem 2013, nebo nemají čísla po nákladech.
- **Zlato/stříbro:** ~11 bp za obě nohy a swap na long stříbra −2,9 bp za noc; studii po nákladech jsem nenašel.
- **Platina/palladium:** jen spready dají přes 100 bp za obě nohy.
- **Plodiny (kakao, káva, sója, pšenice):** spread 11–37 bp, páka 1:1. Sezónnost funguje jen v koši desítek trhů (`2026-12-22-rok2026-metodika.md`).
- **Sezónnost plynu:** drží se měsíce a long platí podle API ~47 bp za noc.
- **OPEC a API v úterý:** OPEC má málo událostí a nenašel jsem pravidlo s výnosem, API vychází ve 22:30 Prahy (ODHAD času), těsně před zavřením.
- **Další články QS o ropě:** staré pravidlo na ropu podle samotných autorů „od 2022 nefunguje“ ([3. 3. 2026](https://quantifiedstrategies.substack.com/p/the-crude-oil-strategy-dead-or-still)).

## 8. Co zůstává otevřené
- Spread NATGAS a mědi, skluz na ropě, den trojnásobného swapu u ropy (MT5 → Specifikace).
- FTMO zakazuje vstupy *kvůli* plánovaným zprávám, pokud se to vyloží přísně (`…-doplnek-udalosti.md`, kap. 3). Týkalo by se to všech pravidel kolem EIA.

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/S33|S33]]
- **Témata:** [[Mapa/Pojmy/Swap a držení přes noc|Swap a držení přes noc]] · [[Mapa/Pojmy/FTMO a challenge|FTMO a challenge]] · [[Mapa/Pojmy/Zlato|Zlato]]
- **Zmiňuje:** [[docs/POSTUP|Postup: co jsme udělali a jak jsme k tomu došli]] · [[knihovna/vyzkum/2026-12-22-rok2026-metodika|Rok 2026: co má quant researcher dělat (stav 22. 12. 2026)]]
<!-- /souvisi -->
