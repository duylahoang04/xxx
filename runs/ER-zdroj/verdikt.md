# Verdikt soudu: ER + logistická regrese jako filtr režimu (NQ) · 20. 12. 2026
(Zapsáno hlavní relací z výstupu soudce.)

**Verdikt: A) ZAMÍTNOUT jako filtr. Jistota 80 %.** Obhájcův test se nepovoluje: pravděpodobně by neprošel (uznává i obhájce) a jen by zvýšil N, s nímž S14 už v DSR neprochází.

## Ověřená čísla
| Bod | Vítěz | Ověřené číslo | Soubor |
|---|---|---|---|
| Model ER nepředpovídá | Žalobce | OOS AUC 0,529 (IS 0,564), 12 vstupů, trénink < 2020, data < 2025-12-01 | podklady.md, scripts/er_nq_kontrola.py |
| Signál je jen volatilita | Žalobce | ER zítra 0,136 vs 0,126; \|pohyb\| 107 vs 77 bp | podklady.md |
| Zdroj sám ukazuje ~0 | Žalobce | Sharpe 1,42 → 1,43 celé období; 0,87 → 1,24 jen ~1,5 roku, kryje se s naším holdoutem | podklady.md |
| Vnitřní rozpor zdroje | Žalobce | práh 0,077 vs příklad 0,22 | podklady.md |
| S14 slabá v IS | Obhájce (fakt sedí) | IS čistý Sharpe 0,25, t 0,7; hrubě 5,0 bp vs náklad 0,6 bp | docs/test-s14.md |
| DSR | Obhájce přesnější | 0,73 platí pro N = 107; při vyšším N hůř | docs/test-s14.md |
| Zdroj peněz | Žalobce | filtr nemá vlastní protistranu; CLAUDE.md: bez odpovědi netestovat | CLAUDE.md |
| Data pro test | Obhájce | vysledky/s14_dny.csv 2010-06..2025-11, bez holdoutu | vysledky/s14_dny.csv |

S14 už řídí velikost podle volatility (sd, lev; cíl 2 % denní vol), takže to, co ER model zachytí, je v S14 zčásti obsažené.
Vady kontrolního skriptu (nemění výsledek): třetiny predikce z celého OOS (jen diagnostika); popisek „Spearman“ = Pearson (opraveno).

## Povinné úpravy
1. ER ani logistickou regresi z videa nepoužívat. Pokus se do N nezapočítává (žádný běh na strategii neproběhl).
2. Filtr na volatilitu jen jako samostatná hypotéza v prereg S14b (soud předem): 1 vstup (včerejší realizovaná vol), 1 pevný práh, započítat do N; laťky DSR ≥ 0,95, zlepšení čistého Sharpe ≥ +0,30 v obou polovinách OOS i v IS, při 2× nákladech > 0; holdout zamčen.
3. Zapsat do docs/POSTUP.md a journal/chyby.md.

## Poznatek
- ER denní seance NQ (RTH, 5m) je skoro nepředvídatelný: autokorelace −0,07 (lag 1), 0,00 (lag 5); po efektivním dni spíš chop.
- Z 12 „režimových“ vstupů jde předpovědět hlavně zítřejší volatilita, ne trend vs chop.
- Kaufmanův ER a variance ratio (Lo & MacKinlay 1988) jsou legitimní míry; původ ER zatím jen z paměti.

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/Holdout|Holdout]] · [[Mapa/Pojmy/Volatilita|Volatilita]] · [[Mapa/Pojmy/Deflated Sharpe|Deflated Sharpe]]
- **Stejný soud:** [[runs/ER-zdroj/1-obhajce|ER-zdroj: 1-obhajce]] · [[runs/ER-zdroj/1-zalobce|ER-zdroj: 1-zalobce]]
- **Zmiňuje:** [[runs/ER-zdroj/podklady|ER-zdroj: podklady]] · [[docs/test-s14|Test S14: intradenní momentum „pásmo šumu“ na NQ – NEPROŠLA (6 z…]] · [[docs/POSTUP|Postup: co jsme udělali a jak jsme k tomu došli]] · [[journal/chyby|Deník chyb]]
<!-- /souvisi -->
