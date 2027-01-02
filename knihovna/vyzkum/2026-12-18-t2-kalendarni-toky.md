# T2 – Kalendářní toky peněz (držení 1–5 dní, ES/NQ, dluhopisy) – 2026-12-18

## 1. Závěr pro Duye
Našel jsem jednu čerstvou studii, která stojí za kontrolu: NBER w33554 „The Unintended Consequences of Rebalancing“ (2025). Tvrdí, že když akcie vyrostly nad cílový podíl, penzijní a jiné fondy je prodávají a kupují dluhopisy, a akcie pak příští den ztratí cca 17 bp. 17 bp je zhruba 8× náš náklad NQ (2 bp), takže projde sítem „≥ 3× náklady“, ale znám jen abstrakt a nevím, kolik takových dnů je ročně ani jak to vypadá po zveřejnění. Doporučuji levný výpočet na našich NQ datech: průměrný výnos dne po silném měsíci/čtvrtletí akcií vs. dluhopisů. Expirace opcí a změny složení indexů jsem zahodil (viz 5).

## 2. Co jsem hledal
- Dotazy: 6× `hledej_studie.py` (pension rebalancing, OPEX/expirace, vol-targeting, leveraged ETF, S&P index effect; část s `--arxiv`), 1× curl na NBER (403, doména nepovolena). Nalezeno ~40 titulů, použito 8.
- Hloubka čtení: **jen abstrakty** (primární zdroj přes OpenAlex), **0 celých studií**. NBER web zablokován, tabulky a strany nemám. Co není z abstraktu, je označeno.

## 3. Kandidáti
| Název | Zdroj | Kdo platí | Hrubý zisk vs. náklady | OOS | Data | FTMO | Verdikt síta |
|---|---|---|---|---|---|---|---|
| Rebalancing penzijních/institucionálních fondů (NBER w33554, 2025; autoři [Z PAMĚTI – ověřit]: Harvey a spol.) | [doi:10.3386/w33554](https://doi.org/10.3386/w33554) abstrakt | Fondy s cílovými váhami, prodávají převáženou složku povinně; odhad ztráty investorů 16 mld. USD/rok (abstrakt) | −17 bp příští den po „převáženosti akcií“ (abstrakt); vs. 2 bp NQ = 8,5×. Neznámo: podmínka (extrémní signál?), vzorek, před/po nákladech | Neověřeno, studie je z 2025; autoři sami píšou, že hrozí front-running → riziko, že se efekt po zveřejnění zmenší | NQ 1m máme; dluhopisová strana (ZN/TLT) ne | Držení 1 den, swing OK; počet signálních dnů neznámý | **POSTUP DÁL** (jediný) |
| Index effect S&P 500 (NBER w30748, 2022) | [doi:10.3386/w30748](https://doi.org/10.3386/w30748) | Indexové fondy kupují přidané akcie | Abnormální výnos 3,4 % (80. léta) → 7,6 % (90.) → 0,8 % (poslední dekáda) (abstrakt) | Mizí | Jednotlivé akcie, ne ES/NQ | Single stock CFD, nejde na FTMO futures | **ZAHODIT** |
| Expirace opcí / quad witching | např. [Warsaw 2019](https://link.springer.com/content/pdf/10.1007/s10100-018-00606-9.pdf), [Ibex 2006](https://www.ivie.es/downloads/docs/wpasec/wpasec-2006-05.pdf) | Arbitrážní odpojení při expiraci | Efekty jsou ve volatilitě a objemu, ne v tradabilním směrovém zisku (z abstraktů) | Jiné trhy, staré (1995–2019) | Ne US ES | – | **ZAHODIT** (nenašel jsem US studii s bp po nákladech) |
| Toky pákových ETF na konci dne | [Survey QFE 2024](https://www.aimspress.com/aimspress-data/qfe/2024/4/PDF/QFE-08-04-031.pdf) | Pákové ETF musí rebalancovat na close | Autor přehledu: většina prací má metodické chyby a vztahy jsou „zdánlivě nevýznamné“ (abstrakt) | Slabé | Intradenní, posledních 30 min = S11 už neprošlo | – | **ZAHODIT** (duplikát S11) |
| Vol-targeting fondy | [Conditional Vol Targeting, FAJ 2020](https://www.tandfonline.com/doi/pdf/10.1080/0015198X.2020.1790853) | – | Studie ukazuje, že vol-targeting obecně nezlepšuje výkon; o tocích na ES nemluví | – | – | – | **ZAHODIT** (nejde o toky, ale o portfolio) |

## 4. Nejlepší kandidát: rebalancing fondů (w33554)
- **Pravidlo dle studie:** z abstraktu jen tolik: když jsou akcie „overweight“ (vyrostly vůči dluhopisům nad cíl), fondy prodávají akcie a kupují dluhopisy a akcie ztratí 17 bp v následujícím dni. Přesnou definici signálu (měsíční/čtvrtletní výnos akcie−dluhopis? percentil?), okno a vzorek **neznám** a nevymýšlím je.
- **Slabiny:** (1) 17 bp může být průměr jen pro extrémní dny, jejich počet za rok může být řádově jednotky, což je málo na 6 měsíců FTMO. (2) Autoři sami zdůrazňují, že obchody jsou předvídatelné a lze je „front-runnovat“, tzn. po zveřejnění se může zeslabit (v roce 2025 ještě nikdo nemohl změřit). (3) Studie měří akcie obecně, ne nutně index futures; ES/NQ mohou reagovat jinak. (4) Dluhopisová noha znamená druhý trh (ZN), nemáme data.
- **Future work autorů:** abstrakt uvádí potřebu „inovativních přístupů ke snížení nákladů“, tj. jiný návrh rebalancování, ne další obchodní test (zbytek nečten).
- **Rozšíření:** short NQ/ES pouze v dny po silné výkonnosti akcií vs. dluhopisů; k tomu 2. test: je-li signál jen na konci čtvrtletí/měsíce, stačí kalendářní filtr (spojitost s TOM z předchozí rešerše).
- **První výpočet (jen počítání, žádný backtest):** na NQ denních datech 2010–2026 spočítat měsíční/čtvrtletní výnos NQ (příp. SPY proxy z NQ) minus výnos dluhopisů; vzít horní tercil/decil; změřit průměrný výnos následujícího dne v bp, počet dnů ročně, a odděleně 2010–2019 vs. 2020–2026. Síto: ≥ 6 bp/obchod, jinak zahodit. Pro dluhopisy je potřeba proxy zdarma (FRED/ETF historie) – ptát se Duye jen kdyby to nešlo.

## 5. Zahozené
- Index effect S&P 500 (w30748, w27593): efekt klesl z 7,6 % na 0,8 %, navíc jednotlivé akcie.
- Quad witching / expirace futures: dohledané studie jsou z Evropy a Indie a měří objem/volatilitu, ne směrový zisk.
- Pákové ETF „late-day“ toky: shodné s již zamítnutým S11; přehled 2024 říká, že asociace jsou slabé.
- Vol-control fondy: nenašel jsem studii s prediktabilním ziskem na ES. ODHAD: efekt pravděpodobně intradenní nebo v dnech šoků (nemám zdroj).
- Pension rebalancing Norway/SFU/Kanada (Equity Allocation GPFG, SFU 2012): o alokaci, ne o časování.
- „Do Local Rebalancing Signals Predict European Equity Returns“ (SSRN 2026): Evropa UK/DE, bez abstraktu, nečteno; možný zdroj definice signálu, **K PŘEČTENÍ** až po prvním výpočtu.

## 6. Otevřené otázky
- Přesná definice signálu a vzorek w33554 (nutné povolit nber.org nebo SSRN, nebo stáhnout PDF jinou cestou).
- Počet signálních dnů ročně a rozdělení před/po 2020.
- Zda efekt je na ES/NQ futures, nebo jen na akciovém indexu/ETF.
- Jestli nahrazení dluhopisového signálu proxy (např. jen trailing výnos NQ) zachová efekt bez dluhopisových dat.

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/Nasdaq|Nasdaq]] · [[Mapa/Pojmy/SP500|SP500]] · [[Mapa/Pojmy/Převažování portfolií|Převažování portfolií]]
<!-- /souvisi -->
