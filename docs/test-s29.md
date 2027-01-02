# Test S29: pásmo šumu na DAX a dalších indexech (22. 12. 2026)

**DAX prošel všech 5 kritérií, těsně. Koš DAX + Francie + Británie neprošel.** Na úplných datech bez díry 0,45, znovu 5/5 (`docs/test-s31.md`). Pravidla S14f beze změny, zámek be810dc, výsledky `vysledky/s29_vysledky.json`.

| Trh (12/2010–11/2025) | Hrubý Sharpe | Čistý | do 2018 / od 2019 | 2× náklady | Hrubý zisk na obrat vs. náklad (bp) |
|---|---|---|---|---|---|
| **DAX** (bez 6/2020–12/2023) | 0,75 | **0,48** | 0,53 / 0,35 | 0,21 | 0,77 vs 0,34 |
| Francie | 0,15 | −0,50 | −0,29 / −0,79 | −1,14 | 0,19 vs 0,77 |
| Británie | 0,25 | −0,33 | −0,09 / −0,62 | −0,90 | 0,25 vs 0,56 |
| Euro Stoxx (jen část let) | −0,55 | −1,40 | −1,60 / −1,24 | −2,22 | −0,88 vs 1,33 |
| Hongkong | **1,17** | −0,10 | −0,10 / −0,10 | −1,33 | 1,82 vs 2,12 (ODHAD) |
| Austrálie | 0,27 | −1,41 | −0,78 / −1,62 | −2,97 | 0,23 vs 1,79 (ODHAD) |
| Koš Evropa-3 | | −0,22 | −0,03 / −0,48 | −0,84 | |
| Koš všech 6, hrubě | 0,85 | | 0,92 / 0,77 | | p 0,0001 |

DAX: p 0,033, korelace s S14f na NQ 0,09, náklady v bodech po celou historii 0,22. DSR 0,05 při N 196 → strážce: nic nedokázáno.

## Co z toho plyne
1. **Hrubý efekt je na více burzách, ale skoro všude ho sní náklady.** Zbude jen tam, kde je index levný vůči vlastnímu pohybu: Nasdaq a DAX.
2. **Číslu 0,48 nevěřit celému.** Data DAX chybí právě v letech 2020–2023, kdy Francie i Británie prodělávaly (hrubě −0,50 a −0,62). Dopočet z nich dává DAX za
   celé období 0,27 až 0,38. Dva testy najednou zvedají p na 0,067.
3. **Hongkong** má silný hrubý efekt a náklad jen odhadnutý. Podle předregistrace se nevybírá. Další krok má smysl jen po změření spreadu HK50 na FTMO (bod nuly asi 1,9 bp na stranu,
   tedy spread ~8 bodů; rozumná rezerva je ≤ 4 body) a s novou předregistrací na zamčeném roce 12/2025–11/2026, který zůstal zavřený.

4. **DAX je křehký na plnění a náklady** (audit): zpoždění o 1 minutu dá Sharpe 0,16, o 2 minuty 0,31, o 5 minut 0,47. Při nákladu 1,0 bp na stranu vyjde −0,04, bod nuly je 0,95 bp. Bez 10 nejlepších dnů má 0,16.

## Postup a chyby
První spuštění spadlo na zápisu do strážce dřív, než cokoli vypsalo (jiné jméno při otevření a zápisu); opraveno a spuštěno znovu bez změny pravidel.
HistData podává pod značkou GRXEUR 15. 6. 2020–3. 12. 2023 Euro Stoxx 50. Odhalila to kontrola proti Yahoo, bez ní by test DAX byl neplatný.

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/S29|S29]]
- **Témata:** [[Mapa/Pojmy/DAX|DAX]] · [[Mapa/Pojmy/Náklady a skluz|Náklady a skluz]] · [[Mapa/Pojmy/Nasdaq|Nasdaq]]
- **Zmiňuje:** [[docs/test-s31|Test S31: DAX a S30 na úplných datech, bez díry 2020–2023 (22. 12.…]]
<!-- /souvisi -->
