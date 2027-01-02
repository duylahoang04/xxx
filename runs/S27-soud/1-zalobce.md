# Žalobce S27 (zkráceno zapisovatelem). Návrh: netestovat, dokud nejsou vyřešené body 1 a 2; jinak s úpravami 3–7
1. Signál bere i dny s kladnou gammou, kde vlastní model čeká pokračování. Pro ně chybí plátce. Pravidlo GEX < 0 sedí lépe, ale dá asi 125 nocí v OOS (ODHAD).
2. Historie GEX se zpětně opravuje, podmínky zakazují soustavné stahování. Bez svolení nebo vlastního výpočtu nejde provozovat.
3. Kritérium 4: v long nocích je strategie totožná se srovnáním. Srovnat se stejným pravidlem bez GEX.
4. Kritérium 5 může projít jen díky 2012–18. Chtít rozdíl i v OOS a p < 0,05.
5. Slabá síla: chyba Sharpe ~0,38 (ODHAD). DSR sjednotit se strážcem dat.
6. FTMO chybí: S27 drží až 4× i během seance, kdy běží S14f až 4×. Portfolio nesmí zhoršit šanci na challenge ani porušení denního limitu.
7. Swap US100 je ~2,6 bp za noc, ne 2,3. Ověřit den trojitého swapu.
8. Podobné nápady padly (−2σ po 2020, S26 0/5).

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/S27|S27]]
- **Témata:** [[Mapa/Pojmy/Gamma a dealeři|Gamma a dealeři]] · [[Mapa/Pojmy/FTMO a challenge|FTMO a challenge]] · [[Mapa/Pojmy/Swap a držení přes noc|Swap a držení přes noc]]
- **Stejný soud:** [[runs/S27-soud/1-obhajce|S27-soud: 1-obhajce]] · [[runs/S27-soud/podklady|S27-soud: podklady]] · [[runs/S27-soud/verdikt|S27-soud: verdikt]]
<!-- /souvisi -->
