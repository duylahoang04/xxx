# Prop firmy: boti, více účtů, kopírování mezi účty (21. 12. 2026)

Dotaz Duye 16:44: více firem a účtů najednou, propojit je kopírováním do „jednoho velkého účtu“, bot.
Pozor: kromě FTMO FAQ jsou zdroje recenzní/affiliate weby (vyhledávání 21. 12.) – **před nákupem ověřit na oficiálním help centru firmy**.
Obcházení pravidel nedoporučujeme a nepomůžeme s ním: firmy ho trestají propadnutím výplat a zrušením všech účtů
(FTMO: „forfeiture of any potential Rewards … termination of all agreements“, ftmo.com/en/forbidden-trading-practices).

| Firma | Trh pro S14f | Bot | Více účtů / strop | Kopírování mezi vlastními účty | Zdroj |
|---|---|---|---|---|---|
| FTMO (CFD) | US100 CFD (spread ~2× model) | ano (EA do 2 000 požadavků/den) | počet neomezen, strop **400 000 USD na tradera/strategii** (1-Step + 2-Step dohromady), pak scaling plán | ano, v rámci stropu | [FTMO FAQ](https://ftmo.com/en/faq/does-the-maximum-capital-allocation-apply-across-both-1-step-and-2-step-accounts/) |
| Topstep (futures) | NQ/MNQ futures (náklady = model) | ano v Combine a Express Funded přes API, ne na Live | ~5 Express Funded + 1 Live (NEOVĚŘENO) | ano, kopírka TopstepX, ne na Live účtu | [Topstep help](https://intercom.help/topstep-llc/en/articles/8284097-can-automated-strategies-be-used-in-the-trading-combine-and-funded-account), [průvodce](https://proptradingvibes.com/blog/topstep-copy-trading-rules) |
| Tradeify (futures) | NQ/MNQ | ano, vlastní bot, ne HFT; **stejná strategie nesmí běžet u jiných prop firem** | ~5 účtů, 750k (NEOVĚŘENO) | ano | [TradersPost](https://blog.traderspost.io/article/tradeify-review), [PropTradingVibes](https://www.proptradingvibes.com/prop-firms/tradeify) |
| Lucid Trading (futures) | NQ/MNQ | uváděno ano, ne HFT (zdroje se liší) | 750k (NEOVĚŘENO) | uváděno ano | [Tradecopia](https://tradecopia.com/propfirms/lucid-trading) |
| Apex (futures) | NQ/MNQ | **zdroje se rozcházejí**, plná automatizace na funded spíš zakázaná | až 20 PA? (NEOVĚŘENO) | spíš ano mezi vlastními | [PickMyTrade](https://blog.pickmytrade.trade/apex-funded-automation-rules-2026/), [Propvator](https://propvator.com/blog/apex-trader-funding-copy-trading/) |
| My Funded Futures | NQ/MNQ | jen poloautomat (člověk dohlíží) | ? | ? | [TradersPost](https://blog.traderspost.io/article/my-funded-futures-review) |
| The5ers | US100 CFD / futures | EA ano (stop-loss povinný) | strop ~500k na tradera (NEOVĚŘENO) | ano s limity (futures ~75–100k) | [PickMyTrade](https://blog.pickmytrade.trade/the5ers-futures-rules-payouts-and-if-copiers-are-allowed/) |

## Co je dovolené a co ne (obecně)
- Dovoleno: více vlastních účtů v jedné firmě do jejího stropu; kopírovat vlastní strategii mezi vlastními účty; mít účty u více firem
  a ve všech obchodovat stejným směrem (kromě firem, které to výslovně zakazují, např. Tradeify).
- Zakázáno: účty na cizí jméno / víc registrací, opačné pozice mezi účty nebo firmami (hedging), kopírovat cizí obchody, překročit strop
  přes jiné jméno. To je přesně „obcházení“ – vede ke ztrátě všeho.
- „Jeden velký účet“ legálně = součet stropů několika firem (např. FTMO 400k + 2–3 futures firmy) + scaling plány, obchodovaný stejnou
  strategií přes kopírku. Riziko: stejný špatný den zasáhne všechny účty najednou (korelace 1).

## Pro S14f důležité
Futures firmy obchodují přímo NQ/MNQ futures → náklady jako v našem modelu (1×), ne 2× spread CFD. S14f je jen intradenní,
což futures firmy vyžadují. Jejich pravidla (trailing drawdown, max. kontrakty, konzistence) jsou jiná než FTMO → nutná vlastní simulace.
Dřív (18. 12., docs/nasdaq-prop-a-data.md, docs/ftmo-futures-pravidla.md) jsme futures firmy odložili kvůli držení přes noc – to S14f nedělá.
