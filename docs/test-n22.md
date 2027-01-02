# N22: „kontext, místo, potvrzení“ z TikToku @tradingelder (23. 12. 2026)
Zadání Duy 23. 12. 2026 16:08. Plán zamčený předem `docs/test-n22-prereg.md` (469207b), kód `scripts/test_n22.py`, čísla `vysledky/n22.json`.

## Verdikt: NEPROŠLO, 0 z 5 na S&P 500 i na Nasdaqu. N 384 → 391
Prodělává i úplně bez poplatků. Nejde tedy o drahého brokera, vstupy samy nemají výhodu.

| | S&P 2010–18 | S&P 2019–11/2025 | Nasdaq 2010–18 | Nasdaq 2019–11/2026 |
|---|---|---|---|---|
| Obchodů ročně | 106 | 104 | 109 | 102 |
| Průměr na obchod před náklady | −0,076 R | −0,043 R | −0,024 R | −0,025 R |
| Průměr na obchod po nákladech FTMO | −0,169 R | −0,129 R | −0,060 R | −0,055 R |
| Sharpe | **−1,68** | **−1,25** | **−0,61** | **−0,54** |
| Sharpe s 2× náklady | −2,55 | −2,05 | −0,98 | −0,84 |
| Dnů v plusu | 47 % | 48 % | 49 % | 50 % |
| Profit factor | 0,70 | 0,77 | 0,88 | 0,89 |

R = částka riskovaná na obchod. Podmínky: starší roky ne; novější roky ne; přidá k S14f ne (S&P −1,44 a −1,37, Nasdaq −0,71 a −0,76, p 1,0, korelace 0);
okolí ne (střední Sharpe 27 nastavení je záporný všude, nejlepší jednotlivé 0,23); strážce ne (DSR 0,0).
Z 16 let byly na S&P v plusu dva (2010 a 2022).

## Tvrzení z videí proti našemu testu
| Autor | My (mechanická verze) |
|---|---|
| 72 % dnů v zisku | 47–50 % |
| Profit factor 3,68–3,73 | 0,70–0,89 |
| Říjen 2026 +172 000 USD | Nasdaq +0,6 R, tedy skoro nula |
| Výpis od brokera | v 19 prošlých videích není |

Známka **D**: jeho výsledky nejde ověřit. Mechanická verze jeho pravidel nevydělává.

## Pomáhá potvrzení podle nákupů a prodejů? Skoro ne
Bitcoin 2020–12/2026, kde máme skutečný objem kupujících (Binance), stejná pravidla i hodiny:

| | Průměr na obchod před náklady |
|---|---|
| Nákup hned při dotyku | −0,192 R |
| Potvrzení odhadem ze svíček | −0,049 R |
| Potvrzení podle skutečných nákupů a prodejů | −0,036 R |

Rozdíl mezi odhadem a skutečností (0,013 R) je menší než chyba každého z obou průměrů (~0,04 R). Odhad se skutečností souhlasí z 83 % (korelace), znaménko sedí v 78,5 % svíček.
Čekání na potvrzení je lepší než nákup naslepo, část rozdílu ale dělá naše pravidlo „v jedné minutě má přednost stop“ (−0,057 R i na náhodných datech).

## Co test neříká
- Skutečný order flow (footprint, heatmapa) pro S&P a Nasdaq nemáme, je placený. Výsledek na bitcoinu naznačuje, že by to nezachránil, důkaz pro S&P to není.
- Autor čte trh očima. Jeho úsudek otestovat nejde, jen pravidla, která popsal.
- Nasdaq je celý už viděný. Rok 12/2025–11/2026 na S&P zůstal zavřený.

## Co si z toho vzít
- Potvrzuje to S26: návraty k hranicím včerejší value area na indexech nevydělávají. Další varianty neladit.
- Zdroj peněz byl slabý už předem (chyba lidí, kterou nic nenutí opakovat).

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/N22|N22]]
- **Témata:** [[Mapa/Pojmy/SP500|SP500]] · [[Mapa/Pojmy/Nasdaq|Nasdaq]] · [[Mapa/Pojmy/Náklady a skluz|Náklady a skluz]]
- **Zmiňuje:** [[docs/test-n22-prereg|N22: předregistrace testu „CLC“ (kontext, místo, potvrzení) z…]]
- **Zmiňuje ji:** [[knihovna/neoverene/REGISTR|Registr neověřených zdrojů]]
<!-- /souvisi -->
