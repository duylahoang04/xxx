# Doplněk k S14f – téma NOC A SEANCE (efekty podle části dne) – 2026-12-22

## 1. Závěr (3 věty)
1. **Nula kandidátů.** Každý efekt podle části dne, který jsem dohledal, po roce 2018–2021 zmizel, nebo je hrubě menší než 2× náklady FTMO.
2. **Nejcennější je tabulka skutečných spreadů FTMO** (kap. 3): US500 0,82 bp, UK100 0,60, US30 0,46, AUS200 1,12, JP225 1,65, EU50 2,20, HK50 3,05 bp tam i zpět. Hongkong a Nikkei tím zůstávají mrtvé, žádný dřívější verdikt se nemění.
3. **Swap se účtuje jednou denně ve 23:00 Prahy a obejít ho jde** (zavřít do 22:50, otevřít od 00:05). To není výhoda sama o sobě, ale zlevní cokoli, co by drželo long přes noc.

## 2. Co jsem prošel
- 22 dotazů OpenAlex, 4 Crossref (2 další odmítnuty 429), 7 dohledaných DOI, 17× WebSearch. SSRN, ScienceDirect, STOXX, propfirmmatch a fxverify vrací 403 (neobcházeno), disertace QUT (An 2012) se nestáhla.
- **Celé:** Boyarchenko, Larsen, Whelan, *The Disappearing Overnight Drift* (NY Fed, 1. 7. 2026). **Části:** *The Overnight Drift* (SR 917: úvod, kap. V, tab. IX), Baltussen a kol. 2021 (tab. 5, 6, B1), Derksen a kol. 2020 (závěrečné aukce), Haghani a kol. 2022 (web Elm Wealth). **Jen abstrakt nebo souhrn:** všechno ostatní, u řádku je to napsané.
- Žádný backtest, žádný pohled na výnosy v našich datech.

## 3. Skutečné náklady FTMO (veřejná stránka [ftmo.com/en/symbols](https://ftmo.com/en/symbols/), živá tabulka)
100 odečtů po minutě, **22. 12. 2026 10:50–12:30 Prahy** (jen evropské dopoledne). Swap z [API FTMO](https://ftmo.com/wp-json/ftmo/symbols), 22. 12., bod = 0,01. Komise 0.
| Trh | Spread medián (min–max), body | **bp tam i zpět** | Swap long, b/noc (bp) | Swap short (bp) | Obchodní doba, Praha |
|---|---|---|---|---|---|
| US30 | 2,28 (2,10–2,88) | **0,46** | −12,64 (−2,5) | +0,1 | 00:05–22:50 |
| GER40 | 1,13 (1,13–1,23) | **0,43** | −5,01 (−1,9) | −0,2 | 00:05–22:50, pá do 21:50 |
| US100 | 1,65 (1,45–1,95) | **0,60** | −7,09 (−2,6) | +0,1 | 00:05–22:50 |
| UK100 | 0,65 (stále) | **0,60** | −2,70 (−2,5) | +0,1 | 00:05–22:50, pá do 21:50 |
| US500 | 0,60 (stále) | **0,82** | −1,81 (−2,5) | 0,0 | 00:05–22:50 |
| AUS200 | 1,00 (stále) | **1,12** | −2,49 (−2,8) | +0,1 | 23:55–06:30, 07:15–21:55 |
| JP225 | 10,0 (stále) | **1,65** | −9,41 (−1,6) | −0,6 | 00:05–22:50 |
| EU50 | 1,36 (0,46–2,46) | **2,20** | −1,20 (−1,9) | −0,2 | 08:05–21:55 |
| HK50 | 6,79 (6,00–7,94) | **3,05** | −5,43 (−2,4) | +0,1 | 02:20–05:00, 06:05–09:30, 10:05–20:00 |
| US2000 | 1,04 (0,74–1,25) | **3,86** | −0,52 (−1,9) | −0,5 | neověřeno |
| FRA40 | **nenalezeno** (v živé tabulce není) | ? | −1,60 | −0,16 b | 08:05–21:55 |

- **Kontrola:** propspread.com 22. 12. 10:47 Prahy: US100 1,57, GER40 1,14 → sedí. Vlastní měření Duye (US100 1,45) taky.
- **Pozor:** HK50, JP225 a AUS200 jsem viděl **mimo jejich domácí seanci**. V ní může být spread jiný. Změřit jde stejným skriptem v noci.
- **Kdy se účtuje swap:** 00:00 času platformy. Ta jede podle amerického letního času ([FTMO 29. 10. 2026](https://ftmo.com/en/blog/trading-updates/trading-update-29-oct-2026/): „from 00:00 GMT+3 to 00:00 GMT+2“) = 17:00 New York = **23:00 Prahy**, v týdnech, kdy USA a Evropa nemají stejný čas, 22:00.
- Swap obsahuje i dividendy a FTMO ho průběžně mění ([FTMO 17. 12. 2026](https://ftmo.com/en/blog/trading-updates/trading-update-17-dec-2026/)).
- **Trojnásobný swap u indexů: den NEOVĚŘEN.** FTMO obecně píše „ze středy na čtvrtek“, příklad je ale EURUSD ([zdroj](https://ftmo.com/en/what-is-a-swap-and-for-whom-is-it-important/)). Jiní brokeři (FxPro, Admiral) mají u indexů pátek. Zjistí se v MT5: symbol → Specifikace.
- Když se platí 7 nocí týdně, vychází na jednu obchodní noc 1,4× víc, než říká tabulka: US100 ~3,6 bp, US500 ~3,5 bp, GER40 ~2,7 bp.

**Co to dělá s hotovými testy (přepočet, ne nový test):**
- S29 Hongkong: náklad na stranu 2,12 → ~1,6 bp, čistý Sharpe −0,10 → **asi 0,2** (lineární ODHAD). Na rozumných 0,6 by bylo potřeba ≤ 4 body.
- S29 Austrálie 1,79 → 0,66 bp/stranu a Británie 0,56 → 0,40: hrubý zisk na obrat je 0,23 a 0,25 bp, takže pořád ztráta.
- S20 Nikkei: 5 b/stranu potvrzeno, bod nuly je ~3,5 b → pořád ztráta.

## 4. Tabulka kandidátů
Náklad = spread + 2× 0,1 bp skluz (ODHAD). Známka A = testovat hned, E = mrtvé.
| Pravidlo | Zdroj | Kdo platí | Hrubě vs. náklad | Po zveřejnění | Obch./rok | Klidné dny? | Skrytý ocas | Data | Známka |
|---|---|---|---|---|---|---|---|---|---|
| Noční drift: long 8:00–9:00 Prahy (2–3 ET) | [NY Fed SR 917](https://www.newyorkfed.org/medialibrary/media/research/staff_reports/sr917.pdf), [2026](https://libertystreeteconomics.newyorkfed.org/2026/07/the-disappearing-overnight-drift/) | instituce, které na konci dne musí prodat | 1,5 vs 1,0 bp (US500) | **2021–25 ≈ 0** i na NQ a YM; už v původním vzorku Sharpe po spreadu −0,54 | 250 | ano | malý | viděno | **E** |
| Long jen v noci (zavření → otevření USA) | SR 917, tab. IX | odměna za riziko | 4,6 %/rok hrubě | po spreadu 0,4 %/rok, Sharpe −0,04 (2004–20) | 250 | ano | noční propad | viděno | **E** |
| Long US500 23 h denně **bez swapu** (00:05 → 22:50) | graf NY Fed 2021–25 (odečet, ODHAD) | odměna za riziko akcií | ~12,6 %/rok vs. ~2,6 % náklady (se swapem ~9 %) | dlouhodobý Sharpe indexu jen 0,42 | 250 | spíš ano | **medvědí trh, −50 %** | viděno | **D** |
| Long GER40 00:05 → 9:00 bez swapu | odvozeno, vlastní studie není | totéž | ES v těch hodinách ~1,5 bp (ODHAD z grafu) vs. 0,63 | neznámé | 250 | ano | noční propad | 2010–25 otevřeno v S29 | **D** |
| Poslední půlhodina, DAX + FTSE, směr dne | [Baltussen 2021](https://www3.nd.edu/~zda/intramom.pdf) tab. B1; Li a kol. 2022 | zajišťování opcí; v Evropě nezměřené | DAX 1,1–1,6 bp vs. 0,63; FTSE ODHAD do 3 bp vs. 0,80 | USA mrtvé (náš S11: −0,12 bp od 6/2020); DAX mimo vzorek R² −0,64 % (Li) | 250 | **ne** | malý | otevřeno v S29 | **D** |
| Short Euro Stoxx otevření → zavření | STOXX 11/2025 (jen úryvek z vyhledávače) | drobní nakupují na otevření | −4,3 %/rok = 1,7 bp vs. **2,4** | neznámé | 250 | ne | rally | EU50 | **E** |
| Nikkei proti silnému dni USA, prvních 30 min | [Iwanaga 2026](https://doi.org/10.1016/j.finr.2026.100108) (abstrakt) | přehnané otevření | bez čísel vs. 1,85 | neznámé | ~250 | ? | střední | NKD viděno | **D−** |
| Obrat po závěrečné aukci v Evropě | [Derksen a kol. 2020](https://arxiv.org/pdf/2003.10353) | indexové fondy | akcie, pohyb v aukci > 10 bp | **zmizel v roce 2018** (MiFID II) | – | – | – | aukce na CFD není | **E** |

## 5. Nejlepší kandidáti: žádný
Poslední půlhodinu DAX + FTSE jsem zvažoval nejdéle a **testovat ji nedoporučuji**:
- Po běžném zeslábnutí o 58 % (McLean & Pontiff) zbude 0,5–1,3 bp proti nákladům 0,6–0,8 bp, tedy nula (ODHAD).
- Je to stejný druh zisku jako S14f (pokračování pohybu ve velkých dnech), takže v klidných měsících nepomůže.
- Předregistrace S29 zapsala, že se z ostatních indexů nic nevybírá. Další okno na stejných datech by byl jen další pokus do N.

**Co jde použít hned, bez testu výhody:** když by některá strategie držela long přes noc (např. S27), ve 22:45 zavřít a v 00:05 znovu otevřít. Na US100 to místo ~3,6 bp swapu stojí ~0,8 bp. FTMO má v tu dobu stejně zavřeno. Předtím ověřit dvě věci: spread kolem 22:45 a 00:05 (**neměřeno**, bývá širší) a u podpory FTMO, že to nevadí.

## 6. Zahozené a proč
- **Short prvních hodin USA** (v letech 1998–2020 klesaly): v letech 2021–25 je hodina 9–10 ET naopak nejsilnější kladná (graf NY Fed).
- **Nákup po prodejním tlaku na konci dne** (SR 917, Sharpe 1,1 po spreadu): vztah se po roce 2021 rozpadl, rozptyl tlaku klesl z 6,5 na 2,9 %. Druhé vlákno ho vyřadilo.
- **Přehnaná reakce Asie na USA:** KOSPI 200 ji ztratil v roce 2009, když začal noční obchod s futures ([Durham](https://doi.org/10.1080/00036846.2015.1058913), abstrakt). CFD se obchodují skoro 24 h, takže platí totéž.
- **Předpověď ranní mezery z jiných trhů** (Si a kol. 2026): na CFD není co obchodovat, mezera vznikne už v noci.
- **Obrat noc → den napříč futures** (Della Corte a kol. 2015): u futures „mnohem slabší“ než u akcií, vše hrubě (souhrn CXO). Rozdíl dvou indexů navíc vyřadilo druhé vlákno.
- **Obrat po otevření na futures USA a Hongkongu** (Grant 2005, Fung 2000): abstrakty nedostupné, data starší 20 let.
- **Obrat po otevření na Dow** (SSRN 7124578, abstrakt): 2023–26 úspěšnost 59,8 %, ale 2021–22 jen 45,2 % → režim, ne výhoda.
- **Víkendový efekt a pondělí:** po roce 1975 −1 bp a nevýznamné ([Robins & Smith 2016](https://doi.org/10.1561/104.00000038), abstrakt).
- **Periodicita po půlhodinách** (Heston a kol. 2010): srovnává akcie mezi sebou, ne index. Důkaz pro index jsem nenašel.
- **Závěrečná aukce v USA** (Bogousslavsky & Muravyev): odchylka jednotlivých akcií se z poloviny vrátí krátce po zavření, zbytek přes noc; na indexovém CFD ji nezachytíme.
- **Lou, Polk, Skouras 2026** (noc předpovídá den): čtvrtletní horizont, pro challenge pomalé.
- **Měny mimo asijskou noc:** stejný jev jako S28 (fixingy), po roce 2020 mrtvý. **Polední obrat:** žádná studie na indexu nenalezena.

## 7. Otevřené
- Den trojnásobného swapu u indexů (MT5 → Specifikace) a spread FRA40.
- Spread HK50, JP225, AUS200 v jejich seanci a všech indexů kolem 22:45 a 00:05.

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/Swap a držení přes noc|Swap a držení přes noc]] · [[Mapa/Pojmy/FTMO a challenge|FTMO a challenge]] · [[Mapa/Pojmy/Asijské trhy|Asijské trhy]]
- **Zmiňuje ji:** [[knihovna/vyzkum/2026-12-22-doplnek-praktici|Doplněk k S14f – zdroje mimo akademii (praktici) · 22. 12. 2026]]
<!-- /souvisi -->
