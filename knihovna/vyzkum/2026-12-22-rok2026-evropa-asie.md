# Rok 2026: Evropa a Asie (GER40, UK100, EuroStoxx, JP225, Hang Seng, ASX) – intradenní momentum, přenos z US seance, aukce, dealerská gamma, náklady, zdarma data

Datum: 22. 12. 2026. Zpracoval: quant researcher (agent G). Zadání: `/tmp/claude-0/aud/zadani.md`.
Metoda: OpenAlex API (rok 2026, ~60 dotazů, abstrakty z OpenAlex), **Crossref API jako náhrada za SSRN** (SSRN stránky vrací 403/Cloudflare, neobcházeno; Crossref ale u většiny SSRN prací vrací plný abstrakt), arXiv API (q-fin.TR/ST/PM/RM/MF za rok 2026 + dotazy; arXiv hodně omezuje počet dotazů), PDF z arXiv a Zenodo, ověření zdrojů dat přímým stažením. Prohlédnuto ~75 položek (abstrakt nebo titul), z toho 15 vybráno níže.
Značky: [Z PAMĚTI] = nevyhledáno/neověřeno; ODHAD = můj odhad.

## 1) Závěr pro Duye (5 vět)

1. Za rok 2026 jsem nenašel žádnou studii s hotovou druhou strategií na GER40, UK100 nebo JP225 s čísly po nákladech CFD; přímo na toto téma vyšlo velmi málo a většina je jen na amerických indexech.
2. Nejdůležitější pro nás je špatná zpráva o S14f: dvě nezávislé replikace (Delgado, Paz; obě SSRN, jen abstrakt) shodně reprodukují původní výsledek, ale od května 2024 (Paz) a hlavně od září 2025 (Delgado: −8,1 %, Sharpe −0,46 za 9/2025–8/2026) strategie na SPY slábne; musíme sledovat vlastní měsíce a nesázet na 37 % ztrátových měsíců jako na stabilní číslo.
3. Největší test ORB na 29 trzích (Klinger, přečteno celé, CFD Capital.com včetně DAX, FTSE 100, Hang Seng a Nikkei) dává po nákladech nulu: DAX hold-out +0,05 R, ale s náhodnou stranou −0,01 R, tedy žádná výhoda; stejný závěr jako náš vlastní ORB.
4. Dealerská gamma mimo USA nemá použitelný signál: pro Euro Stoxx 50 existuje jen studie, že tvůrci trhu při turbulenci v dubnu 2025 zůstali s kladnou deltou (hedging se rozpadá), a evropské 0DTE opce stojí 10–13 % straddlu na jeden obrat (jen pro opce, na FTMO je nemáme).
5. Zdarma data jsou: HistData.com má 1min GER40 (GRXEUR), UK100 (UKXGBP), JP225 (JPXJPY), HSI, ASX a Euro Stoxx 50 od 2010 do 11/2026 (stažení jsem vyzkoušel), ale **bez objemu** (VWAP stop z S14f nejde) a jen jedna cena; jako nejlevnější další krok doporučuji jeden předregistrovaný test noise area na GER40 bez VWAP.

## 2) Tabulka studií (seřazeno od nejužitečnější pro nás)

| # | Zdroj / odkaz | Měsíc 2026 | Co zjistili + čísla | Hloubka čtení | Zdroj peněz (kdo je na druhé straně) | Pro nás |
|---|---|---|---|---|---|---|
| 1 | Delgado, *"Beat the Market" Revisited: Independent Replication and Statistical Audit of an Intraday Momentum Strategy*, SSRN 10.2139/ssrn.7323419 (abstrakt přes Crossref) | 2026 (SSRN, data do 8/2026) | 2,6 mil. 1min svíček SPY 2000–8/2026. Replikace přesně: Sharpe 1,317, výnos 1 989 % (původně 1,33 / 1 985 %). Po zveřejnění: 5/2024–8/2025 Sharpe 1,06 (+19,3 %), pak **9/2025–8/2026 −8,1 %, Sharpe −0,46**. Hledání filtrů: 129 pokusů, PBO 38–41 %; autor sám píše, že retrospektivní zlepšení není důkaz, že pomůže čas. Obchodní náklady v abstraktu neuvedeny. | Jen abstrakt (SSRN 403) | Chyba lidí / nucený účastník (hedging, rebalancing) – slábne po zveřejnění (McLean & Pontiff) | **Kritické pro S14f.** Okno 9/2025–8/2026 porovnat s naším NQ; domluvit pravidlo „kdy S14f vypnout/snížit“ předem. |
| 2 | Paz, *Out-of-Sample Evaluation of an Intraday Momentum Strategy for the S&P 500 ETF (SPY)*, SSRN 10.2139/ssrn.7290621 | 2026 (data do 3/2026) | IQFeed 1min; replikace 2015–2024 Sharpe 1,34 OK. **OOS 5/2024–3/2026: výnos 9,4 % vs 29,5 % buy&hold, Sharpe 0,39**; pokles statisticky významný. Autor zmiňuje 0DTE a mikrostrukturu jako možné vysvětlení (netestováno). | Jen abstrakt | viz #1 | Potvrzuje #1 jinou cestou; rozpor s Delgado (Sharpe 1,06 do 8/2025) je v období/konvenci, ne v datech – nutno ověřit v plném textu. |
| 3 | Chuk, *Noise-band Intraday Momentum in Nasdaq-100 Futures*, SSRN 10.2139/ssrn.7609644 | 2026 (data do 7/2026) | S14f-podobné na NQ, 1 mikro kontrakt, 1min 2020–7/2026: **+10,26 USD/den po nákladech** (bootstrap 95 % [3,27; 17,25]), denní Sharpe 1,14, kladné ve všech 7 letech (2 jen těsně). 1 bod skluzu na stopech ubere 22 % výhody. Percentil 95 max. propadu 3 406 USD (4 081 USD se zpožděním+skluzem). „Jedna ze dvou přeživších ze 144 předregistrovaných testů“, vše in-sample, žádný živý obchod. | Jen abstrakt | viz #1 | Nezávislý důkaz proti „je to jen SPY“; ale in-sample a 144 pokusů; pro nás hlavně číslo 22 % výhody za 1 bod skluzu (FTMO spread 1,45 b). |
| 4 | Klinger, *Opening-Range Breakouts Across 29 Markets*, Zenodo 10.5281/zenodo.25252521 (PDF, nerecenzováno, autor prodává platformu) | 12 | 188 355 variant, 29 CFD trhů (Capital.com, 5min + skutečný spread, náklady 1,5× medián spreadu), výběr jen in-sample, hold-out 2025–2026. Průměr všech variant záporný na všech trzích (DAX a Nikkei −0,03 R). Finalisté (R/obchod, hold-out): **DAX +0,05 (náhodná strana −0,01; 2× náklady +0,01)**, Hang Seng −0,06 (2× −0,11), Nikkei +0,15 (jen 10 měsíců dat, náhodná strana −0,05, nedůvěryhodné), S&P −0,10. Jediný částečný přeživší Nasdaq 100: +0,07 R na tick datech místo +0,15 R v 5min backtestu (chyba „stejná svíčka dotkne obou stran“, 18 % dnů má opačné znaménko). | **Přečteno celé** (8 stran) | ORB = chyba lidí, slábne | **Potvrzuje, že ORB na evropských/asijských CFD nemá výhodu; zároveň varuje: backtest na 5min svíčkách s pásmy nadhodnocuje – naše noise-area testy musí být na 1min a se stopem rozhodnutým pořadím.** Neřeší noise area ani momentum poslední půlhodiny (autor sám píše). |
| 5 | Seeck, *Intraday Momentum in Spot FX and Currency Futures…JPY Amplification…Cost Barrier*, SSRN 10.2139/ssrn.7008318 | 2026 | Pět FX CFD + 6J, Dukascopy M5 2012–2024 (IS 2012–2018, OOS 2019–2024). Signál „znaménko prvních 30 min po London open“ významný na 5 z 6 (permutační p < 0,001); koeficient u JPY ~3,8× větší; GBPUSD obrácený. **Po nákladech a prop-firemních limitech prošel jen USDJPY (Sortino +0,748)**, čtyři ostatní a 6J ne. 2022 (BoJ YCC) zničilo spot signál, 6J futures ne (Sharpe +0,38 vs −0,56). | Abstrakt (Crossref) | Nucený účastník (carry-obchody, JPY jako financování) + chyba lidí | **Jediný kandidát s jinou třídou aktiv (FX) a čísly po nákladech.** Slabé (Sortino 0,75), jeden pár; zjistit přesný výstup v plném textu (nedostupný). |
| 6 | Iwanaga, *How the prior day's S&P 500 returns influence the intraday returns of Nikkei 225 futures*, Finance Research Open 10.1016/j.finr.2026.100108 | 02 | Vyšší včerejší výnos S&P 500 → **nižší výnos prvních 30 min** a **vyšší výnos posledních 30 min** v Tokiu (reverze ráno, momentum večer). Žádná čísla v abstraktu, období „určité“, žádné náklady, mechanismy netestovány. | Jen abstrakt | Chyba lidí / pomalý rebalancing | JP225, ale FTMO spread ~10 b neověřený a náš break-even 3,5 b/stranu → nepravděpodobně použitelné; nejdřív hrubý test. |
| 7 | Kinoshita, *What Crosses Borders? The NY Cash Session…Asia-Pacific*, SSRN 10.2139/ssrn.7091018; navazující *The Global Relay*, SSRN 10.2139/ssrn.7276580; Si a kol., *When "overnight" is not simultaneous*, Borsa Istanbul Rev. 10.1016/j.bir.2026.100871 | 2026 / 07 | NY close předpovídá směr otevření Asie (9 trhů, 17 sektorů TOPIX, 12/2009–1/2024, walk-forward logit): **cash seance (open→close) dává 98,6 % síly, noční gap málo**; přesnost = 60,1 + 16,3 × β (R² 0,49); efekt mizí do ~1 dne. Si: 24 indexů, predikce gapu zlepšena jen u vybraných trhů (SMI, STI, Nasdaq), ne všude. Bez nákladů, jen přesnost směru. | Abstrakty | Chyba lidí (pomalé promítnutí US dění) | **Kritika:** CFD na JP225/GER40 se obchoduje i v noci, takže „gap“ je z velké části už v ceně; obchodovatelné je jen to, co zbude po otevření. Hrubé 60 % směru ≠ zisk po spreadu. |
| 8 | Frongia & Crescenzi, *Counting the Attempts: A Reproducible Protocol…*, SSRN 10.2139/ssrn.7687160 | 2026 | Dvě strategie na **Euro Stoxx 50 futures 1999–2020** (5 535 dnů), předregistrovaný protokol s ≥ 41 předchozími pokusy: obě **FAIL** (p 0,353 a 0,296 proti prahům 2,8·10⁻⁵ a 1,8·10⁻⁵). Pro 22 let denních dat je potřeba skutečný net Sharpe ~0,9 na 50 % šanci projít in-sample a ~1,1 na 80 % celého postupu. | Abstrakt (Crossref) | – | Užitečný práh pro nás: laťka testu při N pokusech; negativní výsledek pro denní Euro Stoxx. Strategie samotné v abstraktu nepopsány. |
| 9 | Kurth, Eisler, Rej, Bouchaud, *Is Trend Still Your Friend?*, arXiv 2607.01550 | 07 | ~100 futures 1995–2025: Sharpe rychlého trendu (EWM τ=5) **0,84 → 0,12** (1995–2009 vs 2009–2025, tab. 1); rozdíl vysvětluje velikost ticku vůči volatilitě: malý tick (indexy, FX) kolabuje, velký tick (komodity, výnosy) přežívá; „trend zmizel u IDX“ (sekce 4). | Abstrakt, tab. 1, kap. 5 (část textu; zbytek jsou obrázky) | Nucený účastník (CTA), smyčka dopadu na cenu | Vysvětluje, proč denní trend na indexech u nás nefunguje; neříká nic o intradenním. Pro zlato/ropu viz soubor o nucených tocích. |
| 10 | Maeda, *The Pre-BOJ Announcement Drift: Evidence from Japanese Equity Indices*, SSRN 10.2139/ssrn.7356758 | 2026 | Japonské indexy rostou ve dnech před zasedáním BoJ, vrchol těsně před rozhodnutím, po něm ne; koncentrované u zasedání s vysokou implikovanou volatilitou; analogie pre-FOMC driftu. Čísla v abstraktu žádná. | Jen abstrakt | Odměna za riziko (nejistota) | JP225, ~8 zasedání/rok, slabé na challenge; US analog po 2011 jen ~20 bp (viz soubor o nucených tocích). Nízká priorita. |
| 11 | Boyarchenko, Larsen, Whelan, *The Disappearing Overnight Drift*, NY Fed Liberty Street 10.59576/lse.20260701 | 07 | Okno 2:00–3:00 ET (otevření Evropy) na US futures dávalo ~3,7 %/rok; **od 2021 přibližně 0**. Zkoumají 3 kanály (nerovnováha uzavíracích příkazů, variance, kapacita poskytovatelů likvidity). | Abstrakt | Nucený účastník (zavírací nerovnováha) – zmizelo | Důkaz, že „evropské otevření“ jako zdroj zisku zanikl po zveřejnění; nehledat tudy. |
| 12 | Sodikov, Loose, van Heeswijk, *Intraday spillovers across global sessions…*, Finance Research Open 10.1016/j.finr.2026.100192 | 10 | Z rozsahů asijské a londýnské seance + gapu lze předpovědět rozsah NY ranní seance NQ (09:30–11:00): OOS 2022–2025, OOS R² 0,245 → 0,356, MSE −14,6 % (Clark–West p 0,002); CatBoost R² 0,40. Jen **rozsah**, ne směr. | Abstrakt | – (volatilita, ne zisk) | Možné pro **velikost pozice / šířku pásma S14f** (EU/Asie → očekávaný rozsah rána); bez nákladů, 12 prediktorů – před použitím zjednodušit na 1–2. |
| 13 | **Dealerská gamma a opce mimo USA:** Wilkens, *Here Today, Gone Today: First Evidence on European Zero-Day Options*, SSRN 10.2139/ssrn.7066558; Wilkens, *One-Day Volatility Indices…European Equity Markets*, SSRN 10.2139/ssrn.7283819; Dekker, Dimitrov, Labout, *Cross-Market Hedging in High Frequency*, SSRN 10.2139/ssrn.7807302; Popovici, *Do GEX Walls Exhibit Strike-Local Effects?*, SSRN 10.2139/ssrn.7082418 | 2026 | Wilkens: 0DTE na Euro Stoxx 50 a DAX (Eurex od 2023); po překročení spreadu stojí syntetická pozice 10 % (SX5E) a 13 % (DAX) straddlu, v poslední půlhodině 40 % / 70 %. Prémie variance (1min Eurex): 2,5 a 3,4 vol. bodu; při ocenění na bid o 48 % a 34 % méně, u SX5E jen těsně kladná. Dekker: tvůrci trhu na Euro Stoxx 50 normálně hedgují deltu futures, ale **v dubnu 2025 zůstali s kladnou deltou** (pravidlo se rozpadlo). Popovici (SPY, předregistrováno): GEX „zdi“ se neliší od uzlů 2.–5. pořadí; žádné pinning ani tlumení volatility. | Abstrakty (Crossref) | Odměna za riziko (VRP); nucený účastník (tvůrci trhu) – ale nedoložený signál | **Gamma jako vstup pro GER40 nemá žádný 2026 důkaz.** Opce na FTMO nejsou. |
| 14 | Villahermosa, *Prop-Firm Challenges: A Barrier Model of Pass Rates*, SSRN 10.2139/ssrn.7445798; Lim, *The Price of a Funded Account*, SSRN 10.2139/ssrn.7178078; arXiv 2609.14859, *Gate Design and Stage-Dependent Incentives in Retail Prop Evaluations* | 2026 | Villahermosa: bez driftu je šance projít = L/(T+L); na 6 letech 1min futures 44,4 % (holá geometrie) → 40,4 % (denní uzavření) → 34,7 % (stahující se limit). Lim: nulová výhoda projde základní smlouvou s p = 0,30 (ne 0,50); hodnota smlouvy se koncentruje u rizika kolem 2 % denní volatility. arXiv 2609.14859: vyhodnocení se dá projít bez schopnosti (velikostí pozice p ≈ 0,40, změřená skupina 0,168). | Abstrakty | – | Pro naše **FTMO Swing** (bez trailing limitu) platí jen částečně; použít jako horní hranici a jako kontrolu, že naše „61 % šance projít“ není nadsazená. |
| 15 | Ceylan, *U.S. Monetary Policy and Central Bank Information Shocks in European Index Futures*, SSRN 10.2139/ssrn.7354354 (+ 7446599, 7321295) | 2026 | 1min FTSE 100, DAX, CAC 40 futures; FOMC šok měnové politiky o 1 SD sníží výnos prvních 30 min o 16–22 bp, šok „informace centrální banky“ ho zvýší o 14–21 bp; reakce 0–5 min vs 5–10 min. Další dvě práce (2000–2025): objem po NFP/CPI/ISM zůstává zvýšený ~120 min. | Abstrakty | Chyba lidí / pomalé zpracování (spekulace) | Směr závisí na rozkladu šoku (Jarociński–Karadi), který v reálném čase neznáme; objemová data nejsou signál. Nezkoušet. |

## 3) Testovatelní kandidáti (nic z toho není slib; každý musí odpovědět „kdo je na druhé straně“ a projít deflated Sharpe)

**K1 – Noise area (Zarattini) na GER40 bez VWAP.**
Pravidla (předregistrovat před pohledem na výnosy, parametry beze změny oproti S14f, žádné ladění): pásmo = průměrný pohyb od otevření za 14 dní × 1; vstup při probití pásma v kontrolních časech (každých 30 min), jen v hodinách Frankfurtu 09:00–17:30 SEČ; stop = hranice pásma (bez VWAP, protože data nemají objem); výstup 17:25 SEČ. ≤ 3 volné parametry (okno 14, násobek 1, interval 30 min).
Zdroj peněz: poskytovatelé likvidity a hedgeři intradenní nerovnováhy – stejný typ jako S14f, **ale chyba lidí/mikrostruktura, slábne po zveřejnění**; korelace s S14f ODHAD 0,3–0,5 (EU a US se překrývají po 15:30 SEČ), tedy ne „jiný zdroj“, ale jiná seance 09:00–15:30. Pro nezávislost zkusit jen okno 09:00–15:30 SEČ a měřit korelaci.
Proč vůbec: Klinger ukazuje, že ORB na DAX je nula, ale noise area je jiné pravidlo; Baltussen a kol. (JFE 2021, už v našem `s14-trhy.md`) mají intradenní momentum na evropských indexech. Prozatím **hypotéza s odhadovanou slabou šancí**.
Data: HistData GRXEUR 1min 2010–11/2026 (viz oddíl 5), náklady: spread GER40 na FTMO **neznámý, nutno změřit na Free Trial** (docs/ftmo-spready.md GER40 neobsahuje); testovat při 1×, 2×, 3× spreadu z Capital.com/Klinger [ODHAD, nenalezeno číslo v textu]. Zastavit hned, pokud hrubý výnos na obchod < 2× spread.
Laťka (Frongia & Crescenzi): pro 15 let potřebujeme net Sharpe ≳ 0,9 mimo vzorek, jinak nelze oddělit od šumu.

**K2 – USDJPY: znaménko prvních 30 min po London open (Seeck).**
Pravidla: směr prvních 30 min po 08:00 londýnského času (nebo otevření Londýna) → obchod stejným směrem do konce londýnské seance nebo pevný čas (přesný výstup autora neznáme – plný text nedostupný; nejdřív zjistit hrubý signál na 2019–2026). ≤ 3 parametry (okno signálu, doba držení, filtr velikosti pohybu).
Zdroj peněz: JPY jako financování carry obchodů (nucené odpojení při změně nálady) + pomalé reakce; typ „nucený účastník“ + chyba lidí; po zveřejnění mohlo zeslábnout. Autor sám: prošel jen jeden pár se Sortino 0,75, 2022 (BoJ) signál zničilo.
Data: HistData USDJPY 1min (zdarma, stejné rozhraní, [Z PAMĚTI] od 2000) nebo Dukascopy; náklady FTMO FX majory známe z `docs/ftmo-spready.md`? (tam jen US100, XAUUSD, JP225) – spread USDJPY změřit. Intradenní → žádný swap.
Korelace se S14f ODHAD blízko 0 (FX vs akcie), ale JPY reaguje na rizikovou náladu; měřit.

**K3 – Pouze pomocné: odhad rozsahu rána podle asijské/londýnské seance pro velikost S14f (Sodikov).**
Pravidlo: ze 2 prediktorů (rozsah asijské seance, gap NY otevření vs včerejšího zavření, oba ve vztahu k 22denní střední hodnotě) odhadnout ranní rozsah a **měnit velikost pozice**, ne směr. Zdroj peněz žádný (řízení rizika). Test: zlepší OOS Sharpe/propad S14f po nákladech? Jinak zahodit. Nízké riziko, malý zisk (ODHAD).

## 4) Zahozené (jedna věta proč)

- Zenodo 10.5281/zenodo.24852213 (Chen, předregistrace intradenního momentum po zveřejnění): jen protokol bez výsledků.
- SSRN 7428398 (Fetna, ORB 225 variant, US futures): 0 z 225 buněk přežilo náklady; ORB už u nás neprošlo a jen US.
- SSRN 7785739 (Yau, ORB na NQ): žádná hypotéza nepodpořena, holdout t = 1,35; ORB neprošlo.
- Zenodo 25454711 a 25388309 (ORB na akciích „in play“): americké akcie, edge po spreadu −0,20 %, pro CFD indexy nepoužitelné.
- SSRN 7435081 (ORB na FX): všechny čtyři varianty ztrácejí, nic nepřidává k Klinger.
- SSRN 7727020 (NIFTY 50 jednořádkové momentum): Indie, 2bodové náklady, ne naše trhy a nepřenositelné.
- Zenodo 10.5281/zenodo.23224047 (Febo, NQ strojové učení): žádný směrový edge, jen NQ.
- arXiv 2610.35887 (ICT „AMD“ na NQ): 57 % cílů se naplní dřív než vstupní okno; model nepoužitelný.
- SSRN 6074846 (SPY intradenní asymetrie): popisné, jen SPY, bez nákladů.
- SSRN 7159638 (TOPIX „krizová reverze“): ukázalo, že 20–59 bp edge byla chyba konstrukce indexu; užitečné jako varování o datech, ne strategie.
- SSRN 7699738 (GEX Nasdaq-100) a 7295618 (PC-GEX Indie): abstrakt nedostupný / Indie, teorie bez čísel pro nás.
- SSRN 7687498, 7771784, 7733420, 7046559, 7314738 (VRP/0DTE/tail na SPX a NIFTY): opce, které na FTMO nemáme.
- SSRN 7729344 (zajištění evropských portfolií futures): řízení rizika portfolia, ne strategie.
- SSRN 7446599, 7321295 (Ceylan, objem po zprávách): jen objem, žádný směr.
- SSRN 7157232 (Racing the News, Eurex/CME): mikrosekundy, neobchodovatelné přes CFD.
- JFQA 10.1017/s0022109026102592 (Goyal a kol., aukce): USA akcie; poučení, že otevírací aukce jsou nelikvidní a zavírací levnější, ale CFD nemá přístup k aukci.
- arXiv 2611.15646 (Butler, TSMOM nelineární) a FMA 10.1111/fima.70055 (hranice TSMOM): denní trend, už neprošel.
- arXiv 2607.00475 (end-to-end politiky na 16 CME futures): denní ML, zpracovává jiný agent.
- arXiv 2610.31141 (institucionální obchodníci, Sharpe 16–63): data burzy nedostupná, hypotetické sledování toků.
- arXiv 2610.21846 (6 chyb mezi backtestem a živým): užitečný kontrolní seznam provedení (UTC vs NY čas, objem otevření), ne strategie – doporučuji přečíst před nasazením K1.
- SSRN 7356724 (meta-labeling intradenní futures trend): ML, abstrakt jsem nečetl.
- FRL 10.1016/j.frl.2026.109842 (cross-market arbitráž index futures, zpoždění): potřebuje rychlé provedení, abstrakt nedostupný.
- Chinese open (IREV 106005, JBEF 101267) a čínské intradenní práce (CSI 300, JRFM 371): tail-risk/ML bez našich trhů a nákladů.
- Nikkei/HSI predikce ML (iBusiness, ICICT LLM, xLSTM HSI, LSTM-TCN): bez nákladů a bez OOS.
- arXiv 2608.23053 (tse_tick, tick data NEEDS): data jsou placená.
- Zenodo čínsko-anglické gamma/0DTE práce (24090159, 25248964, 25162560, 24090159): teorie/simulace bez dat a bez recenze.
- SSRN 6844298 (Nikkei quanto spread), 7186218 (BoJ ETF nákupy): měnový/opční/politický rámec, ne obchodovatelné na CFD.
- Cogent 2772143 (JSE gap), Czarnecki FRO 100209 (ASX akcie), Wu & Pinsky (BTC): jiný trh nebo akcie.
- SSRN 7226378, 7085378, 7104198 (nulové výsledky krypto/SPY): jiné trhy, jen metodické poučení.
- Li a kol. 10.1002/for.70237 (VRP bez noci): bez opcí nepoužitelné (viz soubor o nucených tocích).

## 5) Zdroje dat zdarma pro GER40 a UK100 (min. 1min, aspoň 5 let)

Co jsem **ověřil stažením 22. 12. 2026** (z této sítě):

| Zdroj | Co | Ověření | Omezení |
|---|---|---|---|
| **HistData.com** (`https://www.histdata.com/download-free-forex-data/?/ascii/1-minute-bar-quotes`) | 1min OHLC (ASCII): **GRXEUR (GER40), UKXGBP (UK100), JPXJPY (JP225), HKXHKD (Hang Seng), AUXAUD (ASX), ETXEUR (Euro Stoxx 50), FRXEUR (CAC 40)**, další SPXUSD, NSXUSD. Roky 2010–2025 + 2026 po měsících 1–11. | Stáhl jsem GRXEUR 2020 (3,2 MB zip, 259 840 svíček, 283 dnů, DAX ~13 157) a UKXGBP 2012 (192 939 svíček, FTSE ~5 886). Postup: formulář na stránce roku vrací token, POST na `/get.php` (normální použití webu, bez obcházení). | **Objem = 0** (VWAP nejde, relativní objem nejde); jedna cena (nevím, bid/mid) bez spreadu; časové pásmo [Z PAMĚTI] EST bez letního času (UTC−5) – ověřit po špičce při otevření Frankfurtu 09:00 SEČ (jako Klinger); v nočních hodinách řídké; podmínky užití jsem nečetl (bezplatné). Klinger (#4) použil HistData pro nezávislé ověření Nasdaq 100 2011–2024. |
| Export z MT5 na FTMO Free Trial / Capital.com demo | 1min a 5min svíčky vč. historického spreadu (jak to dělal Klinger) | Klinger popisuje export z demo terminálu MT5; u FTMO jsem nezkoušel | Počet historických svíček omezuje broker (ODHAD stovky tisíc M1); nejlepší pro náklady a pro čas přesně jako obchodujeme. |

Co **nešlo** z této sítě (nepokračoval jsem, neobcházel):
- **Dukascopy** (`datafeed.dukascopy.com/datafeed/DEUIDXEUR/...`, [Z PAMĚTI] také GBRIDXGBP, JPNIDXJPY, HKGIDXHKD, AUSIDXAUD, EUSIDXEUR; tikové .bi5): odpověď HTTP 429 / spojení odmítnuto přes proxy; Seeck (#5) uvádí Dukascopy M5 pro FX 2012–2024. Zkusit z domácího počítače; historie indexů [Z PAMĚTI] od ~2010, neověřeno.
- **Stooq** intradenní: JavaScript ochrana; **Yahoo** `^GDAXI` 1m: HTTP 429 a [Z PAMĚTI] jen 7 dní; neřešeno.
- Databento Eurex: od 3/2025 (zadání), tedy ne pro 5 let.

Doporučení: pro K1 stáhnout HistData GRXEUR 2010–2026 (≈ 16 zip souborů po ~3 MB), skript `scripts/` po 1 souboru za rok s 5s pauzou; před použitím ověřit časové pásmo a mezery (svátky, letní čas) a porovnat 2–3 dny s FTMO grafem.

## 6) Otevřené otázky

1. Plné texty prací #1, #2, #3, #5, #7 jsou za SSRN (403) – chybí **náklady** u Delgado/Paz a **přesné pravidlo výstupu** u Seeck. Požádat Duye o PDF z účtu SSRN, nebo hledat autorské verze na RePEc/ResearchGate/GitHub.
2. Spor Delgado vs Paz: co přesně dělá rozdíl 1,06 vs 0,39 ve stejném období – měsíční konvence nebo okno od zveřejnění (10. 5. 2024)? Pro S14f je to rozhodující: **jaké číslo používáme jako očekávané Sharpe**.
3. Jaký je spread a skluz GER40, UK100 na FTMO (není v `docs/ftmo-spready.md`)? Změřit na Free Trial v 09:00–17:30 SEČ.
4. Má GER40 CFD na FTMO obchodní hodiny kolem 22:00 SEČ a jak se chová spread v noci (relevantní pro K2 / přenos z US seance)?
5. Zda HistData GRXEUR je cenově shodný s tím, co FTMO obchoduje (mid/bid, rozdíl cash index vs futures s rolováním) – porovnat 5 dní proti FTMO MT5.
6. Žádná studie z 2026 neřeší „noise area“ mimo USA po nákladech – K1 je tedy skutečně nová hypotéza, ne replikace; je nutné předem počítat se slabou šancí a jedním pokusem.

## Postup (POSTUP.md – podklady)
Dotazy: OpenAlex `filter=publication_year:2026,title_and_abstract.search:` pro ~60 frází (intraday momentum, opening auction, noise area, DAX, Nikkei 225, Hang Seng, FTSE 100, Euro Stoxx, TOPIX, Eurex, 0DTE, GEX, overnight, pre-announcement drift, prop firm challenge, ORB…); abstrakty z OpenAlex a z `api.crossref.org/works/<DOI>`; arXiv q-fin.* za 2026 (kontrola klíčových slov); PDF: Klinger (Zenodo records/25252522, čteno), Kurth (arXiv 2607.01550, částečně). Zamítnuto: SSRN stránky (403, neobcházeno), stooq/Yahoo/Dukascopy (omezení sítě), arXiv výsledky na téma Evropa/Asie intradenně: žádné.

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/DAX|DAX]] · [[Mapa/Pojmy/Asijské trhy|Asijské trhy]] · [[Mapa/Pojmy/Opce|Opce]]
- **Zmiňuje:** [[docs/ftmo-spready|Spready FTMO z internetu (21. 12. 2026, 11:55 SEČ) – ODHAD, ne…]] · [[docs/POSTUP|Postup: co jsme udělali a jak jsme k tomu došli]]
- **Zmiňuje ji:** [[knihovna/vyzkum/2026-12-22-s29-zdroj-penez-a-skladani|Zdroj peněz (DAX a domácí seance) + skládání nastavení – jen…]]
<!-- /souvisi -->
