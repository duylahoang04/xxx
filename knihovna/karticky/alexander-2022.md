# Alexander, Deng, Feng, Wan (2022) – Net Buying Pressure and the Information in Bitcoin Option Trades
- **Citace:** arXiv 2109.02776 v2 (3/2022) · **Přečteno celé**
- **Data:** Deribit BTC opce tick (strana obchodu, IV, cena), 2017–7/2021, 3,4 mil. obchodů, hodinově
- **Vzorce:** imbalance N = Σ nákupy·|Δ| − Σ prodeje·|Δ|; směrová poptávka D = (A_call − A_put)/2; poptávka po volatilitě V = (A_call + A_put)/2
- **Predikce (tab. 5, 1 lag):**
  - Výnos BTC: objem opcí 1 h γ 0,27***, 1 den 0,51***; **opční imbalance výnos NEpředpovídá** (žádný horizont).
  - Implikovaná volatilita: imbalance předpovídá 1 h a 1 den (***).
  - Realizovaná volatilita: imbalance předpovídá 1 h, 1 den, 5 dní (***).
- **Výsledek:** obchodníci s volatilitou dominují; směroví informovaní jen u OTM. Bez poplatků, bez backtestu.
- **⚠️ Data:** podle autorů Deribit API **historii už neposkytuje** → tick data opcí jen placeně (Tardis, CoinAPI). Konflikt s pravidlem 0 Kč.
- **Bereme:** opční tok = **filtr volatility/režimu**, ne signál směru. To sedí k H1 (gamma režim).

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/Opce|Opce]] · [[Mapa/Pojmy/Volatilita|Volatilita]] · [[Mapa/Pojmy/Order flow|Order flow]]
<!-- /souvisi -->
