# Prop firmy pro náš projekt (ověřeno 2026-12-15)

Zdroj pravidel: jen oficiální stránky firem (odkazy u každé firmy). Co nebylo na oficiálních
stránkách k nalezení, je označeno **NENALEZENO**. Pravidla se mění, před nákupem ověřit znovu.
Seznam kandidátů: ~40 firem z 5 srovnávacích webů (CoinGecko, Kraken Learn, PropFirmMap,
CryptoPropFirms, BestPropFirms). Pozor: srovnávací weby jsou často placené/affiliate.

Kritéria pro nás: BTC, daytrading, **vlastní bot povolen**, účet 200k, renomé (Trustpilot ≥ 4.0
bez skrytého hodnocení), shoda cen s burzou (kvůli order flow), přesné poplatky, Česko povoleno.

> **Všechny fundované účty jsou simulované** (demo). Firma platí podíl ze simulovaného zisku.

## Důležité zjištění: 10 × 200k u jedné firmy nejde
Každá firma má limit na osobu:
- HyroTrader: 1 účet na osobu, max **200k funded** a 400k v challengích (T&C §4.5)
- Propr: max **300k funded**, 200k v evaluacích (Rulebook)
- FundedNext: max 300k dohromady
- The5ers: max 40k v evaluacích
Cíl „10 × 200k" = 2 mil. USD → nutné rozložit na více firem. Návrh: cíl přepočítat na
„celkový fundovaný kapitál napříč firmami".

---

## TOP 5

### 1. HyroTrader – nejlepší shoda s naším order flow
Web: https://www.hyrotrader.com/trading-rules/ · /scaling-plan/ · /terms-and-conditions/ · /faq/
- Obchoduje se na **Bybit demo účtu s reálnými tržními daty Bybitu** → order flow data z Bybitu sedí 1:1.
- **Vlastní bot přes API je výslovně povolen** (i AI agent přes MCP). Zakázáno: cizí bot, copy trading, signální služby.
- Plány 200k: One-Step **1 299 USD** (cíl 10 %, denní ztráta 4 %, max ztráta 8 % statická, min. 3 dny);
  Two-Step **969 USD** (10 % + 5 %, denní 5 %, max 10 %, min. 4 dny). Poplatek vratný. Ceny k 11/2026.
- Denní ztráta: statická z počátečního zůstatku, reset 00:00 UTC. Zůstatek vs. equity: NENALEZENO.
- Min. obchodní den = den s obchodem ≥ 5 % zůstatku a P/L ≥ 1 % velikosti obchodu.
- Konzistence (challenge): žádný den > 40 % cíle.
- Bez časového limitu; 30 dní bez uzavřeného obchodu = konec účtu.
- Poplatky: Bybit USDT perpetual 0,02 % maker / 0,055 % taker. Páka BTC až 150x (omezeno expozicí:
  marže ≤ 25 % zůstatku, pozice ≤ 2× zůstatek na funded).
- Zprávy: obchodování povoleno, zakázány jen strategie čistě na chybách ceny při zprávách. Víkend: NENALEZENO.
- Výplata: na požádání, ~24 h, USDT/USDC; max 5 % počátečního zůstatku na jednu výplatu (zbytek nad limit propadá – ověřit).
- Podíl 80 %, až 90 % dle uvážení. Navýšení po 20 % zisku, individuálně.
- Zakázáno: martingale, hedging mezi účty, > 5 % v low-cap coinech, kombinace spot + margin.
- Česko: v seznamu zakázaných zemí není (úplný seznam na platformě nečten).

### 2. Propr – nejlepší pro bota (oficiální API)
Web: https://www.propr.xyz/rules · /funded-terms · /developers · /terms
- Exekuce/ceny: Hyperliquid. Firma rozhoduje, zda obchod jde na burzu (A-book) nebo interně (B-book).
- **Boti bez omezení** („EA / Bot restrictions: None"), oficiální **REST API**, 1 200 požadavků/min,
  Python/JS SDK. Firma může omezit, pokud frekvence zatěžuje systém; „krabicoví" boti mohou být označeni.
- 200k: Classic 1-Step **1 998 USD** (cíl 10 %, denní 3 %, max 6 % statická); Turbo 899 USD
  (9 %, max 3 %); Pro 1 399 USD (12 %, max 5 %); Classic 2-Step **1 499 USD** (5 % + 10 %, denní 5 %,
  max 8 % trailing). Denní ztráta z počátečního zůstatku dne, reset 00:00 UTC, kontrola na equity.
- Bez min. dnů, bez časového limitu, bez konzistence. Zprávy a víkend povoleny.
- Páka BTC 10x (na webu i rozpor 5x). Poplatky Hyperliquid v nákladech (přesná úroveň NENALEZENO).
- Výplata na požádání, min. 20 USD, do 24 h, USDC. Podíl 80 %.
- Limit: 300k funded na osobu. Česko není v zakázaných zemích. KYC až před výplatou.
- Riziko: firma z BVI, neregulovaná, datum založení NENALEZENO, statistiky výplat se nenačetly.

### 3. Breakout (patří Kraken) – nejlepší renomé mezi crypto firmami
Web: https://intercom.help/breakoutprop/en/collections/13572047-breakout-evaluation · https://support.kraken.com/articles/breakout-x-kraken-faq
- Trustpilot 4,6–4,7 (1 300 recenzí). Vlastník Kraken.
- 1-Step: Classic (cíl 10 %, max 6 %), Pro (12 %, 5 %), Turbo (9 %, 3 %); denní ztráta 3 % ze zůstatku
  v 00:30 UTC. Velikost 200k a ceny: NENALEZENO (Kraken uvádí „až 200 000 USD").
- Poplatky 0,04 % za nákup/prodej kryptoměn, swap 0,033 %/den. Páka 5x. Víkend a zprávy povoleny.
- Více evaluací najednou povoleno. Zakázáno: více účtů z jedné domácnosti/zařízení/IP, cross-account hedging,
  „off-the-shelf" přístupy na projití, kopírované signály, latency exploity.
- **Boti: žádné výslovné pravidlo** → nutné písemně potvrdit u podpory.
- Exekuce/zdroj ceny: NENALEZENO. Česko povoleno (není v seznamu).

### 4. FTMO – nejrenomovanější (Praha), ale CFD
Web: https://ftmo.com/en/faq/ · https://ftmo.com/en/forbidden-trading-practices/
- Trustpilot 4,8 (55 000+). Česká firma.
- BTCUSD jako CFD na MT5 → cena a objemy nejsou z burzy, **order flow z burzy nebude 1:1 sedět s cenou FTMO**.
- EA a algoritmické obchodování výslovně povoleno; limit 2 000 pozic/den a 2 000 požadavků na server/den.
- **Pozor:** zakázáno používat „software, umělou inteligenci, ultra rychlé nástroje" pro „nespravedlivou výhodu"
  → nutné písemně potvrdit u podpory, že náš AI bot je v pořádku.
- 1-Step: cíl 10 %, denní 3 %, max 10 % trailing (end-of-day); 2-Step: 10 % + 5 %, denní 5 %, max 10 % statická,
  min. 4 dny. Denní limit z zůstatku v 00:00 CE(S)T, kontrola na equity. Konzistence 1-Step: nejlepší den ≤ 50 %.
- Účet až 200k. Ceny, páka BTC, poplatky BTC, max alokace na osobu: NENALEZENO (stránky načítají JavaScriptem).

### 5. FXIFY – boti povoleni, ale menší crypto účty
Web: https://fxify.com/programs/crypto/ · https://fxify.com/faqs/
- „EAs Allowed". Crypto účty jen **5k–100k** (200k u crypto není).
- Crypto 1-Step: cíl 9 %, min. 4 dny (funded 7). Instant: denní 3 %, max 6 % trailing, konzistence 25 %.
- Páka BTC/ETH/SOL 5:1. Víkend povolen. **Zprávy: zákaz obchodů 5 min před a po důležité zprávě.**
- Platforma DXTrade/MT5. Česko povoleno (není v seznamu). Ceny, poplatky, limity: NENALEZENO.

---

## Vyřazené
- **FundedNext** – boti zakázáni bez povolení firmy, pokuta 25 000 USD za porušení (T&C §8.14, §9.8).
- **The5ers** – zakázáno HFT a „bulk trading" (více obchodů naráz), evaluace jen do 50k, limit 40k na osobu.
- **SizeProp** – funguje od 10/2025, pravidla pro boty a 200k nenalezena.
- **Funding Pips** – na oficiálních stránkách nedostatek informací o crypto a botech.
- **Crypto Fund Trader, Mubite, BrightFunded, Velotrade** – Trustpilot skryl hodnocení kvůli smazaným falešným recenzím.

## Otevřené otázky (poslat podpoře písemně)
1. Breakout: smím obchodovat vlastním botem přes API? Odkud je cena (která burza)?
2. FTMO: je vlastní AI bot (vlastní pravidla, žádný cizí EA) v souladu s pravidlem o „umělé inteligenci"? Max alokace na osobu?
3. HyroTrader: počítá se denní ztráta ze zůstatku nebo equity? Co přesně se stane se ziskem nad 5% limitem výplaty?
4. Propr: přesná úroveň poplatků Hyperliquid, páka BTC 5x nebo 10x?

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/Prop firmy|Prop firmy]] · [[Mapa/Pojmy/Bitcoin|Bitcoin]] · [[Mapa/Pojmy/Zprávy a události|Zprávy a události]]
- **Zmiňuje ji:** [[docs/prop-firmy-platformy|Prop firmy × platformy × naše nástroje (16. 12. 2026)]] · [[docs/strategie-s6-denni-trend|Strategie S6 „Denní trend + Duyovo řízení rizika“, předregistrace v1]] · [[docs/strategie-s7-prereg|S7 předregistrace: trend + carry s cílovou volatilitou, robustní…]] · [[knihovna/vyzkum/2026-12-18-t3-velikost-pozice|T3: Velikost pozice podle volatility a ochrana před propadem (prop…]] · [[mozek/prepis-chatu|Přepis chatu Duy ↔ Claude (projekt mf-millionaire-trading)]]
<!-- /souvisi -->
