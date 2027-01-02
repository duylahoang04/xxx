# Vlna 2 – Q: Meta-labeling a triple barrier na BTC (3 nové + 1 opakovaná)
Hloubka: 2311.09148, 2411.12753, 2502.14897 celé doslova; 2212.06888 (He a kol., už v kartičce he-2024-perpetuals) dočtena doslova do 80k, přílohy výtah. Springer s40854-025-00866-w nedostupný.

## Yarbakhsh a kol. (2023, arXiv 2311.09148) – Risk/reward s ML
Binance BTC 1h, test 2020–2023. XGBoost směr na 5 h (přesnost/F1 ~0,54) + velikost pozice podle Kellyho z predikované velikosti pohybu: Sharpe 1,65, MaxDD −20 % **hrubě**. → nápad: velikost pozice podle pravděpodobnosti × očekávaného pohybu (zlomkový Kelly).

## Bieganowski, Ślepaczuk (2024, ICAIF) – Supervised autoencoder + triple barrier (arXiv 2411.12753)
Binance BTC/ETH/LTC 2016–2022, OOS od 2020, svíčky 10/20/30 min. BTC 30 min: IR 2,03, MaxDD 14 % (B&H IR 0,97, MaxDD 53 %); poplatek 0,05 %/stranu, bez slippage. 10 min mnohem horší (IR 1,01). Metrika učení trestá **špatný směr vstupu víc než vypršení času**.
→ **Nejbližší studie našemu horizontu.** Potvrzuje: delší svíčky (30 min) > kratší; triple-barrier štítky.

## Moradi-Kamali a kol. (2025, arXiv 2502.14897) – Sentiment z tweetů
Denní, win rate 72–85 % na 45–68 obchodech, hrubě. → ne pro intraday; potvrzuje, že vysoký win rate přichází s málo obchody.

## He, Manela, Ross, von Wachter (2024) – Fundamentals of Perpetual Futures (doplnění)
Arbitráž perp–spot BTC: Sharpe 3,53 → 1,80 po vysokých poplatcích; 2022 jen 0,70. → odchylka ρ jako hodinový filtr (neobchodovat proti extrémní basis).

## Závěr Q
Meta-labeling + triple barrier je správný rámec. Realisticky +2–5 p.b. přesnosti. Velikost pozice podle jistoty je bezpečnější než tvrdý filtr.

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/Bitcoin|Bitcoin]] · [[Mapa/Pojmy/Velikost pozice|Velikost pozice]] · [[Mapa/Pojmy/Funding a perpetuals|Funding a perpetuals]]
<!-- /souvisi -->
