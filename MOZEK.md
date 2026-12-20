# MOZEK: všechno, co Claude ví o projektu (předávací dokument)

> **Pro jakoukoli AI, která tento projekt přebírá (Claude, GPT, Gemini…):** přečti tento soubor celý jako první.
> Pak `CLAUDE.md` (pravidla), `mozek/prepis-chatu.md` (celý rozhovor s Duyem) a soubory, na které tu odkazuji.
> Stav k 16. 12. 2026, 13:30 (Praha). Aktualizuj ho na konci každé session.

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
### 5.2 Testy (stav 17. 12.)
Všechny s náklady, funding, OOS a Monte Carlo podle pravidel HyroTrader. Detail v `vysledky-testu` a `docs/test-*.md`.
| Strategie | Výsledek |
|---|---|
| S1 Shen večerní momentum (1 min) | NEPROŠLA: −7 až −8 bp/obchod, Sharpe ~−2 |
| 9 208 kombinací nástrojů (1 min) | NEPROŠLO: 0 vítězů, nejlepší jako náhoda (2,9 % vs 1,9 %) |
| S5 Duyův VWAP odraz | NEPROŠLA: −0,68 R/obchod, Sharpe −2,1 |
| Hull Suite (denní) | nepřidává nic proti MA50 |
| **S6 denní trend MA50 long/short, stop 2×ATR** | NEPROŠLA (3/6 kritérií), ale **nejlepší dosud**: Sharpe ~0,67 BTC i ETH, DD < 6 %. Challenge 0 % kvůli pravidlu „30 dní bez uzavřeného obchodu“ |
| S7 trend + carry, cílová volatilita (17. 12., 1 080 variant, ~55 mil. scénářů) | NEPROŠLA (1/9): OOS Sharpe 0,26–0,37, PBO 0,90, challenge max 15,6 % vs 5,7 % bez výhody; pravidlo 30 dní vyřešeno, ale výnos 1–1,7 %/rok. `docs/test-s7.md` |
**Závěr:** intradenní order flow 3× selhal. Směr = **denní trend** na více trzích. Další: S6 v2 (viz sekce 9).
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
- `knihovna/v6-kombinace.md`: 16 806 kombinací, z toho 9 208 otestováno → 0 vítězů (viz 5.2).

### 5.5 Neověřené zdroje (TikTok @zscored aj.) → `knihovna/v7-poznatky-zscored.md`
Neověřený zdroj = hypotéza. Dohledáme původní studii, otestujeme, a teprve pak použijeme. 16 převzatých zásad, hlavní:
- Order flow a heatmapa jen jako kontext. „Zdi“ v knize nejsou závazek (rušení, víc burz).
- Výhodu hledat u **nucených účastníků** (likvidace, funding, expirace, ETF toky) a v tom, co velké firmy nechtějí:
  **držet riziko delší dobu**. Rychlostí nikdy nevyhrajeme.
- Prop účet = pohlcující hranice → optimalizovat **přežití**. Každá simulace se srovnává se **strategií bez výhody**.
- **Počítat všechny pokusy v projektu** (zatím > 9 250) pro opravený Sharpe. Hezká křivka nic nedokazuje.
- **Šíře:** stejná pravidla na více trzích. ML jen na volatilitu a režim, ne na předpověď dalšího ticku.
- Stres test skluzu stopek 5/20/50 bp (likvidita mizí při prudkém pohybu).

### 5.5b Kvantová znalostní báze (`knihovna/kvant/`)
- Studijní cykly na pokyn „Pokračuj“ / „Uč se dál“: navázat na „Otevřené otázky“ poslední kapitoly, jen volné zdroje, žádné testy.
- Hotovo 17. 12.: kapitoly 01–13 (LOB, propagátor, Kyle/GM/PIN/VPIN, market making, exekuce, Hawkes, fronty, HFT a latence, statistika přeučení, rozhodování a Kelly, stochastický počet, nízkolatenční architektura, opce a vol surface). Kap. 02–13 čteny přes výtahy → další cyklus = ověření rovnic proti originálům (kap. 14), pak 15+ podle README.
- Klíčové pro projekt: při ~9 250 pokusech je laťka Sharpe z náhody ~1,7 (5 let) – kap. 09. Kelly je horní mez, u prop účtu s bariérou menší sázka – kap. 10.

### 5.6 Mozek vs. reflexy (rychlost)
- Claude (jazykový model) **nikdy nebude obchodovat v mikro- ani milisekundách**: síť + výpočet = stovky ms až sekundy.
- Proto (`docs/ARCHITEKTURA.md`): **kód = reflexy** (vstup, stop, limity prop firmy, ms), **Claude = mozek**
  (píše a testuje kód, ráno nastaví režim, večer rozebere chyby). HFT dělají malé ML modely v C++/FPGA u burzy, to není naše hra.
- Na denním grafu rychlost nehraje roli. „Zrychlení“ pro nás = **rychlejší výzkum** (skripty, automatické testy, hotový
  motor backtestu, který přijme nové pravidlo a za minuty vrátí verdikt), ne rychlejší obchody.

## 6. Data zdarma
- **Binance** (spot + futures 1m, aggTrades s příznakem agresora `m`: true = prodávající agresor) → vlastní CVD a footprint.
  Cache: `data/btc_1m_{spot,futures}.parquet` (gitignored, obnovit `scripts/stahni_binance.py`, ten je zatím na větvi `claude/project-thread-m518il`).
- **Deribit** API: opční obchody se stranou takera → vlastní taker-flow GEX. **Z vestavěného prostředí blokováno (403)**,
  funguje v prostředí „mf-millionaire-trading“.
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
- Riziko pro S6 v2 (karta: porovnat 1 / 1,5 / 2 %) a pokyn „testuj“.
- Ověřit u podpory HyroTrader pravidlo 30 dní (stačí částečné uzavření?).
- GitHub jméno parťáka; registrace Databento (0 Kč) pro ES/NQ.

## 9. Další krok k cíli (stav 17. 12. 2026 22:20)
**Diagnóza** (`docs/diagnoza-backtestu.md`, PR #5): do 6 měsíců s šancí ≥ 40 % potřebuje FTMO 2-Step Sharpe ~1,0, štěstí projde
v ~21 %. Bez časového limitu stačí Sharpe ~0,5. S6 beze změny na Nasdaqu 2010–2026 (S8) = Sharpe −0,10, neprošla.
Data NQ.c.0 mají chybu rolování (oprava před dalším testem na NQ).
1. **S9 = stejný trend na mnoha trzích** (Duy schválil směr 17. 12.): plán `docs/plan-s9-mnoho-trhu.md`. Nejdřív ověřit
   seznam trhů FTMO, cenu denních dat Databento (`get_cost`, souhlas Duye), zamknout předregistraci, pak výpočet (4 agenti souběžně
   + Auditor). Verdikt dělá portfolio, ne vybraný trh.
2. **Kandidáti strategií a seznam „co nám chybí“:** `docs/kandidati-strategii.md` (6 kandidátů s důvodem a zdrojem, netestováno;
   doporučeno začít intradenním momentem poslední půlhodiny na NQ + ES, Baltussen 2021). Testy až na pokyn Duye.
3. Neověřené zdroje řešit v samostatném vlákně.
4. Paper trading → Free Trial → jeden challenge.

**Stav 18. 12. 22:40:** S9 (30 trhů, A = S6, B = TSMOM) NEPROŠLA: portfolio Sharpe A −0,72, B −0,54 s náklady CFD; hrubě A 0,04, B 0,42.
Žádný trh po korekci. Denní trend končí jako cesta k FTMO do 6 měsíců (`docs/test-s9.md`). Další krok: kandidát 1 z `docs/kandidati-strategii.md`
(intradenní momentum poslední půlhodiny NQ/ES) nebo jiný zdroj výhody; data 30 trhů jsou stažená (`data/s9_*.parquet`, mimo git).

## 10. Jak tohle „vědomí“ přenést do jiné AI
1. Dej jí přístup k repu (nebo nahraj ZIP repa).
2. Jako první zprávu jí pošli: *„Přečti MOZEK.md, CLAUDE.md a mozek/prepis-chatu.md. Dodržuj pravidla v sekci 3.
   Pokračuj sekcí 9.“*
3. Všechno podstatné je v souborech, ne v hlavě AI. Proto vše nové hned zapisovat do repa a Notionu.
