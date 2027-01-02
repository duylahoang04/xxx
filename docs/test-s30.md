# Test S30: „Frankfurt + New York“, nový model s pravidly rizika (22. 12. 2026)

**Splnil všech 5 předem zapsaných kritérií, ale lepší než S14f prokazatelně není.** Nezávislý audit ukázal, že náskok stojí na vynechaných letech 2020–2023 (níže).
Základem zůstává S14f, nově s pravidly rizika. S30 běží jen jako stín.
> **Novější výsledek:** na úplných datech DAX (`docs/test-s31.md`, 22. 12. dopoledne) vychází S30 a S14f nastejno. Odhad díry níže byl pro DAX moc přísný.

Zámek 7a71c31, `vysledky/s30_vysledky.json` a `s30_vysledky_holdout.json`, kód `scripts/test_s30.py`, `scripts/motor_s30.py`, `scripts/politika_s30.py`.

Model: S14f na Nasdaqu (⅔ rizika) + totéž pravidlo na DAX (⅓), vše zavřené týž den, společný denní stop −2 %, velikost podle fáze challenge (`docs/pravidla-rizika-s30.md`).

| Stejné dny, dnešní náklady | S14f | **S30** |
|---|---|---|
| Sharpe 12/2010–11/2025 (bez díry DAX) | 1,05 | **1,11** |
| Sharpe od 2019 | 0,88 | **0,91** |
| Sharpe, náklady v bodech (celé / od 2019) | −0,09 / 0,62 | 0,03 / 0,63 |
| Největší propad při 1% denní vol | 24,7 % | **23,0 %** (od 2019: 19,5 vs 20,3, tedy o něco horší) |
| Ztrátové měsíce celé / od 2019 | 42,8 / 43,9 % | **39,1 / 34,1 %** |
| Rok 12/2025–11/2026, DAX poprvé viděn | 1,12 | **1,23** (samotný DAX 0,39) |
| Propad v tomto roce při 1% denní vol | 10,2 % | **7,2 %** |

| Šance projít FTMO do roka, s opakováním | S14f, starý plán | S14f, nová pravidla | S30, nová pravidla |
|---|---|---|---|
| podle historie | 63,8 % | 70,9 % | **73,3 %** |
| **po srážce** (S14f 0,86, DAX 0,27) | 56,4 % | 64,6 % | **65,0 %** |
| jedním pokusem, po srážce | 44,5 % | 49,1 % | 47,9 % |
| bez jakékoli výhody (jen štěstí, S14f) | 24 % | 31 % | neměřeno |

SE do 0,3 p. b. Štěstí podle `docs/politika-challenge-s30.md`, průměr dvou půlek dat; realističtěji 31–38 %.

## Audit: díra v datech DAX zvýhodnila S30
Dny bez dat DAX (6/2020–12/2023) jsme z porovnání vyřadili u obou modelů. S14f v nich ale měla Sharpe **1,58**, mimo ně od 2019 jen 0,87. Doplnění díry z Francie, Británie nebo Euro Stoxx s náklady DAX (ODHAD, `scripts/s30_dira.py`):

| Díra doplněná | S14f | S30 |
|---|---|---|
| Sharpe 12/2010–11/2025 | **1,16** | 1,08–1,14 |
| Sharpe od 2019 | **1,20–1,21** | 0,93–1,08 |
| Ztrátové měsíce od 2019 | 36,1 % | **31,3–33,7 %** |
| Největší propad od 2019 při 1% denní vol | **19,9–20,1 %** | 21,1–21,8 % |

S30 má nižší Sharpe ve všech 6 srovnáních. Aby vyhrál, musel by mít DAX v díře Sharpe aspoň asi 0,0 (celé období) nebo 0,45 (od 2019). Kritéria jsme zamkli s touto chybou v návrhu, verdikt podle nich platí, závěr ne.
Čísla samotná sedí: přepis obou noh od nuly dal S30 1,116, S14f 1,054, DAX 0,484, denní řady korelace 0,9994 a víc, bez pohledu do budoucnosti (`docs/audity/audit-s29-s30-2026-12-22.md`).
**Malá chyba:** v týdnech, kdy se čas USA a Evropy liší, vychází zpráva v Berlíně 13:30, test blokoval 14:00 a 14:30 (mění 10 dnů, DAX 0,480 → 0,473). V paperu opraveno, zamčený test zůstává.

## Jak to číst
- Rozdíl Sharpe S30 − S14f je +0,06, 90% interval −0,14 až +0,26 (p 0,31). **Jistotu, že DAX pomáhá, nemáme.** Po srážce nepřidá na šanci nic měřitelného (65,0 vs 64,6 %).
- Zato rozkládá smůlu: méně ztrátových měsíců. Leden 2026 by při 1% denní vol stál S14f −8,9 %, S30 −7,1 %, protože DAX tehdy vydělal.
- Pravidla rizika přidají 7 až 8 p. b., ale zvednou i šanci bez výhody. Zrychlují, výhodu nevytvářejí.
- DSR 0,62 při N 198 (chtěli bychom 0,95). Data NQ byla viděná už dřív, čistý byl jen rok DAX 2026 (255 dní, 90% interval je široký).

## Dál
Stín v paperu (`paper/s30_papir.py`, sloupce v `s30_dny.csv`), S14f zůstává vedle něj. Váhy, hodiny ani okna se nepřelaďují. DAX běží 9:00–17:30 Prahy: kdo je dostupný jen 16–22 h,
ho ručně obchodovat nemůže, šel by jen automat na účtu, a to je samostatné rozhodnutí Duye.

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/S30|S30]]
- **Témata:** [[Mapa/Pojmy/DAX|DAX]] · [[Mapa/Pojmy/FTMO a challenge|FTMO a challenge]] · [[Mapa/Pojmy/Paper trading|Paper trading]]
- **Zmiňuje:** [[docs/test-s31|Test S31: DAX a S30 na úplných datech, bez díry 2020–2023 (22. 12.…]] · [[docs/pravidla-rizika-s30|Pravidla rizika pro FTMO 2-Step Swing 100k (návrh, 22. 12. 2026)]] · [[docs/politika-challenge-s30|Politika velikosti sázky pro challenge: závěr (22. 12. 2026)]] · [[docs/audity/audit-s29-s30-2026-12-22|Nezávislý audit S29-GER40 a S30 (22. 12. 2026)]]
<!-- /souvisi -->
