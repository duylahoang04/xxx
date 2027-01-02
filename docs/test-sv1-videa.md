# Test SV1: strategie z videí od Duye (22. 12. 2026) – nic neprošlo, nejblíž je nákup propadu v USA (5/7)

Prereg `docs/strategie-sv1-videa-prereg.md` (zámek 025c430), skripty `scripts/test_sv1_videa.py`, `scripts/test_sv1_vwap.py`, čísla `vysledky/sv1_*.json`.
Pravidla jsou z textových verzí a z našeho dřívějšího výtahu sesterského videa. Odpoledne videa celá zhlédl Gemini (popis níže je jeho, ne můj); co se tím změnilo, je v oddílech 3 až 5.

## 1. „8 Quant Trading Strategies“ (Quantified Strategies)
Video zhlédl Gemini (16:15): pravidla i čísla sedí s textovou verzí, ze které jsme testovali. Náklady ani test na neviděných datech ve videu nejsou; u měsíční rotace autor sám říká, že od zveřejnění v roce 2015 funguje hůř.
Dvě z osmi jsou placené bez pravidel, jedna potřebuje dluhopisy (FTMO nemá), přelom měsíce už u nás neprošel. Zbylé čtyři na skutečných datech, po spreadu a swapu FTMO:

| Pravidlo | Tvrzení autora | S&P 500 2010–5/2023 | S&P 500 6/2023–11/2026 | Nasdaq 6/2023–11/2026 |
|---|---|---|---|---|
| Rubber Band | 0,66 %/obchod | 0,52 %, Sharpe 0,47 | 0,56 %, 0,69 | 0,78 %, 0,71 |
| MFI(2) < 10 | 0,46 %/obchod (QQQ) | 0,28 %, 0,62 | 0,25 %, 0,61 | 0,39 %, 0,66 |
| Týdenní RSI(2) < 15 | 1,2 %/obchod (XLP) | 1,49 %, 0,58 | 0,96 %, 0,37 | 1,21 %, 0,36 |
| Russell koncem června | 1,34 %/rok, 76 % výher | 2010–2026: 1,23 % ročně, 65 % výher, t 1,8, jednou za rok | | |

Držení S&P 500 samo mělo v letech 6/2023–11/2026 Sharpe 1,14. **Autor nelže, čísla hrubě sedí**, ale jde hlavně o levnou sázku na růst amerických akcií; na světových indexech totéž nefunguje (vlákno QUANT RESEARCHER).

## 2. Kombinace (zadání „zkus z toho něco vykouzlit“)
10 variant (4 signály a všechny dohromady, s 200denním průměrem a bez) na 4 indexech. Vybráno jen na letech 1993–2009: **Rubber Band nad 200denním průměrem** (tam 0,59).

| | 2010–11/2026 | 2019–11/2026 | 6/2023–11/2026 |
|---|---|---|---|
| Čistý Sharpe | 0,44 (t 1,8) | 0,62 | 0,72 |

| Kritérium | Výsledek |
|---|---|
| 1 t ≥ 2 | ❌ 1,8 |
| 2 od 2019 kladný | ✅ |
| 3 po zveřejnění kladný | ✅ |
| 4 kladný ve dnech ztráty S14f | ✅ +47 p. b. (v měsících ztráty +52) |
| 5 zlepší S14f, p < 0,10 | ❌ 1,18 vs 1,19 za celé období (p 0,50); od 2019 1,37 vs 1,23 |
| 6 přežije 2× spread / pozdní vstup / bez 10 nejlepších dnů | ✅ 0,41 / 0,39 / 0,18 |
| 7 FTMO do roka +3 p. b. | ✅ 78,5 vs 71,7 % (jen zavírací ceny, relativní srovnání, ne skutečná šance) |

Alfa proti S&P 500 1,0 %/rok, t 0,8. DSR 0,02 (N 227). **Verdikt: neprošlo 5/7.** Do paperu nejde. Je to ale zatím nejlepší *tvar* doplňku: korelace −0,09 a vydělává, když S14f ztrácí. Chybí mu síla.

## 3. „$150M Scalping Strategy“ (Robert Rother)
**Jak má fungovat:** VWAP je průměrná cena dne vážená objemem. Velké instituce podle ní měří, jestli nakoupily dobře. Rother čeká, až se cena od VWAP vzdálí a vrátí, tam dá limitní příkaz
ve směru, odkud přišla, stop 10 ticků, cíl 10–15 ticků, k tomu čte likviditu v Bookmap. Tvrdí 75–80 % výher.

ES, minutová data 6/2010–11/2025 (zamčený rok zůstal zavřený, proti zámku o rok kratší), první dotyk dne na 3 VWAP, 6 variant:

| | Úspěšnost cíl 10 (pesimisticky–optimisticky) | Potřeba na nulu, futures / FTMO | Čistě na obchod, futures |
|---|---|---|---|
| Den 2019+ | 44,7–51,9 % | 56,5 / 62 % | −2,3 ticku |
| Londýn 2019+ | 45,2–51,7 % | 56,5 / 62 % | −2,3 ticku |
| USA 2019+ | 47,7–53,8 % | 56,5 / 62 % | −1,8 ticku |

Všech 18 oken (6 variant × 3 období) je po nákladech záporných i v optimistickém čtení. **Bez jeho čtení likvidity je to hod mincí mínus poplatky.** To čtení otestovat neumíme (nemáme data hloubky knihy) a doložený výpis
obchodů neukazuje.

**Doplněno po zhlédnutí (Gemini):** cíl má 11 ticků, stop 10, bere 1–2 obchody denně a jeho hlavní filtr je VIX (ideál 16–18, nad 20 mění pravidla). S tímhle filtrem (jen dny s VIX pod 20) a jeho cílem
vychází úspěšnost od roku 2019 44–49 % pesimisticky a 49–51 % optimisticky, potřeba je 53,8 % (futures) nebo 59 % (FTMO). **Prodělává to i s filtrem** (`vysledky/sv1_vwap_vix.json`). Výpis z účtu ani backtest ve videu není.

Kdo mluví: podle vlastního rozhovoru ([Bookmap](https://bookmap.com/blog/30-years-with-robert-rother)) spravoval v Číně přes 100 mil. USD, v roce 2011 byl zatčen za smluvní podvod
a odsouzen k 8 letům; vinu popírá. Dnes prodává kurz a má slevový kód na prop firmu. Těch 150 mil. není výsledek téhle strategie.

## 4. „I Re-Created A Quant Trading Strategy“ (Miles Deutscher)
Není to strategie, ale velikost pozice podle odhadu volatility (GARCH, Nobelova cena 2003 pro R. Engla za ARCH). Směr neurčuje, autor to sám píše ([text](https://youmind.com/landing/x-viral-articles/claude-code-garch-trading-strategy)).
Jeho důkaz: křížení průměrů na Bitcoinu za 15 let, 21 205 místo 17 957 USD a propad 63 místo 81 %; na akciích ho to stálo 1 p. b. ročního výnosu. Poplatky ani test na neviděných datech ve videu nejsou (Gemini). **U nás už totéž běží** (velikost podle 14denní volatility). Lepší odhad volatility (HAR, `docs/vol-har-kontrola.md`) jsme už zkusili: volatilitu předpoví přesněji, Sharpe S14f ale nezměnil (POSTUP, S29/S30).

## 5. „The ULTIMATE Quant Model Tier List“ (Roman Paolucci)
Zhlédl Gemini, dvakrát, pořadí se shodlo. Žebříček **nástrojů**, ne strategií; žádná pravidla ani výsledky, nic neprodává.

| Třída | Modely | U nás |
|---|---|---|
| S | lineární regrese, Markovovy řetězce, Black-Scholes, Bachelier, Heston/SABR, transformery | regrese → test SV2 (neprošla); oceňování opcí na FTMO nemá využití |
| A | GARCH, PCA | velikost podle volatility máme; PCA je na mnoho trhů najednou |
| B | ARIMA, Kalmanův filtr, autoenkodéry | podle něj Kalman oceňuje, nepředpovídá |
| C | skryté Markovovy modely (přeskakují mezi režimy), VAE/GAN | HMM na S14f neprošel 0/4 (S25) |
| D | binomické stromy, Nelson-Siegel | nepoužíváme |

Test regrese: `docs/test-sv2-regrese.md`.

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/SV1|SV1]]
- **Témata:** [[Mapa/Pojmy/Volatilita|Volatilita]] · [[Mapa/Pojmy/FTMO a challenge|FTMO a challenge]] · [[Mapa/Pojmy/SP500|SP500]]
- **Zmiňuje:** [[docs/strategie-sv1-videa-prereg|Předregistrace SV1: strategie z videí, která poslal Duy 22. 12.…]] · [[docs/vol-har-kontrola|Předpověď volatility seance NQ (9:30–16:00 NY), jen data do 31. 12.…]] · [[docs/test-sv2-regrese|Test SV2: lineární regrese slabých signálů (22. 12. 2026) –…]]
- **Zmiňuje ji:** [[runs/S42-soud/podklady|S42-soud: podklady]]
<!-- /souvisi -->
