# Nasdaq: prop firmy a data (rešerše 2026-12-17)

Pravidlo: číslo je jen z oficiální stránky (URL + citace). Cokoli jiného = NEOVĚŘENO.

## A) Prop firmy

### FTMO 2-Step (US100 CFD), Swing
- Swing: "holding positions past market close for more than 2 hours" povoleno (přes noc/víkend). Páka Swing "reduced from 1:100 to 1:30". Z Standard na Swing nelze přepnout. https://ftmo.com/en/faq/ftmo-swing-account-type/
- Boti: "discretionary trading, algorithmic trading or EAs" jsou povoleny; cizí (třetí strany) EA riziko "denied the FTMO Account"; limity "200 orders at a time", "2000 max positions per day"; zmínka o AI nenalezena. https://ftmo.com/en/faq/which-instruments-can-i-trade-and-what-strategies-am-i-allowed-to-use/ ; také https://ftmo.com/en/forbidden-trading-practices/ (NEPŘEČTENO, ověřit)
- Cíle: Challenge 10 %, Verification 5 %; denní ztráta 5 % (přepočet 00:00 CE(S)T z bilance předchozího dne); max ztráta statická 10 %; min "4 Trading Days". Výjimka: Swing 2-Step koupený od 17/12/26 (vybrané země): Verification 6 %, denní ztráta 3 % - ověřit, zda se týká nás. https://ftmo.com/en/trading-objectives/
- Časový limit: "Unlimited". Poplatek "Refundable ... 100%" po úspěchu. https://ftmo.com/en/2-step-challenge/
- Zakázané praktiky (https://ftmo.com/en/forbidden-trading-practices/, verze z 2026-11-02, přečteno 17. 12. 2026): zakázáno "use any software, artificial intelligence, ultra-high-speed tools, or mass data entry that might manipulate, abuse, or give you an unfair advantage"; EA zakázány jen pokud účet je "hyperactive" (">2,000 server requests per day"); zakázán "gap trading" před zprávami/earnings nebo "two hours or less before a relevant financial market is closed for at least two hours"; zakázáno nechat obchodovat třetí stranu za sebe. Důsledek pro nás: AI smí jen doporučovat, Duy zadává ručně; žádné nové pozice ≤ 2 h před víkendovým zavřením indexu.
- Swing na 2-step stránce: "The Swing account type does not have any restrictions on holding positions overnight or over the weekend" a "no restrictions on trading during news releases". https://ftmo.com/en/2-step-challenge/ (verze 2026-10-22; poznámka o změně od 17/12/26 tam NENÍ, je jen na /trading-objectives/).
- Cena 100k, swap US100, spread, velikost lotu, obchodní hodiny: NEOVĚŘENO. Stránky https://ftmo.com/en/symbols/ a ceník se vykreslují JavaScriptem, robot je nepřečte. Nutno zjistit ručně: ve Free Trialu (MT5 → Specifikace symbolu US100) nebo od podpory FTMO.

### Topstep (NQ)
- Max Loss Limit 100K: trailing "$100K | $3,000" (Combine má uvedeno i "$100K Trading Combine | $4,000" statický - nejasné, ověřit). https://help.topstep.com/en/articles/8284204-what-is-the-trading-combine
- Konzistence Combine: "best trading day must stay below 55% of total profits". Měsíční předplatné ("requires a monthly subscription"). https://help.topstep.com/en/articles/8284099-topstep-program-overview
- Profit target, denní limit, cena, overnight, boti: NEOVĚŘENO (stránky nenačteny). Pozn.: futures typicky nutí zavřít pozice před koncem seance - NEOVĚŘENO.

### Apex Trader Funding (EOD evaluace, 100K)
- Cíl "$6,000"; max drawdown EOD "$3,000" ("calculated once per day at market close, based on the account's EOD balance"); denní limit "$1,500"; "no minimum number of trading days"; konzistence "Not Applied". https://apextraderfunding.com/help-center/eod-trailing-drawdown-accounts/eod-evaluations/
- Overnight, boti/AI, cena: NEOVĚŘENO.

### The5ers (High Stakes, indexy)
- "Overnight and weekend actions are allowed." "Holding indices over the weekend is allowed but carries a high swap." Cíle 10 %/5 %, denní 5 %, max 10 %, "3" profitable days, "Unlimited" čas, ale 30 dní bez aktivity = expirace. Cena 100K nezjištěna. EA na stránce nezmíněno. https://the5ers.com/en/high-stakes/
- Algo FAQ (existuje, nenačteno): https://the5ers.com/futures-faqs/is-high-frequency-algorithmic-trading-and-hedging-allowed/

### Tradeify, Alpha Futures, Take Profit Trader
- NEOVĚŘENO (nestihnuto, rozpočet volání).

### Závěr
Nejlépe sedí FTMO Swing (US100 CFD): jediný doložený pro držení přes noc/víkend + algo/EA povoleno + statická max ztráta 10 % + neomezený čas. Slabiny: páka 1:30, swap, 4 dny, nová pravidla od 17/12/26 (ověřit). The5ers je druhý (víkend povolen, vysoký swap). Futures firmy (Topstep, Apex) mají trailing/EOD drawdown a overnight NEOVĚŘENO.

## B) Data zdarma
- NQ 1m 2010-06..2026-11 JE STAŽENO (Databento, 20 USD z kreditu 125, viz docs/data-nasdaq-1m.md, vlákno Backtestovat strategie). Ratio-upravené rolování: data/nq_1m_adj.parquet.
- Databento: "All new users receive $125 in free credits upon signup"; kredity se dají na historická data nebo první měsíc plánu, sdílené v týmu, "expire after 6 months". https://databento.com/docs/faqs/usage-pricing-and-data-credits . Cena ohlcv-1m GLBX.MDP3 pro NQ: NEOVĚŘENO (pricing stránka vyžaduje JavaScript). Licence: NEOVĚŘENO.
- Yahoo ^NDX / NQ=F hloubka, Stooq, FRED NASDAQ100, CME settlementy, FirstRate, Kibot, Kaggle: NEOVĚŘENO (nestihnuto). Odhad z paměti (ODHAD, neověřeno): FRED NASDAQ100 denní od 2016 (licenční omezení historie), Yahoo ^NDX od 1985.
- Poznámka: FTMO US100 je CFD na cash index, takže denní data ^NDX + swapy FTMO jsou nejpřesnější model; futures NQ mají roll a basis.

## C) Opce/gamma
- Cboe delayed quotes (SPX): stránka uvádí "STRICTLY PROHIBITED TO DOWNLOAD DELAYED QUOTE TABLE DATA ... BY USING AUTO-EXTRACTION PROGRAMS"; stahovat jen "manual ticker symbol entry". Délka zpoždění na stránce nenalezena (obvykle 15 min = NEOVĚŘENO). https://www.cboe.com/delayed_quotes/spx/quote_table
- Bot nesmí scrapovat Cboe. Zdarma GEX zdroj: NEOVĚŘENO. Pro filtr použít jen ručně/licencovaně.

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/FTMO a challenge|FTMO a challenge]] · [[Mapa/Pojmy/Nasdaq|Nasdaq]] · [[Mapa/Pojmy/Swap a držení přes noc|Swap a držení přes noc]]
- **Zmiňuje ji:** [[docs/prop-firmy-vice-uctu|Prop firmy: boti, více účtů, kopírování mezi účty (21. 12. 2026)]] · [[knihovna/vyzkum/2026-12-18-t4-rizikove-premie|T4: Rizikové prémie obchodovatelné u FTMO (FX carry, komoditní…]] · [[runs/S11-navrh/verdikt|S11-navrh: verdikt]] · [[runs/S12-navrh/verdikt|S12-navrh: verdikt]]
<!-- /souvisi -->
