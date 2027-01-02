# Verdikt soudce – S11 návrh (momentum poslední půlhodiny NQ)

**Verdikt: `upravit a pak testovat`**, jistota 80 %. Nápad má recenzovaný základ, ale předregistrace v současném znění by mohla „projít“ i se Sharpe 0,5. Podle měřítka projektu (potřeba ~1,0 po nákladech) to nestačí.

## Body
| Bod | Vítěz | Ověřené číslo | Soubor |
|---|---|---|---|
| NQ je nejsilnější trh | obhájce | β 6,36, t 7,97 (tab. 2, čteno doslova) | baltussen-2021.md ř. 15 |
| „Nezávislá replikace SPY, Sharpe 1,08“ | žalobce | jiný signál (1. půlhodina, Gao) | v2H ř. 5 |
| Efekt slábne | žalobce | β akcií 5,96 → 3,98 (−33 %); tab. 5 je na ř. 20, ne 19 | baltussen-2021.md ř. 20 |
| Gamma filtr jako povinnost | obhájce | β NQ je bezpodmínečné; data gammy zdarma nemáme | ř. 15–16; pravidlo 0 Kč |
| Ředění efektu bez filtru | žalobce (jen jako riziko) | NGE≥0: β 0,82, t 1,03; tab. 7 „OVĚŘIT v PDF“ | ř. 3, 16 |
| Překryv OOS se studií | žalobce (obhájce uznal) | 17 z 83 měsíců | ř. 7; prereg ř. 9 |
| Sharpe bez pátků | žalobce | √(252/201,6) = 1,12 | prereg ř. 8 |
| MAE v MC | žalobce | S10 MAE používal | test_s10_orb_gap.py ř. 186 |
| Tvrdý strop 3 % na obchod | obhájce | pásmo 3σ v ~1 700 obchodech nastane | – |
| Kritérium zpoždění je slabé | žalobce | S10 ho splnila (+0,031/+0,060 R) a stejně neprošla | test-s10.md ř. 24 |
| DSR jen jako diagnostika | žalobce | „počítat všechny pokusy“ | v7 ř. 56 |
| **Nový nález soudce** | – | od 17/12/26 může platit denní limit **3 %**; zadávání jen ručně | nasdaq-prop-a-data.md ř. 10, 12 |

## Povinné úpravy před zamčením
1. **Definice:** výnos v bp ceny i v % equity. σ z 60 předchozích platných dnů bez dne obchodu. Den bez minut 15:29, 15:30 nebo 15:59 se vyřadí. Sharpe s pátky a vyřazenými dny jako nulovými dny, √252.
2. **OOS rozdělit:** A = 2019-01..2020-05, B = 2020-06..2025-11. Kritérium: B čistý průměr > 0 a t ≥ 2. Obě poloviny B mají průměr > 0. Celé OOS bez 3/2020 má t ≥ 2.
3. **Kritérium 3:** OOS Sharpe (s nulovými dny) **≥ 1,0** po základních nákladech a > 0 při 2× nákladech.
4. **Náklady:** uvést hrubý průměr v bp a break-even náklad. Hrubý průměr ≥ 2× základní náklad (ODHAD prahu). Zátěž CFD = +3 ticky na výstupu a s ní OOS čistý průměr > 0.
5. **Slábnutí:** hrubý průměr v B ≥ 50 % hrubého průměru IS (ODHAD prahu).
6. **Zpoždění:** vstup 15:31 i 15:35 má OOS čistý průměr > 0 a t ≥ 1. Výstup 15:58 i 16:00 má průměr > 0. Vstup zadává Duy ručně, proto je 15:35 realistický případ.
7. **FTMO MC:** minutové MAE jako v S10. Kritérium ≥ +10 p. b. nad nulou při denním limitu 5 %. Stejné spočítat při 3 %. Pokud se ověří, že pro nás platí 3 %, rozhoduje výsledek při 3 %. Uvést nejhorší obchod a 99. percentil MAE v % účtu (bez tvrdého stropu).
8. **DSR** s N = 107 jako kritérium: ≥ 0,95. Počítadlo zapsat do POSTUP.md.
9. **Holdout** otevřít jednou, jen když projdou všechna kritéria. Podmínka: čistý průměr > 0. Při nesplnění se S11 zamítá, nic se nepřelaďuje.
10. **Jen diagnostika (nevybírá se):** ES, „vždy long“, β IS v pásmu 6,36 ± 1,6, gamma proxy.
11. **Před zamčením ověřit:** tab. 5 a 7 v PDF a to, že vstup v 15:30 nespadá pod zákaz „gap trading ≤ 2 h před zavřením“.

## Pro Duye
Nápad stojí na kvalitní studii, ale ta nepočítala poplatky a efekt postupně slábne. Test pustíme až po zpřísnění: musí vydělávat i na úplně nových datech po roce 2020 a i při Vašem ručním vstupu o pár minut později. Pozor, nová pravidla FTMO mohou snížit denní limit na 3 %, a to ověříme dřív, než cokoli koupíte.

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/S11|S11]]
- **Témata:** [[Mapa/Pojmy/Náklady a skluz|Náklady a skluz]] · [[Mapa/Pojmy/Nasdaq|Nasdaq]] · [[Mapa/Pojmy/Holdout|Holdout]]
- **Stejný soud:** [[runs/S11-navrh/1-obhajce|S11-navrh: 1-obhajce]] · [[runs/S11-navrh/1-zalobce|S11-navrh: 1-zalobce]] · [[runs/S11-navrh/2-obhajce|S11-navrh: 2-obhajce]] · [[runs/S11-navrh/2-zalobce|S11-navrh: 2-zalobce]] · [[runs/S11-navrh/podklady|S11-navrh: podklady]]
- **Zmiňuje:** [[knihovna/karticky/baltussen-2021|Baltussen, Da, Lammers, Martens (2021) – Hedging Demand and Market…]] · [[docs/test-s10|Test S10: ORB + velký noční gap na NQ – NEPROŠLA (2 ze 6 kritérií)]] · [[docs/nasdaq-prop-a-data|Nasdaq: prop firmy a data (rešerše 2026-12-17)]] · [[docs/POSTUP|Postup: co jsme udělali a jak jsme k tomu došli]]
<!-- /souvisi -->
