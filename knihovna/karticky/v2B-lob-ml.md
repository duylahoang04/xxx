# Vlna 2 – B: Kniha objednávek a ML (5 studií)
Hloubka: 4× celé doslova (1707.01167, 1312.0514, 1808.03668, 2003.00803), 1907.06230 ~40 % doslova + vytažení.

## Xu, Gould, Howison (2019) – Multi-Level Order-Flow Imbalance (arXiv 1907.06230)
Nasdaq 2016, 6 akcií, 10 s. MLOFI = OFI na prvních 10 úrovních knihy; Ridge regrese. Chyba (RMSE) nižší než OFI o 10–70 %.
**Jen souběžně**, žádná predikce, žádné poplatky. → pro BTC 5–60 min: ne.

## Gonzalez, Schervish (2017) – Instantaneous order impact (arXiv 1707.01167)
MSFT, INTC 2015. Nerovnováha I = (Vb − Va)/(Vb + Va) + typ posledního příkazu → Markov.
Přesnost směru další změny mid 85 %, druhé 68 %, třetí 52 % → signál žije ~2 změny ceny (sekundy). Bez poplatků. → ne.

## Lipton, Pesavento, Sotiropoulos (2013) – Trade arrival dynamics and quote imbalance (arXiv 1312.0514)
Vodafone LSE 2012. Při velké nerovnováze pravděpodobnost nepříznivého pohybu ~90 %; pasivní (limitní) plnění ztratí ~60 % teoretické úspory spreadu.
Autoři: nerovnováha **sama nenabízí arbitráž**. → **Důležité pro nás: limitní příkazy při silné nerovnováze proti nám = adverse selection.** Pravidlo: neklást maker proti silné nerovnováze.

## Zhang, Zohren, Roberts (2019) – DeepLOB (arXiv 1808.03668)
LSE 2017, 134 mil. vzorků, CNN+LSTM. Přesnost směru: 70 % (k=20 událostí ≈ 4 s), 64 % (≈10 s), 62 % (≈19 s). Bez poplatků, plnění za mid (autoři: nereálné).
→ přesnost klesá s horizontem; na 5–60 min neověřeno.

## Fang a kol. (2020) – Price formation in crypto with Deep Learning (arXiv 2003.00803)
Coinbase 2018, LSTM. Živě BTC-USD **78 % přesnost směru dalšího ticku**, ale test < 1 den; statický model na 1–5 min se 4 třídami < 40 %, s pravidelným přeučováním ~80 %. Bez poplatků a plnění.
→ užitečné nápady: pásmo ±0,2 % jako „nic nedělat" a pravidelné přeučování. Výsledky nespolehlivé (malý test).

## Závěr skupiny B
Vysoké přesnosti (70–85 %) existují **jen na sekundy** a bez poplatků. S delším horizontem klesají k 52–62 %. Pro win rate je užitečné: **nevstupovat limitním příkazem proti silné nerovnováze knihy** (Lipton 2013).

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/Náklady a skluz|Náklady a skluz]] · [[Mapa/Pojmy/Order flow|Order flow]] · [[Mapa/Pojmy/Strojové učení|Strojové učení]]
- **Zmiňuje ji:** [[knihovna/kvant/19-ml-lob-validace|19 Strojové učení na limitní knize: co z publikovaných čísel platí]] · [[knihovna/kvant/README|Kvantová znalostní báze („mozek“ – mikrostruktura, HFT,…]]
<!-- /souvisi -->
