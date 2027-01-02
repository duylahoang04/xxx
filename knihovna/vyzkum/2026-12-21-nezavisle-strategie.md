# Strategie nezávislé na S14 (intradenní momentum NQ) – 2026-12-21

## Závěr pro Duye
Poctivě: silného kandidáta jsem nenašel. Většina intradenních vzorů na indexech a komoditách padá na nákladech (viz zdroje níže) a denní momentum už u nás neprošlo. Jediný, který je skutečně jiný druh sázky než S14 a má ekonomický důvod, je **měnový carry na G10 (přes FX futures 6A..6S)**. Slabé místo je swap CFD u FTMO, který neznáme. Doporučuji ho nejdřív jen **předregistrovat a přepočítat hrubě**, ne kupovat nic.
Hloubka čtení: jen abstrakty (OpenAlex, BIS, arXiv). Žádnou studii jsem nečetl celou. Čísla níže jsou z abstraktů; co není, neuvádím.

## Kandidáti (seřazeno)
| # | Název | Pravidlo (obecně, z literatury) | Zdroj peněz (kdo platí) | Čísla a zdroj | Data | FTMO / rizika |
|---|---|---|---|---|---|---|
| 1 | **G10 měnový carry, long-short** (+ případně cross-sectional momentum jako 2. noha) | Konec měsíce: seřadit měny podle úrokového rozdílu, long horní třetina, short dolní, držet měsíc. Parametry: 3 (počet v koši, doba držení, volitelně filtr volatility) | **Odměna za riziko**: kdo se kryje proti krizím a platí pojistku (pády při vyklízení pozic). Ne „chyba lidí“ → slábne méně, ale výnos přichází s pády | Menkhoff, Sarno, Schmeling, Schrimpf, *Currency Momentum Strategies*, BIS WP 366 (2011): spread vítězové–poražení až 10 % p.a., „částečně vysvětlen náklady“, čisté číslo v abstraktu není ([bis.org/publ/work366.htm](https://www.bis.org/publ/work366.htm)). *Mispricing and Risk Premia in Currency Markets*, JFQA 2023: zisk systematických FX strategií po zveřejnění klesá (abstrakt, OpenAlex) | 10 FX futures denně 2010–2026 (`/mnt/project-files/data/s9/`, trhy 6A 6B 6C 6E 6J 6L 6M 6N 6S 6Z). Výnos futures už obsahuje carry; úroky na signál z FRED (zdarma). Intradenně nic | Swap CFD nad nulou nejspíš sní velkou část (T4: `2026-12-18-t4-rizikove-premie.md`, swap NEOVĚŘEN). Nízká korelace s NQ intradenně, ale v krizi carry padá spolu s akciemi. Nízká vol → malé výnosy vs. cíl 10 %. Momentum část S9 už padla (TSMOM na FX futures) |
| 2 | **Přenos US seance na otevření Asie/Evropy** (JP225, GER40) | Z návratu US seance odhadnout očekávané otevření, obchodovat odchylku skutečného otevření od odhadu, výstup ve stejný den | Místní investoři reagují na US informaci s chybou/zpožděním (**chyba lidí**, počítat se slábnutím, McLean & Pontiff −58 %) | QUT disertace 2012 (An), 12 zemí, index futures 2000–2011, „vyšší výnos upravený o riziko než benchmarky“ po nákladech, čísla v abstraktu nejsou ([eprints.qut.edu.au/60251](https://eprints.qut.edu.au/60251/1/Byeongung_An_Thesis.pdf)) | ES 1m ano; intradenní data Nikkei/DAX zdarma nemáme (NKD jen denní a 24h Globex) | Vzorek končí 2011 = riziko vymizení, slabý zdroj. Směr koreluje s NQ. Bez dat k ověření → **neposuzovat**, jen pozorovat |

## Doporučení k soudu (1)
Kandidát 1 v nejužší podobě: **jen carry, bez momentum nohy** (momentum už padlo v S9). Nejdřív dvě levné věci, než půjde do soudu: (a) Duy zjistí v MT5 swap long/short u AUDUSD, NZDUSD, USDJPY, USDCHF, USDNOK; (b) hrubý výnos po odečtení swapu a spreadu musí vyjít aspoň 3× náklady. Pokud (a) swap sní polovinu rozdílu úroků, zahodit. Předregistrovat, že OOS = po 2019. Očekávání ODHAD: Sharpe pod 0,5, nesplní laťku ~1,0 sám, jen jako příměs portfolia.

## Zahozené
- **Overnight/denní „sezení“ v komoditách (zlato, ropa)**: *Commodities* 2026 (MDPI, 9 ETF, 2007–2025): po nákladech 1–2 bp přežily 4 z 207 kombinací, žádný test nepřežil více testování, závěr „bez robustního zisku“ ([doi 10.3390/commodities5040026](https://doi.org/10.3390/commodities5040026)). Navíc overnight drift máme vyloučený.
- **Další intradenní OHLCV signály na NQ/MNQ**: arXiv 2605.04004: 14 rodin signálů, 11 má hrubý zisk 0,07–1,50 bodu pod nákladovou hranicí 2 body, žádná neprošla všech 5 kritérií (abstrakt).
- **Sektorové ETF overnight/denní strategie**: *Risks* 2026: nadvýkon po nákladech „výrazně klesá“ (abstrakt); ETF nejsou na FTMO.
- **Pairs/spread mezi futures (NQ–ES, zlato–stříbro, Brent–WTI)**: nenašel jsem důvěryhodný zdroj s výsledkem po nákladech mimo vzorek (jen ML „sustainable pairs trading“ 2020, nečteno). Bez zdroje netestovat.
- **Cross-sectional momentum indexů/FX samostatně**: Menkhoff: omezení arbitráže, náklady; TSMOM na 30 futures už neprošel (S9).
- **Komoditní carry**: CFD nemá křivku futures (viz T4).

## Otevřené otázky
- Swap a spread FTMO u FX párů (jen Duy v MT5; ftmo.com z robota nečitelné).
- Existuje zdarma intradenní JP225/GER40 (potřeba pro kandidáta 2)? Neověřeno.
- Zda číst celý JFQA 2023 (kolik carry po zveřejnění ubylo): PDF jsem nenašel zdarma.

## Doplněk Stratéga (21. 12. 2026): carry na FTMO ověřen z oficiálního API
Swapy FTMO (https://ftmo.com/wp-json/ftmo/symbols, 21. 12. 2026; přepočet na %/rok při ODHAD dnešní ceně):
AUD/JPY long +1,51 % (short −5,06 %), GBP/JPY long +0,90 %, USD/JPY long +0,42 %, NZD/JPY long +0,32 %, USD/MXN short +0,13 %,
AUD/USD long −1,60 %, NZD/USD long −2,83 %. FTMO tedy z úrokového rozdílu vyplácí nanejvýš ~1,5 %/rok (u USD/MXN skoro nic).
Při vol měn ~10 %/rok (ODHAD) to dává Sharpe řádově ~0,1 před spreadem → **carry na FTMO zamítnut bez testu**.

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/FTMO a challenge|FTMO a challenge]] · [[Mapa/Pojmy/Swap a držení přes noc|Swap a držení přes noc]] · [[Mapa/Pojmy/Momentum|Momentum]]
- **Zmiňuje:** [[knihovna/vyzkum/2026-12-18-t4-rizikove-premie|T4: Rizikové prémie obchodovatelné u FTMO (FX carry, komoditní…]]
<!-- /souvisi -->
