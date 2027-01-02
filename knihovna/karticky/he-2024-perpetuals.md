# He, Manela, Ross, von Wachter – Fundamentals of Perpetual Futures
- **Citace:** arXiv 2212.06888 v7 (9/2026) · **Přečteno:** ~66 % doslova, zbytek (tab. 9–12, rizika likvidace) shrnutí
- **Data:** Binance perps + spot hodinově, BTC/ETH od 1/2020, BNB, DOGE, ADA, do 3/2024; funding každých 8 h
- **Vzorce:** prémie p = (F − S)/F; funding Binance Φ = κ·p + clamp(ι − κ·p, −γ, γ), κ 1, γ 0,05 %, ι 0,01 %.
  Roční odchylka ρ = κ(F − S)/F + sgn(ι − r)·γ − r; spravedlivě ρ = 0.
- **Odchylka BTC (tab. 4):** průměr 0,42, medián 0,19 ročně; **před 2022 průměr 0,69, po 2022 jen 0,17** (medián 0,08).
- **Arbitráž (short perp + long spot když ρ > 0):** BTC Sharpe 11,65 bez nákladů, 3,35 s vysokými maker poplatky, 3,27 i se spreadem. Drží se ~4,9 h. Výnos hlavně z konvergence ceny, v 2024 už hlavně z fundingu.
- **Order flow (tab. 12, shrnutí):** dopad nerovnováhy takerů 0,031 bp na p.b. při malé odchylce, 0,094 bp při velké (rozdíl t ~2,7).
- **Korelace ρ s výnosem BTC:** jen −0,02 až 0,09 → **odchylka nepředpovídá směr ceny**.
- **Bereme:** (1) ρ jako **filtr režimu**: order flow má větší váhu, když je perp daleko od spotu (H5); (2) arbitráž funding je samostatná strategie, ale po 2022 edge malý a prop firmy hedging spot+perp často zakazují; (3) spread BTC perp ~0,1 bp → slippage malý.

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/Bitcoin|Bitcoin]] · [[Mapa/Pojmy/Funding a perpetuals|Funding a perpetuals]] · [[Mapa/Pojmy/Náklady a skluz|Náklady a skluz]]
<!-- /souvisi -->
