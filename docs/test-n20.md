# N20 podrobně: test 15 strategií „Vader“ (23. 12. 2026)

**Výsledek: 0 z 15 prošlo.** Plán a laťka zamčené před výpočtem zisku (`docs/test-n20-prereg.md`, commit 3d35a2f), jeden běh.
Kód `scripts/test_n20.py`, čísla `vysledky/n20_vsech.json`, denní výsledky `vysledky/n20_dny.csv`. Stránka s grafy: https://claude.ai/artifact/58yqEvGmjkoEL22Z1B6HJc (soukromá, vidí ji jen Duy).

| Strategie | Obchodů on / my | Úspěšnost on / my | PF on / my | Nejlepší PF ze všech nastavení | Let v zisku od 2020 | Sharpe 2010–19 | Sharpe 2020–26 | Přidá k S14f (do 2019 / od 2020) | FTMO do roka (jen štěstí) | Laťka |
|---|---|---|---|---|---|---|---|---|---|---|
| Eclipse | 1230 / 1251 | 37 % / 37 % | 1,39 / **1,24** | 1,35 | 7 ze 7 | 0,88 | 0,95 | 0,18 / 0,09 | 58 % (23 %) | 3/5 |
| Havoc | 725 / 726 | – / 32 % | 1,70 / **1,34** | 1,71 | 6 ze 7 | 0,59 | 0,98 | 0,01 / 0,13 | 63 % (29 %) | 2/5 |
| Blackout | 3585 / 3545 | 67 % / 67 % | 1,36 / **1,18** | 1,33 | 7 ze 7 | 0,29 | 1,27 | −0,21 / 0,23 | 74 % (25 %) | 1/5 |
| Tyrant X | 984 / 947 | 57 % / 57 % | 1,30 / **1,20** | 1,33 | 6 ze 7 | 0,38 | 0,65 | −0,14 / −0,11 | 45 % (22 %) | 1/5 |
| Revenant | 1774 / 1693 | 51 % / 51 % | 1,20 / **1,10** | 1,40 | 5 ze 7 | 0,24 | 0,49 | −0,22 / −0,20 | 45 % (28 %) | 0/5 |
| Reaper | 1567 / 1615 | 46 % / 46 % | 1,52 / **1,06** | 1,15 | 4 ze 7 | 0,18 | 0,27 | −0,21 / −0,29 | 39 % (31 %) | 0/5 |
| Bastion | 1411 / 1413 | 70 % / 69 % | 1,13 / **1,05** | 1,20 | 4 ze 7 | −0,42 | 0,12 | −0,57 / −0,35 | 32 % (27 %) | 0/5 |
| Tyrant | 1720 / 1648 | 55 % / 53 % | 1,17 / **1,03** | 1,16 | 5 ze 7 | −0,83 | 0,07 | −0,82 / −0,43 | 25 % (23 %) | 0/5 |
| Sovereign | 1343 / 1410 | 52 % / 52 % | 1,63 / **1,04** | 1,51 | 5 ze 6 | −0,84 | 0,07 | −0,82 / −0,29 | 45 % (42 %) | 0/5 |
| Wraith X | 1841 / 1811 | 85 % / 85 % | 1,02 / **1,04** | 1,14 | 5 ze 7 | −0,68 | −0,04 | −0,75 / −0,44 | 28 % (29 %) | 0/5 |
| Vanguard | 2526 / 2728 | 79 % / 79 % | 1,03 / **0,96** | 1,04 | 3 ze 7 | −0,93 | −0,60 | −0,87 / −0,82 | 15 % (34 %) | 0/5 |
| Specter | 2590 / 2604 | 83 % / 83 % | 1,13 / **0,90** | 1,14 | 2 ze 7 | −1,27 | −1,06 | −1,11 / −1,11 | 6 % (35 %) | 0/5 |
| Legion | 11328 / 10806 | 57 % / 57 % | 1,54 / **0,94** | 1,11 | 3 ze 7 | −1,44 | −1,34 | −1,22 / −1,30 | 9 % (39 %) | 0/5 |
| Wraith | 2622 / 2630 | 85 % / 84 % | 0,97 / **0,88** | 1,13 | 1 ze 7 | −0,85 | −1,63 | −0,81 / −1,50 | 2 % (35 %) | 0/5 |
| Onslaught | 940 / 929 | 83 % / 83 % | – / **0,77** | 1,29 | 2 ze 7 | −1,28 | −1,71 | −1,10 / −1,56 | 0 % (26 %) | 0/5 |
| **S14f** | | | | | 7 ze 7 | 0,89 | 1,23 | | 65 % (14 %) | |

PF, roky v zisku a úspěšnost s jeho nákladem 1,18 bodu; Sharpe a FTMO s nákladem 1,95 bodu (do roku 2019 0,7 bp z ceny). Sovereign od 2021, Reaper od 7/2020 (jako u autora). FTMO = obě fáze 2-Step, denní vol 1,25 / 0,75 %, stop −2 %, opakované pokusy.

## Co z toho plyne
1. **Vlajkové strategie nejdou zopakovat.** Legion, Sovereign a Reaper dělají asi 430 z jeho 608 tis. USD. S pravidly, která popisuje, jim vychází PF 0,94–1,06 proti jeho 1,52–1,63 a ani nejlepší nastavení z celé mřížky na jeho čísla nedosáhne (1,11 / 1,51 / 1,15). Proč, nevíme: buď je ve videu neřekl celé, nebo má test příznivější (ODHAD).
2. **Blackout, Havoc a Eclipse od roku 2020 vydělávají** (Sharpe 0,95–1,27), nejlepší nastavení se jeho číslům blíží. Zdroj zisku je stejný jako u S14f (korelace 0,33–0,47).
3. **Eclipse došel nejdál (3 z 5).** Je to v podstatě S14f jen na long. Přidá +0,18 / +0,09, p = 0,14, deflated Sharpe 0,48. Nestačí.
4. **Blackout vypadá od roku 2020 líp než S14f** (FTMO 74 proti 65 %), v letech 2010–2019 hůř (Sharpe 0,29 proti 0,89, FTMO 51 proti 61 %). Pravidla známe právě proto, že v letech 2020–2026 vyšla.
5. **Spojení nepomáhá:** „Blackout + Legion“ Sharpe −0,05, jeho 7 nejlepších 0,15, všech 15 −0,21 (2020–2026, stejná volatilita).
6. **Skalpy s úspěšností 79–85 %** (Onslaught, Specter, Vanguard, Wraith, Wraith X) po nákladech prodělávají nebo jsou na nule.

## Dodatek po testu (jen popis, nic nemění)
Když se vstup účtuje na hraně rozpětí, ačkoli se čeká na závěr svíčky, vyskočí PF: Legion 0,94 → 2,26, Reaper 1,06 → 1,30, Havoc 1,34 → 2,05, Bastion 1,05 → 2,07, Blackout 1,18 → 4,26. U Sovereignu se nezmění. Ukazuje to jen citlivost průlomů na vstupní cenu. Není to důkaz, že tu chybu autor má.

## Výhrady
- Je to rekonstrukce podle otisku (počet obchodů, úspěšnost, podíl longů), ne jeho kód. U Havocu známe jen počet obchodů.
- Zkouška dopředu 8–11/2026: Blackout 190 obchodů, PF 1,26 (on 271, ~1,5); Havoc 1,05 (~1,9); Eclipse 1,23 (1,37); Revenant 1,01 (1,52); Sovereign 0,94 (1,14); Legion 9–11/2026 1,00 (1,21).
- Data NQ jsou viděná a S14f na nich vznikla, srovnání jí proto mírně přeje.
- Netestováno 7: Dominion (kniha příkazů), Nemesis (Wraith bez čísel), Nightfall, Shadow, Phantom, Phantom X, Obsidian (žádné pravidlo).
- N 358 → 373. Kdyby se s některou pokračovalo, přičíst všech 17 240 nastavení.

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/N20|N20]]
- **Témata:** [[Mapa/Pojmy/FTMO a challenge|FTMO a challenge]] · [[Mapa/Pojmy/Náklady a skluz|Náklady a skluz]]
- **Zmiňuje:** [[docs/test-n20-prereg|N20 podrobně: předregistrace testu všech strategií „Vader“ (23. 12.…]]
- **Zmiňuje ji:** [[docs/test-tym-prereg|Tým: S14f a modely, které po roce 2020 vydělávají. Předregistrace…]] · [[knihovna/neoverene/REGISTR|Registr neověřených zdrojů]]
<!-- /souvisi -->
