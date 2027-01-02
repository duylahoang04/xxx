# Vlna 2 – E: Opční tok a informace (5 studií)
Hloubka: u všech ~35–40 % doslova, zbytek cíleně vytažen (⚠️ ověřit v PDF). Žádná studie neuvádí výsledky po poplatcích.

## Pan & Poteshman (2004/2006) – The Information of Option Volume for Future Stock Prices
NBER w10925 (RFS 2006). CBOE 1990–2001. Signál: **P/(P+C)** z putů a callů *koupených na otevření* ne-market-makery.
Výsledek: long-short ~42 bp/den (t 28,6), >1 % za týden; efekt slábne ~3 týdny, bez reverze. Veřejně dostupná verze signálu (Lee-Ready) předpovídá jen 1–2 dny a slabě (t −1,68).
Silnější u hluboce OTM opcí. Indexové opce: **žádný** informovaný obchod.
→ BTC: potřeba info o otevření/zavření pozice a straně obchodu; Deribit veřejně jen stranu. Horizont dny, ne minuty.

## An, Ang, Bali, Cakici (2013) – The Joint Cross Section of Stocks and Options
NBER w19590 (JF 2014). Signál: měsíční změna IV callů (ΔCVOL) a putů (ΔPVOL).
Výsledek: ΔCVOL D10−D1 +1,09 %/měs (t 3,45); ΔPVOL po kontrole −1,04 %/měs (t −6,4). Horizont měsíc až 6 měsíců.
→ BTC intraday: slabě přenositelné.

## Bernile, Gao, Hu (2017) – Center of Volume Mass (VWKS)
Signál: VWKS = Σ objem·(strike/spot − 1) / Σ objem. Long-short 46 % ročně (t 7,25) před náklady; horizont 1–5 dní.
Pozor: mechanická korelace −0,16 (cena ve jmenovateli) → použít zpožděný spot.
→ BTC: **počitatelné z Deribitu**; „kam míří objem opcí" (nad/pod spot). Testovat hodinově.

## Hameed & Jeon (2021) – Why Does Option Volume Predict Stock Returns? Disagreement
Signál: syntetický long (long call + short put) vs syntetický short; Disagmt = 2·min(L,S)/objem akcie; NetBuy/NetSell.
Výsledek: NetSell vysoký −0,12 %/týden (t −4,4); disagreement 0,09 %/týden. Týdenní horizont.
→ BTC: rozklad na syntetický long/short je počitatelný; disagreement jako filtr volatility.

## Gkionis, Kostakis, Skiadopoulos, Stilger (2018) – Positive Stock Information in OTM Option Prices
QMUL WP 859. Signál: risk-neutral skewness (Bakshi-Kapadia-Madan) a její denní změna.
Výsledek: high−low 24 bp/týden (t 5,0); celé se vydělá **přes noc**. Silnější u likvidních opcí.
→ BTC: RNS z řetězce Deribit počitatelná; „přes noc" se na 24/7 trh nepřenáší.

## Závěr skupiny E
Opční tok předpovídá akcie hlavně na **dny až týdny**, ne minuty; indexové opce (nejbližší analogie BTC) informovaný tok nemají (Pan & Poteshman). Pro BTC intraday kandidáti: VWKS a RNS jako **filtr směru dne**, ne vstupní signál.

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/Opce|Opce]] · [[Mapa/Pojmy/Bitcoin|Bitcoin]] · [[Mapa/Pojmy/Swap a držení přes noc|Swap a držení přes noc]]
<!-- /souvisi -->
