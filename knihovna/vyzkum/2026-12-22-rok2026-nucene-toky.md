# Rok 2026: nucené toky a rizikové prémie – zdroje DRUHÉ nezávislé strategie

Datum: 22. 12. 2026. Zpracoval: quant researcher (agent B). Téma: rebalancing, pákové ETF, indexové změny, CTA/vol-targeting, opční expirace, FOMC/ECB, makro zprávy, overnight vs intraday, sezónnost, FX fixingy, zlato, ropa.
Metoda: arXiv (kategorie q-fin.* za celý rok 2026 = 1 766 prací stažených a prohledaných klíčovými slovy, plus dotazy po měsících/tématech), OpenAlex (obor Economics/Finance, rok 2026, ~35 dotazů), PDF přečtená z volných zdrojů. SSRN stránky vrací 403 → neobcházeno, u těchto prací mám jen titul (označeno „jen titul“). Prohledáno ~150 titulů, ~65 z nich posouzeno podrobněji (abstrakt), 4 práce čteny po částech.

## 1) Závěr pro Duye (5 vět)

1. Za rok 2026 jsem nenašel žádnou studii, která by dala hotovou druhou strategii s čísly po nákladech CFD; poctivě: nejlepší nález je spíš „co nezkoušet“.
2. Nejcennější je předregistrovaný audit z listopadu 2026 (Zenodo, jeden autor, není recenzovaný): zkusil dealer-gamma, pre-announcement drift, FX fixingy (WM/Reuters, Tokyo), měsíční rebalancing a post-zprávový drift na ES a 6E/6J – nic nepřežilo náklady (hrubý zisk 1–3 bp na obchod vs. náklady stejné řádové velikosti).
3. Jediný „nucený tok“, který drží i v nové práci Fedu (Knox a Vissing-Jørgensen, FEDS 2026-023), je drift před FOMC, ale po roce 2011 zbyl jen ~20 bp za noc před zasedáním (8× ročně ≈ 1,6 %/rok hrubě) – na challenge málo, jen jako doplněk.
4. Pomalý trend na zlatě/ropě (velké tick = „přežívající“ trh podle práce 2607.01550) a řízení velikosti S14f podle dealer-gamma (norská diplomka: vysoká gamma → nižší volatilita příštího dne) jsou jediné dva testovatelné směry; oba jsou slabé a vyžadují naše data.
5. Doporučení: nehledat druhou strategii v dalších kalendářních efektech; testovat max. 2 věci (viz oddíl 3) a hlavní práci věnovat provedení a riziku S14f.

## 2) Tabulka studií (seřazeno od nejužitečnější)

| # | Zdroj / odkaz | Měsíc 2026 | Co zjistili + čísla | Hloubka čtení | Zdroj peněz (kdo je na druhé straně) | Pro nás |
|---|---|---|---|---|---|---|
| 1 | Flores Rangel, *Empirical Audit of Intraday Signals and 0DTE Options on SPY*, Zenodo 10.5281/zenodo.25365798 (PDF zenodo.org/records/25365799) – preprint, nerecenzováno | 12 (testy 24.–25. 11.) | Předregistrace (hash), zapečetěný OOS 2022–2024, 1min Databento, Bonferroni. Dealer-gamma posledních 30 min na ES: nejlepší varianta t 0,53 (stres), 123 obchodů, 3 z 6 variant záporné. Pre-announcement drift (Hu, Pan, Wang, Zhu, NBER w25817) bez FOMC: 4,08 bp, t 0,61, n=72. FX fixingy 6E/6J (Krohn, Mueller, Whelan): hrubé t −0,73 až +1,76, čisté záporné ve všech 4. Měsíční rebalancing na WM/Reuters: −1,52 bp (t −0,53) a +1,66 bp (t 0,37). Post-CPI/NFP/FOMC drift: +1,48 bp, t 0,45. Poslední půlhodina (Gao): t −0,03. Overnight držení: t 1,31 = beta. | Celé PDF (739 řádků), tabulky ověřeny | Všechny hypotézy = chyba lidí/nucený tok, ale po zveřejnění zmizely nebo jsou menší než náklady | **Silný negativní důkaz: vyřazuje FX fixingy, měsíční rebalancing, opex-gamma na poslední půlhodinu, post-zprávový drift na FX.** Slabina: jediný autor, ne ES/NQ CFD, USA futures. |
| 2 | Knox & Vissing-Jørgensen, *The Effect of the Federal Reserve on the Stock Market*, FEDS 2026-023, https://www.federalreserve.gov/econres/feds/files/2026023pap.pdf | 05 | Přehled. Pre-FOMC drift (Lucca & Moench 2015): 49 bp za 24 h před oznámením v 1994–03/2011 (~4 %/rok, ~80 % ročního excess výnosu). Po 04/2011–2023: slabší, „~20 bp za noc před“ zasedáním. Cyklus FOMC (sudé týdny +12 bp/den) v 2017–2021 obrácený. Opční premie za FOMC dny jen ~1–2 bp. | Čteny kapitoly 5–6 (řádky 570–840) | Částečně odměna za riziko (nejistota), spíš dobrá zpráva o premii; autoři: „převážně není risk premium“ → riziko slábnutí | Nejlepší nezávislé shrnutí; drift existuje, ale malý a 8×/rok. Kandidát K1. |
| 3 | Sejersted & Rørtveit, *Dealer Gamma Exposure and Intraday Volatility in the S&P 500* (diplomka, NVA) https://hdl.handle.net/11250/5601662 | 01 | Včerejší GEX predikuje nižší volatilitu zítřka; krátká gamma zesiluje volatilitu 5–8× víc než dlouhá tlumí; stabilní přes 0DTE expanzi 2022. Čísla výnosů žádná. | Jen abstrakt (PDF nečten) | Nucený účastník (dealeři zajišťují) – ale týká se volatility, ne směru | Ne zdroj zisku; **možný filtr/velikost pozice pro S14f** (K2). Data GEX nejsou zdarma → ODHAD ceny nutno ověřit. |
| 4 | Butler a kol., *Is Trend Still Your Friend?* arXiv 2607.01550 | 07 | ~100 futures 1995–2025: Sharpe rychlého trendu 0,84 (1995–2009) → 0,12 (2009–2025); pomalý (τ=50) 0,70 → 0,40. Rozdíl vysvětluje volatilitou-normalizovaná velikost ticku: malý tick (indexy, FX) ~0 Sharpe po zlomu, velký tick (komodity, dluhopisy) Sharpe 1,0–1,2 u portfolia. | Části (kap. 3, 5, Fig. 11), řádky 265–290, 918–940 | Chyba lidí/CTA feedback; samy říkají, že kapacita nevysvětluje | Potvrzuje, proč denní trend na indexech/FX nešel. Naznačuje pomalý trend na komoditách (zlato, ropa) – K3. Čísla jsou HRUBÁ portfolia ~100 trhů, ne 2 trhy. |
| 5 | Butler a kol., *Global Seasonality Factor Investing*, arXiv 2611.15657 | 11 | Rychlé sezónní vzory (den v týdnu/měsíci) po nákladech záporné (net Sharpe ≈ −0,50). Pomalé (den v roce) net Sharpe 0,39 (hrubé 0,64). Ensemble net 1,04 vs 0,80 bez sezónnosti (+30 %). | Abstrakt + kap. 3.3, 3.5, 4 (řádky 560–1100) | Chyba lidí/sklizňové cykly; nezávislé na carry/momentum | Nepoužitelné přímo: stovky futures, nelineární ML (mnoho parametrů). Potvrzuje: kalendářní efekty s vysokým obratem zabíjí náklady. |
| 6 | Zhang a kol., *Stocks' macro announcement incremental information and intraday momentum*, Int. Rev. Econ. Finance 10.1016/j.iref.2026.105679 | 08 | Intradenní momentum silnější kolem makro oznámení; u měnové politiky slabší při clusterovaných chybách. | Abstrakt (akcie, ne indexy) | Chyba lidí (institucionální pomalé úpravy) | Podporuje **filtr S14f „dny s makro zprávou“**; žádná čísla po nákladech. |
| 7 | Antolín-Díaz, Cenedese, Han, Sarno, *U.S. Interest Rate Surprises and Currency Returns*, RFS 10.1093/rfs/hhag109 | 12 | Měny citlivější na US měnovou politiku mají kladný excess výnos; long-short podle expozice velké hlavně ve dny FOMC, i po kontrole faktorů. | Abstrakt | Odměna za riziko | Univerzum široké (vč. EM), ne jen majors; čísla nezjištěna. Test na majors možný, ale 8 dní/rok. |
| 8 | Barthelemy, *Predicting intraday S&P 500 returns following U.S. monetary policy announcements* (diplomka, Fordham) https://research.library.fordham.edu/context/gabelli_thesis/article/1187/ | 05 | SPY 1min 02/1997–09/2025: predikovatelnost nejvyšší ~26 min po oznámení, trend ~49 min. | Jen abstrakt (PDF se nestáhlo – vrátilo HTML, neobcházeno) | Chyba lidí (pomalé zpracování) | Diplomka, nerecenzovaná; zkontrolovat je třeba s auditem č. 1 (post-FOMC drift tam t 0,45 na 6E/6J). |
| 9 | Amédée-Manesme a kol., *Pre-announcement drift around Bank of Canada meetings*, Finance Research Letters 10.1016/j.frl.2026.111016 | 11 | 201 zasedání BoC: +14 bp tři dny před, po 2013 +18 bp. | Abstrakt | Premie za oznámení | Kanada, nic z naší sady; jen důkaz, že drift není jen Fed. |
| 10 | Sammon & Shim, *Index rebalancing and stock market composition*, JFE 10.1016/j.jfineco.2025.104229 | 01 | Rebalancing indexových fondů = nechtěné „market timing“, long-short 4,61 %/rok. | Abstrakt | Nucený účastník (indexové fondy) | Akademické, ne obchodovatelné intradenně. |
| 11 | Fleming, Liu, Nguyen, *Intraday Price Pressure and Order Flow Around U.S. Treasury Auctions*, NY Fed SR 1188 | 03 | 33 let: výnosy rostou hodiny před aukcí a po ní se vrací; tlak souvisí s omezením dealerů. | Abstrakt | Nucený účastník (dealeři) | Státní dluhopisy nemáme na FTMO. Jen analogie. |
| 12 | Lv a kol., *Liquidity withdrawal before scheduled macro announcements*, Economics Letters 10.1016/j.econlet.2026.113256 | 09 | ES: 10 s před zprávou spread +5,3 %, hloubka −8,7 % (78 oznámení, 2024). | Abstrakt | – | Užitečné pro provedení: neobchodovat/neotvírat okamžitě před zprávou (slippage). |
| 13 | Johannes, Seeger, Stroud, *Time-varying macroeconomic announcement risk*, J. Econometrics 10.1016/j.jeconom.2026.106194 | 02 | Rizikovost oznámení u ropy kolísá až 10×. | Abstrakt | – | Pro ropu: velikost pozice kolem zpráv (EIA). |
| 14 | Li, Yao, Izzeldin, *VRP modified for overnight returns*, J. Forecasting 10.1002/for.70237 | 11 | Oddělení overnight a denní variance obnoví predikci výnosů trhu (OOS). | Abstrakt | Riziková prémie (VRP) | Nemáme opce; jen možný vstup do režimu volatility. |
| 15 | Mesfin, arXiv 2605.04004 (už máme) | – | 14 rodin intradenních signálů na MNQ: žádný neprošel | – | – | Vynecháno (máme). |
| 16 | Seeck, *Intraday Momentum in Spot FX and Currency Futures: …JPY amplification*, SSRN 10.2139/ssrn.7008318 | 01 | Jen titul (SSRN 403). | Jen titul | Chyba lidí | **Zajímavý titul pro náš cíl (momentum S14f na FX/JPY), ale nečitelný zdarma – otevřená otázka.** |
| 17 | Kelly, *Gold and Silver Shine During the Day*, SSRN 10.2139/ssrn.5976178 | 01 | Jen titul (SSRN 403); podle titulu denní vs. noční výnosy zlata. | Jen titul | ? | Ověřit jinak (autor, RePEc). Pozor: naše „overnight“ testy už jsou beta. |

## 3) Testovatelní kandidáti (nic z toho není slib; každý musí projít pravidlem „kdo je na druhé straně“ a deflated Sharpe)

**K1 – Noc před FOMC (long US100, jen ~8 obchodů/rok).**
Pravidlo: koupit US100 ~14:00 NY den před zasedáním (nebo na zavření), zavřít ~10 min před oznámením (14:15 NY) v den zasedání. Max 2 parametry (čas vstupu, čas výstupu).
Zdroj peněz: premie za nejistotu / dobrá zpráva o equity premium (Knox & VJ 2026); autoři sami říkají, že vysoké hodnoty 1994–2011 nejsou čistě risk premium → riziko slábnutí. Zdroj tvrzení „~20 bp po 2011“: FEDS 2026-023, str. s Fig. 3a.
Očekávání (ODHAD): 8 × ~20 bp = ~1,6 %/rok hrubě, spread US100 1,5 b při indexu ~20 000 = ~0,75 bp na stranu → po nákladech ~1,4 %/rok. Pro challenge (+10 %) zanedbatelné; jediná hodnota = korelace ~0 s S14f. Audit č. 1 našel u ES bez FOMC t 0,61, ale exploratorní FOMC-only 37,7 bp (t 2,88, n=24, tažené rokem 2022) – nespolehlivé.
Data: 1minutové US100 CFD (nebo NQ) 2011–2026, kalendář FOMC (Fed web, zdarma). Hrozí: noční gap −287 bp (nejhorší noc ES 2022-02-24 v auditu) vs denní limit −3 % → riziko dimenzovat max 0,5 % účtu.

**K2 – Dealer-gamma jako velikost pozice pro S14f (ne nová strategie).**
Pravidlo: snížit velikost S14f v dnech, kdy je dealerská gamma záporná (krátká gamma zesiluje volatilitu 5–8×; Sejersted & Rørtveit 2026, abstrakt). Parametry: 1 (práh GEX).
Problém: GEX data zdarma pro NQ nejsou; lze použít proxy (VIX1D, včerejší realizovaná volatilita) – to je jen volatility targeting, které už známe. Audit č. 1 ukázal, že obchodování směru podle gamma nefunguje (t 0,53); tedy testovat jen jako riziková velikost, ne signál.
Data: denní GEX (placené → NEKUPOVAT bez schválení), alternativně proxy zdarma.

**K3 – Pomalý trend na zlatě a ropě (dlouhý lookback, denní/týdenní).**
Pravidlo: signál = znaménko 50–250denního výnosu / vol, velikost = cíl volatility, 1 parametr. Důvod: práce 2607.01550 – trendy přežívají u velkých ticků (komodity) Sharpe ~1,0–1,2 u portfolia, ale to je portfolio ~100 trhů, hrubě; u 2 trhů čekej výrazně méně (ODHAD Sharpe ≤ 0,4). Podobné „denní trend“ už u nás neprošlo (jen indexy/FX?). Pokud denní trend na zlatě/ropě testován nebyl, je to jediná mezera; **ověřit v docs, co přesně bylo testováno**.
Zdroj peněz: hedgeři a nucení prodejci komodit (odměna za riziko / chyba lidí); důkaz Dudda a kol. (JBF 2026): prediktivnost se mění s financializací ropy.
Data: denní zlato a ropa od 2000 (zdarma: Stooq/Yahoo/EIA); náklady FTMO swapy v `config/ftmo.yaml`.

## 4) Zahozené (jedna věta proč)

- 2612.11507 Forecasting Index Rebalancing with Private Inventories – už máme.
- 2608.03703 Preying on Leveraged ETFs – už máme (Korea).
- 2611.01392 Costs and Benefits of Leveraged ETFs – teorie, žádný obchodovatelný signál.
- 2610.39097 Measuring Longer-Horizon LETF Performance – měření výkonnosti, ne strategie.
- 2608.22768 Loop-Gain Matrix (LETF rebalancing) – model stability, bez dat k obchodování.
- 2603.05862 LETF–futures arbitráž při krachu – arbitráž pro market makery, ne CFD.
- 2609.15901 Strategic Index Reconstitution – diferenciální hry, teorie.
- 2607.19497 Science and Practice of Trend-Following – teorie, ne nový důkaz po nákladech.
- 2609.12227 Seasonal Trading in Commodity Futures – benchmark long poráží sezónní modely (Sharpe 0,191), 15 komodit bez zlata/ropy-specifik.
- 2607.03669 Split-Session Cluster GARCH – model rizika overnight/intraday, žádná strategie.
- 2610.06948 Opening-Price Shortcut – akcie, predikce, bez nákladů.
- 2605.11423 VVG classifier MNQ – už pokryto auditem 2605.04004 (nespolehlivý, t 1,26).
- 2606.29591 Bounce Has No Direction – autokorelace SPY je velikost, ne směr → potvrzuje, že mean-reversion lag-1 není obchodovatelná.
- 2604.13458 Systematic Risk around the Clock – akciový faktorový portfolio z LLM novinek, není CFD.
- 2610.31141 Intraday forecasting ability of institutional traders – Sharpe 16–63 z toků neveřejných dat, nedostupné.
- 2610.35702 Weekend Crypto Volatility and Monday Market Risk – predikuje volatilitu pondělí, ne směr; slabé před 2024.
- 2608.24786 Harvesting VRP learning-to-rank (SPXW 0DTE) – opce, Sharpe 4–5 na jednom roce, FTMO opce nemá.
- 2609.01183 VRP v jaderných akciích – opce na akcie, nelze.
- 2607.00475 End-to-End Parametric Portfolio Policies – ML, mnoho parametrů, nevyšlo uniformně.
- 2601.13421 Market Making in Spot FX – teorie tvůrců trhu.
- 2608.10693 When the Fed Speaks (IV surface) – predikce IV, ne CFD.
- 2606.12872 Non-Spanning Identification of Scheduled Event Risk – oceňování opcí.
- 2610.32300 Jawboning the Fed – politická ekonomie, ne signál.
- 2604.15531 Spurious Predictability in Financial ML – metodika (užitečná pro Auditora), ne zdroj zisku.
- 2612.17389 Evaluation Choices… LLM pipeline – kritika; užitečná jako varování.
- 2611.06607 Hard to Fool – metodika.
- 2606.25811 Hierarchical Graph Learning for Calendar Spread – komoditní spready, nelze na CFD.
- 2609.07946 Simple Dynamic Stock/Bond/Gold Portfolios – měsíční alokace, ne pro challenge.
- 2610.35702, 2610.21491, 2607.09426 – krypto, mimo zadání.
- 2603.01298, 2610.03280 – konstrukce indexů s cílovou volatilitou, simulace/teorie.
- 2609.20224 Year-End Toll – 2–3 bp na opční funding basis, není obchodovatelné.
- Pre-announcement drift BoC, ECB stress (JIMF 10.1016/j.jimonfin.2026.103702) – efekt zmizí po 2018 (autoři: „does not reappear in 2018–2025“), nepoužitelné.
- Index inclusion studie 2026 (CSI 300, Nifty 500, frontier markets, S&P CEO) – cizí trhy nebo jednotlivé akcie, ne CFD indexy.
- Turn-of-month studie 2026 (Pákistán, Nairobi, JIFMIM 10.1016/j.intfin.2026.102309 – jen abstrakt nenalezen) – TOM už u nás neprošlo.
- Commodities 5(3)16 a 5(4)26 – 5(4)26 už máme; 5(3)16 (deep learning overnight vs. daytime ETF) – ETF, ML, bez CFD.
- Zenodo/Research Square/IJIREEICE práce (Tested Combo v2, ARMA futures, XAUUSD M15 engulfing, indické expiry-day) – nerecenzované, často bez nákladů; Tested Combo v2 je jen kopie Zarattini/Aziz/Barbon na NQ (naše S14).
- SSRN: Dealer Gamma NQ (10.2139/ssrn.7699738), Opening-Range Reversal in Dow futures (7124578), Intraday Gamma-Variance Channel (7202999), Index futures vs. US macro surprises (7403718), Intraday reaction FOMC (7589493, 7533561) – jen titul, SSRN 403, nečitelné.
- Currency Speculation (Annual Review, 10.1146/annurev-financial-082123-105444) – přehled; hlavní zjištění: v likvidních floatingových měnách s otevřeným kapitálem jsou výnosy carry/momentum „podstatně slabší“ → potvrzuje naše vyřazení carry FX.
- Passive Pressure ETF flows S&P 500 (diplomka Göteborg) – kvartální data na akciích, ne intraday.
- Overnight Returns and Intraday Reversals (diplomka Turku, 2011–2024 US akcie) – gap-reverz funguje hlavně u malých nelikvidních akcií, ne u indexů.
- RiskAnalysisVector (Zenodo, FX/krypto) – vlastní firemní report bez nezávislé kontroly.

## 5) Otevřené otázky

1. FX fixingy (WM/Reuters 16:00 London), měsíční rebalancing: **žádná recenzovaná studie z roku 2026 nenalezena**; jediný důkaz (audit č. 1) je negativní. Chybí mi 2026 prací v recenzovaných časopisech – OpenAlex je nemusí indexovat.
2. SSRN práce „Gold and Silver Shine During the Day“ a „Intraday Momentum in Spot FX…JPY“ jsou nečitelné zdarma (403). Pokud je Duy přečte nebo je dá přes SSRN účet, mohou být relevantní.
3. Je mezera „pomalý trend na zlatě/ropě“ opravdu netestovaná? Kontrola v `docs/` (denní trend) nebyla součástí tohoto úkolu.
4. K1 (FOMC noc) – lze testovat zdarma, ale statisticky málo událostí (~120 od 2011); i kladný výsledek nedosáhne deflated Sharpe významnosti → doporučuji jen jako doplněk, ne jako druhou strategii.
5. Pro ECB, makro zprávy (NFP/CPI), opční expirace na GER40/UK100 nebyla nalezena žádná použitelná studie z 2026; GER40 (ECB, Eurex expirace) zůstává nepokrytý.
6. Čísla z oddílu K1/K3 označená ODHAD nejsou ze zdroje.

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/Zprávy a události|Zprávy a události]] · [[Mapa/Pojmy/Gamma a dealeři|Gamma a dealeři]] · [[Mapa/Pojmy/Opce|Opce]]
<!-- /souvisi -->
