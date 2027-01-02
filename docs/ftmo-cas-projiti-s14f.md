# Jak dlouho by S14f procházela FTMO 2-Step (21. 12. 2026, ODHAD)
Není to nový test strategie (N beze změny), jen přepočet velikosti. Bootstrap bloků 20 dnů z OOS 2019–11/2025 (`vysledky/s14f/s14_dny.csv`),
20 000 cest, max. 5 let, cíl +10 % a pak +6 %, denní limit 3 %, max. ztráta 10 %, min. 4 obchodní dny. Kód `scripts/cas_projiti_ftmo.py`.
FTMO 2-Step nemá časový limit (`docs/ftmo-pravidla-2step-swing.md`).

| Velikost (denní kolísání) | Pojistky | Do 1 roku | Do 2 let | Do 5 let | Medián | Porušení limitu |
|---|---|---|---|---|---|---|
| 0,40 % | bez | 5 % | 52 % | 99 % | 23 měs. | 0,1 % |
| 0,40 % | R1+R2 | 4 % | 44 % | 95 % | 25 měs. | 0,0 % |
| 0,50 % | bez | 16 % | 71 % | 99 % | 19 měs. | 0,6 % |
| 0,50 % | R1+R2 | 14 % | 58 % | 97 % | 21 měs. | 0,0 % |
| 0,75 % | bez | 38 % | 58 % | 60 % | 10 měs. | **40 %** |
| 0,75 % | R1+R2 | 28 % | 64 % | 97 % | 18 měs. | 0,5 % |

**Pozor:** OOS obsahuje silné roky 2022–2024; v letech 2010–2018 byla S14f slabší (Sharpe 0,46). Čísla platí jen, když výhoda vydrží
(ověří paper trading). Pojistky R1+R2 umožní větší velikost bez rizika porušení; bez nich je 0,75 % hazard (40 % porušení).

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/S14f|S14f]]
- **Témata:** [[Mapa/Pojmy/FTMO a challenge|FTMO a challenge]]
- **Zmiňuje:** [[docs/ftmo-pravidla-2step-swing|FTMO 2-Step Swing: oficiální pravidla (ověřeno 18. 12. 2026, 22:55…]]
<!-- /souvisi -->
