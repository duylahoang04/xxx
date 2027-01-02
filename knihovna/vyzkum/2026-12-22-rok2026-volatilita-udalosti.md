# Rok 2026: signály z volatility a událostí (VIX, GEX, FOMC/CPI/NFP, výsledky firem, geopolitika) – 2026-12-22
Role: quant researcher. Téma: co z roku 2026 jde obchodovat přes indexové CFD a není to další intradenní momentum Nasdaqu.

## 1. Závěr pro Duye
1. **Druhou nezávislou strategii z tohoto tématu jsem nenašel.** Studie z roku 2026 s poctivým testem (předem zapsaná pravidla, data mimo vzorek, náklady) vycházejí skoro vždy „nula“ nebo „po nákladech nic“.
2. **Nejdůležitější zjištění je varování pro S14f:** dvě nezávislé replikace Zarattiniho strategie na SPY (obě 2026) ukazují, že výsledek jde přesně zopakovat, ale od května 2024 slábne. Jedna dává Sharpe 0,39 mimo vzorek (05.2024 až 03.2026), druhá −0,46 pro září 2025 až srpen 2026 (předtím +1,06 až +1,28). Je to SPY, ne náš Nasdaq, ale je to přesně ten zdroj peněz, na kterém celé stojíme.
3. **Prémie za volatilitu (VIX vs. realizovaná) je skutečná, ale pro nás nepoužitelná:** Sharpe kolem 0,5, nejhorší den −99 % (5. 2. 2018), na CFD ji obchodovat nejde a denní limit −3 % by ji zabil. „Časování podle struktury VIX futures“ je podle největšího testu (2006–2026) jen ta samá prémie v přestrojení (po opravě na více testů neprošlo, p = 0,09).
4. **Realisticky použitelné jsou VIX struktura (VIX/VIX3M) a dealer gamma (GEX z SqueezeMetrics) jako filtr velikosti pozice pro S14f, ne jako nová strategie.** Data jsou zdarma (ověřeno dnes), test je levný. Čekám zlepšení průběhu (menší propady), ne vyšší zisk: i nejlepší pravidlo z testu 525 pravidel nepřekonalo nákup-a-drž v růstu.
5. **Události (FOMC, CPI, NFP) a geopolitika:** pre-FOMC drift po zavedení 0DTE opcí zmizel a je jen ~8 událostí ročně; reakce na CPI/geopolitiku jsou popsané zpětně (event study), ne jako obchodní pravidlo. Použít je jako kalendář „nevstupovat / zmenšit“, ne jako zdroj zisku.

## 2. Co jsem hledal a jak (poctivě)
- ~90 dotazů do OpenAlex (rok 2026) přes `curl`, ~400 titulů prošlo; přes 60 abstraktů přečteno (SSRN abstrakty přes Crossref API; SSRN web = 403 Cloudflare, **neobcházel jsem**). arXiv API často vracelo chybu (limit), takže arXiv jsem pokryl hlavně přes OpenAlex.
- Měsíce: nálezy jsou rozprostřené od ledna (arXiv 2601/2602, FEDS 2026-010) do prosince (Zenodo 2612, RFS 12/2026). Prošel jsem všechna témata zadání: VRP, VIX struktura, GEX/0DTE, výsledky firem, CPI/NFP/FOMC, extrémní pohyby/mean reversion, geopolitika, vol targeting, replikace intradenního momentumu.
- **Celé jsem přečetl (PDF):** Akula 2026 „One Premium in Four Disguises“ (Zenodo; přečteny úvod, definice, tabulky 2, 3, 5, 9, náklady; ne celých ~30 stran), Knox & Vissing-Jørgensen FEDS 2026-023 (oddíly 5–6 o pre-FOMC driftu a FOMC cyklu + úvod), a částečně arXiv 2609.14859 (abstrakt + úvod) a arXiv 2607.20093 (abstrakt + úvod + tabulka bran). Zbytek jen abstrakty.
- Vynechal jsem studie ze seznamu „už máme“ (nenašel jsem žádnou z nich v mých výsledcích; MDPI Commodities 5(4)26 jsem nezařadil).
- Pozor na kvalitu: velká část 2026 prací jsou **Zenodo/SSRN preprinty bez recenze** (některé s AI asistencí, autor to sám uvádí). Označeno ve sloupci „kvalita“.

## 3. Tabulka studií (seřazeno podle užitečnosti pro nás)
| # | Studie (odkaz) | Měsíc 2026 | Co zjistili / čísla | Hloubka | Zdroj peněz („kdo platí“) | Pro nás |
|---|---|---|---|---|---|---|
| 1 | Delgado: *„Beat the Market“ Revisited – nezávislá replikace* ([SSRN 7323419](https://doi.org/10.2139/ssrn.7323419)), preprint | 2026 (bez měsíce; data do 14. 8. 2026) | SPY 1min 2000–2026. Původní výsledek reprodukován (Sharpe 1,317; 1989 % celkem). **Květen 2024–srpen 2025: +19,3 %, Sharpe 1,06; 2. 9. 2025–14. 8. 2026: −8,1 %, Sharpe −0,46.** Pooled V.2024–VIII.2026 Sharpe 0,35. Hledali 129 variant, PBO 38–41 %, autor sám říká, že výběr byl adaptivní, takže to není prospektivní důkaz. | abstrakt (celý, přes Crossref) | Chyba lidí/poptávka po likviditě intradenně (podle původních autorů, hedging) – slábne po zveřejnění | **KLÍČOVÉ.** Potvrzuje reprodukovatelnost i nedávnou slabost. Chceme vědět, co S14f dělá na NQ ve stejném okně 9/2025–12/2026. |
| 2 | Paz: *Out-of-Sample Evaluation of an Intraday Momentum Strategy for SPY* ([SSRN 7290621](https://doi.org/10.2139/ssrn.7290621)), preprint | 2026 (data do III.2026) | In-sample 2015–2024 Sharpe 1,34 (shoda). **OOS V.2024–III.2026: +9,4 % vs. +29,5 % buy&hold, Sharpe 0,39**, pokles statisticky významný. Zmiňují 0DTE a mikrostrukturu jako hypotézy. | abstrakt | jako výše | **KLÍČOVÉ** (druhá nezávislá replikace; stejný směr jako #1, liší se jen v tom, co je „OOS“ okno). |
| 3 | Akula: *One Premium in Four Disguises* ([Zenodo 23355138](https://doi.org/10.5281/zenodo.23355138)), preprint, AI asistence uvedena | X.2026 | VIX futures 1M/5M z veřejných settlementů, 5 219 dní 2006–IX.2026. Čtyři „volatility arbitrage“ strategie (implied−realized, term-structure kalendář, disperze, skew) mají Sharpe 0,42–0,60, korelaci 0,71–0,95 s prostým short VIX. Nejvyšší alfa t = 2,16 (kalendář) **neprojde Holmem (p = 0,09)**, s ETP t = 1,37. **Po nákladech 15 bps jednosměrně: Sharpe 0,38–0,49, tj. ne lépe než prostý short vol (0,44).** Nejhorší den prostého short VIX −99,4 % (5. 2. 2018). Jen VIX-proporcionální velikost přežije mimo vzorek (Sharpe 0,57→0,79), ale po korekci na více testů je to pořád ta samá prémie. | **část PDF** (úvod, tabulky 2/3/5/9, náklady) | Odměna za riziko: platí kupci pojištění proti pádu, nemohou přestat (regulace, hedging) | **Silný „ne“ pro samostatnou VRP strategii**; potvrzuje, že VIX struktura = VRP. |
| 4 | Panchal: *525 CMT strategií na SPY/SPX* ([SSRN 7332378](https://doi.org/10.2139/ssrn.7332378)), preprint | 2026 | SPX od 1927, vstup na dalším openu, 5 bps jednosměrně, 60/40 split. **Nejlépe skóroval „VIX term-structure contango exposure filter“: OOS růst 12,09 %/rok, Sharpe 0,94, max DD −30,06 %.** Ale „žádné ranked pravidlo nemělo OOS nadvýnos oproti srovnávacímu benchmarku“. Nejobhajitelnější: volatilitní filtry, sezónní, long-only trend. | abstrakt | Odměna za riziko (držíš akcie jen když je struktura klidná) | **Podpora pro VIX/VIX3M jako filtr (K1)**, ne jako alfa. Nečteno celé: nevím přesná pravidla ani počet zkoušených variant u vítěze. |
| 5 | Cha: *Does Option Gamma Exposure Add Anything to a Trend Rule? QQQ 2018–2026* ([SSRN 7715198](https://doi.org/10.2139/ssrn.7715198)) | 2026 (data do VI.2026) | 2 118 dní, GEX z SPX opcí 1–8 DTE (1,77 mil. kontraktodnů), long/short/cash v QQQ. **Sharpe 0,88 po nákladech (0,73 se vším), QQQ drž 0,74, samotný trend 1,02**; rozdíly nevýznamné. GEX nikdy neurčuje směr, jen vybírá dny (lépe než náhodný filtr, p = 0,004, vše na short straně). Deflated Sharpe 0,932 (12 pokusů) < 0,95. | abstrakt | „Nucený účastník“ (dealeři zajišťují gamma) – podle autora se nepotvrdilo jako samostatný zdroj | Poctivý negativní výsledek. GEX **nepřidává** nad prostý trend → nejlepší jako filtr, ne signál. |
| 6 | Mathurawale & Sharma: *Contemporaneous Power of Dealer Gamma* ([SSRN 7718000](https://doi.org/10.2139/ssrn.7718000)), preprint | 2026 (data do 13. 11. 2026) | SqueezeMetrics GEX 2011–2026 (3 909 dní). Změna GEX vysvětluje denní výnos S&P R² 17,6 %, ale **jen současně, ne předpovědně** (zítřek t = −0,49) a většinu sdílí s VIX (R² VIX regrese 65,5→67,6 %). **Úroveň GEX předpovídá zítřejší absolutní pohyb (R² 10,9 %), ne směr.** | abstrakt | – (popis, ne zdroj peněz) | Zdůvodnění pro K2: GEX jako předpověď *rozsahu* dne, ne směru. Pozor: R² 10,9 % může být jen volatilita po volatilitě (stejně dá VIX/ATR). |
| 7 | Mesfin: *Structural Limits of OHLCV-Based Intraday Signals in MNQ* ([SSRN 6709401](https://doi.org/10.2139/ssrn.6709401)), preprint | V.2026 | MNQ 5min 2021–2025 (947 dní), 14 rodin signálů (ORB, gap, volume, Asie, news, vol-režimy). **Žádný nepřežil: t ≥ 2 OOS, ≥ 30 obchodů, kladný zisk po 2 bodech round-trip.** Hrubý okraj 0,07–1,50 bodu. Gap-continuation short t = 3,23 jen na 22 obchodech. | abstrakt | – | Náklady NQ (náš spread ~1,5 b.) jsou ve stejné řádové výši jako hrubý okraj OHLCV signálů. Potvrzuje, že intradenní signály bez *zvláštního* důvodu nepřežijí. |
| 8 | Yau: *Does ORB Work in Nasdaq-100 Futures? Pre-registered* ([SSRN 7785739](https://doi.org/10.2139/ssrn.7785739)), preprint | 2026 (data do XI.2026) | NQ 1min 2016–2026, 5 hypotéz zapsaných předem. 30min ORB: +15,1 ticku/obchod (t = 1,75) v rozvoji, **+33,5 ticku (t = 1,35) v zapečetěném holdoutu**; „konzistentní s hranou, nepotvrzeno“. Filtry šířky, 200denního trendu, objemu nepomáhají. Holdout poznal jen hranu ~70 ticků. | abstrakt | – | ORB už máme jako neprošlé; tohle jen potvrzuje (a že 10 let nestačí rozlišit malou hranu od nuly – platí i pro náš S14f). |
| 9 | Knox & Vissing-Jørgensen: *The Effect of the Federal Reserve on the Stock Market* ([FEDS 2026-023](https://doi.org/10.17016/feds.2026.023), PDF přečtený oddíl 5–6) | V.2026 | Pre-FOMC drift Lucca-Moench: **49 b.b. za 24 h před oznámením, 1994–III.2011**; po 2011 je přes noc před zasedáním ~20 b.b./zasedání (od 3/2011). Ex-ante prémie za akcie je ve dnech FOMC jen o ~1–2 b.b. vyšší (VIII.2016–2023). **FOMC cyklus (sudé týdny +11–12 b.b.) se v 2017–2021 obrátil.** Autoři: není to hlavně rizikový prémie, těžko udržitelné. | **část PDF** | Nejasné: autoři uvádějí mix (dobré zprávy o ekvity premium + stabilní komunikace), nikdo jednoznačně neplatí | Jen ~8 událostí/rok; na challenge málo, efekt nestabilní. **Nehodí se jako strategie.** |
| 10 | Pre-FOMC uncertainty accumulation, 0DTE ([SSRN 7411158](https://doi.org/10.2139/ssrn.7411158)); What survives an FOMC surprise ([SSRN 7533561](https://doi.org/10.2139/ssrn.7533561)) | 2026 | (a) **Pre-announcement drift zmizel**, souvisí se zavedením středečních 0DTE opcí; implikovaná nejistota roste do 14:00 a po zprávě se zhroutí. (b) 261 zasedání 1994–2026: „monetární momentum se rozpustí do měsíce, post-FOMC drift výnosů zmizí“. | abstrakty | – | Potvrzení, že FOMC drift neobchodovat. Zajímavé: 0DTE jako společné vysvětlení zániku driftu **i** slábnutí intradenního momentu (hypotéza, ne důkaz). |
| 11 | Flores Rangel: *Empirical Audit of Intraday Signals and 0DTE on SPY* ([Zenodo 25365798](https://doi.org/10.5281/zenodo.25365798)), preprint | XII.2026 | Předregistrace, zapečetěný OOS. Hlavní zjištění **nulové**: hrubý okraj +0,006 R/obchod, po OOS záporný; ES, closing-auction a 6E/6J hypotézy po tření a Bonferroni neprošly. Zisk 0DTE opcí v simulaci = „iluze konvexity“ ze špatné IV. | abstrakt | – | Další nulový výsledek; ES už jsme zamítli. |
| 12 | Akula: *Volatility Targeting Is Risk Management, Not Alpha* ([Zenodo 23271926](https://doi.org/10.5281/zenodo.23271926)), preprint | X.2026 | 31 ETF 2008–VIII.2026: **průměrná změna Sharpe po nákladech +0,01**, žádné nevýznamnější 5 %. Reálný čas „managed+unmanaged“ −0,12. Spolehlivě to jen sníží vol (−16 %) a hloubku propadů. | abstrakt | – | Podporuje K1/K2 jako *risk overlay* s očekáváním „menší propady, stejný Sharpe“. |
| 13 | Hall: *Gate Design … Retail Prop Evaluations* ([arXiv 2609.14859](https://arxiv.org/abs/2609.14859)) | IX.2026 | Pass rate lze „vyrobit“ velikostí pozice u nulové dovednosti (0,36–0,47 vs. naměřených 0,168); po nákladech žádná změřená strategie nevyšla nad break-even. **Pozor:** mluví o futures s trailing DD a konzistenčním pravidlem, ne o FTMO 2-Step se statickým limitem. | abstrakt + úvod | – | Upozornění na to, že samotný „pass“ není důkaz; FTMO pravidla jsou jiná, je třeba přepočítat. |
| 14 | Darmanin: *Retail Trader's Ruin* ([arXiv 2607.20093](https://arxiv.org/abs/2607.20093)) | VII.2026 | 5 rodin populárních signálů (trend, oscilátor, svíčky, objem, kalendář) na SPY atd., 5 bps/noha: 4 z 6 **vyvráceno**, trend a momentum „nerozhodnuto“, nic podpořeno. Kalendářní „Sell-in-May“ Sharpe-rozdíl [−0,618; 0,000]. | abstrakt + úvod + tabulka bran | – | Obecná prevence proti ověřování populárních pravidel; nic nového pro nás. |
| 15 | Memon & Tahir: *2026 US–Israel–Iran conflict* ([Risks 14(12):287](https://doi.org/10.3390/risks14120287)); Bhatti & Umer ([Research Square rs-11801169](https://doi.org/10.21203/rs.3.rs-11801169/v1)); Zenodo 20268070 (ropa) | V–XII.2026 | Válka od 28. 2. 2026 (zavření Hormuzu). **Ropa 71,23 → 111,54 USD (+57 %) 2. 3.–2. 4. 2026, zlato 5 294 → 4 651 USD**, 2Y výnos 3,49 → 3,80 %. Americké indexy se zotavily nejvíc (Amerika „obnovila podstatnou část“ počáteční ztráty), KOSPI −18,8 % za 5 dní, poločas šoků vol FTSE 3,5 dne vs. KOSPI 41,5 dne. | abstrakty | Nucení prodejci / panika; ale N = 4–5 událostí | **Žádné obchodní pravidlo.** Užitečné jen pro riziko: gapy přes víkend, ropa/zlato 2026 velmi volatilní (zlato −12 % za měsíc!). |

Nezařazeno do tabulky, ale užitečné: *Knox/Wright „Kalshi and the Rise of Macro Markets“* ([FEDS 2026-010](https://doi.org/10.17016/feds.2026.010)) – predikční trhy jako real-time konsenzus pro CPI/Fed (potenciální zdarma-data pro „překvapení“; nečteno).

## 4. Testovatelní kandidáti (1–3)
**Všichni jsou upozornění: nejde o druhou nezávislou strategii, ale o doplněk k S14f.** Pokud Duy chce nezávislou strategii z tohoto tématu, **nemám co doporučit**; ať se hledá jinde (viz sousední soubory knihovny).

### K1 – VIX/VIX3M filtr velikosti pro S14f (nejlepší)
- Pravidlo: když VIX / VIX3M ≥ 1,0 (křivka v backwardaci) na zavření předchozího dne, S14f handluje 50 % velikosti (nebo vůbec ne). Jinak 100 %. **Parametry: 1–2** (práh 1,0 přirozený, bez ladění; podíl 0,5).
- Zdroj peněz: ne nový zisk, jen ochrana (odměna za riziko; v backwardaci jsou vyšší skoky).
- Důkaz: Panchal 2026 (VIX contango filtr nejlepší z 525, Sharpe 0,94 OOS, ale bez nadvýnosu proti benchmarku); Akula (vol targeting = nižší vol, ne alfa). Očekávání: **ODHAD** menší propady, podobný Sharpe.
- Data (ověřeno 22. 12. 2026, HTTP 200): CBOE [VIX_History.csv](https://cdn.cboe.com/api/global/us_indices/daily_prices/VIX_History.csv), [VIX3M_History.csv](https://cdn.cboe.com/api/global/us_indices/daily_prices/VIX3M_History.csv) (od 18. 9. 2009), FRED `VIXCLS`.
- Test: denní P&L S14f 2009–2026 rozdělit podle signálu (předchozí zavření, žádný look-ahead); porovnat Sharpe, max DD, podíl ztrátových měsíců a **počet dní filtru**; předregistrovat, N = 2 varianty; deflated Sharpe. Úspěch: DD ↓ ≥ 20 % bez poklesu Sharpe > 0,1 v obou polovinách vzorku.

### K2 – GEX z SqueezeMetrics jako předpověď rozsahu dne pro S14f
- Pravidlo: percentil GEX za 252 dní (hodnota z předchozího dne). Hypotéza z Mathurawale: nízký/negativní GEX → větší dnešní rozsah → S14f by měl mít lepší výsledek; vysoký GEX → malé pohyby → pásmo šumu neprorazí. Test: S14f Sharpe po terciích GEX. **1 parametr** (hranice percentilu).
- Zdroj peněz: nucení účastníci (dealeři zajišťují gamma) – ale Cha 2026 ukazuje, že GEX nepřidává nad trend; zůstává jen jako filtr dne.
- Data: [DIX.csv](https://squeezemetrics.com/monitor/static/DIX.csv) (sloupce date, price, dix, gex; **2011-05-02 až 2026-12-21**, ověřeno). Pozor: GEX je z opcí na S&P 500, my obchodujeme US100; nutno ověřit, kdy se hodnota zveřejňuje (look-ahead) – **proto zpoždění 1 den**.
- Riziko: úroveň GEX může být jen jiný zápis VIX (podle Mathurawale se vysvětlení sdílí). Kontrola: porovnat s prostým ATR/VIX filtrem; jen když GEX přidá nad VIX, má smysl.

### K3 – Fade po extrémním propadu s VIX > 30 (nízká priorita)
- Pravidlo z dřívějšího souboru T5 (navrženo námi, ne ze studie 2026): denní propad ≤ −2σ a VIX > 25 → long na zavření, držet 1–5 dní.
- Důkaz 2026: jen Fazio & Spohn (Preprints.org 2602.1048): VIX > 45 je kontrariánský signál, ale na **3 měsíce / 1 rok** a málo událostí; pro 6měsíční challenge nepoužitelné. Žádná nová 2026 studie s denním OOS na indexech jsem nenašel.
- Doporučení: jen hodinový hrubý test (počet událostí NQ 2010–2026, hrubý zisk vs. náklady). Pokud hrubý zisk < 3× spread, zahodit.

## 5. Zahozené (jedna věta proč)
- Variance Risk Premium NIFTY / Where is VRP earned NIFTY ([SSRN 7733420, 7795684]) – indické opce, ne CFD.
- Restoring Predictability: VRP for Overnight Returns ([J. Forecasting, for.70237]) – předpověď měsíčního výnosu (mean-variance investor), ne obchodovatelné pravidlo; abstrakt bez nákladů.
- The Equity Premium across VIX States ([SSRN 7787599]) – měsíční rozklad prémie (teorie), nic obchodovatelného.
- VRP compression ([SSRN 7124759]) – ETF covered call; opce, nejsou na FTMO.
- VRP across markets: crash-conditional, not harvestable carry ([SSRN 7046559]) – bez abstraktu, nedostupný (SSRN 403); podle názvu potvrzuje #3.
- Harvesting VRP: Learning-to-Rank ([arXiv 2608.24786]) – SPX 0DTE put-selling, Sharpe 4–6 (nereálné, opce, žádné CFD).
- Containing 0DTE tail risk ([Zenodo 24942066]) – opce na QQQ/SPX, parametry zatajeny („exact parameters withheld“).
- Sizing the risk: Kelly+VIX put-writing ([Knowl.-Based Syst.]) – opce; CFD na FTMO nemá.
- Dispersion/implied correlation (Akula; [SSRN 6413578]) – nelze přes CFD; prémie po 2020 nulová.
- Variance-/Volatility ML papers (SSRN 6570380, 6813778) – bez ověřitelných čísel / „ML volatility premium“, abstrakty bez OOS po nákladech.
- Time-varying macro announcement risk (J. Econometrics) – crude oil, ne index; modelový článek.
- Asymmetric S&P 500 reactions to CPI (Appl. Econ. Letters) – event study CAR s konstantním průměrem, zahrnuje den 0 (nelze obchodovat předem), 2021–2025 jediná éra.
- Non-spanning scheduled event risk (arXiv 2606.12872) – cenotvorba opcí kolem FOMC/CPI/NFP, ne obchodní pravidlo.
- Liquidity withdrawal before announcements (Econ. Letters) – spready ES se rozšíří o 5,3 % posledních 10 s: jen varování pro vstupní příkazy kolem zpráv.
- Transmission of US employment surprises to implied vol (Finance Res. Open) – IV v zahraničí klesá o 1,2–1,8 % v den zprávy, mikro efekt, ne obchod.
- Stocks' macro announcement incremental info and intraday momentum (IREF 105679) – akcie jednotlivě (pravděpodobně Čína, makro „high-level meeting“), ne index CFD.
- Earnings Price Discovery Outside Regular Hours (arXiv 2611.39750) – 29 907 zpráv, after-hours podíl odezvy 0,42 beze změny za 10 let (trend n.s.): nic se nezměnilo, žádný nový okraj.
- PEAD (Brazílie, Čína, Nordics, Technology 2023–25, SEC T+1) – jednotlivé akcie/jiné trhy; PEAD v indexu neexistuje.
- Pre-earnings premium Švédsko, Overreaction to accruals – jednotlivé akcie.
- Predicting stock price on earnings days (multi-modal DL, arXiv 2605.25894) – ML na akcie.
- Geopolitical shocks (Indie, GCC, ASEAN, Uzbekistán, Vietnam, Amman, ~20 článků) – jiné trhy, event studies bez pravidla.
- Impact of Trump tariffs on market efficiency (arXiv 2602.00548) – Hurst/MFDFA popis, žádný signál.
- Tariff announcement event studies (ASEAN, LQ45, GARCH 2025) – popisné; cesta k pravidlu nejasná.
- Predictive Signals from VIX Spikes (Preprints 2602.1048) – 3M/1R horizont, málo událostí; viz K3.
- Predictive content of VVIX for VIX (thesis Pisa) – diplomka, bez OOS po nákladech.
- Early Birds Get the Vol ([SSRN 6212458]) – VVIX v 10:00 předpovídá výnosy VIX produktů (Sharpe > 2 – tvrdí); na CFD nejsou VIX futures/ETP; **ověřit, zda FTMO nabízí VIX CFD** (z paměti ne; nezjištěno).
- Time-Series Momentum in the ETF Era / Rethinking TSMOM (Zakamulin) – denní trend už neprošel.
- Drawdown Protection: vol targeting vs 200DMA ([SSRN 7564983]) – SPY drž; Sharpe 6,28 %/6,12 % ročně, žádná alfa.
- True Cost of Volatility Targeting (SSRN 7600220) – VVIX-podmíněné VT se po resamplingu neliší od nuly.
- Persistent Latent States… regime detection fails ([SSRN 6864738]) – podporuje naše zamítnutí HMM (Sharpe −0,344, t = −7,6); jen potvrzení.
- Residual Mean Reversion Avellaneda–Lee 2017–2026 (Zenodo) – akciová statarb, ne CFD.
- End-of-Day Reversal 2019+ (SSRN 7682698), Overnight Returns & Intraday Reversals (thesis Turku) – jednotlivé akcie, průřez.
- Overnight vs Daytime Sector ETFs (Risks 14(4):84) – reverzní strategie vyhrávají před náklady a po 1–2 bps nákladech výrazně slábnou; CFD overnight = swap (nezměřen).
- When "overnight" is not simultaneous (Borsa Istanbul Rev.) – předpověď otevíracích gapů 24 indexů, zisk jen pro vybrané trhy, žádné náklady/pravidla.
- Intraday spillovers → NQ ranges (Finance Res. Open 100192) – ML předpověď rozsahu 9:30–11:00 (HAR-X, LSTM); jen rozsah, ne směr; možný vstup pro K2-like filtr, nečteno.
- Opening range / ICT / AMD / order block / VWAP-return studie (Zenodo/SSRN, NQ/ES) – nulové nebo slabé; anchored-VWAP efekt se zmenšil z +4,4 na +1,3 p.b. (Zenodo 23679031).
- Sixteen Years of NQ Against Chance (Zenodo 23224047) – po nákladech −0,093 R, hrubý okraj nula; potvrzuje #7.
- Volume-conditioned price impact NQ; One-Minute Edge: Nasdaq futures lead QQQ ([SSRN 7217599]) – mikrostruktura/HFT, na CFD nedosažitelné (latence, spread).
- Can AAII beat the market? E-mini S&P (IREF 105688) – kontrariánský sentiment: kladné čisté zisky při extrémech, ale **žádná strategie nepřekonala Sharpe pasivního long futures**; málo obchodů (týdenní data).
- Options traders, short-term reversals (JBF) – jednotlivé akcie.
- Volatility Disagreement in the Options Market (NBER w35500), Tail risk and asset prices (RoF), Tail Risk Premium in Index Options ([SSRN 7771784]) – opční prémie/faktory z SPX opcí; TRF signál snižuje DD, ale vyžaduje opční data (placená).
- Realized drift and equity premium (FRL 110284) – měsíční předpověď prémie; ne pro swing 1–5 dní.
- Equity risk premium predictability (Bayes, climate, eco incidents) – měsíční/roční, nepoužitelné.
- Faster, Wider, More Fragile? (Zenodo 23933409) – šíření šoků mezi akciemi; popis.
- Kalshi/macro markets krypto vol (arXiv 2604.01431) – krypto vol, ne index.
- Prop firem: *Headline Evaluation Fees vs. Expected Cost to First Payout* (Zenodo 25295629) – 163 firem; medián poplatku 300 USD vs. očekávaných 608 USD (abstrakt useknutý); zajímavé pro ekonomiku, ale ne pro tuto práci.

## 6. Otevřené otázky
1. **Co dělá S14f na US100 od září 2025 do prosince 2026?** (replikace #1: SPY −8,1 %, Sharpe −0,46). Nejlevnější a nejdůležitější další krok; potřebujeme poctivé OOS číslo pro tohle okno a pro 0DTE éru, včetně rozdělení pro dny FOMC/CPI/NFP.
2. Je pokles od 2024–2025 u SPY i u NQ stejný? Autoři (#2) nabízejí 0DTE jako vysvětlení, ale je to hypotéza; test: S14f výsledek před/po 1. 5. 2022 (středeční 0DTE na SPX, [Z PAMĚTI], ověřit datum) a podle podílu 0DTE.
3. Má FTMO **VIX / VOLX CFD**? Nezjištěno (web FTMO je z tohoto prostředí blokován). Bez toho jsou „Early Birds“ a další VIX-produktové studie nepoužitelné; s ním by se dala prověřit krátkodobá kalendářní chyba, ale -99% den by nás zabil, takže jen malé pozice.
4. Přidává GEX něco nad VIX? (K2). A jde o S&P 500 GEX pro Nasdaq – korelace jemně ověřit.
5. Zda je „konzistence“ S14f (37 % ztrátových měsíců) lepší s overlay K1 – nebo jen zmenšíme zisk a ztráta zůstane.
6. Kalshi (FEDS 2026-010) jako zdarma kalendář „překvapení“ pro CPI/NFP: přečíst celé, ověřit, zda jsou historická data zdarma (není ověřeno).
7. Čísla z #1–#2 jsou jen z abstraktů; **žádné z nich jsem nepřepočítal**. Než na ně Duy začne stavět rozhodnutí, ať někdo (nebo skript) zopakuje výpočet na našich datech.

## 7. Poznámka k zápisu
Tento soubor je výstup úkolu; nic jiného v repu jsem nezměnil, nic necommitoval. Do `docs/POSTUP.md` zápis nepřidávám (zadání: neupravovat jiné soubory).

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/Volatilita|Volatilita]] · [[Mapa/Pojmy/Zprávy a události|Zprávy a události]] · [[Mapa/Pojmy/Gamma a dealeři|Gamma a dealeři]]
- **Zmiňuje:** [[docs/POSTUP|Postup: co jsme udělali a jak jsme k tomu došli]]
- **Zmiňuje ji:** [[knihovna/vyzkum/2026-12-22-doplnek-volatilita|Doplněk k S14f – téma VOLATILITA (krátká gamma, expirace, VRP) –…]]
<!-- /souvisi -->
