# Prop firmy × platformy × naše nástroje (16. 12. 2026)

Otázka Duye: na které prop firmě a platformě najdeme nástroje, které jsme se naučili, a kde smí obchodovat AI bot (Claude)?

## Klíčový poznatek
**Bot nepotřebuje placenou platformu s nástroji.** Footprint, CVD, VWAP, profil, OI, funding i opční tok si spočítá sám
z veřejných dat burzy (`knihovna/v5-manual-nastroju.md` §T, §I). Platforma (ATAS, Bookmap, TradingView) je jen pro oči Duye.
Důležité je, aby **data, ze kterých bot počítá, pocházela ze stejného trhu, na kterém prop firma obchoduje**.

## Srovnání
| Firma | Trh / kde se obchoduje | Vlastní bot / AI | Data pro naše nástroje | Držení přes noc / víkend | Zdroj |
|---|---|---|---|---|---|
| **HyroTrader** | BTC perp, demo Bybit s reálnými daty Bybitu | **Ano, výslovně, i AI agent** | Bybit veřejná data = 1:1 s cenou | víkend NENALEZENO, ověřit | prop-firmy.md (oficiální web, 15. 12.) |
| **Propr** | Hyperliquid | **Ano, oficiální API**, bez omezení | Hyperliquid veřejná data (i peněženky) | povoleno | prop-firmy.md |
| **Breakout (Kraken)** | krypto, zdroj ceny NENALEZENO | nevýslovně, nutno potvrdit | nejisté | povoleno | prop-firmy.md |
| **FTMO** | BTC jako CFD na MT5 | EA povoleno, „AI pro nespravedlivou výhodu“ zakázáno → potvrdit | **nesedí** s burzou | swing účet povolen | prop-firmy.md |
| **Topstep** | ES/NQ futures (CME) | **Ano** přes TopstepX/ProjectX API, 29 USD/měs (14,50 se slevou), zákaz HFT | CME data = 1:1 | pravidlo o zavírání na konci dne zde neověřeno | help.topstep.com (API Access, 16. 12.) |

Topstep navíc: **obchody musí jít z osobního počítače, ne ze serveru/VPS** („your server can watch and record, but it cannot trade“).
Bot by musel běžet na Duyově PC. API jen pro simulované účty.
Ostatní futures firmy (Apex, Tradeify, Lucid, Take Profit Trader, Alpha Futures, MyFundedFutures): pravidla pro boty jen z webů
třetích stran (TradersPost, DamnPropFirms, oba affiliate), navzájem si odporují → neověřeno.

## Platformy pro Duye (prohlížení nástrojů)
- **ATAS:** krypto připojení Bybit, Binance, OKX, Bitget, WhiteBIT; footprint (600+ variant), heatmapa, Smart DOM. Zkušební verze zdarma, ceny neověřeny (atas.net/crypto, 11/2026).
- **TradingView:** footprint se stranou agresora pro BINANCE, COINBASE, BITSTAMP, HYPERLIQUID, CME (ne Bybit). Footprint je placená funkce.
- **Bookmap:** stránka pro krypto nevrátila seznam burz ani ceny → neověřeno.
- **Deribit** (opční tok BTC): data zdarma přes API, vlastní web s opčním řetězcem.

## Vliv výsledku testu kombinací (16. 12.)
Test 9 208 minutových kombinací neprošel (`docs/test-kombinace-2021-2026.md`, PR #1): order flow na minutách nemá hranu ani před poplatky.
Další směr je **delší horizont (denní trend + žebříček propadu)** → firma musí povolit **držení přes noc a víkend**.
To mluví pro HyroTrader (ověřit víkend) a Propr; proti futures firmám s denním zavíráním.

## Doporučení
1. **HyroTrader**: jediná, kde je bot i AI výslovně povolen a data burzy sedí 1:1. Napsat podpoře: víkend, denní ztráta ze zůstatku/equity.
2. Záloha **Propr** (API, víkend povolen; riziko: BVI, neregulovaná).
3. ES/NQ později přes **Topstep** jen pokud strategie bude intradenní a bot poběží na Duyově PC.

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/Prop firmy|Prop firmy]] · [[Mapa/Pojmy/Bitcoin|Bitcoin]] · [[Mapa/Pojmy/Opce|Opce]]
- **Zmiňuje:** [[knihovna/v5-manual-nastroju|Manuál nástrojů order flow a option flow (BTC, Nasdaq, S&P 500)]] · [[docs/prop-firmy|Prop firmy pro náš projekt (ověřeno 2026-12-15)]]
<!-- /souvisi -->
