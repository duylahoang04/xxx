# Rok 2026: FX majory, zlato, ropa – studie a anomálie (22. 12. 2026)

Metoda: OpenAlex API (filtr publication_year:2026, ~40 dotazů: FX intraday, fixing, momentum, carry, order flow, zlato, ropa, EIA, seasonality, prop firmy…), arXiv (export API byl nespolehlivý, stahoval jsem PDF přes arxiv.org/pdf), WebSearch. Prohlédnuto cca 300 titulů, vážně posouzeno ~65 kandidátů. **Poctivé omezení:** SSRN odpovídá 403 (neobcházel jsem) a OpenAlex u SSRN nemá abstrakt, takže u SSRN prací znám jen název/autora. Ty jsou označeny „jen název“ a nemají žádná čísla.

## 1) Závěr pro Duye (5 vět)
1. Rok 2026 nepřinesl žádnou ověřenou FX/zlato/ropa strategii, kterou bychom po nákladech CFD na FTMO mohli rovnou nasadit; většina FX prací je buď měsíční long/short (swapy FTMO nás zabíjejí), nebo jen predikce bez nákladů.
2. Nejdůležitější je teoretická studie Bouchaud a kol. (arXiv 2607.01550): rychlý trend na „malém ticku“ (akciové indexy a FX) po roce 2008 zmizel, na „velkém ticku“ (většina komodit) žije dál. To vysvětluje, proč nám neprošel denní trend na FX a varuje nás, že trend na FX se vracet nebude.
3. Nejslibnější nezávislá myšlenka je pomalá kalendářní sezónnost (ReSolve, arXiv 2611.15657): net Sharpe 0,62 napříč futures a korelace <0,05 k trendu/carry/skewness, ale v ní je zlato/FX jen část a rychlé varianty (den v týdnu/měsíci) po nákladech prodělávají.
4. Krátkodobá FX predikce z order bookem (Petrova a kol., IJF 2026) vychází „skoro nepředvídatelná“ (efektivní trh); intradenní FX momentum a fixing patří profesionálům s nulovými náklady, ne CFD se spreadem.
5. Doporučení: nehonit FX; druhou strategii hledat spíš v pomalé sezónnosti/ropě kolem EIA zpráv (jen jako test) a nejdřív zjistit skutečný spread FTMO ve Free Trialu – veřejně se ho ověřit nepodařilo.

## 2) Tabulka studií (seřazeno podle užitečnosti pro nás)
Čtení: CELÉ = přečteno ve velké části PDF (abstrakt, tabulky, diskuse, závěr); ČÁSTI = vybrané sekce; ABSTRAKT; NÁZEV = jen název (SSRN 403).

| # | Studie (odkaz) | Měsíc 2026 | Co zjistili / čísla | Čtení | Zdroj peněz | Pro nás |
|---|---|---|---|---|---|---|
| 1 | Kurth, Eisler, Rej, Bouchaud: *Is Trend Still Your Friend?* arXiv 2607.01550 | 7/2026 | ~100 futures 1995–2025. Sharpe trendu EWM-5: 0,84 (1995–2009) → 0,12 (2009–2025); EWM-50: 0,70 → 0,40 (tab. 1). Malý tick: Sharpe ~0,8 → ~0; velký tick: 1,4 → 1,0–1,2. Trend zmizel u akciových indexů a FX, u komodit a dluhopisů zůstal. Měřeno bez exekučních nákladů (zero-lag) | ČÁSTI (abstrakt, §3, §5, závěr, seznam kontraktů) | „Chyba lidí“/dopad CTA obchodů; mechanismus: market makeři ustupují před předvídatelným tokem | Vysvětluje náš neúspěch trendu na FX/indexech; naznačuje, že komodity (zlato GOLD0, ropa WTI/Brent v jejich vzorku) trend drží. Pozor: jejich kontrakty jsou futures, ne CFD, a jejich Sharpe je před poplatky |
| 2 | Butler, Butler, Zawadzki (ReSolve): *Global Seasonality Factor Investing* arXiv 2611.15657 | 11/2026 | Futures 1995–6/2026, walk-forward, po slippage a komisi. Den v týdnu: gross Sharpe ~0,50, net ~−4,0; den v měsíci: 0,75 → net ~−0,50; den v čtvrtletí net ≈ 0; ensemble pomalých faktorů gross 0,85, net 0,62, korelace <0,05 k carry/momentum/skewness; přidání zvedne net Sharpe portfolia 0,80 → 1,04 | ČÁSTI (abstrakt, §3.6, závěr, tabulky) | Částečně chyba lidí/kalendářní toky (spekulace; rationale v textu neověřen celý) | Jediná práce s „nulovou korelací“ k jiným faktorům, ale sektor FX/zlato/ropa samostatně nevyčíslen; slabé pro 1 účet CFD (swapy, drift mezi roll daty). Nutno replikovat |
| 3 | Antolín-Díaz, Cenedese, Han: *U.S. Interest Rate Surprises and Currency Returns*, Rev. Financial Studies hhag109 | 12/2026 | Měny citlivější na překvapení Fedu mají vyšší výnos; long-short podle expozice má vysoké průměrné výnosy zvlášť ve dny FOMC, významné i po kontrole rizikových faktorů. Čísla nemám (jen abstrakt) | ABSTRAKT | Odměna za riziko (měnové riziko politiky Fedu) | FOMC-denní FX efekt je testovatelný na majorech, ale potřebuje překvapení z futures na sazby (data zdarma?) a je to cross-sectional |
| 4 | Petrova, Vilhelmsson, Nordén: *Cross-currency predictability in forex… limit order book*, Int. J. Forecasting 2026 (10.1016/j.ijforecast.2025.12.007) | 1/2026 | Horizont 1 min–1 h, více párů: obecně nízká predikovatelnost, podporuje efektivní trh; jen order flow má krátkou, přechodnou sílu | ABSTRAKT | – (negativní výsledek) | Odrazuje od intradenní FX predikce; data LOB nemáme |
| 5 | Izadyar: *AI and Exchange Rate Predictability* arXiv 2608.00761 | 8/2026 | G10, měsíční, ChatGPT/DeepSeek čtou makro zprávy; long/short podle „síly fundamentů“: Sharpe >0,7, alfa 74 % výnosu po kontrole dolaru, carry, momentum, value. Tvrdí, že obrat je mírný, náklady neměřeny | ČÁSTI (abstrakt, popis dat/strategie) | Chyba lidí (pomalé zpracování makro dat) | Měsíční drženi = swapy FTMO; nevěrohodné bez nákladů a s rizikem look-ahead (autor testuje). Spíš poznámka |
| 6 | Xu, Kozhan, Taylor: *Prospect Theory and Currency Returns*, J. Financial & Quantitative Analysis 11/2026 (10.1017/s0022109026103469) | 11/2026 | Long-short podle prospect-theory hodnoty ≈ 5 % ročně, silnější při omezené arbitráži; fondy jdou proti | ABSTRAKT | Chyba lidí (investoři) | Měsíční cross-section, 5 % p.a. před náklady → pro 100k CFD slabé |
| 7 | Filippou, Rapach, Taylor: *Economic Fundamentals and Short-Run Exchange Rate Prediction: ML*, JFQA 11/2026 | 11/2026 | Fundamenty předpovídají lépe při vysoké FX volatilitě („flight to fundamentals“), „podstatná ekonomická hodnota“ (čísla nemám) | ABSTRAKT | Odměna za riziko | Mohlo by být filtrem režimu; složité (mnoho parametrů) |
| 8 | Petric, Schadner: *Option-implied Hurst exponent for FX timing*, Finance Research Letters 8/2026 (10.1016/j.frl.2026.110641) | 8/2026 | Devět majorů, týdenní vahy; snižuje volatilitu, max drawdown, VaR u všech měn; přežije náklady týdenně. Bez parametrů | ABSTRAKT | Risk management (ne alfa) | Zajímavé jako riziková vrstva, ale potřebuje opční data (placená) |
| 9 | Miao, Yang: *Intraday Liquidity in Crude Oil Futures: News Impacts*, J. Futures Markets 4/2026 (10.1002/fut.70106) | 4/2026 | EIA zásoby významně hýbou intradenními výnosy WTI/Brent/INE a méně likviditou; WTI je zdrojem likvidity | ABSTRAKT | Informační (veřejná zpráva) | Podklad pro test „EIA středa 16:30 SEČ“ na USOIL; čísla nemám |
| 10 | Mahadzva (SSRN 7435081, 7430758, 7430998) – série „Deflated Alpha“ o ORB/ICT/retailových pravidlech na G10 FX | 2026 | NÁZEV: tituly (Momentum Mirage, Smart Money or Costly Folklore) naznačují null výsledky po deflated Sharpe | NÁZEV | – | Pravděpodobně potvrzuje, že retailová FX pravidla nefungují; stáhnout, až bude přístupné |
| 11 | Lim: *Testing Common Forex Trading Strategies: A Null Result* SSRN 6871118 | 2026 | NÁZEV: nulový výsledek | NÁZEV | – | viz výše |
| 12 | Seeck: *Intraday Momentum in Spot FX and Currency Futures… Cost Barrier to Retail Exploitability* SSRN 7008318 | 2026 | NÁZEV: už název říká, že nákladová bariéra pro retail existuje | NÁZEV | Informovaný tok/hedging (z literatury k intraday momentu v FX) | Nejrelevantnější téma, ale nepřístupné; ověřit přes autora |
| 13 | Fanelli, Fontana, Rotondi: *HMM statistical arbitrage in crude oil futures (Brent, WTI, Shanghai)*, J. Banking & Finance 4/2026 (10.1016/j.jbankfin.2026.107714) | 4/2026 | Statarb se Šanghajskou ropou ziskový i při konzervativních nákladech; čísla nemám | ABSTRAKT | Odměna za poskytování likvidity/arbitráž | Šanghajský kontrakt na FTMO není; Brent–WTI spread jako dva CFD = dvojité spready |
| 14 | Melvin, Mergner, Ryzhenkov: *FX Trading During World Cup Events*, JMCB 7/2026 | 7/2026 | Klienti přesouvají obchody na London 4pm fix („trade-shifting“) | ABSTRAKT | Nucený účastník (benchmarkový tok) | Potvrzuje, že fix je tok klientů; viz Krohn a kol. níže |
| 15 | Iwanaga: *State-dependent cross-momentum in currency markets*, Applied Economics Letters 8/2026 | 8/2026 | Akciové výnosy zemí předpovídají měnu; efekt jen při vysoké disperzi a silném dolaru; OOS | ABSTRAKT | Chyba lidí | Cross-section; ne CFD-friendly |

Kontext mimo 2026 (jen z vyhledávání, ne do tabulky podle pravidla): Krohn, Mueller, Whelan *Foreign Exchange Fixings and Returns Around the Clock*, Journal of Finance 2024 (abstrakt viz Bank of Canada WP 2021-48, https://www.bankofcanada.ca/2021/10/staff-working-paper-2021-48/): dolar posiluje před fixy a po nich slábne (W-vzor), příčina nerovnováha objednávek a hedging dealerů. [Z VYHLEDÁNÍ; nečteno celé] Tohle je pro nás pravděpodobně správný mechanismus „nuceného účastníka“, ale okno kolem 16:00 Londýn je několik minut a spread CFD ho sežere (ODHAD).

## 3) Kandidáti k testu (max 3)
**K1 – ropa kolem EIA zásob (USOIL, testovací hypotéza)**
- Pravidlo (≤3 parametry): středa v čase zveřejnění EIA (obvykle 16:30 SEČ [Z PAMĚTI]); zjisti směr prvních 5 min po zprávě; vstup v 5. minutě ve směru, výstup po N minutách nebo na konci seance; stop = násobek ATR.
- Zdroj peněz: nucení/pomalejší účastníci reagují na veřejnou zprávu; slábne po publikaci (McLean & Pontiff).
- Data: 1min–5min USOIL/WTI CFD nebo futures (zdarma?), kalendář EIA 2018–2026, spread FTMO ze Free Trialu. Metrika: Sharpe po nákladech, korelace ke S14f.
- Riziko: ODHAD – je jen ~50 obchodů ročně; deflated Sharpe bude velmi přísný.

**K2 – pomalá kalendářní sezónnost jako druhá nezávislá noha (zlato, ropa, indexy, FX)**
- Pravidlo: sezónnost „den roku“/„den ve čtvrtletí“ s pomalou rotací, vol-targeting; 1–3 parametry (okno, zpoždění, rozsah).
- Zdroj peněz: opakující se toky/rebalancing, rizikové (ReSolve to jen naznačuje, nedokazuje); korelace <0,05 k trendu a carry.
- Data: denní zlato, ropa, FX 1995–2026 (free: Stooq/yfinance/FRED). Náklady: swap FTMO u držení přes noc – nutno spočítat; slabé místo je high turnover.
- Riziko: net Sharpe 0,62 je u diverzifikovaného ensemblu 60+ trhů; na 3–5 CFD bude výrazně horší (ODHAD).

**K3 – FOMC-denní FX (USD proti ostatním majorům)**
- Pravidlo: směr podle překvapení (změna 2letého futures kolem 14:00 ET), vstup po 5 min, držet do konce dne; ≤3 parametry.
- Zdroj peněz: odměna za riziko měn citlivých na Fed (RFS 2026). Test na 8 FOMC ročně = málo dat; jen jako doplněk.
- Data: FF futures/2Y yield 1min (placené?) – alternativa denní změna 2Y z FRED (zdarma, hrubé).

## 4) Zahozené (jednou větou)
- Intradenní FX momentum/ORB/fixing (Seeck, Mahadzva, Lim, Osler–Turnbull *Dealer misconduct at the fix* JBF 1/2026): bez čísel, nákladová bariéra retailu; fixing okno příliš krátké pro CFD spread.
- Kodeih a kol. *USD/CAD news signals* (arXiv 2609.32773): jen přesnost směru (vyvážená přesnost 0,63–0,72), bez nákladů a bez obchodování.
- *A hybrid / intraday ML ensemble FX* (Orion 42-1-798, Gaona a kol. Frontiers 2026, Jukl–Lánský Metrics 2026): ML s mnoha parametry, slabé ověření; Jukl–Lánský je next-day s nákladovými omezeními, ale bez čísel v abstraktu.
- Pollok & Robik (arXiv 2607.00475): LSTM/transformer portfolio, hluboké učení – složitost nad naši laťku.
- Lou, Polk, Skouras *Day destroys the night* (FMG DP961): akcie/ETF, ne FX/zlato.
- Fan a kol. *Rethinking currency factors* (JIMF 2026): Bayesovská MV optimalizace faktorů; měsíční, DeMiguel říká, že optimalizace nepřidá.
- Luo a kol. *Basis momentum* (JFM 2026): čínské komodity.
- Salotra OSF 9wpa6, Macharia OSF v82cx: jen předregistrace (bez výsledků); Macharia testuje FX momentum po nákladech na 13 párech 2008–2025 – sledovat, až vyjdou výsledky.
- Cross-sectional currency momentum and order flow (Sakemoto, Suda SSRN 6618279), Mahadzva dále: bez abstraktu.
- Prop-firm práce (SSRN 7445798, 7178078, 7453580…): ne strategie; vhodné jinému agentovi (risk/challenge).
- Zenodo/GitHub „AI engine“ dokumenty (EURUSD macro regime, DpthLab…): neověřené, bez recenze, marketingové.
- Tokenizované zlato, krypto, CBDC, mnoho měnových ekonomických prací (FX intervence Japonska, ECB-krypto apod.): mimo téma.

## 5) Otevřené otázky
1. **Spread FTMO:** veřejně neověřeno. Stránka https://ftmo.oanda.com/simulated-assets/ ukazuje „live spreads“, ale čísla se načítají dynamicky; FAQ o specifikacích (upraveno 12. 10. 2026) o spreadu mlčí a říká jen, že se na pozice přes noc účtuje swap. Tvé odhady (FX 0,1–0,3 pipu, zlato ~42 ¢) jsou **ODHAD**, nutno změřit ve Free Trialu (MT5 specifikace symbolu + zaznamenání spreadu po hodinách).
2. Je tick-size dichotomie z Bouchaudovy práce platná i pro CFD cena? CFD se obchoduje z feedu OANDA/FTMO; mechanismus futures LOB tam nemusí platit.
3. Zlato/ropa: v jejich vzorku nejsou rozepsané sektorové Sharpe; potřebujeme tabulku pro GOLD0/WTICRUDE0 (appendix, nedočten).
4. Chybějící přístup k SSRN abstraktům: požádat Duye o ruční vložení abstraktů u Seeck 7008318, Mahadzva 7435081, Sakemoto–Suda 6618279, Kelly *Gold and Silver Shine During the Day* 5976178.
5. Gold overnight/denní asymetrie (Blose a kol. 2014/2018, znaménko se mění podle vzorku [z vyhledávání]) – ověřit na 2020–2026 vlastními daty, pokud bude čas.
6. Korelace k Nasdaqu: nikde v těchto studiích není spočítána pro konkrétní návrhy; musí se změřit u K1–K3 na našich datech.

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/S28|S28]]
- **Témata:** [[Mapa/Pojmy/Zlato|Zlato]] · [[Mapa/Pojmy/Momentum|Momentum]] · [[Mapa/Pojmy/Zprávy a události|Zprávy a události]]
<!-- /souvisi -->
