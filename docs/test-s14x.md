# Test S14x: cíl zisku na S14f (2. 1. 2027)

**Verdikt: NEPROŠLO, 3 z 5. S14f zůstává beze změny.** N 582 → 599. Zadání Duy 2. 1. 2027 17:58. Prereg `docs/test-s14x-vystup-prereg.md` (zámek 1303446), kód `scripts/test_s14x.py`, čísla `vysledky/s14x.json`. Report vyrábí `scripts/report_s14x.py` a `reporty/s14x.html`.
Kontrola: bez cíle a bez stopu sedí všech 3 938 dnů se strojem paperu na 0,0.

| Cíl | Sharpe 2010–18 | Sharpe 2019–11/2026 | Ročně 2019+ | Propad 2019+ | Cíl zavřel obchodů 2019+ |
|---|---|---|---|---|---|
| bez cíle | 1,03 | 0,97 | 11,4 % | −13,3 % | 0 z 1 581 |
| 0,25 % ceny | 0,38 | 0,48 | 2,9 % | −11,1 % | 53 % |
| 0,5 % | 1,01 | 1,10 | 8,9 % | −9,8 % | 32 % |
| **0,75 % (vybráno)** | 1,08 | 1,10 | 10,3 % | −12,2 % | 21 % |
| 1 % | 1,01 | 1,11 | 11,2 % | −11,7 % | 14 % |
| 2 % | 0,99 | 1,00 | 10,9 % | −12,4 % | 2 % |
| 10 % | 1,03 | 0,97 | 11,4 % | −13,3 % | 1 obchod |
| +1 % účtu | 1,01 | 1,19 | 10,4 % | −10,1 % | 24 % |
| +1,5 % účtu | 0,87 | 1,25 | 12,4 % | −11,8 % | 12 % |

Podmínky: (1) rozdíl +0,13, p 0,21 ne; (2) 2× náklady 0,63 proti 0,59 ano; (3) sousedé 1,10 a 1,11 ano; (4) FTMO do 3 let 87,5 proti 83,4 % ano (ODHAD); (5) DSR 0,25 ne.

## Co z toho plyne
1. Obchod, který od roku 2019 dosáhl +1 %, skončil bez cíle v průměru na +1,01 % před náklady. Další čekání tedy v průměru nic nepřidává ani nebere.
2. Cíl kolem 1 % nechá podobný zisk a uhladí dny: bez 5 nejlepších dnů v roce +0,2 % místo −4,3 % ročně (zčásti proto, že cíl velké dny sám uřízne).
3. Cíl 0,25 % výhodu ničí. 5 až 10 % se skoro nikdy nepoužije (jeden obchod od roku 2019).
4. Moje předpověď, že cíl do 1 % Sharpe sníží, platila jen pro 0,25 % ceny a 0,5 % účtu.
5. Další výstupy na těchto datech nezkoušet. Cíl +1,5 % účtu vypadá od 2019 nejlíp, ale v letech 2010–18 byl horší než S14f. Nevybírat.

## Mapa po 0,1 % a dvojice cíl × stop (dopočet po testu, 2. 1. 2027)
`scripts/mapa_s14x.py`, čísla `vysledky/s14x_mapa.json`, N se nemění (nic se nevybírá).
- V % ceny: cíle 0,1 až 0,4 % Sharpe kazí v obou obdobích, od 0,5 % výš je 2010–18 mezi 0,95 a 1,07 a od 2019 mezi 0,94 a 1,18 (bez cíle 1,03 a 0,97).
- Nejlepší cíl 2010–18 je 0,7 % ceny, od roku 2019 dá ale jen 0,97, stejně jako bez cíle. Nejlepší od 2019 je 1,2 %, ve starších letech dal 1,00, méně než bez cíle.
- V % účtu: nejlepší 0,8 % (2010–18) proti 1,6 % (od 2019). Cíl 0,8 až 0,9 % účtu byl o něco lepší v obou obdobích (1,08 a 1,17; 1,04 a 1,23), bez započtení náhody.
- Stop: 2010–18 vychází nejlíp nejtěsnější 0,5 %, od roku 2019 naopak nejhůř (0,67 proti 0,97). Nastavení se nepřenáší, stop 1,5 % zůstává.

<!-- souvisi -->
---
## Souvisí
- **Patří k:** [[Mapa/Strategie/S14f|S14f]]
- **Zmiňuje:** [[docs/test-s14x-vystup-prereg|S14f s cílem zisku: předregistrace (2. 1. 2027, zamčeno před výpočtem)]]
<!-- /souvisi -->
