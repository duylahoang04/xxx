# Žalobce, 1. kolo – S11 (momentum poslední půlhodiny NQ)

## 1. Největší riziko
Test měří zředěnou, bezstopovou verzi efektu: obchoduje každý den, i když studie našla efekt jen při záporné gammě dealerů, a nestanovuje, jak změřit riziko jednoho obchodu proti FTMO limitům. Prahy (t ≥ 2, Sharpe ≥ 0,5) jsou při efektivním N ≈ 107 slabé.

## 2. Útoky
| Tvrzení | Číslo | Zdroj |
|---|---|---|
| Efekt je soustředěný do dní se zápornou gammou. Prereg tuto podmínku vynechává, i když ji karta označuje „Bereme“. | NGE<0: β 6,63 (t 4,78); NGE≥0: β 0,82 (t 1,03); 2 930 vs 3 158 dnů. Zhruba polovina obchodů tedy nemá očekávaný zisk a jen přidává rozptyl. | baltussen-2021.md ř. 16, 28; prereg ř. 11–15 |
| Sharpe 1,73 je pro koš akciových indexů bez nákladů, ne pro samotné NQ. Karta uvádí, že čísla z tab. 4–12 je třeba ověřit v PDF. | 1,73 (akcie); „OVĚŘIT v PDF“ | baltussen-2021.md ř. 3, 18, 24 |
| „OOS“ 2019-01..2025-11 se překrývá s vzorkem studie (do 5/2020). Skutečně nová data jsou jen od 6/2020. | ~17 měsíců z ~83 měsíců OOS leží uvnitř vzorku studie. | baltussen-2021.md ř. 7; prereg ř. 9 |
| Prereg nestanoví MAE ani stop. Pozice je velká a drží 29 minut bez stopu. Při sizingu 1 % = 1 σ půlhodiny stačí pohyb 5 σ, aby jediný obchod prorazil denní limit 5 %. Prereg nezmiňuje, že MC musí použít minutové MAE jako v S10. | 5 σ ≈ −5 %; sizing z 60 dnů zaostává za skokem volatility. | prereg ř. 14, 20; test_s10_orb_gap.py ř. 186 |
| Sharpe: pokud se pátky vyřadí a roční faktor je √252, je Sharpe nadsazený. | √(252/201,6) ≈ 1,12, tedy +12 % (výpočet z 4/5 dnů). Pátky nejsou v prereg definované jako nulové dny. | prereg ř. 8, 19 |
| Náklady jsou futures 1,5 ticku/stranu. Cílový nástroj je CFD US100. Výstup „close 15:59“ je fill v minutě s uzavírací likviditou. CFD spread a slippage v 15:59 podklady neuvádějí (ODHAD, že jsou vyšší). | 1,5 ticku = 0,375 b. | prereg ř. 16; test-s10.md ř. 7 |
| Kritéria nejsou deflovaná. DSR je jen „diagnostika“. Projekt přitom chce počítat všechny pokusy (Harvey–Liu–Zhu: laťka t > 3). | t ≥ 2 při N ≈ 107; ODHAD prahu Sharpe z náhody ≈ 1,1. | prereg ř. 21; v7-poznatky ř. 56 |
| Kritérium 5 (zpoždění) je jen „průměr > 0“, bez t, bez zpoždění výstupu. | Test S10 prošel stejně slabým kritériem (+0,031 / +0,060 R) a stejně nevyšel. | prereg ř. 20; test-s10.md ř. 24 |
| Holdout 2025-12..2026-11 má ~200 obchodů, takže nepotvrdí Sharpe 0,5. V prereg není psáno, jak se použije. | SE ročního Sharpe ≈ 1 (ODHAD). | prereg ř. 10 |

## 3. Co uznávám
Jedna varianta bez ladění, předregistrace před testem, permutace znamének (zachovává poměr long/short, takže kontroluje i drift), náklady a 2× zátěž, holdout nepoužitý, podklady z recenzované studie.

## 4. Požadavky na test (aby mě přesvědčil)
1. Definovat průměr (v bp na obchod i v R), sizing (60 dnů bez dne obchodu), chybějící minuty a Sharpe s pátky jako nulovými dny.
2. Hrubý průměr v bp a break-even náklad. Musí být ≥ 3× náklad a platit při CFD spreadu a 3 ticích na výstupu.
3. OOS jen od 6/2020: průměr > 0 a t ≥ 2. Obě poloviny OOS kladné, i bez března 2020.
4. Regrese β na IS v rozmezí 2 σ od 6,36. Srovnání s „vždy long“ poslední půlhodinou.
5. MC s minutovým MAE. Uvést nejhorší obchod v % účtu. Žádný obchod nesmí přesáhnout 3 % účtu.
6. Zpoždění 15:35 má t ≥ 1 a zpoždění výstupu o 1 min nic nezmění. Totéž na ES jako nezávislá kontrola.
7. DSR s N = 107 uvést předem jako kritérium, ne diagnostiku. Předem určit, co se stane po průchodu a po neprůchodu.

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/S11|S11]]
- **Témata:** [[Mapa/Pojmy/Nasdaq|Nasdaq]] · [[Mapa/Pojmy/Velikost pozice|Velikost pozice]] · [[Mapa/Pojmy/Deflated Sharpe|Deflated Sharpe]]
- **Stejný soud:** [[runs/S11-navrh/1-obhajce|S11-navrh: 1-obhajce]] · [[runs/S11-navrh/2-obhajce|S11-navrh: 2-obhajce]] · [[runs/S11-navrh/2-zalobce|S11-navrh: 2-zalobce]] · [[runs/S11-navrh/podklady|S11-navrh: podklady]] · [[runs/S11-navrh/verdikt|S11-navrh: verdikt]]
- **Zmiňuje:** [[knihovna/karticky/baltussen-2021|Baltussen, Da, Lammers, Martens (2021) – Hedging Demand and Market…]] · [[docs/test-s10|Test S10: ORB + velký noční gap na NQ – NEPROŠLA (2 ze 6 kritérií)]]
<!-- /souvisi -->
