# Obhajoba S42

**Nejsilnější argument:** Slepá zkouška na ES, Dow a Russellu je levný test (data už máme), který jediný odpoví, jestli ranní směr podle VWAP existuje i mimo NQ, a nic při ní neladíme.

**Návrh soudci:** nejdřív jen kritérium 1. Když neprojde, konec. Když projde, spustit NQ část jen jako informaci, nejvýš se štítkem KANDIDÁT. Celý test najednou obhajovat neumím.

## 1. Zdroj peněz (nejslabší místo)
Na druhé straně je ten, kdo jde proti rannímu pohybu nebo na noční zprávy reaguje pozdě (ODHAD). Typ je hlavně „chyba lidí“, takže čekejme slábnutí. „Nucený účastník“ je doložen jen pro posledních 30 minut, ne pro ráno (prereg, oddíl Zdroj peněz). Proč protistrana nemůže přestat, doložit neumím. Pokud soudce chce doklad, a ne hypotézu, správná odpověď je netestovat.

## 2. Argumenty

| Tvrzení | Číslo | Zdroj |
|---|---|---|
| Na NQ je hrubý signál kladný ve všech obdobích (první pohled, základní verze) | Sharpe 0,88 / 1,20 / 1,51 | `knihovna/neoverene/REGISTR.md` |
| Tím se liší od S10, které bylo do 2018 záporné už hrubě | S10: −0,047 R | `docs/test-s10.md` |
| Od 2019 výsledek přežil i tvrdší podmínky | čistě 0,84; 2× náklady 0,40; o minutu později 0,68 | REGISTR |
| Cizí zopakování vidí ve směru informaci, ale po nákladech nulu | +0,124 R, t 2,1 (blog, jiná metoda vstupu) | prereg |
| Málo parametrů, všechny převzaté | 4 | prereg, bod 6 |
| Náklad US100 odpovídá měření v čase vstupu | spread 1,45; skluz 0,50 je ODHAD | `docs/ftmo-spready.md` |
| V kódu jsem nenašel pohled do budoucnosti (jen čtením) | signál z 9:34, vstup 9:35, A posunuté o den | `scripts/test_s42.py`, `dny()` |

## 3. Kritérium 5: jako kritérium ho neobhájím
Úvaha je správná: pevných 1,95 bodu na indexu 5–10× nižším přehání náklad. Kritérium ale vzniklo po výsledku −1,25 a skoro se dá dopočítat. Hrubě je 0,88. Náklady 2019–26 ubraly 0,44 (1,28 − 0,84). Výsledek tedy vyjde zhruba +0,4 nebo lépe (ODHAD, základní verze). Není „slepé“. Navrhuji ho vést jako informaci a vedle něj vždy uvést −1,25.

## 4. Chyby v kódu a návrhu (opravit před zámkem)
1. **Kritérium 3 také není slepé.** Alfa je průměr minus beta krát průměrný pohyb trhu. Při malém průměrném pohybu (ODHAD) kopíruje už viděné t 2,4.
2. **RTY začíná až 7/2017** (`config/zony_dat.json`). Text kritéria 1 slibuje 2010–11/2025. Do 2017 jde jen o ES a YM, a u RTY má „do 2018“ jen rok a půl.
3. **`main()` neumí spustit jen slepou část.** Je potřeba ji oddělit a pořadí zapsat do předregistrace.
4. **Kontrola kódu** porovnává jen základní verzi na NQ 2019. Přísnou verzi a formát souborů ES/YM/RTY neověřuje.
5. **Registr už má záznam** S42 „otevreni es_1m IS“ bez zámku (řádek 109). Podle kódu jde asi o spuštění, které zastavil zámek před načtením dat (ODHAD). Zapsat vysvětlení do `docs/POSTUP.md`.

Přísná verze je spíš proti strategii: kdo v minutě vstupu dosáhne +1R, skončí na nule.

## Co uznávám
- Celý test prakticky nemůže projít. Kritérium 7 chce Sharpe asi 1,73 proti viděným 0,84, šance pod 1 % (prereg). NQ je navíc celé viděné.
- „Cizí trhy“ nejsou nezávislé. U S14b byla korelace NQ a ES 0,68 (`docs/test-s14b.md`), u S42 ji neznáme.
- Předchozí zkušenost mluví proti: S14f na YM dala 0,04 a na RTY −0,71 (`docs/test-s24.md`).
- Účet má známku C. Autor zkoušel 4 025 nastavení, deflated Sharpe 0,27, „live“ účet je cvičný (REGISTR).
- Doplněk S14f prokázaný není: 1,34 proti 1,28, p 0,38, ještě se starým nákladem u S14f.
- Kritérium 1 je hrubé. I když projde, neznamená to obchodovatelnost. Čisté výsledky se musí ukázat vedle.
- Podle pravidla z 22. 12. S42 do paperu teď nepatří.

## Co by mě přesvědčilo, že nápad je špatný
- Kritérium 1: t < 2, nebo záporný průměr v některém období, nebo kladný nejvýš jeden trh. Pak konec bez dalších variant.
- NQ v přísné verzi od 2019: čistý Sharpe < 0,5 nebo při 2× nákladech < 0,3.
- Společně se S14f: rozdíl Sharpe ≤ 0, nebo šance na FTMO vyšší o méně než 3 p. b.

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/S42|S42]]
- **Témata:** [[Mapa/Pojmy/Nasdaq|Nasdaq]] · [[Mapa/Pojmy/Náklady a skluz|Náklady a skluz]] · [[Mapa/Pojmy/SP500|SP500]]
- **Stejný soud:** [[runs/S42-soud/1-zalobce|S42-soud: 1-zalobce]] · [[runs/S42-soud/podklady|S42-soud: podklady]] · [[runs/S42-soud/verdikt|S42-soud: verdikt]]
- **Zmiňuje:** [[knihovna/neoverene/REGISTR|Registr neověřených zdrojů]] · [[docs/test-s10|Test S10: ORB + velký noční gap na NQ – NEPROŠLA (2 ze 6 kritérií)]] · [[docs/ftmo-spready|Spready FTMO z internetu (21. 12. 2026, 11:55 SEČ) – ODHAD, ne…]] · [[docs/POSTUP|Postup: co jsme udělali a jak jsme k tomu došli]] · [[docs/test-s14b|Test S14b: „pásmo šumu“ NQ + ES, velikost pro FTMO – NEPROŠLA (7 z…]] · [[docs/test-s24|Test S24: S14f na Dow (YM) a Russell 2000 (RTY) – NEPROŠLA (21. 12.…]]
<!-- /souvisi -->
