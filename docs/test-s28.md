# Test S28: návrat dolaru kolem denních fixingů (EUR/USD, USD/JPY, GBP/USD), 22. 12. 2026

**Verdikt: NEPROŠLA, 0 z 8 kritérií.** Efekt ze studie byl do roku 2018 silný, po roce 2019 zmizel. Předregistrace `docs/strategie-s28-prereg.md` (zámek 00d68f9),
soud `runs/S28-soud/` (1 kolo), kód `scripts/test_s28.py`, výsledky `vysledky/s28_vysledky.json`. N = 139 (včetně 4 variant prohlédnutých při návrhu).

| | 2013–2019 (ladění) | 2020–13. 11. 2026 (nikdo neviděl) |
|---|---|---|
| Čistý Sharpe | 1,61 | **−0,38** |
| Hrubý Sharpe (bez nákladů) | 2,20 (t 5,9) | 0,15 (t 0,4) |
| 2× náklady | 1,02 | −0,91 |
| Obchodů ročně | 476 | 468 |
| Bez filtru volatility, čistě | 1,30 | 0,06 |

Obě poloviny 2020+ záporné (−0,21 / −0,64), mechanismus neprůkazný (p 0,17), korelace s S14f −0,01. Součet s S14f je horší: Sharpe 0,74 proti 1,22,
ztrátových měsíců 34 proti 28 z 83, šance FTMO do roka 42 proti 62 %.

## Rok 2026 po měsících (v %, S14f při 1 % denní volatility, S28 v polovičním riziku, prostý součet dní)
| | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | Součet |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| S14f | −7,7 | 1,4 | 4,6 | −0,6 | 0,1 | 4,4 | −0,1 | 2,0 | −0,2 | 5,9 | 1,9 | **11,8** |
| S28 | 0,0 | −0,9 | −0,4 | −4,4 | −0,8 | 0,6 | −0,2 | 0,0 | 1,9 | 1,4 | 0,3 | **−2,6** |
| Spolu | −7,7 | 0,5 | 4,2 | −5,0 | −0,7 | 5,0 | −0,3 | 2,0 | 1,7 | 7,3 | 2,2 | **9,2** |

Oba řádky končí 13. 11. 2026, protože data měn (HistData) dál nejsou. S14f za celý listopad má +3,9 % a za leden–listopad +13,7 %. S28 udělala za rok 269 obchodů.

## Chyba nalezená během testu
První běh (také 0/8, Sharpe −0,73, `vysledky/s28_vysledky_chybny_cas.json`) měl v létě okna posunutá o hodinu. HistData tvrdí „EST bez letního času“, ve skutečnosti
letní čas přepíná: do 2018 podle USA, od 2019 podle Evropy. Odhalilo to srovnání s futures na jen z CME. Po opravě sedí všechny týdny 2016–2026 bez posunu.
Pravidla, nohy ani kritéria se po opravě neměnily. Druhý běh měl opravený jen režim USA (−0,28), třetí je konečný. Verdikt je ve všech třech stejný.
Výběr noh proběhl ještě na datech s chybným časem, na opravených datech by GBP se ziskem 1,85 bp prošla taky.

## Co jsme se naučili
- Učebnicový příklad slábnutí: efekt s t 11 ve studii na datech do roku 2019 potom nestačí ani na náklady. Dobrý výsledek na letech, která zná studie, nic nezaručuje.
- Nápady ze studií ověřovat nejdřív na letech po konci jejich vzorku.

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/S28|S28]]
- **Témata:** [[Mapa/Pojmy/Náklady a skluz|Náklady a skluz]] · [[Mapa/Pojmy/Volatilita|Volatilita]]
- **Zmiňuje:** [[docs/strategie-s28-prereg|Předregistrace S28: návrat dolaru kolem denních fixingů (EUR/USD,…]]
<!-- /souvisi -->
