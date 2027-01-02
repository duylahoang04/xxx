---
name: top10-metodika-quant-2026-12-21
description: Top 10 nejnovějších studií (2022–12/2026) o metodice quant výzkumu: přeučení, replikace, mnohonásobné testy
---
# Top 10: jak má pracovat quant researcher – nejnovější výzkum (stav 21. 12. 2026)
Zdroj: OpenAlex (metadata, abstrakty) a arXiv. Plné texty nečteny. Kde abstrakt chyběl, je to označeno.

| # | Studie | Co říká | Co to znamená pro naši práci |
|---|---|---|---|
| 1 | Jensen, Kelly, Pedersen 2023, *J. of Finance*, „Is There a Replication Crisis in Finance?“ doi 10.1111/jofi.13249 | většina faktorů jde replikovat, sdruží se do 13 témat, fungují mimo vzorek v 93 zemích; Bayesovský pohled | ne všechno je náhoda – ale jde o pomalé faktory akcií, ne intradenní triky |
| 2 | Bryzgalova, Huang, Julliard 2023, *J. of Finance*, „Bayesian Solutions for the Factor Zoo“ doi 10.1111/jofi.13197 | 2,25 kvadrilionu modelů; průměrování modelů (BMA) je robustnější než výběr jednoho vítěze | nevybírat jednoho „vítěze“ z mnoha variant; spíš průměr |
| 3 | Arian, Norouzi Mobarekeh, Seco 2024, *Knowledge-Based Systems*, „Backtest overfitting in the ML era“ doi 10.1016/j.knosys.2024.112477 | srovnání metod testování mimo vzorek (walk-forward, CPCV…) [abstrakt v OpenAlex chybí, závěr Z PAMĚTI: CPCV nejlépe odhalí přeučení] | přidat CPCV k našemu walk-forward |
| 4 | Chen, Lopez-Lira, Zimmermann 2022, SSRN, „Does Peer-Reviewed Research Help Predict Stock Returns?“ doi 10.2139/ssrn.4308069 | [abstrakt chybí; Z PAMĚTI: náhodně „vytěžené“ signály po zveřejnění slábnou podobně jako publikované] | publikace ≠ důkaz; počítat se slábnutím |
| 5 | Aleti, Bollerslev, Siggaard 2025, *Management Science*, „Intraday Market Return Predictability Culled from the Factor Zoo“ doi 10.1287/mnsc.2023.01657 | intradenní výnos celého trhu jde předpovídat ze zpožděných vysokofrekvenčních výnosů faktorů (ML s regularizací), jednoduché intradenní strategie | NEJBLIŽŠÍ našemu NQ/ES intradennímu tradingu – kandidát na /quant (data akciových faktorů ale nemáme zdarma) |
| 6 | Brodeur, Cook, Heyes 2020/2022, *AER*, „Methods Matter: p-Hacking and Publication Bias“ doi 10.1257/aer.20210121 | p-hacking hlavně u metod s volností (IV, DiD) | čím víc volnosti v metodě, tím víc falešných objevů → předregistrace |
| 7 | arXiv 2612.02302 (12/2026), „Testing the Premises Behind Popular Technical-Analysis Scripts under Pre-Registration“ | Fibonacci, kanály, MA stužky, pivoty, oscilátory, 232 pravidel, HMM – předregistrováno, 9 bran, srovnání s držením | přesně náš postup; číst celé |
| 8 | arXiv 2612.03609 (12/2026), „From Forecast Error to Trading Outcomes“ | 45 modelů, 10 bp náklady → všechny prodělávají, hotovost je poráží | náklady počítat od prvního dne |
| 9 | arXiv 2612.04972 (12/2026), „Do LLMs Chase Trends?“ | prospektivně 9/2025–11/2026 na Nasdaq-100: LLM extrapolují, trh se mírně vrací (−0,083) | AI jako přímý prediktor ceny nepoužívat |
| 10 | Peng, de Moraes Souza 2024, *Int. Review of Financial Analysis*, „Chaos, overfitting and equilibrium: can ML beat the market?“ doi 10.1016/j.irfa.2024.103474 | [abstrakt chybí] | k přečtení, pokud bude zdarma |

## Shrnutí pro náš proces (co už děláme ✓ / co přidat ➕)
✓ předregistrace, soud, walk-forward, PBO, DSR s kumulativním N, náklady, zamčený holdout.
➕ CPCV (kombinatorická křížová validace) vedle walk-forward (#3). ➕ průměrovat varianty místo výběru vítěze (#2).
➕ prověřit intradenní předpověď trhu z faktorů (#5) – nejdřív zjistit, zda jsou data zdarma.

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/Přeučení|Přeučení]] · [[Mapa/Pojmy/Strojové učení|Strojové učení]] · [[Mapa/Pojmy/AI agenti|AI agenti]]
<!-- /souvisi -->
