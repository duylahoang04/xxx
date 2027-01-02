# Audit S19 po testu (auditor-backtestu, 21. 12. 2026): neúspěch zlata je skutečný
| Bod | Stav | Důkaz |
|---|---|---|
| Data GC | OK | 3 242 382 minut, 0 duplicit, ceny násobky 0,10, vrchol 1922,8 (9/2011); okno 8:20 ET; 2362 dnů, 46 rolů mezi dny, 1811 obchodů; hlavní kontrakt (medián objemu 81 tis.) |
| Záznamová úprava kódu | OK | výsledek s ní i bez ní stejný (Sharpe −0,0176) |
| Vlastní přepočet 50 dnů | OK | 41 obchodů na 26 dnech, rozdíl 0 |
| Viděná data 2020–25 | OK | zlato 0,406, korelace −0,009, NQ 1,446 = S17 |
| NQ 0,183 vs. 0,245 | vysvětleno | jiný motor (náklad z upravené ceny ~+11 %, jiné vyřazení dnů); oficiální motor 0,235 pro stejné období; verdikt zlata nemění |
| Look-ahead | prošel | useknutí dat k 2015-02-27 a náhodné budoucí ceny nemění výsledky do toho dne |
| Verdikt | OK | k1, k2, k5 neprošly; portfolio se správně neposuzuje |
Drobné: Sharpe zlata po letech skáče (2017 −2,38, 2012 +1,0); hrubý Sharpe ~+0,8 (ODHAD přímkou), ziskové jen při nákladu výrazně pod 1,5 ticku/stranu – u CFD nereálné.

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/S19|S19]]
- **Témata:** [[Mapa/Pojmy/Zlato|Zlato]] · [[Mapa/Pojmy/Nasdaq|Nasdaq]] · [[Mapa/Pojmy/Náklady a skluz|Náklady a skluz]]
- **Stejný soud:** [[runs/S19-soud/1-obhajce|S19-soud: 1-obhajce]] · [[runs/S19-soud/1-zalobce|S19-soud: 1-zalobce]] · [[runs/S19-soud/podklady|S19-soud: podklady]] · [[runs/S19-soud/verdikt|S19-soud: verdikt]]
- **Zmiňuje ji:** [[docs/test-s19|Test S19: S14 na zlatě na nových datech 2010–2019 (21. 12. 2026) —…]]
<!-- /souvisi -->
