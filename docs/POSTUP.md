# Postup: co jsme udělali a jak jsme k tomu došli

Každý výsledek: **cíl → zdroje → kroky → výsledek → co jsme zamítli a proč**.

---

## 2026-12-15/16 – Session 1

### 1. Zadání a plán
- **Cíl:** pochopit, co má projekt dokázat, a rozplánovat ho.
- **Kroky:** 2 kola otázek (cíl, publikum, AI, trh, data, spolupráce) → plán o 4 krocích → úpravy podle Duye.
- **Výsledek:** `docs/PLAN.md`. Start jen s BTC, backtest → paper trading → fundovaný účet do 6 měsíců.

### 2. Repozitář
- Starý `ai-obchodni-tym` měl pravidlo „systém nikdy neobchoduje" a swing/FTMO zaměření → nehodí se. Nic se v něm neměnilo.
- Založen nový soukromý `mf-millionaire-trading`.

### 3. Prop firmy → top 5 (`docs/prop-firmy.md`)
- **Zdroje:** 5 srovnávacích webů (CoinGecko, Kraken Learn, PropFirmMap, CryptoPropFirms, BestPropFirms) jen pro seznam kandidátů (~40 firem); pravidla **jen z oficiálních stránek** firem.
- **Kroky:** 1) seznam z 5 webů, 2) výběr 10 kandidátů (BTC, renomé, Trustpilot ≥ 4,0 bez skrytého hodnocení),
  3) 1. kolo čtení oficiálních pravidel, 4) 2. kolo doplnění mezer u nejlepších, 5) seřazení podle kritérií:
  vlastní bot povolen, účet 200k, shoda cen s burzou (order flow), přesné poplatky, Česko povoleno.
- **Zamítnuto:** FundedNext (boti zakázáni, pokuta 25k USD), The5ers (zákaz HFT/bulk trading, limit 40k),
  SizeProp (nová, chybí pravidla), Funding Pips (málo informací), firmy se skrytým Trustpilotem.
- **Zjištění:** limity na osobu → 10 × 200k u jedné firmy nejde.

### 4. Architektura a tokeny (`docs/ARCHITEKTURA.md`)
- **Úvaha:** Claude odpovídá v sekundách a stojí tokeny, order flow se mění v milisekundách → kód = motor, Claude = mozek.

### 5. Order flow a option flow (`docs/strategie-zdroje.md`)
- **Zdroje:** vyhledávání na webu → 6 studií o order flow (arXiv, J. Financial Econometrics, Digital Finance)
  a 5 zdrojů o option flow (J. Financial Economics, Glassnode, arXiv, pracovní verze).
- **Kroky:** u každé studie zjištěno: data, definice, čísla, **predikuje vs. jen vysvětluje**, **po poplatcích**.
- **Výsledek:** order flow predikuje BTC jen 0,1–3 s a po poplatcích prodělává → scalping zamítnut.
  Gamma dealerů + vnitrodenní momentum doloženo jen na S&P 500 → hlavní hypotéza k testu na BTC (H1–H4).

### 6. Získávání znalostí (`knihovna/README.md`)
- **Zamítnuto:** ruční čtení stovek SSRN studií (pomalé), placené API pro shrnutí (požadavek 0 Kč).
- **Zvoleno:** OpenAlex (zdarma, indexuje SSRN) → třídění podle citací, přednost přehledovým studiím → plné čtení top ~20 → kartičky.
- **Blokováno:** prostředí neumí na OpenAlex ani data burz → vytvořeno prostředí `mf-millionaire-trading`, čeká na výběr v Project settings.

### 7. Získávání znalostí přes web (2026-12-16)
- **Proč:** prostředí zatím blokuje OpenAlex → webové vyhledávání (zdarma).
- **Kroky:** 5 cílených dotazů (BTC vnitrodenní momentum, přehledy mikrostruktury, VPIN, opční tok, perpetuals) →
  výběr 10 zdrojů → přečtení → kartičky (`knihovna/karticky/`, celkem 19).
- **Hlavní zjištění:** Shen, Urquhart, Wang (2022) prokázali vnitrodenní momentum přímo na BTC, ale edge je jen 3–10 bps
  → nutné limitní příkazy. Order flow na BTC na minutách stále bez důkazu (Jeon 2026). Přehledy ukazují neefektivitu
  na 5–120 min, ne na 1 min.
- **Zamítnuto:** Fieberg (týdenní, ne intraday), Atanasova a Cestari (jiný předmět), day/night pravidla (Wu & Pinsky – selhala v holdoutu).

### 8. Kompletní čtení klíčových studií (2026-12-16)
- **Proč:** Duy chce čtení celých studií, ne kousků.
- **Jak:** čtecí nástroj vrací doslova jen ~40k znaků → dlouhé PDF čteno opakovaně s cílenými dotazy na každou sekci a tabulku.
- **Shen 2022:** 89 % doslova. Nové: SLH (obrácený signál) je silnější než ONFH; **edge slábne – Sharpe 2020 jen 0,21**; zisk na obchod 0,096 %.
- **Baltussen 2021:** 33 % doslova + všechny tabulky vytaženy. Potvrzeno: β 6,63 při záporné gammě vs 0,82 při kladné; bez poplatků.
- **Omezení:** 100% doslovné čtení dlouhých PDF jde až v novém prostředí (`scripts/stahni_texty.py` + pdftotext).

### 9. Dočtení zbylých 12 studií (2026-12-16)
- **Jak:** opakované čtení po sekcích až do konce každého dokumentu.
- **Výsledek:** celé přečteno 10 z 12; Silantyev 2019 (plný text na stránce není) a tabulky některých článků (jen obrázky) chybí.
- **Nová zjištění:** (1) opční imbalance na Deribitu **nepředpovídá směr BTC**, jen volatilitu (Alexander 2022) → opce = filtr režimu;
  (2) tick data opcí Deribit jsou dnes jen placeně (Tardis, CoinAPI) → konflikt s 0 Kč;
  (3) sekundový order flow na BTC statisticky nevyhrál nad buy-and-hold (Bieganowski 2026, p 0,75);
  (4) odchylka perp–spot BTC po 2022 klesla na medián 0,08 ročně (He a kol.);
  (5) přehledy: BTC neefektivní na 5–120 min, ne na 1 min → náš horizont jsou desítky minut.

### Náklady zatím: 0 Kč

## 10. Vlna 2: 100 studií a výběr strategie (2026-12-15)
**Zadání:** přečíst 100 studií o order flow / option flow, vybrat nejlepší strategie a kombinaci pro vyšší win rate.
**Postup:**
1. Seznam skupin A–N (`knihovna/SEZNAM.md`), pak dohledání dalších přes web (skupiny O–S).
2. Každá studie čtena po částech (WebFetch vrací ~40k znaků naráz, proto opakované čtení s posunem). U každé kartičky je napsáno, co bylo čteno doslova a co jen výtahem.
3. Kartičky: `knihovna/karticky/v2A…v2S`.
**Počet (přibližně):** zpracováno ~106 různých studií (20 z vlny 1 + ~86 z vlny 2). Celé doslova ~69, většinou (60–95 %) ~20, částečně (~40 %) ~17. Nedostupné (zablokované weby): 5, nepočítají se. 1 jen abstrakt (Neo 2026), nepočítá se.
**Co se zamítlo:** scalping na order flow, VPIN, opční skew jako směr, pinning, klasická TA, čtvrthodinový efekt (důvody v `docs/nejlepsi-strategie.md` sekce 4).
**Výsledek:** `docs/nejlepsi-strategie.md` – kandidát č. 1 „Večerní momentum s filtry" (Shen 2022 + F1–F11), záložní „Fade po extrémním pohybu" (De Nicola 2021). Realistický cíl win rate 60–65 % (ODHAD), nutný test na datech 2021–2026.
**Náklady:** 0 Kč.

## 11. Den 2026-12-16 dopoledne: nástroje, tradeři, materiály profíků
- **Rekapitulace** noci: 106 studií, S1 vybrána (Shen + filtry).
- **Nástroje order flow / option flow** ze studií vypsány (OFI, nerovnováha fronty, taker flow, VPIN zamítnut, GEX, VWKS, skew, risk reversal, VRP).
- **Prostředí:** Duy přidal www.youtube.com do prostředí „mf-millionaire-trading" (výchozí). Nové vlákno stahuje přepisy videí a BTC data.
- **Praxe nástrojů** (`knihovna/nastroje-prakticky.md`): praktické zdroje nemají backtesty, pravidla traderů = jen hypotézy.
- **Tradeři:** ověřitelný jen Valentini (Robbins Cup umístění, citováno), Unger (automat, 4× vítěz dle sebe); QVR −30 % 2026 jako varování. Bereme risk management (0,25 %/obchod, stop po 3 ztrátách).
- **Materiály profíků (vlna 3):** GEX white paper, Gamma Gravity, CBOT Market Profile, Kaiko. Kandidáti filtrů F4b, F12, F13 (`knihovna/karticky/v3T`, `v3U`).
- **Test S1 (jiné vlákno): NEPROŠLA** – BTC 2021–11/2026 −7 až −8 bps/obchod po nákladech, Sharpe ~ −2. Další v pořadí S2 (fade po ≥3σ).
- **Zamítnuto:** pirátské stahování placených knih (nelegální); místo toho knihovna nebo nákup se souhlasem.

## 12. Samostudium 20 min (16. 12. 12:34–12:54)
Cíl: najít ziskovost podloženou daty po pádu S1. Hledání: „BTC OOS po nákladech 2022–2025", trend/volatility targeting, intraday sezónnost. 11 zdrojů (`knihovna/karticky/v4-ziskovost-po-nakladech.md`).
Závěr: intraday edge na BTC po nákladech není nikde doložen; nejlépe podložený je denní trend (MA50, 10denní max.) + řízení propadu. Kandidáti k testu: S3 denní trend s intraday vstupem, S4 21–23 UTC long (předregistrováno), žebřík propadu jako risk management.

## 13. Samostudium nástrojů, 16. 12. 12:41–13:01 (jen učení, žádné testy strategií)
- Zadání Duye: učit se celých 20 minut, jak pracovat s nástroji order flow a option flow na BTC, Nasdaqu a S&P 500,
  a jak se kombinují. Nezkoušet strategie.
- Postup: 12 dávek čtení (návody Bookmap, ATAS, TradingView, NinjaTrader, SpotGamma HIRO/TRACE, FlashAlpha, Glassnode,
  CryptoQuant, BloFin, Deribit API, Databento, Cboe, CME, Anchorage) + studie (Frino 2025, Alexander 2022, Zotikov 2019,
  Frey & Sandas 2009, Fabre & Challet 2025, Kim & Hansen 2026, MDPI Risks 2025, Dalvi & LaFond 2026).
  Každé tvrzení označeno [E] doloženo / [C] tvrzení. Hloubka čtení uvedena u každého zdroje.
- Výsledek: `knihovna/v5-manual-nastroju.md` (sekce A–V, ~50 zdrojů v 21 dávkách).
- Hlavní zjištění: návody prodejců dávají nastavení a pravidla čtení, ale **žádný nedokládá úspěšnost**.
  Studie potvrzují, že nástroje ukazují, co se děje (icebergy, tok, režim volatility, časy aktivity),
  ale vydělat jen na nich po poplatcích nikdo nedoložil. Rozumné použití = filtr režimu + místo vstupu.
- Zamítnuto / nečteno: Medium návod ES/NQ GEX (chyba), Amberdata skew (přesměrováno), Deribit API z tohoto vlákna (403).

## 14. Katalog kombinací nástrojů (16. 12. 13:30)
- Zadání Duye: stovky kombinací, najít nejnižší chybovost a nejvyšší zisk.
- Postup: z manuálu v5 jsem každé pravidlo převedl na stavební kámen se zdrojem: 15 režimů, 11 úrovní, 8 spouští, 5 časových oken, 4 výstupy.
  Vyřadil jsem dvojice, které si podle zdrojů protiřečí. Výsledek: 16 806 kombinací (`knihovna/kombinace.csv`, `scripts/kombinace.py`).
- Test předregistrován v `knihovna/v6-kombinace.md` §5 (trychtýř, OOS 2024–2026, deflated Sharpe, permutace, Wilson).
- Testy běží ve vlákně „Najít nejlepší kombinace nástrojů“ (toto vlákno nemá přístup k Binance/Deribit).

## 15. Test 9 208 kombinací nástrojů (16. 12. 13:30–14:15)
- Zadání Duye: stovky kombinací, nejnižší chybovost a nejvyšší zisk. Plán předregistrovaný v `knihovna/v6-kombinace.md` §5.
- Postup: stažena data Binance (BTCUSDT perp 1m 2021-01 až 2026-11, OI 5 min, funding) → `scripts/kombinace_data.py`
  spočítal úrovně (VWAP pásma, profil, IB, naked POC, kulatá čísla…), deltu/CVD a režimy jen z minulosti →
  `scripts/kombinace_test.py` otestoval všech 9 208 kombinací, které jdou z dat Binance (16 s díky numba) →
  `scripts/kombinace_vyhodnoceni.py`: výběr top 10 jen na 2021–23, ověření 2024–26, deflated Sharpe, permutace, Monte Carlo challenge.
- Výsledek: **0 vítězů.** Medián −9,8 bps/obchod po nákladech, −0,9 bps i před náklady. Order flow spouště nejsou lepší než
  obyčejný dotyk úrovně. Nejlepší kandidát K12487: OOS +4,7 bps, Sharpe 0,16, pravděpodobnost 2-Step 2,9 % (náhoda 1,9 %).
  Detail: `docs/test-kombinace-2021-2026.md`.
- Zamítnuto: Deribit (DVOL/GEX) – z prostředí nedostupný; aggTrades (T7) – velký objem dat, bez šance na změnu závěru,
  protože ani hrubý výsledek spouští není kladný.
- Chyba během práce: cache numba zapekla nulové náklady → opraveno, viz `journal/chyby.md`.

## 16. Test S5 „Odraz na VWAP ve směru trendu“ (16. 12. 14:15–14:30)
- Zadání: Duyova strategie, předregistrovaná v `docs/strategie-duy-v1.md` (32 variant). Pravidla po výsledcích neměněna.
- Postup: `scripts/test_s5_vwap.py` na stejných datech jako test kombinací, funding podle skutečných sazeb, výběr na 2021–23,
  ověření 2024–26, deflated Sharpe N = 32, permutace, Monte Carlo HyroTrader 2-Step a 1-Step.
- Výsledek: **neprošla**, všechny varianty záporné. Diagnostika bez nákladů: úspěšnost ~33 % při 2R = nulová hrubá výhoda.
  Medián stopu 21 bps, náklady ~13 bps na ztrátový obchod. Detail `docs/test-s5-vwap.md`.
- Chyby během práce: časy převedené přes `asi8` byly v sekundách místo nanosekund (pandas 2.x) → 0 obchodů. Opraveno převodem na datetime64[m].

## 17. Test Hull Suite (TradingView) na BTC denních svíčkách (16. 12. 15:45)
- Zadání: čísla pro „Hull Suite Strategy“ (HMA 55, jen long / long-short) s náklady a fundingem, srovnání s buy & hold a MA50.
- Postup: `scripts/test_hull_suite.py`, perp 2021–11/2026 + spot 1d od 2017 (staženo z data.binance.vision), IS/OOS, citlivost délky, MC HyroTrader.
- Výsledek: Hull55-A IS −22,48 % CAGR, OOS +17,93 %. MA50-A je stejně dobrý nebo lepší. 2-Step ~17 % při páce 1×. Detail `docs/test-hull-suite.md`.

## 18. Předregistrace S6 (17. 12. 2026)
Hull Suite test (16. 12., větev h53hpo) ukázal, že denní trend je zatím nejlepší, ale obchod celým kapitálem neprojde 5% denním limitem.
S6 = MA50 / MAX(10) denně + velikost podle ATR stopu + Duyovo riziko 1 % → 0,5 % → pauza. 8 variant + žebřík propadu na vítězi.
BTC OOS 2024–26 je už „vypálený“ (MA50 viděn v Hull testu), proto je čistý vzorek ETHUSDT perp. Detail: docs/strategie-s6-denni-trend.md.
Kontext: TikTok shrnutí mikrostruktury (Lillo-Farmer, Bouchaud, Tóth, Cont OFI, Wyart) potvrzuje náš nález, že order flow vysvětluje současný pohyb, ne další → order flow jen jako filtr režimu.

## 19. Test S6 denní trend (17. 12.)
- Podle předregistrace `docs/strategie-s6-denni-trend.md`: 8 variant + žebřík, BTC i čisté ETH perp (staženo nově), MC HyroTrader s blokovým bootstrapem a pravidlem 30 dní.
- Výsledek: neprošla (2 z 5). Kladný Sharpe ~0,7 a DD do 6 % na obou trzích, ale 2-Step ≈ 0 % kvůli pravidlu 30 dní a nízkému výnosu. Detail `docs/test-s6-denni-trend.md`.

## 16. Kvantová znalostní báze, cyklus 1 (17. 12. 2026)
- Zadání Duye: jen studium (žádné testy), úroveň quant/market maker, jen volné legální zdroje.
- Založeno `knihovna/kvant/` (README = obsah a pravidla zápisu). Kapitola 01: anatomie LOB a tvorba ceny.
- Postup: kontrola existujících karet (cont-2014, v2A, v2B, aby se neopakovaly) → výběr 5 základních prací
  (Gould 2013, Bouchaud–Farmer–Lillo 2009, Wyart 2008, Cont–Stoikov–Talreja 2010, Tóth 2011) → čtení přes
  web-fetch (arxiv.org je v prostředí vlákna blokovaný pro curl) → zápis rovnic, předpokladů, čísel a hloubky čtení.
- Co se nepovedlo: Glosten–Milgrom, Roll a propagátor z BFL za limitem čtení → označeno [Z PAMĚTI – ověřit], přesunuto do kap. 02–03.
- Nalezen překlep ve Wyart 2008 (b' 0,53 vs. 1,80) a nesoulad R_ℓ v MRR mezi BFL a Wyart.

## 20. Test S7 trend + carry, miliony scénářů (17. 12. 21:40–22:15)
- Podle `docs/strategie-s7-prereg.md`: fáze A (S7 1/1,5/2 %), B (1 080 variant, PBO CSCV, DSR s efektivním N, plató), C (1 000 000 cest
  na firmu × riziko × typ, bez výhody, stres dny, bloky 10/40, kontrola vzorcem bariéry). `scripts/test_s7.py`.
- Výsledek: neprošla (1 z 9). OOS Sharpe 0,26–0,37, DD 6–7 %, PBO 0,90, DSR 0,33, permutace p 0,18, projití max 15,6 % vs 5,7 % bez výhody.
- Rozdíl vzorec vs MC (77 vs 16 %) vysvětlen časovým limitem 730 dní (ověřeno simulací Brownova pohybu), ne chybou.

## 21. Diagnóza backtestů a test S8 (17. 12. 22:05–22:45)
- Zadání Duye: „co děláme špatně, co zlepšit, naprav to“. Prošel jsem kód S6/S7 a výsledky S1–S7.
- Spočítal jsem laťku: `scripts/challenge_matematika.py` (MC FTMO 2-Step, Sharpe × volatilita × okno 6 m / 1 rok / 5 let,
  i nová pravidla 10/6 % a 3 % denně). Výsledek: do 6 měsíců s šancí ≥ 40 % je potřeba Sharpe ~1,0; štěstí projde v ~21 %.
- Předregistrace S8 (commit 07b76a3) → test S6 beze změny na NQ 2010–11/2026 (`scripts/test_s8_nq_trend.py`): Sharpe −0,10, 0 z 6 kritérií.
  Kontrola motoru jednoduchým výpočtem close-to-close (L+S 0,18, long 0,85, držení 0,92) potvrdila směr.
- Nalezené chyby: S6 denní výnos jako rozdíl equity (< 5 % vliv), MC limit 730 dní, malá velikost pozic vůči cíli. `journal/chyby.md`.
- Nezávislý audit S8 dělal agent Auditor backtestu (souběžně).
- Doporučení: šíře (trend na 15–25 trzích FTMO, denní data z Databento kreditu se souhlasem), rozhodnout časový rámec,
  zamknout poslední rok dat jako finální kontrolu. `docs/diagnoza-backtestu.md`.

## 22. Test S9 trend na 30 trzích (18. 12. 21:40–22:40)
- Cena dat přes `metadata.get_cost` (zdarma): 23 trhů 1,80 USD, 30 trhů ~2,1 USD; Duy schválil „obojí“. Stáhl jsem 30 trhů `.v.0` + `.v.1`
  (3,10 USD), druhý kontrakt kvůli přesnému rolování (výnos z téhož kontraktu; oprava chyby S8).
- Kontrola dat (`vysledky/s9_kontrola_dat.csv`), pak zamčená předregistrace (commit d3bbd9b), pak výpočet (`scripts/test_s9_trhy.py`).
- Výsledek: A Sharpe −0,72, B −0,54, žádný trh po korekci, zamčený rok neotevřen. Rozpad nákladů ukázal hrubou výhodu TSMOM 0,42
  a že přirážka CFD ničí klidné trhy. `docs/test-s9.md`.
## 18. 12. 2026 – agent Quant researcher (`/quant`)
- Zadání: Duy poslal přepis videa „jak se stát quant researcherem“ a chtěl agenta, který bude dělat quant researchera a hledat na internetu.
- Z videa převzato do metody: problém, který stojí za to A je řešitelný; kritické čtení předpokladů a „future work“; disertace (nedávné nebo zakladatelské); základy před módou (žádné LSTM předpovědi); rozumět, ne přepisovat.
- Vytvořeno: `.claude/agents/quant-researcher.md`, `.claude/skills/quant/SKILL.md`, `scripts/hledej_studie.py --arxiv` (+ výpis abstraktu a odkazu).
- Zkušební běh: `knihovna/vyzkum/2026-12-18-swing-kalendarni-efekty-nq.md` (kalendářní efekty NQ/ES). Pre-FOMC a overnight drift zahozeny (po zveřejnění zmizely, sekundární zdroje), TOM = jediný kandidát na rychlou kontrolu hrubý zisk vs. náklady. Poučení: cloud blokuje repec/newyorkfed/univerzity → agent má brát abstrakty z OpenAlex/arXiv jako primární zdroj.

## 17. Instalace skills (18. 12. 2026)
- Zadání Duye: stáhnout skills ze 7 GitHub repozitářů do repa a říct, co který dělá a jak pomůže.
- Postup: klon všech 7 → kontrola licencí (vše MIT / Apache 2.0) → přečtení SKILL.md a hledání podezřelých
  příkazů ve skriptech → výběr 15 skills pro cíl (riziko, backtest, prop firma) do `.claude/skills/`.
- Zamítnuto: ~225 skills mimo cíl (investiční bankovnictví, poradenství, compliance USA), protože by každá session
  platila tokeny za jejich popisy. Jsou v katalogu v `docs/skills-prehled.md`.
- Testy cizí knihovny quantdesk zatím nespuštěny.

## 18. 12. 2026 – rešerše 5 témat a 4 hrubé kontroly na NQ
- 5 agentů quant-researcher (sonnet, ≤ 8 hledání) → `knihovna/vyzkum/2026-12-18-*.md`, přehled `…-prehled-5-temat.md`. Jen abstrakty.
- Kontroly `scripts/rychle_kontroly_nq.py` → `docs/rychle-kontroly-nq.md`: přelom měsíce bez výhody nad drift; převažování a návrat po −2σ fungovaly do 2019 (t 2,3 / 2,2), po 2020 zmizely. Poslední rok zamčený. +15 pokusů.
- 18. 12. 23:05 Replikace NBER w33554 (PDF nahrál Duy, agent přečetl celé) na ES+ZN 2010–11/2025: čistý Sharpe 0,99, po zveřejnění 0,43–0,50, korelace s ES 0,06 → `docs/replikace-nber-prevazovani.md`. Zatím ne plný backtest.
- 18. 12. 23:25 S12 (převažování na US500 CFD): předregistrace → soud (1 kolo + soudce, 10 úprav) → zamčeno → test. NEPROŠLA 1/10: hrubý Sharpe 0,89, čistý 0,15 – swap CFD za noc sní výhodu. Holdout neotevřen. Další: FTMO Futures (bez swapu). `docs/test-s12.md`.
- 18. 12. 23:30 S13 (převažování jen během seance, ES konfirmačně) NEPROŠLA 1/7, čistý Sharpe 0,16. `docs/test-s13.md`.

## 19. 12. 2026 – S13 v2 (soud + walk-forward optimalizace) NEPROŠLA 3/10
Soud runs/S13v2/ (obhájce, žalobce, 2 kola, soudce opus) → povolen úzký test: 4 okna ES, výběr IS 2010–16, kotvený WF 2017–11/2025,
PBO 16 bloků, DSR N 141, NQ potvrzení, náklad s tickem. Zamčeno (3789b67), pak běh. Čistý OOS Sharpe 0,07, hrubý 0,36, FTMO = nula.
Poplatek FTMO Futures na ftmo.com nenalezen → ODHAD 5 USD/RT. Detail docs/test-s13v2.md. Převažování fondů pro FTMO definitivně uzavřeno.
## 20. 12. 2026 – N7: TikTok @kovaalpha, ORB na akciích ve hře
- Snímky od Duye → strategie = Zarattini, Barbon, Aziz 2024 (SSRN 4729284). Abstrakt přes RePEc potvrdil 1 600 %+, Sharpe 2,81, S&P 198 %.
- Plný text nedostupný (SSRN 403, St. Gallen mimo síť) → detaily jen ze sekundárních zdrojů (CXO, QuantConnect), označeno D.
- Rozbor slabin (páka, skluz vs. stop 10 % ATR, survivorship, FTMO páka 1:1 na akcie, denní limit 3 %) a odhad ceny dat
  v `knihovna/neoverene/REGISTR.md` (N7). Nic netestováno, nic nezaplaceno.
- N8: celý účet @kovaalpha stažen (yt-dlp seznam + obrázky z dat stránky, Duy povolil hosty TikToku), 333 slidů přečetli 4 agenti,
  výsledek `knihovna/neoverene/kovaalpha-ucet.md`. Nejlepší nový kandidát: noise-area intradenní momentum US100/US500. Netestováno.

## 20. 12. 2026 – S14: noise-area intradenní momentum na NQ (z TikToku @kovaalpha → Zarattini, Aziz, Barbon 2024)
- Předregistrace zamčena (860a14b), test 19 s. OOS 2019–11/2025 čistý Sharpe 1,21 (t 3,1), 2× náklady 1,02, permutace p 0,0008.
- NEPROŠLA 6/8: DSR 0,73 (N 107) a FTMO 6 měs. (chybně malá velikost, zapsáno v journal/chyby.md). Bez časového limitu 85 % vs 1 %.
- IS 2010–18 jen 0,25 → riziko režimu. Další krok: S14b (ES + NQ, velikost pro FTMO, audit kódu), holdout zamčený. Soud se tentokrát nekonal (šetření tokenů).
- S15 (20. 12.): Instagram @danielbuilds.ai, IBS a Turnaround Tuesday na NQ (náhrada S&P/DAX). Obě NEPROŠLY (3/7, 4/7):
  čísla z reelu sedí, ale IBS = hlavně beta, TT malý výnos; FTMO 6 m ~0 %. Zlato, USD/JPY, DAX netestovány (chybí data/klíč).
- S16 (20. 12.): zlato kanál 175 h a USD/JPY denní rozsah (Instagram), hodinová data Databento 1,28 USD. Obě NEPROŠLY (1/7, 3/7);
  tvrzení „10 z 11 let ziskových“ nesedí (4/10, 6/10). Zápis i do journal/chyby.md.
## 18. MCPT – permutační test celé optimalizace (18. 12. 2026)
- Zdroj: přepis videa neurotrader888 (vložil Duy) + repo neurotrader888/mcpt (MIT) → `vendor/mcpt/`.
- Postup: přečten celý přepis a `bar_permute.py`, porovnáno s naší permutací (posun signálu v S6/S7), DSR a PBO.
- Závěr: nové je opakování optimalizace na permutovaných cenách; slabina = ničí shluky volatility. Detail
  `docs/mcpt-permutacni-test.md`. Nic nespuštěno. Původně zadané video (Aman Manazir, kariéra quanta)
  z cloudu nejde stáhnout, přínos odhadem malý.
- 18. 12. (doplněk): 7 přepisů videí QuantPad/OFI → `docs/videa-quantpad.md`. Nový kandidát ORB + velký overnight gap (NQ), čeká na OK.
- 18. 12. S10 (ORB + velký gap, NQ): předregistrace → test 8 s → NEPROŠLA 2/6 (docs/test-s10.md). Holdout neotevřen.
- 18. 12. Soud strategií: agenti `.claude/agents/obhajce|zalobce|soudce.md`, postup `.claude/skills/soud/`. První soud nad návrhem S11 → „upravit a pak testovat“, 11 úprav zapracováno.
- 18. 12. S11 (momentum poslední půlhodiny NQ): NEPROŠLA 0/9 (docs/test-s11.md). Počítadlo pokusů N = 107.
- 20. 12. Kanál Václav Kuchryk: 31 videí přes Gemini → docs/videa-kuchryk.md + knihovna/videa/kuchryk/. Hlavní nové: portfolio nekorelovaných strategií, krypto universe top 50, stop dle typu strategie.

## 20. 12. 2026 – 6 studií z fotek (RL, LOB, LLM agenti)
Duy poslal fotky 6 studií. Nalezeny přes OpenAlex, staženy z arXiv/ACL (zdarma), každou celou přečetl agent (sonnet).
Karty + souhrn: knihovna/studie-2026-12-20/. Žádná strategie; převzaty metody (pásmo bez obchodování, skluz dle velikosti, N pro LLM kandidáty).
