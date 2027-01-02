# Obhajoba S11 (momentum poslední půlhodiny NQ) – 1. kolo

## 1. Nejsilnější argument
Je to jediný kandidát z projektu s recenzovaným efektem, který na NQ vychází nejsilněji (β 6,36, t 7,97), drží se v obou půlstoletích vzorku, má ekonomický mechanismus (hedging dealerů, ne „informace“) a předregistrace přidává jen 1 pokus s 0 laděnými parametry.

## 2. Argumenty
| Tvrzení | Číslo | Zdroj |
|---|---|---|
| Efekt je největší právě na NQ | β 6,36, t 7,97, R² OOS 3,76 % (akcie celkem 2,88 %) | baltussen-2021.md ř. 15–16 |
| Není to jedno období | akcie β 5,96 (1974–1999) a 3,98 (2000–2020) | baltussen-2021.md ř. 19 |
| Má mechanismus, který nezmizí po zveřejnění hned: dealerské zajišťování | NGE<0: β 6,63, t 4,78; následný obrat ceny −29 (t −3,16) potvrzuje hedging | baltussen-2021.md ř. 16–18 |
| Nezávislá replikace jiným týmem na SPY | Sharpe 1,08, úspěšnost 54 %, po spreadu 4,5 % p. a. zůstává kladných | v2H-intraday-momentum.md ř. 5 |
| Jeden obchod denně, intraday (15:30–15:59), bez víkendového rizika: dobře sedí na FTMO Swing, nemá noční gapy | pravidla vstup/výstup | strategie-s11-prereg.md ř. 12–14 |
| Náklady jsou u 30minutového držení proti gapovým/ORB nápadům malé: pevných 3 ticků na obchod vs. výnos celé půlhodiny. Rozdíl proti S10, kde náklady (~0,05 R) sežraly hrubých +0,025 R | S10 nákl. 1,5 ticku/strana, stejné jako S11 | test-s10.md ř. 33; prereg ř. 15 |
| Zpřísnění proti S10: permutace znamének, bootstrap CI, 2× náklady, zpoždění 15:31 a 15:35, FTMO MC ≥ 10 p. b. | 6 kritérií, všechna musí platit | prereg ř. 18–21 |
| Poučení z chyb je zapracováno: nejdřív hrubý výnos vs. náklady, holdout zamčený, pátky vyřazeny kvůli pravidlu FTMO | | chyby.md ř. 8; prereg ř. 8–9 |
| Pokus je levný: 1 varianta; deflated Sharpe s N ≈ 107 se počítá jako diagnostika | | prereg ř. 21; v7-poznatky ř. 56 |

Poctivé shrnutí šance: velikost pozice cílí na 1 % denní směrodatné odchylky (prereg ř. 14), takže při Sharpe ≥ 0,5 (kritérium 3) je roční zhruba 8 % ODHAD. Na 10 % za 126 seancí to bez Sharpe ~1 nestačí, proto je kritérium 6 (≥ 10 p. b. nad nulou) správně přísné a nechává rozhodnout simulaci, ne mě.

## 3. Co uznávám
- Baltussen **nepočítá náklady** a sám píše, že strategie „nemusí být využitelná po nákladech“ (ř. 24). Sharpe 1,73 je hrubé číslo za všech 62 trhů (akcie), ne NQ po nákladech. Reálný čistý Sharpe je ODHAD, v repu ho nemám.
- Naše „OOS“ 2019–2025 se **překrývá s daty studie** (do 5/2020). Není to pravý out-of-sample; skutečně nová jsou jen data po 5/2020 a zamčený holdout.
- Pravidlo vynechává **gamma filtr**, který je v paperu jádrem (NGE ≥ 0: β 0,82, t 1,03, R² 0,05 %, ř. 16). Bez filtru obchoduju i dny, kdy efekt neexistuje, a signál se ředí zhruba na polovinu dnů ODHAD.
- Pátky vyřazeny, v paperu jsou (odchylka od replikace, jde jen o diagnostiku).
- Silnější efekt bývá ve vysoké volatilitě (Gao: R² 3,3 % vs 0,6 %), což je i režim s vyšším skluzem; 1,5 ticku může být optimistické.
- Efekt byl po 2018 zveřejněn, slábnutí je reálné riziko. Číslo karty u tab. 4–12 je v kartě označeno „OVĚŘIT v PDF“ (ř. 3).

## 4. Co by mě přesvědčilo, že nápad je špatný (měřitelné)
1. IS čistý průměr ≤ 0 nebo t < 2 (selhala replikace na NQ s našimi daty a náklady).
2. OOS čistý průměr ≤ 0, nebo t < 2, nebo bootstrap CI zasahuje pod 0.
3. Při 2× nákladech Sharpe ≤ 0 (výhoda je menší než nejistota nákladů).
4. Permutace znamének p ≥ 0,05 (signál nepřidá nic proti náhodě – jako u S10, p 0,53).
5. Průměr po zpoždění 15:31 nebo 15:35 ≤ 0 (výhoda je jen v nedosažitelném fillu).
6. FTMO MC méně než +10 p. b. nad nulovou výhodou.
7. Čistý výnos po 2019 výrazně pod IS (slábnutí po zveřejnění) – to by mě přesvědčilo, že je to uzavřená anomálie.

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/S11|S11]]
- **Témata:** [[Mapa/Pojmy/Holdout|Holdout]] · [[Mapa/Pojmy/Permutační test|Permutační test]] · [[Mapa/Pojmy/Gamma a dealeři|Gamma a dealeři]]
- **Stejný soud:** [[runs/S11-navrh/1-zalobce|S11-navrh: 1-zalobce]] · [[runs/S11-navrh/2-obhajce|S11-navrh: 2-obhajce]] · [[runs/S11-navrh/2-zalobce|S11-navrh: 2-zalobce]] · [[runs/S11-navrh/podklady|S11-navrh: podklady]] · [[runs/S11-navrh/verdikt|S11-navrh: verdikt]]
- **Zmiňuje:** [[knihovna/karticky/baltussen-2021|Baltussen, Da, Lammers, Martens (2021) – Hedging Demand and Market…]] · [[knihovna/karticky/v2H-intraday-momentum|Vlna 2 – H: Intraday momentum a reverze (4 studie + 1 abstrakt)]] · [[docs/strategie-s11-prereg|S11 předregistrace (ZAMČENO po soudu 18. 12. 2026): momentum…]] · [[docs/test-s10|Test S10: ORB + velký noční gap na NQ – NEPROŠLA (2 ze 6 kritérií)]] · [[journal/chyby|Deník chyb]]
<!-- /souvisi -->
