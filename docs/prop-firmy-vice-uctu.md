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

## Maximum na jednoho člověka a cena (ODHAD, 21. 12. 2026, zdroje převážně srovnávací weby – ověřit)
| Firma | Max. účtů × velikost | Kapitál | Cena 1 pokusu za účet | Celkem 1 pokus |
|---|---|---|---|---|
| FTMO 2-Step | 2 × 200k (strop 400k) | 400k (scaling až 2M) | ~1 080 EUR, vrací se s 1. výplatou | ~2 160 EUR |
| Apex | až 20 × 150k | 3 000k | ~55 USD/měs. (akce) + 130–160 aktivace | ~4 000 USD |
| Topstep | 5 Express Funded × 150k | 750k | ~229 USD/měs. | ~1 150 USD/měs. |
| Lucid | 5 × 150k | 750k | ~193–222 USD | ~1 100 USD |
| Take Profit Trader | 5 × 150k | 750k | ~216 USD (+130 aktivace) | ~1 700 USD |
| Tradeify | 5 × 150k (300k max 3) | 750k | ~185–221 USD | ~1 000 USD (zakazuje stejnou strategii u jiných firem!) |
| My Funded Futures | 3 × 150k | 450k | ? | ? |
| Alpha Futures | 3–5 × 150k | 450–750k | ? | ? |
| The5ers | strop ~500k | 500k | ? | ? |
Součet bez Tradeify ~7 mil. USD simulovaného kapitálu, 1 pokus na každý účet ~10–13 tis. USD; při úspěšnosti ~50–60 % reálně ~20–25 tis. USD (ODHAD).
Zdroje: [FTMO FAQ strop](https://ftmo.com/en/faq/does-the-maximum-capital-allocation-apply-across-both-1-step-and-2-step-accounts/), [FTMO scaling](https://ftmo.com/reward-growth-and-scaling-plan/), [ceny FTMO](https://proptradingvibes.com/de/blog/ftmo-account-sizes-pricing), [počty účtů](https://fundedtruth.com/which-futures-prop-firm-allows-the-most-funded-accounts/), [damnpropfirms](https://damnpropfirms.com/best-prop-firms-with-multiple-accounts/), [ceny 150k](https://damnpropfirms.com/account-plans/150k/), [TradersPost Apex](https://blog.traderspost.io/article/top-one-futures-pricing-evaluation-guide).

## Časový limit zkoušky (21. 12. 2026, ověřit u firem)
- FTMO 2-Step: bez časového limitu (ftmo.com/en/trading-objectives, ověřeno 18. 12.).
- Topstep, Lucid, Tradeify, Take Profit Trader: bez limitu; Topstep je měsíční předplatné (platí se, dokud zkouška běží).
- Apex: ZDROJE SE LIŠÍ – novější průvodce (24. 11. 2026) uvádí 30 kalendářních dní, starší bez limitu.
- The5ers: bez limitu, ale účet bez obchodu 30 dní (funded 60) zaniká.
- Obecně: „bez limitu“ ≠ bez pravidla neaktivity (např. E8 7 dní). S14f obchoduje v ~59 % dnů → neaktivita nehrozí.
Zdroje: [Phidias](https://phidiaspropfirm.com/education/prop-firm-no-time-limit), [damnpropfirms](https://damnpropfirms.com/best-prop-firms-with-no-time-limit/), [The5ers blog](https://the5ers.com/the5ers-evaluation-rules-mistakes-that-get-you-disqualified/), [TradeTanto](https://tradetanto.com/learn/the-5-ers-rules-explained-a-complete-guide).

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/Prop firmy|Prop firmy]] · [[Mapa/Pojmy/FTMO a challenge|FTMO a challenge]] · [[Mapa/Pojmy/Nasdaq|Nasdaq]]
- **Zmiňuje:** [[docs/nasdaq-prop-a-data|Nasdaq: prop firmy a data (rešerše 2026-12-17)]] · [[docs/ftmo-futures-pravidla|FTMO Futures: pravidla důležitá pro S12 (ověřeno 18. 12. 2026,…]]
<!-- /souvisi -->
