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

## 15. Předregistrace S6 (17. 12. 2026)
Hull Suite test (16. 12., větev h53hpo) ukázal, že denní trend je zatím nejlepší, ale obchod celým kapitálem neprojde 5% denním limitem.
S6 = MA50 / MAX(10) denně + velikost podle ATR stopu + Duyovo riziko 1 % → 0,5 % → pauza. 8 variant + žebřík propadu na vítězi.
BTC OOS 2024–26 je už „vypálený“ (MA50 viděn v Hull testu), proto je čistý vzorek ETHUSDT perp. Detail: docs/strategie-s6-denni-trend.md.
Kontext: TikTok shrnutí mikrostruktury (Lillo-Farmer, Bouchaud, Tóth, Cont OFI, Wyart) potvrzuje náš nález, že order flow vysvětluje současný pohyb, ne další → order flow jen jako filtr režimu.

## 16. Kvantová znalostní báze, cyklus 1 (17. 12. 2026)
- Zadání Duye: jen studium (žádné testy), úroveň quant/market maker, jen volné legální zdroje.
- Založeno `knihovna/kvant/` (README = obsah a pravidla zápisu). Kapitola 01: anatomie LOB a tvorba ceny.
- Postup: kontrola existujících karet (cont-2014, v2A, v2B, aby se neopakovaly) → výběr 5 základních prací
  (Gould 2013, Bouchaud–Farmer–Lillo 2009, Wyart 2008, Cont–Stoikov–Talreja 2010, Tóth 2011) → čtení přes
  web-fetch (arxiv.org je v prostředí vlákna blokovaný pro curl) → zápis rovnic, předpokladů, čísel a hloubky čtení.
- Co se nepovedlo: Glosten–Milgrom, Roll a propagátor z BFL za limitem čtení → označeno [Z PAMĚTI – ověřit], přesunuto do kap. 02–03.
- Nalezen překlep ve Wyart 2008 (b' 0,53 vs. 1,80) a nesoulad R_ℓ v MRR mezi BFL a Wyart.

## 17. Vlákno pro neověřené zdroje (17. 12. 2026)
- Zadání Duye: jedno vlákno, kam posílá obsah z TikToku a od jiných lidí; brát jako neověřené, ověřit původ,
  otestovat, omyly brát jako učení, dobré převzít. Aktualizovat „mozek“ (MOZEK.md).
- Postup: sepsal jsem pravidla `knihovna/neoverene/POSTUP-OVERENI.md` (kroky 1–6, známky A–E, varovné znaky)
  a registr `knihovna/neoverene/REGISTR.md`. N1 = série @zscored (rozbor v7), N2 = text od Gemini o rychlosti.
- N2 ověřeno webem: fyzika vlákna (CommScope, TeleGeography, arXiv 1811.10737) a měření Claude Haiku 4.5
  (Artificial Analysis, DEV Community). Gemini má v jádru pravdu, jen podcenil dobu do prvního slova (ve skutečnosti cca 0,7–1 s).
- Nic se netestovalo na datech (testy jen na výslovný pokyn).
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

## S14b pásmo šumu NQ + ES, velikost FTMO (20. 12. 2026)
- Předregistrace → soud (obhájce, žalobce, soudce; 1 kolo kvůli tokenům) → 7 povinných úprav (korelace NQ/ES 0,92, laťka DSR ≈ Sharpe 1,6,
  test mechanismu, bez 10 nejlepších dnů, rolování ES, pásmo vol FTMO, URL pravidel) → zamčeno acf28a0.
- ES.v.0 1m z Databento za 21,04 USD (Duy schválil kartou), holdout oddělen do zvláštního souboru před analýzou.
- `scripts/test_s14b.py`: NQ část ověřena proti S14 (Sharpe 1,21 shodně). Výsledek 7/10, neprošla (ES t 1,96, DSR 0,59, mechanismus a).
- Audit agentem Auditor: bez chyby měnící verdikt. `docs/test-s14b.md`.

## 20. 12. 2026 – 6 studií z fotek (RL, LOB, LLM agenti)
Duy poslal fotky 6 studií. Nalezeny přes OpenAlex, staženy z arXiv/ACL (zdarma), každou celou přečetl agent (sonnet).
Karty + souhrn: knihovna/studie-2026-12-20/. Žádná strategie; převzaty metody (pásmo bez obchodování, skluz dle velikosti, N pro LLM kandidáty).

## 20. 12. 2026 – Video „efficiency ratio + logistická regrese“ (NQ): ZAMÍTNUTO soudem
Snímky od Duye; vzorce = Kaufman ER + logistická regrese. Kontrola na NQ 2010–11/2025 (scripts/er_nq_kontrola.py): OOS AUC 0,529, autokorelace ER −0,07.
Zdroj sám: Sharpe 1,42 → 1,43 za celé období. Soud runs/ER-zdroj/ (obhájce, žalobce, soudce): zamítnout, jistota 80 %. Do N se nepočítá.
## S17 simulace NQ + zlato pro 1 mil. USD ve FTMO (20. 12. 2026)
Duy chtěl vidět „naše čísla“ vedle TikTok účtů NQ+zlato (N16, N17). Pravidla S14 beze změny i na zlatě, 1/2020–11/2025 (holdout zamčený,
Duy zvolil na kartě). GC 1m stáhlo vlákno S9 (9,03 USD). Výsledek `docs/sim-s17-nq-zlato-ftmo.md`. Není to test s verdiktem
(žádná předregistrace), jen popis; zlato přidává diverzifikaci (korelace ~0), ale samo je slabé.
## 20. 12. 2026 večer – úklid MOZEK.md, pravidlo jednoduchosti, odpovědi na Duyovy otázky
- Zdroje ověřené přes OpenAlex: DeMiguel, Garlappi, Uppal 2009 (doi 10.1093/rfs/hhm075), Bailey, Borwein, López de Prado 2016
  (doi 10.21314/jcf.2016.322), Savor & Wilson 2013 (doi 10.1017/s002210901300015x), Moreira & Muir 2017 (doi 10.1111/jofi.12513),
  Kaminski & Lo 2014 (doi 10.1016/j.finmar.2013.07.001).
- RR S14 spočítáno z `vysledky/s14_obchody.csv` (čisté výnosy): win 37,7 %, průměrný zisk/ztráta 1,94, PF 1,17.
- MOZEK.md: zkrácena BTC éra (5.1, 5.3, 5.4) a prop firmy, doplněna S14b, PR 17/20, nová sekce 5.8, další krok S14c místo S14b.
- CLAUDE.md: pravidlo jednoduchosti (málo parametrů, každá varianta je pokus do N).
- Zamítnuto: přesun starých dokumentů do archivu (odkazují na ně POSTUP a předregistrace; historie musí zůstat dohledatelná).

## 21. 12. 2026 – plán „co chybí“ bod 1 a 2
- Bod 1: `docs/jak-backtest-lze.md` (16 způsobů, jak backtest lže; zdroje Bailey & López de Prado 2014, Bailey a kol. 2016,
  Harvey, Liu, Zhu 2016, DeMiguel 2009, ověřeno přes OpenAlex). Nezávislý audit S14/S14b podle něj: `docs/audit-s14-podle-seznamu.md`
  (verdikt beze změny; 5 oprav před S14c).
- Bod 2: `docs/ftmo-naklady-us100.md` z oficiálního API FTMO (komise 0, swap, obchodní doba). Spread API neposílá → změřit v paper tradingu.
  Zamítnuto: hledat spread v JS stránky FTMO (načítá se živě, ne z dat).

## 21. 12. 2026 – bod 3: kalendář zpráv 2010–2026
- `scripts/kalendar_zprav.py` → `config/kalendar_historie.csv`: FOMC z federalreserve.gov, CPI a NFP z ALFRED (vintage = den zveřejnění).
- Zamítnuto: bls.gov (blokuje automatický přístup), FRED kalendář (načítá se jen v prohlížeči), FRASER (jiná struktura stránek).
- Kontrola: 12 CPI a 12 NFP ročně (2025 jen 11 kvůli zastavení vlády), FOMC 8 ročně + mimořádná 2020; 5 nepolitických prohlášení Fedu označeno FED_jine.
- Výsledky S14 ve dny zpráv záměrně nepočítány před předregistrací S14c.

## 21. 12. 2026 – bod 4 a 5: stínový paper trading S14 + deník
- `paper/s14_papir.py`: Yahoo 1m NQ=F → stejná funkce jako backtest → deník `/mnt/project-files/paper/denik.md` + CSV, srovnání s backtestem.
- Ověření shody: 107 dní 2024 na Databento datech, rozdíl ≤ 0,15 bp. Prvních 3 dny (16.–18. 12. 2026): 3 obchody, účet +0,67 % (malý vzorek, nic neznamená).
- Zamítnuto: yfinance knihovna (stačí přímé JSON API), MT5 v cloudu (běží jen na Windows) → MT5 až na Duyově počítači.

## 21. 12. 2026 – S14c: velikost podle síly dne, dny zpráv, posun stopu (Duyovo zadání)
- Předregistrace → soud (1 kolo + soudce, 7 povinných úprav) → zámek 3d6f368 → test `scripts/test_s14c.py` → `docs/test-s14c.md`.
- A NEPROŠLA 7/10, ale zlepšila IS z 0,25 na 0,66 (p 0,0003) a OOS na 1,33; FTMO 12 m 3,0 → 10,6 %. B a C bez efektu.
- Zamítnuto: přelaďovat A po testu (normalizace expozice) – pravidla zamčena; chyba zapsána do `journal/chyby.md`.

## 21. 12. 2026 – Risk management: věda + pod-fondy + slavní manažeři
4 agenti paralelně (velikost pozice, propady a stopy, pod-fondy, slavní manažeři), zdroje OpenAlex/arXiv/volné články, paywall neobcházen.
Výstup knihovna/risk-management/ (0-souhrn.md + A–D + sim_cil_vs_limit.py). Podložené: zlomek Kelly, 1/N, vol targeting ořezává extrémy, kontrola propadu.
Anekdoty: PTJ, Druckenmiller, čísla Millennia (jen z druhé ruky). Návrh pravidel pro FTMO je ODHAD, ověřit na dnech S14.
## 21. 12. 2026 – S14d: bez stopu (D) a A2 (Duyovo zadání 1:15)
- Předregistrace `docs/strategie-s14d-prereg.md`, soud před testem (`runs/S14d-soud/`, 8 povinných úprav), zámek a461546.
- Test `scripts/test_s14d.py`: základ shodný se S14 (4e-16). D: OOS 0,80 vs. 1,21, max DD 13,7 vs. 6,3 % (předpověď Kaminski & Lo splněna).
  A2 (c = 1,0721, expozice IS 1,0): OOS 1,33, FTMO 10,6 % < 13 %, DSR 0,80 < 0,95 → NEPROŠLA 6/8, holdout zavřený.
- Po testu: nezávislý audit (čísla sedí, bez look-ahead) + Býk ∥ Ďáblův advokát (`runs/S14d-soud/`). Shrnutí `docs/test-s14d.md`.
- Zamítnuto: odstranit stop. Ponecháno: A jen jako stín v paperu. Nová hypotéza (netestovat na stejných datech): méně vstupů za den.
- Risk management v1: `docs/risk-management.md` (5 úrovní, škálování; hodnoty ODHAD k testu).

## 21. 12. 2026 – S14e: risk pravidla jako pojistka (Duy 1:24)
- Pravidla z `docs/risk-management.md` sladěná s rešerší quant researchera; předregistrace, soud (upravit a testovat, 6 úprav), zámek fbbed14.
- Test 19 s, základ reprodukován (3,005 %, −1,79 %). Audit: nezávislý MC v pythonu sedí, look-ahead prošel.
- Výsledek: DOPLNIT DŮKAZ. IS ztráta financovaného účtu 8,9 → 0,5 %, výnos stejný. R2 nese efekt, R3 v challenge škodí (pauza = neprojití).
## 21. 12. 2026 – Audit S14 proti studii (Duy 10:04: data nekupovat, ověřit VWAP a nástroje)
- Plný text studie zdarma z alexandria.unisg.ch (str. 6–14). Pravidla porovnána s `test_s14_noise_area.py` řádek po řádku.
- σ, hranice s mezerou, časy HH:00/HH:30, stop jen v kontrolách, VWAP stop max/min, VWAP z RTH, velikost min(4, 2 %/σ14) = shoda.
- Chyba: vstup i pod VWAP (13 % vstupů) a výstup + znovuvstup ve stejné kontrole (11 %). Oprava „cílová pozice“: IS 0,24 → 0,46, OOS 1,21 → 1,33 (t 3,41), bez nového parametru; plná kritéria ještě ne. N = 121. Detail `docs/audit-s14-vs-studie.md`.

## 21. 12. 2026 – Rešerše: jak zlepšit S14
4 agenti quant-researcher (navazující studie, protistrana, velikost, další trhy). Souhrn knihovna/vyzkum/2026-12-21-s14-souhrn.md.
Zdroj peněz = nucený účastník (záporná gamma dealerů, pákové ETF). Kandidáti: šíře (GER40/UK100/JP225), NR4, GEX jako zesílení, ranní vol. Nic netestováno.
## 21. 12. 2026 – S14f: plný test opravené S14 (Duy 10:10 „chci opravenou verzi“)
- Prereg zámek bc248db (jediná změna = cílová pozice podle studie, N 121). Bez soudu: jde o opravu věrnosti studii, ne nový nápad.
- Výsledek 6/8 (jako S14): OOS 1,33 t 3,41, DSR 0,82, FTMO 6 m 0 % (malá zamčená velikost), bez limitu 91 %. Paper trading přepnut na S14f. Detail `docs/test-s14f.md`.


## 21. 12. 2026 – S18 přelom měsíce: staženo před testem
- Duy zvolil „víc nezávislých strategií“. Kandidáti ověřeni přes OpenAlex: pre-FOMC drift zamítnut (Kurov a kol. 2021: zmizel),
  přelom měsíce (McConnell & Xu 2008, Ogden 1990, Etula a kol. 2020) → předregistrace `docs/strategie-s18-prereg.md`.
- Soud před testem: žalobce našel, že stejný efekt už zamítla rychlá kontrola 18. 12. (`docs/rychle-kontroly-nq.md`). Ověřeno → staženo, netestováno.
- Quant researcher (21. 12.): žádný silný nezávislý kandidát; nejlepší G10 carry. Ověřeno v API FTMO: swap vyplácí nanejvýš ~1,5 %/rok
  (AUD/JPY), u většiny párů platíme oběma směry → carry zamítnut bez testu (`knihovna/vyzkum/2026-12-21-nezavisle-strategie.md`).

## 21. 12. 2026 – S19: S14 na zlatě na nových datech (NEPROŠLO)
- Data GC 2010-06..2019-10 koupena za 11,84 USD (Duy schválil cenu), audit dat před zámkem; soud (upravit a testovat, 6 úprav), zámek e625105.
- Výsledek: zlato Sharpe −0,02 (poloviny 0,42 / −0,48), 2× náklady −0,85, p 0,52 → NEPROŠLO; portfolio s NQ se neposuzuje. Audit: skutečný neúspěch.
- Závěr: zlato 2020–25 (0,41) byl režim; simulace S17 (FTMO 43 %) neplatí. Jediný zdroj nad nulou zůstává S14 na NQ.

## 21. 12. 2026 – S14g walk-forward S14f (Duy: „ladit na novějších datech kvůli aktuálnosti?“)
Předregistrace + soud (obhájce ∥ žalobce → soudce: přidat náhodnou kontrolu, prahy +0,10/+0,05, 2× náklady ≥ 0,5) → zámek 6197575 →
`scripts/test_s14g.py`. Výsledek: pevná S14f zůstává (p 0,14; 2019+ WF horší). 2020–11/2025: WF 1,33 vs pevná 1,48. Klouzavé okno od
2022 honilo krátká okna a 2025 prodělalo. Detail `docs/test-s14g.md`. N = 122.

## 21. 12. 2026 – S14f na zamčeném roce 12/2025–11/2026 (Duy 10:39: „Ano, jen pevná S14f“)
Prereg zamčen f5ef8d7 před otevřením (laťka Sharpe > 0, ≥ 0,5, 2× náklady > 0), bez soudu (žádný nový parametr). Výsledek: Sharpe 1,19
(2× náklady 1,11, NQ držení 0,28) → POTVRZENO. FTMO s R1+R2 za ten rok fáze 1 +6–7 %, bez porušení. Holdout spotřebován. `docs/test-s14f-holdout.md`.

## 21. 12. 2026 – Strážce dat (Duy: „testovat různé strategie na stejných datech, ale správně a opakovaně“)
`scripts/strazce_dat.py` + 7 testů: zámek předregistrace (hash), registr pokusů (N samo), DSR laťka, viděná zóna = jen KANDIDÁT.
Všechny zóny NQ 2010–11/2026 jsou už viděné; čistá je jen PAPER (od 12/2026). `docs/strazce-dat.md`, soud SKILL odkazuje.

## 21. 12. 2026 – S14f 2020–11/2026 souhrn pro Duye (viděná data, žádný nový test)
Velikost ze studie (2 % denní vol, páka ≤ 4): Sharpe 1,44, ročně 21,4 %, celkem +260 %, max DD −16 %; bez nákladů 1,56 / 23,5 % (náklady jen 1,8 %/rok).
NQ držení 0,79, 17,7 %/rok, DD −38,6 %. FTMO velikost + R1: 0,5 % vol 10,9 %/rok DD −8,5 %; 0,75 % 15,3 %/rok DD −10,6 %; 1 % 19,9 %/rok DD −11,6 %.
Roky: 2020 +20,5, 2021 +14,1, 2022 +25,1, 2023 +31,6, 2024 +31,4, 2025 +4,9, 2026 +15,4 %. Nízký zisk = malá velikost kvůli limitům FTMO, ne náklady.

## 21. 12. 2026 – Challenge do roka > 50 % (Duy 10:51)
Strategie beze změny; MC velikosti po fázích × pojistky × opakování (`scripts/challenge_do_roka.py`, `docs/challenge-do-roka.md`).
Zjištění: zabiják je denní limit 3 %; R2 brzdí. Kandidát: fáze 1 1,25 % vol + stop −2 %, fáze 2 0,75 %: ~55 % (Sharpe 1,0) až ~70 % (1,31)
do roka, 1,3–1,5 pokusu; štěstí 14–17 %. Zamítnuto: stop −2,5 % (bez rezervy na skluz), vol > 1,5 % (kraj mřížky, poplatky).
Paper: stínový sloupec ucet_CH_pct. N +1 (rodina velikostí) → 124.

## 21. 12. 2026 – S20: S14f na Nikkei (NKD 1m, 13,25 USD, Duy schválil)
DAX zamítnut (Eurex na Databento až od 3/2025). Kontrola dat → prereg → soud (k1 ≥ 0,3, likvidita, korelace t±1, seance 15:30) → zámek 0ee7804
→ test přes strážce. Výsledek NEPROŠLO: čistě −1,03, hrubě 0,95; náklady NKD 2,7–4,2 bp/stranu zabíjejí signál. N = 126. `docs/test-s20.md`.

## 21. 12. 2026 – S21: S14f + potvrzení ES (Duy: „trh, co koreluje s Nasdaqem, pomůže?“)
Prereg → soud (AND, p < 0,05, ≥ 10 % vyřazeno, challenge +10 p. b.) → zámek eae2bcb → test přes strážce. NEPROŠLO: 2010–18 0,75 vs 0,46,
ale 2019–25 1,21 vs 1,34 a 2023–25 1,01 vs 1,50; challenge do roka 62 % vs 70 %. S14f beze změny. N = 127. `docs/test-s21.md`.

## 21. 12. 2026 – RR S14f (Duy: průměrné a nejvyšší RR), obchody bez páky, po nákladech
2019–11/2026: 1 619 obchodů, úspěšnost 40,8 %, průměrný zisk 53,7 bp, ztráta −28,2 bp → RR 1,90 (medián 1,53), profit factor 1,31,
největší obchod +1 038 bp (≈ 37× průměrná ztráta), největší ztráta −238 bp; 10 % nejlepších obchodů = 265 % čistého zisku.
2010–2026: 3 357 obchodů, 38 %, RR 1,99, PF 1,22.

## 21. 12. 2026 – S22: S14f na zlatě (Duy: „nezkoušeli jsme nejlepší strategii na zlatě?“)
S19 měla starou chybu vstupu → S22 = S19 s opraveným vstupem, 0 nových parametrů, zámek 190a00e, přes strážce. NEPROŠLO: čistě 0,22
(poloviny −0,01 / 0,45), hrubě 0,88, 2× náklady −0,44, p 0,19. Holdout zlata neotevřen. N = 128. `docs/test-s22.md`.

## 21. 12. 2026 – Pokus zabít S14f (Duy: „zkusit tu strategii zabít na Nasdaqu“)
`scripts/zabij_s14f.py`: bez top dní, náklady 2–6×, nejhorší cena minuty, long/short, krize, MC propad. Přežila vše kromě plnění za nejhorší
cenu minuty (−1,40) a nákladů ≥ 3× na celém období (2019+ drží i 3×: 1,00). Laťka pro FTMO: spread + skluz ≤ ~1,1 bodu/stranu. `docs/zabij-s14f.md`.

## 21. 12. 2026 – Spready FTMO z internetu (Duy: „prohrab internet“)
propspread.com/live (živě), fxverify, GitHub bot: US100 ~1,5–1,7 bodu (≈ 2× náš model), XAUUSD 42,5 ¢ (1,6×), JP225 ~10 (neověřeno).
S14f při 2–2,5× nákladech: Sharpe 1,15–1,07, challenge do roka ~58–61 % (ODHAD). Zlato a Nikkei na FTMO nepoužitelné. `docs/ftmo-spready.md`.

## 21. 12. 2026 12:10 – Soulad S14f s pravidly FTMO (Duy: „nesmí porušit pravidla FTMO“)
- Přečteny oficiální stránky FTMO (zakázané praktiky, trading objectives, Swing FAQ, symboly a hodiny US100.cash), stav 21. 12.
- Nalezeno: pravidlo „gap trading“ zakazuje otevírat obchody ≤ 2 h před zavřením trhu na ≥ 2 h (pátek, svátky) a při velkých plánovaných zprávách.
  S14f otevírá až do 15:30 ET → v pátek 15:00/15:30 porušení; FOMC 14:00 ET riziko.
- Oprava provozu (ne ladění): pátek/před svátkem bez vstupu 15:00+, v den FOMC flat od 13:30. Cena: Sharpe od 2020 1,44 → 1,40 (1×), 1,31 → 1,27 (2×).
- Zapojeno do paperu (paper/s14_papir.py přes scripts/ftmo_soulad_s14f.py). Consistency pravidlo u výplat: nejasné u 2-Step, ověřit u podpory.
- Podrobně docs/ftmo-soulad-s14f.md.

## 21. 12. 2026 12:35 – Velké dny S14f a výsledky velkých firem (diagnostika, ne test)
- Velké dny (≥ +2 % účtu při 1 % denní vol): od 2020 ~8 ročně (6–12), ≥ +4 % ~1 ročně. Dávají ~26 % ročně, celý rok 20,5 % → ostatní dny dohromady ~−5 %.
- Výsledky 7 největších firem Nasdaqu (NVDA, AAPL, MSFT, AMZN, GOOGL, META, TSLA; data yfinance, den reakce = další seance po zveřejnění po zavření), 2015–11/2026:
  244 dní, průměr S14f +0,13 % vs ostatní +0,07 %, velký den 7,4 % vs 3,3 %; rozdíl NEPRŮKAZNÝ (p 0,34).
- Závěr: S14f už tyto dny chytá sama (jde po pohybu, nepotřebuje vědět proč). Případné „větší sázka v den výsledků“ = nový parametr na viděných datech → jen kandidát s preregistrací. Počítá se jako pohled do dat (N ≈ 129).

## 21. 12. 2026 12:45 – S23 (výsledky velkých firem), Duy OK 12:32
- Prereg 7941ae9 (pevně ×1,5, žádné ladění), kalendář výsledků z yfinance (config/vysledky_firem.csv).
- 5/5 srovnávacích kritérií, ale malé: Sharpe 2019+ 1,11→1,18 (2× náklady), challenge 61→63,5 %. DSR 0,68 → strážce NEPROŠLO absolutně, verdikt KANDIDÁT.
- Do paperu jako stín (ucet_S23_pct). Podrobně docs/test-s23.md. N = 129.

## 21. 12. 2026 13:05 – S24 S14f na Dow a Russell (Duy: „hledáme správný trh, Nasdaq není priorita“)
- Kontrola zdarma z denních dat (2016–11/2025): korelace trhů a náklady v % denního rozpětí: NQ 0,22, YM 0,41, RTY 0,48, GC 0,83, ES 0,85, HG 1,32, CL 1,96, SI 2,04 → komodity zamítnuty předem (náklady), Duy souhlasil s YM+RTY.
- Data YM+RTY 31,61 USD (kredit ~12 USD). Prereg c37bb9c. Motor ověřen na NQ (OOS 1,32).
- NEPROŠLA: YM OOS 0,04 (hrubě 0,41), RTY −0,71. Holdout neotevřen, OOS zóny označeny jako viděné. N = 131. Detail docs/test-s24.md.

## 21. 12. 2026 13:20 – S25: Markovovy režimy (HMM) na S14f (Duy 13:12 „použij nástroj správně … maximální jistota“)
- Rešerše praxe (filtrované ne vyhlazené pravděpodobnosti, přeodhad jen na minulosti, srovnání se základnou), prereg zámek bfbd4f8, přes strážce.
- 0/4: OOS Sharpe 1,33 → 0,45; režimy nemají stálý vztah k zisku (IS opačně než OOS); DSR 0,06, N 132. Žádný práh ani směr nepomohl. `docs/test-s25.md`.

## 21. 12. 2026 13:30 – Sebereflexe (Duy: „kde je chyba, kterou přehlížíme“)
- `docs/sebereflexe-2026-12-21.md`: 37 % ztrátových měsíců je matematika Sharpe 1,3; cesta dál = 2. nezávislá strategie + změřit provedení ve Free Trial, ne další filtry na S14f.

## 21. 12. 2026 17:30 – 6 YouTube kanálů (SMB, Raffaello, IQ Capital, Lewis Jackson, BMG, playlist)
- yt-dlp výpis kanálů (2 645 videí) → výběr 308 (malé celé, SMB/Lewis podle názvu) → Gemini `watch` se skeptickou otázkou → 180 hotovo, pak limit 429.
- 3 agenti výtahy po kanálech, Žalobce útok na 8 kandidátů. Závěr: nic hotového; levný test zaslouží jen návrat do value area na NQ. `docs/videa-6-kanalu.md`.

## 21. 12. 2026 19:55 – S26: návrat do value area (Duy 19:48 „zkusme kandidáta a spusť další test“)
- Zdroj: rozbor videí `docs/videa-6-kanalu.md`, kandidát B (IQ Capital). Pravidla doplněna podle Market Profile (Steidlmayer, Dalton:
  value area 70 %, POC). Pravidlo 80 % je jen tvrzení praktiků (ODHAD).
- Předregistrace, potom zkrácený soud (obhájce a žalobce paralelně, soudce): 6 povinných úprav, pak zámek cd76df0.
- Test `scripts/test_s26.py` (30 s): NEPROŠLO 0/5. OOS −0,01, IS −2,57, hrubě OOS 0,48. Náklady na úzkých stopech sežerou slabou
  hrubou výhodu. Nekorelovaná s S14f, ale nevydělává. Varianty se nezkouší. N = 133. Detail `docs/test-s26.md`.
- Chyba: import přepsal konec OOS, takže se načetl spotřebovaný holdout. Do kritérií nevstoupil. Zapsáno v journal/chyby.md a opraveno.

## 21. 12. 2026 18:40–20:40 – dokumenty, graf, spread (HLAVNÍ CHAT)
- Claude Doc „Strategie S14f: kompletní popis“ (2 stránky: podrobně + pro kamaráda): https://claude.ai/artifact/7icTHboT48ZikbMhwz99pt.
- Odpovědi Duyovi: order/option flow S14f nepoužívá; obchoduje jen US seanci (rozhodování 16:00–21:30 Praha, flat 22:00); videa do pravidel nic nového;
  zprávy jsou v ceně (velké dny = dny zpráv), velikost podle zpráv = S14c nic, S23 stín.
- S26 návrat do value area: NEPROŠLO (viz výše, `docs/test-s26.md`).
- Graf obchodů na svíčkách (5 min, pásmo, VWAP, vstupy/výstupy, 5 ukázkových + 45 posledních dní): https://claude.ai/artifact/QhNgewiLQDEup25FomhW9q,
  skripty `/mnt/project-files/vizualizace/extract.py`, `build.py` (logika S14f bez denního stopu a pravidel FTMO).
- Spread US100: Duy změřil na webové platformě FTMO 1,45 bodu (20:15) → `docs/ftmo-spready.md`. Přihlásit se za Duye Claude odmítl (heslo Googlu v chatu → doporučena změna + 2FA).
- 21. 12. 21:32: kontrolní měření spreadu US100 na FTMO = 1,45 b (stejné jako 20:15). Spread hotový, zbývá skluz (paper).

## Nezávislý audit projektu (21. 12. 2026 večer)
Jiný model přepsal S14f od nuly z minutových dat a dostal stejná čísla (1,326 / 1,193). Pak přepočet nákladů podle změřeného spreadu, období po zveřejnění
studie, šance challenge a kontrola paperu na kopii dat. Výsledek a doporučení: `docs/audit-nezavisly-2026-12-21.md`. Kód se neopravoval, čeká na Duye.

## 21. 12. 2026 – slepá místa, kolo 1 (soukromí repa)
- Viditelnost ověřena přes GitHub API i otevřením bez přihlášení; soukromá repa projektu pro kontrolu vrátila 404.
- Celá historie větví a PR prohledána podle vzorů klíčů a hesel: nic. Registr: `docs/slepa-mista.md`.
- Kolo 2 (role AI): Duy vybral stínový zápis AI rozhodnutí před otevřením burzy. Pravidla zamčena předem v `docs/ai-rozhoduje-prereg.md`.

## 21. 12. 2026 23:50 – Signály S14f na mobil (Duy: „ano jsem připravený“, bude dostupný 16–22 h)
- Cesty: TradingView zdarma nemá technická upozornění, cloud má Yahoo se zpožděním 10 min → zvolen MT5 indikátor na Macu + push zprávy (0 Kč, ceny FTMO).
- `mt5/S14f_signaly.mq5`: pravidla S14f + soulad FTMO, velikost jako paper, stop R1. Bez obchodních funkcí. VWAP bez objemu (shoda 99,4 % rozhodnutí).
- Ověření: indikátor přehrán na NQ 2019–11/2026 (`mt5/test/`), 23 199/23 244 rozhodnutí shodných s Pythonem; přeložen v MetaEditoru bez chyb. Živý běh čeká na Duye.

## 22. 12. 2026 00:30 – Oprava paperu podle auditu (Duy: „ano“)
- Náklad 0,975 bodu/stranu, režim challenge na skutečných 1,25 % denní vol, nová srovnávací čísla (`scripts/paper_ocekavani.py`), test výpočtu `tests/test_papir.py`.
  Pravidla vstupu a výstupu beze změny, N beze změny. Podrobně `paper/README.md`. Dny 16.–21. 12. přepočítány.
- Duy nechce nic instalovat ani zadávat: signály v MT5 a měření skluzu odloženy do doby před koupí challenge, paper běží jen v cloudu.

## 22. 12. 2026 00:45 – Rok 2026 po měsících (Duy chtěl vidět, co se kdy dařilo)
- `scripts/rok_2026.py` přehrál S14f + pravidla FTMO, náklad 0,975 b, 1. 1.–21. 12. 2026 (237 dní, 201 obchodů; prosinec z Yahoo, sedí s paperem). Není to nový test.
- Velikost paperu: +6,7 %, propad −2,8 %, 8 z 12 měsíců v plusu. Prodeje +6,3 %, nákupy +0,3 %; 5 nejlepších dnů +7,4 % = víc než celý rok.
- Velikost challenge: +19,6 %, ale 30. 1. by účet prorazil −10 % → challenge zahájená 1. 1. 2026 by skončila.
## 22. 12. 2026 – návrh S27 (opční tok)
- Duy chtěl nový kvantový model z order flow / option flow jako doplněk S14f. Nalezena veřejná řada GEX/DIX, ověřena jen předpověď velikosti pohybu, ne zisk.
- Směr podle DIX, denní obrat při vysoké gammě, filtr S14f a noční drift zamítnuty bez testu, důvody v `docs/navrh-s27-tlak-zajisteni.md`.
- Duy schválil soud a jeden test. Soud změnil signál z nejnižší pětiny GEX na GEX < 0, zpřísnil srovnání, swap, FTMO a DSR. Test jednou: 6/8, neprošla. Podrobně `docs/test-s27.md`, N = 134.

## 22. 12. 2026 – S28 (Duy: „hledej dál zdroj zisku, který by obchodoval častěji“)
- Zamítnuto bez testu: noční drift (NY Fed 7/2026: v letech 2021–25 plochý), hodinové vzory zlata (jen diplomka, zlato už dvakrát padlo na nákladech), páteční ORB na NQ (S10 padl, silný jen po 2018).
- Vybrán návrat dolaru kolem fixingů (nucený účastník, JF 2024). Data HistData zdarma (Dukascopy server odmítal, limit neobcházen). Soud 1 kolo, zámek 00d68f9, výsledek 0/8. `docs/test-s28.md`.

## 22. 12. 2026 – Studie roku 2026 (Duy 0:57, „swarm it“ 1:00)
- 8 agentů (sonnet) paralelně po tématech, ≈1 500 titulů; klíčové abstrakty ověřeny přes Crossref/arXiv. Souhrn `knihovna/vyzkum/2026-12-22-rok2026-souhrn.md`.
- Hlavní: S14f na SPY po zveřejnění slábne (9/25–8/26 Sharpe −0,46; u nás NQ 0,15 po nákladech FTMO ve stejném okně, 0,33 bylo před náklady), Delgado potvrdil naši opravu vstupu (VWAP při vstupu); provedení rozhoduje (1m vs 5m půl výhody); bez výhody strop challenge ~1/3; DSR díra s rozptylem pokusů; silná 2. strategie v 2026 nenalezena.

## 22. 12. 2026 – strážce, S29 (DAX) a nový model S30 (Duy 1:27, „swarm it“ 1:31)
- **Strážce:** laťka nikdy neklesá, každý jiný výsledek i varianta z návrhu zvedá N (`docs/strazce-dat.md`). Moje dřívější věta „podobné slabé pokusy laťku snižují“ byla nepřesná, vysvětleno tamtéž.
- **Data zdarma:** HistData DAX, Francie, Británie, Euro Stoxx, Hongkong, Austrálie (`scripts/data_histdata_indexy.py`, `data_indexy_cisti.py`). Pod značkou GRXEUR je 6/2020–12/2023 Euro Stoxx; odhalilo porovnání s Yahoo.
- **Návrh na 2010–2018, 54 variant (všechny do N):** skládání nastavení (27 členů) na NQ nic (0,92 vs 0,99), na S&P pomáhá (0,39 → 0,66), ale korelace s NQ 0,73; seance mimo domácí burzu a forex bez hrubého zisku;
  denní obrat indexů (Baltussen a kol. 2019) po nákladech záporný; HAR předpoví volatilitu líp než σ14 (QLIKE −51 %), Sharpe ale nezmění. Nic z toho v modelu není.
- **S29** zámek be810dc: DAX 5/5 (0,48), koš Evropa-3 neprošel, 6 indexů hrubě 0,85. `docs/test-s29.md`.
- **Pravidla rizika** (agent, dynamické programování): 1,25 % / 1,00 %, poslední 2 % před cílem polovina, stop −2 %. `docs/politika-challenge-s30.md`, `docs/pravidla-rizika-s30.md`.
- **S30** zámek 7a71c31: 5/5, KANDIDÁT, stín v paperu. `docs/test-s30.md`. N = 199.
- **Audit druhým agentem:** čísla sedí, ale náskok S30 stojí na vyřazených letech 2020–2023. S doplněnou dírou má vyšší Sharpe S14f. Základ zůstává S14f + nová pravidla rizika.
- **Správná data DAX (Duy 9:43):** Dukascopy stahování z cloudu blokuje („Bot blocked“, neobcházeno; oficiální archiv na AWS stojí centy, ale chce účet), archiv Deutsche Börse na AWS je zavřený, FirstRate placený. Nalezen FXOpen přes Hugging Face, bid i ask 2/2020–6/2026.
- **S31** zámek 2e75dc2: DAX 5/5 (0,45), S30 proti S14f 1/4 → nastejno, základ zůstává S14f. `docs/test-s31.md`. N = 201.
- **Report S30 pro Duye (9:53):** stejná podoba jako report S14f, `scripts/report_s30.py` → `vysledky/report_s30*`. Výpočet sedí se zamčeným testem (korelace dnů 1,0, liší se 1 den kvůli času zprávy v holdoutu). S30 14 z 16 let v zisku, 18,1 % ročně, propad −20,5 %; S14f 15 z 16, 17,6 %, −17,3 %. Náklady jsou dnešní v bp, starý report S14f je měl v bodech, proto se čísla starších let liší. https://claude.ai/artifact/NWavobpxGZ8HzBMhrbhY6S

### S32: zlepšení S14f (Duy 10:04, volná ruka)
- **Cíl:** vyšší ziskovost S14f bez ladění na viděném Nasdaqu. **Kroky:** plán s 8 variantami zamčen (aabbace) → výběr na 7 cizích trzích → potvrzení NQ do 2018 → ořez kvůli pravidlu FTMO o velikostech → prereg (807104a) → jeden běh na NQ 2019–11/2026 → přepis od nuly.
- **Výsledek:** Sharpe 1,23 → 1,36, ale jen 3 ze 6 podmínek. Zůstává stín. **Zamítnuto:** výstup na VWAP (Maróy), RSI5, NR4, živá první půlhodina, kontrola po 15 a 60 minutách.
- **Poznatek:** na challenge nerozhoduje jen Sharpe. Soustředěnější zisk ubere asi 3 p. b. šance při stejném Sharpe. `docs/test-s32.md`. N = 212.

## 22. 12. 2026 – KR1 krypto a TikTok N19 (Duy 11:30: „model čistě na krypto, top 10“)
- **TikTok:** obrázky staženy přes adresu /video/, 10 signálů zopakováno na BTC (sedí), pak na 10 mincích a 5 trzích. AI „Theta“ napodobena třemi modely, únik přes jiné mince dává stejná čísla. `knihovna/neoverene/N19-giskegjerde-10-signalu.md`.
- **Data zdarma:** data.binance.vision, 5min svíčky, funding, otevřené pozice, denní panel 935 trhů i zrušených (`scripts/data_krypto.py`). Bez klíče, api.binance.com z cloudu nejde (451).
- **Vesmír:** top 10 podle tehdejšího obratu (`scripts/krypto_vesmir.py`). Akcie a kovy, které Binance přidává od konce 2025, jsou ručně vyřazené.
- **KR1** (při zámku S33) zámek 684d2d9: nohy neprošly, součet K KANDIDÁT. Zamítnuto při vývoji: funding (3 % ročně v 2026), carry mezi mincemi, denní obrat, hodiny dne. `docs/test-kr1.md`. N = 348 před sloučením vláken.

### Futures prop firmy (Duy 10:04 přes HLAVNÍ CHAT)
- Pravidla a poplatky staženy z webů Topstep, Lucid a FTMO Futures (`docs/futures-prop-pravidla.md`), plán napsán před výpočtem. Simulace na celé mikro kontrakty, s výplatami a poplatky, 24 měsíců.
- **Výsledek:** FTMO 2-Step 100k vychází lépe než všech 12 futures účtů, i při drahých nákladech a nejlepší velikosti (`docs/sim-futures-prop.md`). Ověřeno nezávislým přepisem. Signály se neměnily, N zůstává 212.
- Duy 10:37: stíny S30 a S32 z paperu pryč, hledá se model na klidné dny.

### S33: model, který doplní S14f (Duy 10:37 a 10:42, „maximum effort“)
- **Kroky:** podmínky zamčené předem, 8 rodin po 4–10 variantách, každá rodina zapsaná v gitu před výpočtem, jen data do 2018. Tři rodiny počítali agenti, zbytek hlavní relace. Soud (obhájce, žalobce, soudce) nad jedinou stopou, ropou.
- **Výsledek:** neprošlo nic, 53 variant, `docs/test-s33.md`. Ropa odložena, data od 2019 neotevřena. N = 274.
- **Nová data zdarma:** minutové ceny všech amerických akcií a fondů 1992–3/2026 (Hugging Face mito0o852/OHLCV-1m, licence neuvedena, jen výzkum), denní indexy opčních strategií Cboe, ropa HistData od 11/2010, živé spready FTMO na ftmo.com/en/symbols.
- **Zamítnuto:** otevřít data ropy 2019+ bez účtu, kde by se dala obchodovat.

## 22. 12. 2026 10:40 – Spojení S30 + S32 (Duy: „jak vypadají výsledky obou modelů, kdybychom je sloučili“)
- `scripts/spojeni_s30_s32.py`, 50:50 při stejné vol, bez hledání vah, jen z už spočítaných řad (přehled, ne test). 2019–11/2026: Sharpe 1,28 (S32 1,24, S30 1,15, S14f 1,13), 19,7 %/rok, propad −16,0 %.
- Lepší než S14f s p 0,12, než S32 s p 0,34 → neprokázáno. Základ zůstává S14f.
- Čísla jsou o ~5 % nižší než v docs/test-s32.md: řady NQ mají ~240 dní za rok (chybí rolování), přepočet přes 252 dní výnos i Sharpe nadsazuje. Roky 2025 a 2026 jsou u S32 citlivé na pár dnů se stopem (2025: −3 až −8 % podle měřítka 4 %).

## 22. 12. 2026 – Videa od Duye (SV1) a široký průzkum doplňku (Duy 10:42, 12:22–12:25)
- **Průzkum:** 11 agentů, po dvanácti minutách narazili na limit účtu, zbytek běžel po skupinách po 14:30. Hotové soubory `knihovna/vyzkum/2026-12-22-doplnek-*.md`: volatilita, události, noc a seance, vlastní knihovna, oponent = nula kandidátů.
  Hlavní poznatek oponenta: ztráta v klidných dnech je tvar výplaty pásma šumu (náhodná cena bez výhody dá −446 p. b.), takže doplněk se musí soudit podle společného účtu.
- **Zdroje videí:** YouTube z cloudu chce ověření proti botům, neobcházeno. Pravidla z textových verzí (Elite Trader, youmind, Bookmap) a z výtahu XWJlBBikUc0 v repu.
- **SV1** zámek 025c430: výběr na 1993–2009, test 2010–11/2026, 5/7 neprošlo; VWAP scalping 0 z 6 variant. `docs/test-sv1-videa.md`. N = 233. První spuštění testu spadlo na chybě ve výpisu A1 před zápisem výsledku, registr vrácen, pravidla beze změny.
- **Spready FTMO** jsou veřejně živě na ftmo.com/en/symbols (našli agenti). Medián zapsán v `docs/ftmo-spready.md`.
- **Videa přes Gemini (Duy 14:45):** Duy dal klíč jen na tahle videa, v repu není. Tier List je žebříček nástrojů, ne strategií. Z Rothera vyšel navíc filtr VIX < 20 → doplněk 3 varianty, dál ztrátové (44–49 % výher, potřeba 53,8 %).
- **SV2** zámek 0e6c832: lineární regrese tří slabých signálů, učení jen z minulosti, 2/7 neprošlo (čistý Sharpe 0,09, 98 % dnů long). `docs/test-sv2-regrese.md`. N = 237.
- **Matematika doplňku** (`knihovna/vyzkum/2026-12-22-doplnek-matematika.md`): při nulové korelaci pomáhá doplněk od Sharpe ~0,22 a +5 p. b. šance přidá od ~0,54; „vydělává, když S14f ztrácí“ samo skoro nic nepřidá, pomáhá až záporná korelace.
- **Komodity a praktici:** nula kandidátů, `…-doplnek-komodity.md`, `…-doplnek-praktici.md`. Ropa stojí na FTMO 7–10 bp tam i zpět, vzory dávají 1–5 bp hrubě.
- **„8 strategií“ přes Gemini (16:15):** pravidla sedí s textovou verzí, výsledek SV1 platí. Klíč smazán. **Spread US100 v 16:00–16:15 Prahy 1,45 b** (stejně jako Duyovo měření 21. 12. ve 20:15 a 21:32), `docs/ftmo-spready.md`.

## 22. 12. 2026 17:00–17:30: jedna stránka v Notionu a MOZEK
- Deník, jeho podstránky a MOZEK spojeny do jedné stránky v Notionu, původních 11 podstránek přesunuto do soukromého archivu (nic nesmazáno). Nové zápisy patří na konec hlavní stránky.
- MOZEK.md: nová sekce 5.10 se závěry dne ze všech vláken (podklad: `docs/test-*.md` ve větvích PR 55, 57, 58 a větvi `vd2ih0`), opraveny sekce 3, 8, 9 a 11.

## 22. 12. 2026 10:25 – S27 na roce 2026 (Duy: „Ano, jednou a beze změny pravidel“)
- Čtení výsledku zamčeno předem (ca7e262), jeden běh, kontrola minulosti i druhý výpočet sedí. 5 nocí, −0,8 %, součet se S14f 0,98 vs 1,06. Uzavřeno jako doplněk. `docs/test-s27.md`.
- Opravena drobná chyba v `strazce_dat.py stav` (padal na záznamech bez zóny).

## 22. 12. 2026 odpoledne – zbrusu nová cesta mimo S14f (Duy 12:25)
- **Zadání:** nic, co staví na tom, co už vyšlo. Videa řešil HLAVNÍ CHAT, krypto vlastní vlákno, klidné dny QUANT RESEARCHER.
- **Kroky:** co už padlo (vše stálo na ceně) → platformy bez kapitálu, 2 agenti na oficiálních stránkách → výsledky a výplaty Metaculus z veřejného API → bot připravený a vypnutý → nová informace místo ceny (počasí, plyn).
- **Metaculus** (`knihovna/vyzkum/2026-12-22-jina-hra.md`): nejlepší nová cesta k důkazu, že AI něco umí. Zdarma, peníze malé (medián vyplacených 267 USD za sezonu). Čeká na Duye.
- **S40 počasí → plyn** zámek 6d7005b, jeden běh: 4/6, NEPROŠLA. Hrubý Sharpe 0,76 → 0,75, na FTMO −0,12 kvůli swapu. `docs/test-s40.md`. N = 221 (jen registr téhle větve).
- **Zamítnuto bez testu:** trojúhelníky swapů FTMO (nejlepší −2,6 % ročně), pozice spekulantů COT (čekaný čistý Sharpe 0,2–0,3), příplatek za extrémní počasí (zisk je z přechodu mezi kontrakty).

## Druhá várka skills (23. 12. 2026)
- Zadání Duye: projít 7 repozitářů a začít používat to, co šetří tokeny, zrychlí práci a pomůže projektu.
- Postup: klon → licence a bezpečnost → čtení kandidátů → měření (headroom na našich souborech, SkillEvaluator, velikost načítaných pravidel)
  → 2 skills přidány, 3 pravidla úspory do CLAUDE.md, 4 málo používané skills skryty. Verdikty a čísla: `docs/skills-prehled.md`.

## 23. 12. 2026 – S41: předpověď počasí na dalších trzích (jen vývoj 2010–2019)
- Duy 1:22 chce vážný model, který vydělá. Ověřeno, jestli je S40 obecný efekt: stejné pravidlo na topném oleji (zima, severovýchod), kukuřici a sóji (červen–srpen, Corn Belt), 6 bp na stranu (ODHAD), směr daný předem.
- **Zamítnuto už ve vývoji:** čistý Sharpe v sezoně −0,35 / −0,25 / 0,50, součet −0,18. Roky 2020–2026 se neotevřely. Efekt počasí tedy není obecný a i výsledek plynu je tím o něco slabší důkaz. `scripts/s41_vyvoj.py`, +3 do N.

## 23. 12. 2026 – rozhodující test ropy (S33, Duy 1:24)
- Zámek 98e9743, jeden běh na 2019–11/2026: 1/6, hrubý Sharpe −0,38, čistý −1,17. Uzavřeno. `docs/test-s33.md`, dodatek. N = 278.

## 23. 12. 2026: kde je FTMO levné a kde se dá vydělat
- **Otázka (Duy):** kde má FTMO levný spread a kde bychom mohli vydělat slušné peníze.
- **Kroky:** živé spready ze stránky ftmo.com/en/symbols (den 22. 12., noc 23. 12.), komise a swapy z jejího API, denní pohyb z Yahoo, přepočet už viděných testů pravidel S14f se skutečným nákladem (`scripts/naklady_ftmo.py`). Žádná nová varianta, N se nemění.
- **Výsledek:** `docs/ftmo-spready.md`, poslední kapitola. Levné: US100, GER40, US30, pak US500, zlato, JP225, UK100. Zisk po nákladech drží jen US100.
- **Zamítnuto:** DAX jako druhý trh (1,19 vs. 1,25), Nikkei (od 2019 nula i se správným spreadem), ropa, stříbro, krypto a zemědělské komodity kvůli nákladům.

## 23. 12. 2026 – prověrka TikTok účtu vantxr (N17 podruhé, Duy 1:27)
- **Cíl:** zjistit strategii, nástroje a jestli je to jen předvádění. **Zdroje:** všech 10 příspěvků účtu, nápověda Topstepu, Yahoo 5min, naše 1min zlato do 11/2025.
- **Kroky:** pravidla přečtena z obrazovek bota → jeho obchody a EMA ověřeny na datech → přibližná rekonstrukce zlaté části → běh 2010–11/2025 → přepočet jeho statistik.
- **Výsledek:** bot je skutečný, ale „LIVE“ běží na zkušebním účtu Topstepu. Zlatá část před rokem 2025 po nákladech prodělává. `knihovna/neoverene/REGISTR.md`, `scripts/overeni_n17_vantor.py`.
- **Doplněk 1:39 (Duy: „udělali jsme test?“):** Nasdaq část rozluštěna přesně a puštěna na 2010–11/2026: od 2019 čistý Sharpe 0,84 na FTMO, korelace s S14f 0,25. Jen první pohled, řádný test čeká na OK.
- **Zamítnuto:** kopírovat strategii; otevřít kvůli tomu holdout zlata 12/2025–11/2026.

## Kronos: předpověď volatility NQ (23. 12. 2026)
- Zadání Duye: stáhnout Kronos a zkusit ho. Modely mini a small z Hugging Face, počítáno na procesoru v cloudu asi hodinu.
- Test jen na datech po konci tréninku modelu (od 7/2024), pravidla zapsána předem. Neprošel: k HAR přidá 0,6 až 1,8 %, laťka byla 5 %.
  Detail `docs/test-kronos-volatilita.md`.

## 23. 12. 2026 – Soud: doučit Kronos? (zadal Duy 3:35)
- **Kroky:** změřen strop, tedy S14f s dokonalou předpovědí výkyvů (`scripts/strop_predpovedi_vol.py`) → obhájce a žalobce ve 2 kolech → soudce.
- **Výsledek:** teď nedoučovat, jistota 85 %. Rozbor v `docs/test-kronos-volatilita.md`.
- **Poučení:** před zlepšováním předpovědi nejdřív změřit, co by přinesla dokonalá.

## 23. 12. 2026 – Obchody politiků a vedení firem (Duy 18:42, Instagram)
- **Kroky:** popis příspěvku → hledání balíku a náhrad → studie → měření zpoždění na 175 hlášeních → malý skript `scripts/kdo_nakupuje.py`.
- **Výsledek:** jen přehled, ne signál. Podrobně zápis N24 v `knihovna/neoverene/REGISTR.md`.

## 23. 12. 2026 – hlídač důležitých osob (Duy 18:50)
- **Kroky:** ověření zdrojů zdarma → filtr podle slov → měření na 619 příspěvcích Trumpa z roku 2025 → spouštění přes GitHub s e-maily, večer nahrazené tím, že zprávy čte Claude (Duy 19:52). Vše v `docs/hlidac-osob.md`.
- **Výsledek:** upozorňuje, ale typické upozornění trhem nepohne (1,00× obvyklého pohybu). Slouží k přehledu, ne ke vstupům.
- **Zamítnuto:** AI hodnocení zpráv (placené), obchodování podle upozornění, starší zpravodajský bot z PR 2 (musel by běžet na Duyově počítači).

## 23. 12. 2026 – Číselný model pro Metaculus Market Pulse (Duy 3:51 „ano“)
- **Kroky:** rešerše (`knihovna/vyzkum/2026-12-23-presny-predpovidac.md`) → data Yahoo, Treasury, SEC → ladění na 2008–2018 (4 varianty) → zámek 2e9a1f9 → jeden test 2019–2026.
- **Výsledek:** prošel 4/4, náskok malý, ale stálý (t 4,4 a 3,9). `docs/market-pulse-model.md`. Směr nepředpovídá.

## 23. 12. 2026 – S42: soud nad řádným testem Nasdaq části vantxr (zadání koordinátora 1:44)
- **Kroky:** návrh předregistrace a kód → zkrácený soud (obhájce, žalobce, soudce; jedno kolo jako u S26) → verdikt **nespouštět**, jistota 80 %. Test neběžel.
- **Proč:** známe už 0,84 a strážce dat chce při N = 303 asi 1,73; zdroj peněz je doložený jen pro posledních 30 minut dne; ani úspěch na ES, Dow a Russellu by strategii nedostal do paperu.
- **Poučení:** před psaním testu nejdřív spočítat, jestli už známá čísla vůbec můžou splnit laťku. Kritérium vymyšlené po výsledku (náklady přepočtené na dnešní poměr) není slepé.
- **Záznam v registru** „otevreni es_1m IS“ s `commit: null` (23. 12. 0:48 UTC) vznikl při zkoušce, že zámek drží. Skript skončil chybou na zamčené zóně dřív, než načetl data. Nemazat.
- Zóny ES 1m doplněny do `config/zony_dat.json` (do 11/2025 viděné S14b a SV1, rok 12/2025–11/2026 zamčený). N = 304.

## 23. 12. 2026 – S43: upravený model vantxr (Duy 3:14 „zkus to“)
- **Kroky:** 24 variant jen na 2010–2018 s pravidlem výběru daným předem → vybrán filtr 0,3 rozpětí, ostatní beze změny → zámek 78961ed → jeden běh 2019–11/2026 → srovnání se S14f → pokus o zabití. Soud se před testem znovu nedělal, Duy rozhodl po verdiktu S42.
- **Výsledek:** 3/5, neprošla. Čistý Sharpe 1,05, spolu se S14f 1,38 (p 0,13), DSR 0,44. `docs/test-s43.md`.
- **Zamítnuto:** širší stop (0,5 a 0,75) a zrušení posunu stopu, na 2010–2018 horší. Další varianty se nedělají, filtr je na kraji mřížky a hledání dál by bylo ladění.
- **Stín v paperu (Duy 3:21, karta):** `paper/s43_papir.py`, podmínky konce zapsané předem v `docs/test-s43.md`. Rozběhne se po sloučení PR 65.
- **Denní report (Duy 3:22):** `paper/report_papir.py` a šablona, křivka účtu, výsledky dnů, obchody na svíčkách, limity FTMO, srovnání s backtestem. Aktualizuje ho úloha ve 22:17.

## 23. 12. 2026 – kdyby challenge začala v lednu 2026 (Duy 3:33)
- **Kroky:** `scripts/rok_2026.py` (nově čistí přechod kontraktu na Yahoo a ukládá výsledky bez stopu) → `scripts/challenge_2026.py` přehrál S14f a S43 podle pravidel FTMO → kontrola proti deníku paperu, jiné velikosti, starty v lednu 2019–2025. `docs/challenge-2026.md`.
- **Výsledek:** S14f by první pokus ztratila 30. 1. a druhý prošla 3. 8. S43 při 0,5 % riziku fázi 1 do 22. 12. nedokončila. Jeden rok o výhodě skoro nic nedokáže, zisk nese 5 dní.
- **Kontrola, která vypadala jako chyba:** účet bez brzdy byl 8. 5. na +7,5 %, s brzdou na +10 %. Rozdíl vznikl 31. 3., kdy poloviční velikost nezasáhla denní stop.

## 23. 12. 2026 – Revize rozboru 6 YouTube kanálů novějším modelem
- Závěry porovnány s výtahy videí a s testem S26. Hlavní závěr drží, 7 oprav odůvodnění (payday, „3×“, domyšlená příčina ztráty účtů…), doporučení zbytek videí nesledovat. `docs/videa-6-kanalu.md`.

## 23. 12. 2026 – S50: model na akciích (Duy 3:19 a 3:41)
- Data: minutové ceny všech US akcií 2004–3/2026 včetně zaniklých → denní tabulka (`scripts/data_akcie_denni.py`), uloženo v `/mnt/project-files/data/akcie/`, do repa ne (licence neuvedena).
- 28 pravidel v 6 rodinách, každá zapsaná v gitu před výpočtem, jen 2005–2018. Neprošlo nic, `docs/test-s50.md`. N = 357 po sečtení vláken.
- Chyba cestou: první verze simulace půl roku usekávala ztráty stopem na zavření, takže i bez výhody vycházelo 50 %. Opraveno na skutečný nejhorší bod dne, kontrola proti teoretickému stropu 31 % sedí.

## 23. 12. 2026 – J1: jeden test šíře trhu na 2019–3/2026 (Duy 7:17, karta)
- **Kroky:** skript s plněním o minutu později a pravidly FTMO → kontrola na 2005–2018 → zámek bfed6fc → jeden běh → pokus o zabití → kontrola dat proti NQ futures.
- **Výsledek:** 0/6, čistý Sharpe −0,44. `docs/test-j1.md`. N = 358, zóna us_akcie_1d 2019+ je spotřebovaná pro trend a šíři uvnitř dne.

## 23. 12. 2026 – proč máme zatím jen S14f a co zvedne zisk (Duy 7:23)
- **Podklady:** tabulka testů v MOZEK §5.2, `knihovna/vyzkum/2026-12-22-doplnek-matematika.md`, spojení denních výsledků S14f, S43, S27 a DAX za 2019–11/2026 (přehled už viděných dat, N se nemění).
- **Proč ostatní padly:** náklady sní hrubý signál (Nikkei 0,95 → −1,03, zlato 0,88 → 0,22), efekt po zveřejnění zmizel (S28 1,61 → −0,38), nebo výhoda nikdy nebyla (9 208 kombinací na BTC).
- **Laťka:** DSR ≥ 0,95 při N přes 200 je pro druhý model skoro zákaz, model s pravým Sharpe 1,0 projde za 10 let dat v 6 % případů. Neprošla jí ani S14f (0,82).
- **Páky na funded účtu (ODHAD, denní vol 0,75 %, Sharpe S14f 0,8, před dělením, bez pádů účtu):** 100k ≈ 9 500 USD ročně; lepší provedení +0,12 Sharpe ≈ +1 400; druhý model typu S43 ≈ +1 200 (výhoda S43 po srážce na polovinu) až +3 800 (jak naměřeno); kapitál 400k ≈ +28 500.
- **Chybí:** informace mimo cenu na levném trhu FTMO (počasí → plyn byl jediný nový signál, který se na neviděných letech zopakoval, 0,76 → 0,75, ale plyn je na FTMO drahý), férový test druhého modelu, změřený skluz, kapitál.

## 23. 12. 2026 – ověření N20: „7 strategií Vader bez ztrátového roku“ (Duy 11:00)
- **Kroky:** přepis reelu a 17 videí autora → pravidla čtyř strategií → přehrání 526 nastavení na NQ 2010–11/2026 → srovnání s obdobím před rokem 2020, se S14f a s čistým štěstím. `knihovna/neoverene/REGISTR.md` (N20), `scripts/overeni_n20_vader.py`.
- **Výsledek:** známka C. Zelené roky 2020–2026 jdou zopakovat (Blackout 75 ze 150 nastavení), protože Nasdaq od roku 2020 přes den trenduje. Je to stejný zdroj zisku jako u S14f, ne nový model. N se nemění, audit nic nevybíral.
- **Oprava během práce:** první srovnání s lety 2010–2019 používalo pevný náklad v bodech, který je při nízké ceně nepoměrně drahý, a efekt před rokem 2020 vypadal nulový. S nákladem v podílu z ceny je třetinový až poloviční.

## 23. 12. 2026 – N20: test všech strategií Vader (Duy 11:12)
- **Kroky:** přepis všech 73 videí → pravidla 15 strategií (7 nemá pravidlo nebo data) → 17 240 nastavení, vybraná jen podle otisku (počet obchodů, úspěšnost, longy), zisk skrytý → zkouška nanečisto se zamíchanými zisky → zámek 3d35a2f → jeden běh → dodatek (strop mřížky, citlivost na vstupní cenu, šance bez výhody).
- **Výsledek:** 0 z 15, `docs/test-n20.md`. Nejblíž Eclipse 3/5. N 358 → 373.
- **Zamítnuto:** ladit dál Eclipse nebo Blackout. Zdroj zisku mají stejný jako S14f a prokazatelně nic nepřidají.

## 23. 12. 2026 – Tým S14f + modely Vader, které po roce 2020 vydělávají (Duy 11:39)
- **Kroky:** pravidlo výběru (v plusu i s 2× náklady) → účet po minutách, kontrola proti dřívějším dnům → zámek e56a174 → jeden běh → dodatek (challenge začatá každý měsíc).
- **Výsledek:** 2 ze 6, `docs/test-tym.md`. Od 2020 +13 až +23 % zisku, 2010–2019 −14 až −3 %. Výběr bez znalosti budoucnosti je horší než S14f. N 373 → 383.
- **Zamítnuto:** každý model v plné velikosti (94 % účtů zrušených do roka), tým do paperu.

## 23. 12. 2026 – jak zmenšit propad a zvednout šanci challenge (Duy 12:04)
- **Kroky:** pravidlo výběru do gitu (9ce6d50) → 192 nastavení na 2010–19 → ověření na 2020–26 → doplněk bez časového limitu a funded → nezávislý přepočet a veto risk manažera → upravený návrh. `docs/risk-plan-challenge.md`, `scripts/risk_challenge.py`.
- **Výsledek:** návrh 0,75 % vol v obou fázích, stop −1,5 %, funded 0,50 %. První pokus do 3 let 67–74 % proti 56–63 % u dosavadních 1,25 / 1,00 % (Sharpe 0,86, ODHAD). Duy vybral v 16:16 („Střed“). N se nemění (jen velikost).
- **Zamítnuto:** vítěz předem zapsaného pravidla (1,00 % a stop −1,5 %; na 2020–26 60,7 proti 72,6 %), 1,00 % se stopem −2 % (veto: 2 % na obchod), brzdy po propadu (nic nepřidaly).

## 23. 12. 2026 – N21: průlom prvních 30 minut z reelu (Duy 16:02)
- **Kroky:** přepis zvuku a obrazu → mřížka 100 000 verzí na 2023–24, kontrola proti 6 číslům z videa → zkouška nanečisto na zamíchaných dnech → zámek d958e8a → jeden běh na 2010–22 a 2025–26.
- **Výsledek:** 0 z 5, `docs/test-n21.md`. Čísla autora sedí, strategie ne. N 383 → 384.
- **Zamítnuto:** hledat v mřížce jinou verzi. Byl by to výběr ze 100 000 pokusů na viděných datech.

## 23. 12. 2026 – rok 2026 po dnech: S14f a Vader s rizikem „Střed“ (Duy 16:17)
- **Kroky:** modely a váhy z `docs/test-tym.md` → prosinec doplněný z Yahoo (na 24., 25. a 30. 11. dalo Yahoo u 37 ze 45 kontrol tytéž obchody jako Databento) → účet po minutách se stopem −1,5 % → S14f sedí den po dni s `rok_2026.json`, ostatní korelace > 0,999 s dřívějšími testy → stránka s kalendáři.
- **Výsledek:** čísla v `vysledky/report_2026.json`, souhrn v MOZEK 5.12. Je to přehrání viděných dat, N se nemění a nic se podle něj nevybírá.
- **Pozor:** pětice Vader byla vybraná podle let 2020–2026, letošek jí lichotí. Rozdíl 3 % proti S14f je menší než jeho běžné roční kolísání (~8 %).

## 23. 12. 2026 – N22: „kontext, místo, potvrzení“ z TikToku (Duy 16:08)
- **Kroky:** přepis videa a dalších 18 videí autora → pravidla do kódu → 14 losování na zamíchaných minutách (výsledek nula, jak má být) → zámek 469207b → jeden běh na ES a NQ → popisná kontrola na BTC se skutečným objemem kupujících.
- **Výsledek:** 0 z 5 na obou trzích, `docs/test-n22.md`. N 384 → 391 (2 trhy, 2× nákup naslepo, 3× BTC).
- **Zamítnuto:** kupovat data order flow. Na BTC skutečné nákupy a prodeje proti odhadu ze svíček nepomohly. Zamítnuto i hledání lepší varianty, celé okolí 27 nastavení je v průměru záporné.

## 23. 12. 2026 – plán challenge krok za krokem
- **Kroky:** přečteno rozhodnutí „Střed“ → dopočet šance do 6/12/24/36 měsíců (`scripts/plan_challenge_sance.py`, stejný simulátor jako `risk_challenge.py`, 20 000 cest) → ověření Free Trialu, ceny a podmínek na ftmo.com → `docs/plan-challenge.md`.
- **Nově zjištěno:** zrušení účtu při nečinnosti (30 dní bez obchodu, nebo ztráta 8–10 % déle než 30 dní), akční cena jen pro Standard, indikátor má výchozí velikost poloviční.

## 23. 12. 2026 – S51: model na klidné dny na Nasdaqu vedle S14f
- **Kroky:** Duyův nápad → S33 ho na NQ netestovala → zámek plánu (c3dc29c) → 3 pravidla návratu × klidné/všechny dny na 2013–2018 → strop s dokonalým a uměle zlepšeným odhadem dne.
- **Výsledek:** neprošlo nic, nejlepší čistě 0,36 a po 2016 nula. Rozhoduje kvalita odhadu dne (`docs/test-s51.md`).
- **Zamítnuto:** ladit cíl a stop R1 na stejných datech; otevírat 2019+.

## 23. 12. 2026 – N23: „Twin Continuation“ z TikToku (Duy 18:28)
- **Kroky:** snímky videa → pravidla z kódu a 13 obchodů v obraze → digitalizace jeho křivky zisku a asi 550 nastavení podle podobnosti s ní → 12 losování na zamíchaných minutách (nula, jak má být) → zámek 6bda271 → jeden běh na NQ 2010–2026 → zámek 0c5a12a → stejný průlom na S&P, Dow a Russellu.
- **Výsledek:** kopie sedí 13 z 13, test 1 z 5, `docs/test-n23.md`. N 533 → 562.
- **Zamítnuto:** hledat chybějící filtr tak, aby vyšly i roky 2010–2017 (přeučení), a obchodovat 1 kontrakt na účtu 100 000 USD.
- **Úpravy (Duy 18:52):** pět úprav s důvodem zamčeno předem, spuštěno na NQ a S&P jako kontrole. Žádná neprošla, nejblíž je menší stop (2 × ATR). N 562 → 574.
- **Stín v paperu (Duy 19:03, karta „Sledovat nanečisto“):** dvě verze (kopie a malý stop), pravidla zamčena f137cec v `docs/twin-stin.md`, začátek 24. 12. 2026. Noční ceny bere z archivu Yahoo; 25. 11. seděl obchod s Databento na minutu, obchod z 30. 11. Yahoo nemá, protože archiv začíná až 22. 11. a chybí starší hladiny.
- **Poučení:** poměrově navázaná data NQ nemají skutečné ceny, USD na kontrakt se musí počítat přes c_raw.

## 23. 12. 2026 – vizuální report Twin Continuation (N23)
- **Kroky:** `scripts/report_twin.py` přehraje obě verze Twin, S14f a účet ¾ S14f + ¼ Twin s malým stopem s rizikem „Střed“ po minutách → `reporty/twin_stranka.py` sestaví stránku. Přehrání viděných dat, N se nemění.
- **Výsledek:** Twin 2018–2026 +18,5 % ročně (propad −11,7 %), 2010–2017 −1,6 % (propad −34,1 %), rok 2026 +20,6 %. Bez 5 nejlepších dnů v roce mu od 2018 zbude +4,5 %, S14f −0,9 %.
- **Kontrola:** bez denního stopu stejný Sharpe jako `docs/test-n23.md` (−0,26 a 1,57), všech 950 cen obchodů leží uvnitř svíček. Svíčky se do repa nedávají (cizí data).

## 23. 12. 2026 – Tým 2: modely, které si kryjí mezery (Duy 19:47)
- **Kroky:** 5 modelů s různým zdrojem zisku → zámek 38194d5 (dvě pravidla skládání) → jeden běh → mapa mezer podle typu dne → vizuální report `scripts/report_tym2.py`.
- **Výsledek:** neprošlo (`docs/test-tym2.md`). Od 2019 Sharpe 1,72 proti 1,10, v letech 2011–18 0,93 proti 1,12, p 0,165. N +3.
- **Zamítnuto:** vypínání modelů podle posledních 12 měsíců; tvrdit, že tým je lepší než S14f. Nekrytá mezera jsou klidné dny.

## 23. 12. 2026, 20:10 – aktualizace MOZKU ze všech vláken
- **Kroky:** projity všechny dnešní vlákna, PR 55–81, paměť a Notion → nová sekce 0 „Stav teď“ v `MOZEK.md`, zastaralé seznamy úkolů a PR opraveny.
- **Chybí:** výsledek VD1/VD2, v tu chvíli ještě běžel.

## 23. 12. 2026 – S14f s předpovídacím botem na starších datech (VD1, VD2)
- **Kroky:** Duyův nápad použít AI starší než testovaná data. Titulky z GDELT před otevřením, Qwen3-30B (duben 2025) odhadla 570 dnů na procesoru, pravidla zamčená předem, pak jedno vyhodnocení a nezávislý přepočet.
- **Výsledek:** AI velké dny nepoznala (AUC 0,46) a S14f zhoršila (Sharpe 0,35 → 0,26). Číselný model bez AI 0,70, laťku těsně netrefil. Podrobnosti `docs/test-velky-den.md`, report https://claude.ai/artifact/FEX4MGVpdWXP92GNEP1Az1
- **Zamítnuto:** měnit zadání AI a zkoušet znovu na stejných měsících; dnešní AI na minulosti (zná ji z tréninku).

## 23. 12. 2026, 21:30 – stín „Tým“: S14f + Twin + S43 na jednom účtu
- **Kroky:** Duy schválil kartou → pevné podíly podle rizika 2019–11/2026 (`paper/tym_papir.py`), kontrola proti řadám z `test_tym2` (shoda 1,00 / 1,00 / 0,96) → pravidla zamčená v `docs/tym-stin.md` před první seancí 24. 12. → čtvrtá čára v denním reportu, testy.
- **Rozdíl 0,96 u Twin:** test pustil průlom samostatně (1 507 dnů s obchodem), paper ho bere z celého bota, který má jen jednu pozici, takže když běží ranní obchod, průlom se vynechá (1 442 dnů). Liší se 70 dnů z let 2011–2026.
- **Zamítnuto:** společný denní stop −1,5 %. Se stopem vycházel backtest líp (Sharpe 2,05 proti 1,74), ale počítal by se ideálně, bez skluzu a bez stavu účtu během dne.

---

## 23. 12. 2026, 23:55 – roj na slepá místa a oprava indikátoru
- **Kroky:** 10 agentů po vlnách (indikátor, pravidla FTMO, peníze, metodika, data, provoz a další) → kontrola jejich tvrzení v souborech → 20 zjištění v `docs/slepa-mista.md` (řádky 8 až 27).
- **Opraveno:** indikátor po denním stopu mlčí a pošle „DENNÍ STOP“; deník paperu přeskočil den, když bylo jeho datum v poznámce; přechod kontraktu se hledá 29 dní zpět místo 6; pražské časy při změně času.
- **Ověření:** přehrání 1 937 dnů proti nezávislému výpočtu v Pythonu, shoda 23 199 z 23 244 rozhodnutí. Neshody jsou dny s dírou v datech. V MT5 zatím nezkompilováno.
- **Zamítnuto:** tvrzení agentů, která kontrolou neprošla, jsou dole v registru.

---

## 24. 12. 2026, 23:00 – druhý roj na slepá místa a indikátor po výpadku Macu
- **Kroky:** 10 agentů ve dvou vlnách (šance challenge, stíny, podmínky FTMO, bezpečnost, provedení, síla pokusů, rozpory v dokumentech, kam jde práce, indikátor, zdroj zisku) → kontrola v souborech → řádky 28 až 47 v `docs/slepa-mista.md`.
- **Opraveno:** indikátor počítá zprávy proti poslední oznámené pozici, zavře den i bez dat, opakuje nedoručenou zprávu a drží velikost celý den. Paper nepřijme seanci bez konce. Plán sladěn s kódem (Fed, zpoždění, stop od začátku dne).
- **Ověření:** běžné dny beze změny (23 199 z 23 244 rozhodnutí), nový test výpadků na 1 921 dnech bez chyby, stará verze v něm neprošla. V MetaEditoru zatím nepřeloženo.
- **Nepřepočítáno:** co je v registru označené „výpočet agenta“, stojí na jeho simulaci.

---

## 25. 12. 2026, 23:00 – třetí roj, kontrola vlastní opravy
- **Kroky:** kód se od 24. 12. nezměnil, proto jen 5 agentů na nepokryté oblasti (kontrola PR 90, typ a velikost účtu, čísla v reportech, S43, příprava Free Trialu) → kontrola v souborech → 12 řádků (48 až 59) v `docs/slepa-mista.md`. Na 20 jich poctivě nebylo dost.
- **Opraveno:** tři chyby indikátoru, jednu z nich zavedla oprava z 24. 12. Test výpadků nově zkouší restart, noc, nedostupný mobil a hodiny napřed. Verze z 24. 12. v něm má 1 669 chyb, nová 0. Běžné dny beze změny.
- **Nepřepočítáno:** simulace 1-Step a růstu účtu jsou z jednoho výpočtu agenta.

---

## 28. 12. 2026, 22:50 – 1-Step proti 2-Step, nezávislý přepočet
- **Kroky:** pravidla obou typů z webu FTMO zapsaná v hlavičce skriptu → vlastní simulace z hotové denní řady S14f (20 000 cest, tvar 2010–19 / 2020–26), nic se neladilo.
- **Výsledek (ODHAD, Sharpe 0,86, jeden pokus):** do roka 1-Step 58 / 46 %, 2-Step 36 / 24 %. Do 3 let 67 / 73 % proti 67 / 75 %. Při Sharpe 0,5 do roka 47 / 30 % proti 25 / 13 %.
- **Co 1-Step nemá:** poplatek 499 EUR se nevrací, typ Swing neexistuje a na financovaném účtu platí zákaz provádět příkazy 2 minuty kolem velkých zpráv. Bez výhody projde také snáz, takže projití méně dokazuje.
- **Nepočítáno:** výplaty a zákaz kolem zpráv.

---

## 30. 12. 2026, 22:50 – výpadek minutových dat Yahoo
- **Co se stalo:** Yahoo večer neposílalo minuty žádných futures, index ^NDX a QQQ ano. Paper za 30. 12. zatím chybí.
- **Kroky:** dotaz na 8 symbolů → kontrola, jak archiv doplňuje mezery → oprava v `paper/s14_papir.py` (hledá 7 dní zpět) a test, který bez opravy padá.
- **Zamítnuto:** počítat den z ^NDX, protože 23. 12. dal jiné obchody než NQ.
- **31. 12.:** výpadek trvá druhý den. Prověřeny Dukascopy (odmítá) a HistData (neúplný listopad 2026), ani jeden není spolehlivá náhrada. Další cesta je export minut US100 z MT5.

## 2. 1. 2027: dokument se všemi pravidly (Duy 17:37)
- Duy chce začít od pravidel. Dokument: https://claude.ai/artifact/NJb1xv7v9KUFvJiFnXZL9J (co platí, kdy je strategie dobrá nebo flop, riziko, FTMO, paper, práce).
- Zdroje: `CLAUDE.md`, `docs/strazce-dat.md`, předregistrace S14f a N20–N23, `docs/plan-challenge.md`, `docs/risk-plan-challenge.md`, `ai-obchodni-tym/config/pravidla.yaml` (main).
- Přepočet: při N = 582 a 7 letech dat potřebuje strategie k deflated Sharpe 0,95 Sharpe kolem 1,8. Celou laťku zatím nesplnila žádná.
- Sedm rozporů čeká na Duye: laťka se píše pro každý test znovu, propad 6 % proti S14f, S14f nemá v paperu konec, výjimky v paperu, 100 obchodů před koupí, termín 6/2027, příkazy do MT5 v `agenti/`.

## 2. 1. 2027: cíl zisku na S14f (S14x, Duy 17:58)
- Duy: chybí nastavitelný výstup. Pevný cíl zisku jsme na S14f nikdy netestovali (jen posun stopu S14c a běh bez stopu S14d).
- 16 cílů, výběr 2010–18, kontrola 2019–11/2026. Vybraný cíl 0,75 % ceny 3 z 5, neprošlo. Detail `docs/test-s14x.md`. N 599.

## 2. 1. 2027: Duy rozhodl o rozporech v pravidlech
- Souhlas se čtyřmi návrhy: jedna pevná laťka, −6 % jen jako pauza, žádné další výjimky v paperu, otázka 100 obchodů před koupí až po zkušebním účtu. Zapsáno v `docs/latka-a-konec.md` a `CLAUDE.md`.
- Konec S14f nanečisto: návrh spočítaný skriptem `scripts/konec_s14f.py`, Duy ho vybral na kartě 18:13. Hranice podle 1 % případů (jako Twin a Tým) by byla −19 %, tedy až za koncem účtu FTMO, proto je návrh přísnější.
- Zbývá: konečný termín projektu.

## 2. 1. 2027: mapa cílů po 0,1 % (Duy 18:07)
- Duy chtěl všechny cíle i po 0,1 %. `scripts/mapa_s14x.py`: 100 cílů v % ceny, 100 v % účtu a 7 denních stopů. Na 16 cílech sedí s testem S14x na 0,0.
- Je to popis známých dat, nic se z něj nevybírá, proto N zůstává 599. Kdyby se z mapy měl vybrat kandidát, musí se do N započítat všech 1 400 dvojic.

## 2. 1. 2027: robot pro S14f (Duy zrušil „systém nikdy neobchoduje“)
- Duy v komentáři 18:05: systém má reagovat rychleji než člověk, zadávat obchody a sám nastavit velikost. Podpora v datech: zpoždění vstupu o 1 minutu srazilo Sharpe 2019+ z 1,31 na 1,10 (`docs/zabij-s14f.md`).
- FTMO algoritmy a EA povoluje ([pravidla](https://ftmo.com/en/faq/which-instruments-can-i-trade-and-what-strategies-am-i-allowed-to-use/), nejvýš 2 000 požadavků denně), ověřeno 2. 1. 2027. Robot posílá jednotky příkazů denně.
- Zamítnuto: zapnout příkazy v `agenti/` (jen Windows, Duy má Mac; pojistka „jen demo“ nerozezná placenou challenge). Místo toho robot přímo v MT5 ze stejného výpočtu jako indikátor.
- Testy a omezení v `docs/mt5-robot-navod.md`.

## 2. 1. 2027 večer: jak často má S14f kontrolovat trh
- **Otázka Duye:** není kontrola po 30 minutách málo? **Kroky:** nejdřív dohledáno, že 15 a 60 minut neprošlo v S32, pak mapa 1–60 minut s posuny začátku (`docs/mapa-casu-s14f.md`).
- **Výsledek:** po nákladech 2019+ Sharpe po 1 min −0,18, po 5 min 0,46, po 15 min 0,68, po 30 min 0,97. Bez nákladů jsou 1 min (1,31) a 30 min (1,37) skoro stejné, rozhoduje spread. Rychlejší jen zavírání: 0,87 až 0,99, tedy beze změny.
- **Pozor:** posun 30minutové mřížky o 10/20 minut dává jen 0,59/0,52. S14f je na čas citlivá.
- **Zamítnuto:** změna frekvence v robotovi. N zůstává 599, nic se nevybíralo.

## 2. 1. 2027 večer: propojení mozku v Obsidianu
- **Duy:** v mozku je dost informací, které na sebe nenavazují. **Změřeno:** z 440 poznámek mimo Mapu jich 423 nemělo ani jeden odkaz dál, 5 nových nemělo odkaz vůbec žádný. Důvod: poznámky se zmiňují cestou v textu (`docs/…`), a to Obsidian nebere jako odkaz.
- **Řešení:** `scripts/propoj_mozek.py` bere souvislosti z toho, co poznámky samy zmiňují, a z Mapy od Draga. Nic se nevymýšlí, text poznámek se nemění, přibývá jen blok „Souvisí“.
- **Zamčené předregistrace** blok nemají, změna souboru by změnila jejich zámek.

## 2. 1. 2027 večer: robot i agenti na jednom zkušebním účtu
- **Duy:** na účtu zdarma je jedno, co na něm běží. Má pravdu, FTMO to nezakazuje. Překážka byla v kódu: agenti při cizím obchodu na stejném trhu nic neotevřou a dvě plné velikosti by zdvojily risk.
- **Řešení:** nastavení `vedle_robota` v `agenti/nastaveni/Exekuce.md`, každý obchoduje půlku. Zkouška na napodobeném MT5 (`tests/test_agenti_vedle_robota.py`), na živém účtu neověřeno. Výchozí stav je vypnuto.
- Free Trial trvá 14 dní, opakuje se bez omezení, vždy jeden najednou ([FTMO](https://ftmo.com/en/ftmo-free-trial/), ověřeno 2. 1. 2027).

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/S14f|S14f]]
- **Témata:** [[Mapa/Pojmy/Paper trading|Paper trading]] · [[Mapa/Pojmy/AI agenti|AI agenti]] · [[Mapa/Pojmy/Zlato|Zlato]]
- **Zmiňuje:** [[docs/PLAN|Plán (schváleno 2026-12-15)]] · [[docs/prop-firmy|Prop firmy pro náš projekt (ověřeno 2026-12-15)]] · [[docs/ARCHITEKTURA|Architektura: motor (kód) + mozek (Claude)]] · [[docs/strategie-zdroje|Order flow a option flow: co říká výzkum (ověřeno 2026-12-15)]] · [[knihovna/README|Knihovna znalostí (mozek projektu)]] · [[knihovna/SEZNAM|Seznam studií (cíl: 100 přečtených celých)]] · [[docs/nejlepsi-strategie|Nejlepší strategie z order flow a option flow + jak zvednout win rate]] · [[knihovna/nastroje-prakticky|Jak se pracuje s nástroji order flow a option flow (praxe)]]
- **Zmiňuje ji:** [[docs/strategie-s14c-prereg|S14c předregistrace: S14 + velikost podle síly dne, dny zpráv,…]] · [[docs/strategie-s14d-prereg|S14d předregistrace: D = S14 bez posuvného stopu, A2 = varianta A s…]] · [[docs/strategie-s23-prereg|Předregistrace S23: S14f + větší pozice v den reakce na výsledky…]] · [[docs/strategie-s24-prereg|Předregistrace S24: S14f na Dow (YM) a Russell 2000 (RTY) jako…]] · [[docs/strategie-s7-prereg|S7 předregistrace: trend + carry s cílovou volatilitou, robustní…]]
<!-- /souvisi -->
