# Test S31: DAX a S30 na úplných datech, bez díry 2020–2023 (22. 12. 2026)

**DAX sám obstál (5 z 5), S30 je ale jen stejně dobrá jako S14f, ne lepší (1 ze 4). Základ zůstává S14f.**
Zámek 2e75dc2, jeden běh, `vysledky/s31_vysledky.json`, kód `scripts/test_s31.py`, data `scripts/data_dax_fxopen.py`. N = 201.

## Data
Díru 13. 6. 2020–31. 12. 2023 doplnil minutový DAX brokera FXOpen (bid i ask), stažený ze [sady na Hugging Face](https://huggingface.co/datasets/thomas819/eurusd-dax-calendar-data). Licence není uvedená a autor ji dává jen
pro výzkum, proto data nejsou v repu. Shoda s Yahoo ^GDAXI: korelace denních výnosů 0,9976, žádný den nad 3 %. Shoda s HistData v překryvu: minutové výnosy 0,99, denní výsledky strategie 0,98 (552 dní).

## A. Samotný DAX, 12/2010–11/2025, 3 776 dní
| | S29 s dírou | **S31 úplná data** |
|---|---|---|
| Sharpe po nákladech | 0,48 | **0,45** |
| do 2018 / od 2019 | 0,53 / 0,35 | 0,53 / 0,36 |
| 2× náklady / náklady v bodech | 0,21 / 0,22 | 0,18 / 0,22 |
| p, korelace s NQ | 0,033, 0,09 | 0,028, 0,07 |
| jen doplněná léta 6/2020–12/2023 | odhad z Francie a Británie: záporný | **0,38** |

Skutečný spread FXOpen v minutě obchodu dá za 2/2020–11/2025 Sharpe 0,48, náš předpokládaný náklad 0,55. DSR 0,02: samo o sobě nic nedokazuje.
Křehkost na plnění trvá: zpoždění o 1 minutu 0,14, 2 minuty 0,26, 5 minut 0,46.

## B. S30 proti S14f, všechny dny
| Dnešní náklady | S14f | S30 | |
|---|---|---|---|
| Sharpe celé / od 2019 | 1,15 / 1,20 | 1,20 / 1,21 | lepší o 0,04 / 0,01 |
| Sharpe, náklady v bodech celé / od 2019 | 0,22 / **0,97** | 0,29 / 0,95 | od 2019 horší → **k1 ne** |
| Propad při 1% denní vol celé / od 2019 | 25,2 / **20,1 %** | 23,6 / 21,2 % | od 2019 horší → **k2 ne** |
| Ztrátové měsíce celé / od 2019 | 39,4 / 36,1 % | **37,8 / 33,7 %** | k3 ano |
| Challenge do roka s opakováním, po srážce, nová pravidla | 63,1 % | 64,6 % | +1,5 p. b., chtěli jsme 2 → **k4 ne** |

Starý plán velikosti má po srážce 56,0 %, nová pravidla rizika tedy přidají asi 7 p. b. i na úplných datech.
Rozdíl Sharpe S30 − S14f +0,05, 90% interval −0,13 až +0,22; od 2019 +0,01 (−0,27 až +0,28).

## Co z toho plyne
1. Podle rozhodnutí zapsaného předem **S30 nenahradí S14f**. Stín v paperu běží dál jen pro kontrolu. Váhy se nepřelaďují.
2. Závěr auditu „S30 je horší v 6 z 6“ stál na odhadu díry ze sousedních trhů. Skutečný DAX si v těch letech vedl líp než Francie a Británie. Správně je: **S30 a S14f vycházejí nastejno**.
3. DAX je slabá, ale skutečně nezávislá stopa (korelace 0,07). Na pomoc portfoliu je malá: S30 má o něco méně ztrátových měsíců a jinak nic měřitelného.

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/S31|S31]]
- **Témata:** [[Mapa/Pojmy/DAX|DAX]] · [[Mapa/Pojmy/Náklady a skluz|Náklady a skluz]] · [[Mapa/Pojmy/Korelace|Korelace]]
- **Zmiňuje ji:** [[docs/test-s29|Test S29: pásmo šumu na DAX a dalších indexech (22. 12. 2026)]] · [[docs/test-s30|Test S30: „Frankfurt + New York“, nový model s pravidly rizika (22.…]]
<!-- /souvisi -->
