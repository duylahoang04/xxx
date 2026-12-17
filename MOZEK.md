# MOZEK: všechno, co Claude ví o projektu (předávací dokument)

> **Pro jakoukoli AI, která tento projekt přebírá (Claude, GPT, Gemini…):** přečti tento soubor celý jako první.
> Pak `CLAUDE.md` (pravidla), `mozek/prepis-chatu.md` (celý rozhovor s Duyem) a soubory, na které tu odkazuji.
> Stav k 16. 12. 2026, 14:30 (Praha). Aktualizuj ho na konci každé session.

---

## 1. Kdo je Duy a jak s ním mluvit
- **Duy Hoang La**, ekonom/trader, neprogramuje (kód píše a spouští AI). Mluví česky. Piš česky, jednoduše, celými větami, bez žargonu
  (nebo ho vysvětli). Časy uváděj v pražském čase.
- Má málo času, často se vrací po hodinách → začni výsledkem, ne postupem.
- **Sám říká, že má tendenci odbočovat. Drž ho na cestě k cíli**: po každé vedlejší otázce připomeň další krok k cíli.
- Chce **hloubku**: studie číst celé, ne kousky, a poctivě říct, kolik bylo přečteno.
- Chce **„černé na bílém“**: každé tvrzení podložené zdrojem nebo daty. Co je odhad, označit slovem **ODHAD**.
- Chce **samostatnost**: když řekne „uč se 20 minut“, učit se celých 20 minut, i když je hotovo dřív.
- Když řekne „jen se uč, nezkoušej strategie“, netestuj strategie.
- Jeho priority pro strategii (16. 12. 0:50): **malá ztrátovost (nízký drawdown), co nejvyšší ziskovost, vyšší Sharpe.**
  Chce počítat do setin a „miliony scénářů“ (Monte Carlo) s kontrolou přeučení.
- Tým: Duy (strategie, financování, důkaz backtestu) + parťák (automatizace, hledání děr). Jméno parťáka zatím neznámé.

## 2. Cíl projektu
- **Dokázat, že AI trading není „slop“.** Úspěch = projít certifikací fundovaného (prop) účtu a dělat ~1 % měsíčně.
  Později 10 fundovaných účtů × 200k USD, pak živý účet.
- **Hypotéza padá, když:** po backtestu a paper tradingu první koupený fundovaný účet neprojde.
- **Termín:** 6 měsíců (do ~června 2027).
- **AI = Claude:** čte zprávy, rozhoduje podle pevných pravidel, vysvětluje každý obchod, učí se z chyb. Mix autonomního
  obchodování a signálů, do kterých může Duy zasáhnout.
- **Strategie:** daytrading s order flow + option flow. Nejdřív jen **BTC**, později možná Nasdaq/S&P 500.
- Plán po fázích: `docs/PLAN.md` (1. základy a data → 2. backtest → 3. paper trading → 4. jeden challenge).

## 3. Nepřekročitelná pravidla (Duy je řekl výslovně)
1. **„Nevymýšlej si.“** Každé obchodní pravidlo musí mít zdroj s odkazem. Odhad = ODHAD.
2. **0 Kč.** Jen zdarma. Nic placeného (data, API, knihy, účty) bez Duyova souhlasu a předem spočítané ceny.
3. API klíče jen v `.env` (je v .gitignore). Nikdy je nevypisovat.
4. Pravidla prop firem jen z jejich oficiálních stránek s datem ověření.
5. Backtest vždy s přesnými poplatky, slippage, pravidly prop firmy a testem mimo vzorek (OOS).
6. Každou chybu zapsat do `journal/chyby.md`. Postup ke každému výsledku do `docs/POSTUP.md`.
7. Po každé session zápis do **Notion deníku**: https://app.notion.com/p/4373201df20481d1b9a0cf1b8977d847
8. Starý repozitář `ai-obchodni-tym` **nepoužívat** („zapomeň ho“).
9. Pirátské knihy ne (nelegální). Placené knihy jen legálně, s jeho souhlasem a cenou.
10. Architektura: **kód = motor** (běží každý tick), **AI = mozek** (jen v rozhodovacích bodech). Šetřit tokeny:
    nejdřív číst `docs/` a `knihovna/`, pak web. Opakované úkoly převést na skript. Viz `docs/ARCHITEKTURA.md`.

## 4. Prop firmy (`docs/prop-firmy.md`)
- Top 5: **HyroTrader, Propr, Breakout, FTMO, FXIFY.** Vyřazeny: FundedNext (zakazuje boty), The5ers (zákaz HFT).
- Limity na osobu znemožňují 10 × 200k u jedné firmy → bude potřeba víc firem (Duy zatím nerozhodl).
- Poplatky pro výpočty: Bybit/HyroTrader maker 0,02 %, taker 0,055 %.

## 5. Co jsme se naučili (výzkum)
### 5.1 Studie (~106+ studií, karty v `knihovna/karticky/`)
- **Order flow předpovídá BTC jen na 0,1–3 sekundy** a po poplatcích nevydělá → žádný scalping (Cont 2014, Silantyev 2019, v2A, v2B).
- **Žádný zdroj nedokládá intradenní BTC strategii, která je po nákladech zisková mimo vzorek 2022–2025 s drawdownem
  vhodným pro prop firmu** (`knihovna/karticky/v4-ziskovost-po-nakladech.md`).
- Nejlépe podložené: **denní trend** (MA50, MAX(10)) a **žebříček drawdownu** (Talyxion: −20 % expozice při −2 %,
  −40 % při −4 %, flat při −6 %, den pauza). Filtr nákladů (Bysik): obchodovat jen když předpověď > 2× náklady.
- Po vyplnění limitu je průměrně −1 bp nepříznivý výběr (Albers 2025).
### 5.2 Testy
- **Kandidát S1 = večerní momentum (Shen 2022) NEPROŠEL** na BTC 2021–11/2026: −7 až −8 bp/obchod po maker
  nákladech, Sharpe ~−2, ne lepší než náhoda. Detail: `docs/test-shen-2021-2026.md` (větev `claude/project-thread-m518il`).
- Čekají na Duyovo schválení: S2 fade po pohybu ≥ 3σ (De Nicola 2021), S4 long 21–23 UTC (pre-registrováno),
  samostatné testy filtrů režimu (GEX×DOOD, typ dne, víkend). Kandidáti a filtry F1–F13: `docs/nejlepsi-strategie.md`.
- **Test 9 208 kombinací nástrojů (16. 12.) – 0 vítězů.** Katalog `knihovna/v6-kombinace.md` (režim × úroveň × spoušť × čas
  × výstup) na BTC perp 1m 2021–11/2026: medián −9,8 bps/obchod po nákladech a −0,9 bps už PŘED náklady. Order flow spouště
  (delta divergence, absorpce, failed break, CVD průraz, taker extrém, likvidace) nejsou lepší než obyčejný dotyk úrovně.
  Nejlepší K12487 OOS +4,7 bps, Sharpe 0,16, šance na 2-Step 2,9 % (náhoda 1,9 %). Detail `docs/test-kombinace-2021-2026.md`,
  kód `scripts/kombinace_*.py` (celý test běží 16 s). Netestováno: Deribit (DVOL/GEX) a aggTrades.
  **Závěr: minutové kombinace jako hlavní strategie opustit, jít na delší horizont (hodiny–dny).**
- **S5 „Odraz na VWAP ve směru trendu“ (Duyova strategie, předregistrace `docs/strategie-duy-v1.md`) NEPROŠLA (16. 12.).**
  32 variant, vítěz z 2021–23 (P2+P3, 2R) v 2024–26: úspěšnost 34 % (na nulu potřeba 55 %), −0,68 R/obchod, Sharpe −2,1,
  HyroTrader 2-Step ≈ 0 %. Před poplatky je odraz hod mincí (33 % při 2R = nula); stop ~21 bps je proti nákladům ~13 bps moc blízko.
  Detail `docs/test-s5-vwap.md`, kód `scripts/test_s5_vwap.py`.
- **Hull Suite (TradingView, HMA 55) na BTC denně (16. 12.):** jen long perp IS 2021–23 −22,48 % CAGR, OOS 2024–26 +17,93 %
  (Sharpe 0,68, DD 34,7 %). MA50 cross je stejně dobrý nebo lepší. HyroTrader 2-Step ~17 % (páka 1×, kvůli denním propadům > 5 %).
  TradingView bez nákladů nadhodnocuje o 1–6 p.b. CAGR (hlavně funding). Detail `docs/test-hull-suite.md`.
- **S6 denní trend + Duyovo riziko (17. 12.) NEPROŠLA (2 z 5 kritérií).** Vítěz MA50 long/short, stop 2×ATR20:
  BTC OOS 2024–26 Sharpe 0,67, DD 4,71 %, CAGR 3,41 %; čisté ETH 2021–26 Sharpe 0,68, DD 6,03 %. Ale DSR 0,57, permutace p 0,10 (ETH 0,04)
  a HyroTrader 2-Step ≈ 0 %: zabíjí ho pravidlo „30 dní bez uzavřeného obchodu“ (12 mezer > 30 dní) a nízký výnos.
  První strategie kladná po nákladech na BTC i ETH. Detail `docs/test-s6-denni-trend.md`.
### 5.3 Nástroje (16. 12., samostudium)
- **`knihovna/slovnik-nastroju.md`**: všechny pojmy lidsky (DOM, footprint, delta, CVD, imbalance, absorpce, iceberg,
  VWAP, profil, POC, IB, gamma, GEX, zero gamma, walls, 0DTE, VIX, DVOL, skew, funding, OI, likvidace…).
- **`knihovna/v5-manual-nastroju.md`**: manuál A–V, ~50 zdrojů, nastavení, pravidla čtení, kombinace, BTC vs ES/NQ.
- **`knihovna/nastroje-prakticky.md`**: praktické tabulky + ověření top traderů (Valentini, Robbins Cup…).
- **Hlavní poznatek:** prodejci (Bookmap, ATAS, SpotGamma) dávají nastavení, ale úspěšnost nedokládá nikdo.
  Nástroje dobře ukazují, co se děje → použít jako **filtr režimu a místo vstupu**, ne jako samostatný signál.
- Skládání ve 4 vrstvách: **režim** (gamma, DVOL/VIX1D, skew) → **úrovně** (VWAP, profil, walls) →
  **spoušť** (delta, imbalance, absorpce) → **čas** (otevření NY, expirace 08:00 UTC Deribit, zprávy).
- BTC: ~50 % denní volatility v hodinách USA (13–22 UTC), víkend ~0,5× objem. BTC jde s akciemi hlavně při výprodejích.

### 5.4 Kombinace nástrojů (16. 12.)
- `knihovna/v6-kombinace.md` + `knihovna/kombinace.csv`: 16 806 kombinací Režim × Úroveň × Spoušť × Čas × Výstup, každý kámen se zdrojem.
- Test (předregistrovaný, s korekcí na počet pokusů) běží ve vlákně „Najít nejlepší kombinace nástrojů“. Výsledky doplnit sem.

## 6. Data zdarma
- **Binance** (spot + futures 1m, aggTrades s příznakem agresora `m`: true = prodávající agresor) → vlastní CVD a footprint.
  Cache: `data/btc_1m_*.parquet`, `data/rysy.npz` (gitignored; obnovit `scripts/stahni_binance.py futures 2021-01 2026-11`, `scripts/stahni_metriky.py`, `scripts/kombinace_data.py`).
  Binance metrics (OI 5 min, long/short poměry) a funding zdarma od 2021-01.
- **Deribit** API: opční obchody se stranou takera → vlastní taker-flow GEX. 16. 12. v prostředí vlákna povolen jen
  history.deribit.com (www.deribit.com 403) a ten DVOL nevrací („Bad request“).
- **Hyperliquid:** obchody i s adresami peněženek, zdarma.
- **ES/NQ:** Databento dává kredit 125 USD (historie obchodů na roky). **Registrace jen se souhlasem Duye.**
- **SPX/QQQ GEX:** Cboe zpožděné kotace, free API se zpožděním 15–30 min.
- **Studie:** OpenAlex, arXiv, Semantic Scholar (`scripts/hledej_studie.py`).
- **YouTube:** z cloudu přepisy odmítá („nejsi bot?“). Jde jen na Duyově počítači nebo ručním vložením.
  Seznam 25 videí: `knihovna/prepisy/SEZNAM.md` (na větvi `claude/project-thread-m518il`).

## 7. Prostředí a nástroje
- Repo: `duylahoang04/mf-millionaire-trading` (soukromý), větev `main`.
- Cloudové prostředí projektu: „mf-millionaire-trading“ (env_0137xpGY7LwKmpMsAK174LSa), povoleno: OpenAlex, arXiv,
  Binance, Bybit, Deribit, YouTube. Navíc nepoužívané „Obchodní výzkum (data + YouTube)“ (Duy ho může smazat).
- Notion deník: odkaz výše. Paměť projektu (Claude): `/channel_private/` (project-goal, preferences, vysledky-testu).

## 8. Otevřené otázky na Duye
- Umí parťák programovat a jaké má GitHub jméno?
- Schválit testy S2, S4 a filtrů režimu?
- Registrace Databento (0 Kč, kredit) pro ES/NQ?
- Strategie pro 10 × 200k přes víc prop firem.

## 9. Další krok k cíli
1. Předregistrovat a otestovat **denní trend (MA50, 10denní max.) + žebříček propadu** na BTC, nástroje jen jako filtr
   (minutové kombinace selhaly, viz 5.2). Stejný motor (`scripts/kombinace_*.py`) + Monte Carlo challenge.
2. Po schválení: testy S2/S4 a filtrů (s náklady, OOS, permutační test, Monte Carlo).
3. Vybrat prop firmu a spočítat pravděpodobnost projití challenge simulací.
4. Paper trading → Free Trial → jeden challenge.

## 10. Jak tohle „vědomí“ přenést do jiné AI
1. Dej jí přístup k repu (nebo nahraj ZIP repa).
2. Jako první zprávu jí pošli: *„Přečti MOZEK.md, CLAUDE.md a mozek/prepis-chatu.md. Dodržuj pravidla v sekci 3.
   Pokračuj sekcí 9.“*
3. Všechno podstatné je v souborech, ne v hlavě AI. Proto vše nové hned zapisovat do repa a Notionu.
