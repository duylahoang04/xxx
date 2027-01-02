# Kanál Václav Kuchryk (@vaclavkuchryk) – co je pro nás užitečné

Prošlo se všech 31 videí kanálu (11 videí ~2,2 h + 20 shorts) k 20. 12. 2026 přes skill `watch` (Gemini).
Výtahy po videích: `knihovna/videa/kuchryk/<id>.md`. **Neověřený zdroj** (známka B/C): čísla jsou z videí bez
backtestových souborů, nákladů a období; výtahy jsou pozorování Gemini, ne doslovný přepis.

Autor: CEO alternativního krypto fondu (logo ClarQ Investments), systematický/algoritmický trading. Nic přímo
neprodává (zdarma „návod na backtesting“ za komentář, odkaz na clark…/education). Většina kanálu = kritika
prodejců kurzů, diskrečního tradingu a prop firem.

## 1. Co potvrzuje náš postup (nic nového, ale shoda)
- Exaktní pravidla v kódu, stovky až tisíce obchodů, in-sample/out-sample + holdout, stres testy, náklady
  (slippage, funding, spread, komise), EV místo win rate, Monte Carlo přeházením obchodů (95% percentil DD).
- Příklad MC (K9beq_yEHFo): BTC strategie 1 300 obchodů, DD v backtestu −18,3 %, MC 95 % −30,3 % → reálně počítat s ~1,7× DD.

## 2. Nové a užitečné pro nás
1. **Portfolio mnoha nekorelovaných strategií** (pgLSYCsIrhE, pcw6O2yV1C0, Q7zuV7ZbP1M): fond jede 25+ strategií
   (trend following, momentum/breakout, mean reversion; long i short), korelace ~0. „S jednou strategií nemáš šanci.“
   My jsme zatím testovali vždy jednu strategii → **největší mezera v našem přístupu.**
2. **Krypto universe** (mZysS5qplFo, pcw6O2yV1C0): top 50 nejlikvidnějších coinů na Binance Futures, denní
   rebalancování, stejné váhy, denní/týdenní timeframe. Data zdarma (Binance) → testovatelné hned.
3. **Stop-loss podle typu strategie** (pgLSYCsIrhE): trend/momentum se stopem (momentum: výnos 161 % vs 25 %, max DD
   18 % vs 41 % bez stopu; období a náklady neuvedeny), mean reversion **bez** stopu (stop „sebevražda“), časový výstup
   + široký „black swan“ stop; velikost pozice tak, aby −20 % pohyb = 1–2 % účtu. Win rate TF 25–35 %, momentum ~40 %.
   Vstup momentum: stop-market na 10/20/50denní high.
4. **Trendovost BTC klesá** (mZysS5qplFo, Kaufman Efficiency Ratio): dny s ER > 0,75 v 2017 11 % vs „minulý rok“ 3 %;
   10denní pohyb > 10 % v 56 % vs ~10 % období. Vysvětluje, proč náš denní trend na BTC (S6/S7) slábne.
5. **Výstup rozhoduje** (short 3ZZrfphjdnc): stejný vstup (close nad horním Bollingerem), 5 výstupů → výnos 43 až 116 %.
6. **Prop firmy realita** (a_P-ReL6_p4, PTbLb8jw8Hg): My Forex Funds ~10 000 účtů: fáze 1 30 %, fáze 2 36 %, první payout
   4 % → celkem ~0,3 %; obecně pass 5–10 %, první payout ~7 % (zdroj studie neověřen). Autor + kolega spálili 35 challenge
   (476 000 Kč poplatků). → potvrzuje: bez výhody prakticky nikdo neprojde; naše „náhoda 20–30 %“ je model, realita je horší.
7. **Nástroje**: RealTest (portfolio, dynamické universe), MultiCharts; MetaTrader neumí portfolio ani MC. Infrastruktura
   fondu: 2× AWS t3.medium ~2 500 Kč/měs. My máme vlastní Python engine → zatím nepotřebujeme.

## 3. Co brát s rezervou
- Žádné z čísel (161 %, 43–116 %, DD) nemá období, náklady ani OOS → hypotézy, ne důkazy.
- Krypto u FTMO = CFD s vyšším spreadem a omezeným výběrem coinů (ověřit, které FTMO nabízí) → universe top 50
  na FTMO nejde 1:1.

## Pomůže projít challenge?
Nepřímo ano: ukazuje směr, který jsme ještě nezkusili – **portfolio několika jednoduchých, nekorelovaných strategií**
(trend + breakout + mean reversion, long + short) místo hledání jedné „zázračné“. Návrh dalšího testu (po OK Duye
a soudu): portfolio S14 (pásmo šumu, nejlepší dosud) + 2–3 jednoduché nekorelované strategie z bodu 3 na koši trhů, které FTMO nabízí, verdikt podle Sharpe **portfolia** po nákladech.

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/Stop-loss|Stop-loss]] · [[Mapa/Pojmy/Momentum|Momentum]] · [[Mapa/Pojmy/Bitcoin|Bitcoin]]
<!-- /souvisi -->
