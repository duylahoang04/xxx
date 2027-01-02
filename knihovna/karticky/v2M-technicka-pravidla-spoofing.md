# Vlna 2 – M: Technická pravidla a spoofing (4 studie)
Hloubka: Hudson & Urquhart celé (Hull + Springer = stejná studie); Wei a kol. do ~120k znaků (chybí závěr); Fabre & Challet ~60 % doslova; Tuccella celé.

## Hudson, Urquhart (2019, Annals of OR) – Technical trading and cryptocurrencies
14 919 pravidel, denní data do 2017. Ve vzorku mnoho významných; breakeven náklady 11–148 bps. **Mimo vzorek (2018) nejlepší pravidlo pro BTC: −0,1 %, Sharpe −0,05.** → klasická TA na BTC po výběru nejlepšího pravidla nefunguje. Varování proti přeoptimalizaci.

## Wei, Kyriakou, Sermpinis, Stasinakis (2024, IJFE) – Lucky Factors
7 851 pravidel + 59 fundamentů 2015–2022. Po korekci na data-snooping přežije jen týdenní poměr cen (PMA1) a hash rate; OOS R² 0,02–0,8 %. → ne pro intraday.

## Fabre, Challet (2025, arXiv 2504.15908) – Spoofability knihy (Coinbase L3)
Model říká, že ~31 % velkých příkazů *mohlo* spoofovat; nevalidováno. → velké příkazy blízko ceny **nebrat jako signál** (mohou být falešné).

## Tuccella, Nadler, Serban (2021, arXiv 2110.03687) – Detekce spoofingu GRU
Přesnost 0,75, falešné poplachy 35 %. → pravidlo „velké zrušení blízko ceny + skok volatility" jako výstraha, ne stop.

## Závěr M
1) Klasická TA na BTC mimo vzorek selhává (silný argument pro pre-registraci a OOS test). 2) Kniha může lhát (spoofing) → raději **skutečně provedené obchody (taker flow)** než stojící příkazy.

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/Bitcoin|Bitcoin]] · [[Mapa/Pojmy/Přeučení|Přeučení]]
<!-- /souvisi -->
