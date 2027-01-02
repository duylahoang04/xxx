# Politika velikosti sázky pro challenge: závěr (22. 12. 2026)
**Návrh:** fáze 1 1,25 %, fáze 2 1,00 % (dnes 0,75 %), poslední 2 % před cílem poloviční velikost, denní stop −2 % beze změny.
Proti dnešku: do roka s opakováním **50 → 57 %**, jedním pokusem 39 → 43 %. Bez výhody ale skoro stejně: 24 → 31 % a 15 → 18 %.
Zlepšení je tedy hlavně rychlost a méně zbytečných ztrát před cílem. Lepší využití výhody v tom není.

## Srovnání (30 000 cest na každý Sharpe a půlku dat, průměr 2010–18 a 2019–26, SE do 0,3 p. b.)
| Politika | 1 pokus 12 m | opak. 12 m | 1 pokus 18 m | opak. 18 m | pokusů 12 m | poplatky | opak. 12 m, Sharpe 0 |
|---|---|---|---|---|---|---|---|
| Dnešní 1,25 / 0,75 | 39,0 | 50,2 | 47,7 | 69,5 | 1,5 | 824 EUR | 24,2 |
| Konstanta 1,25 / 1,00 | 41,9 | 56,6 | 47,2 | 74,0 | 1,6 | 857 EUR | 29,4 |
| **Návrh (s brzdou)** | **42,9** | **57,3** | **48,6** | **75,4** | 1,6 | 850 EUR | 30,6 |
| Plné DP s hodinami, laděné na druhé půlce | 44,9 | 61,9 | 51,8 | 75,9 | 1,5 | 835 EUR | 35,2 |

Návrh podle Sharpe (opak. 12 m; v závorce dnešek): 0,5 → 49 % (41), 0,86 → 62 % (55), 1,1 → 71 % (64), 1,3 → 77 % (71).

## Co DP přidalo
- Proti nejlepší jednoduché konstantě málo. Brzda před cílem dá ~1 p. b., DP s hodinami dalších 0,5–5 p. b., ale podobně i při Sharpe 0 (1,5–5). Zrychluje, když dochází čas, který FTMO nevyžaduje. Nedoporučuji.
- Vyšší hodnota projití v kritériu tlačí DP na horní mez velikosti (1,5 % i 2 %): kupuje víc losů za 540 EUR. FTMO přitom mezi zakázanými praktikami jmenuje „overleveraging“ a „account rolling“.
- Zmenšování u podlahy −10 % se vyplatí jen tomu, kdo má jediný pokus. S opakováním ne.

## Proč je štěstí 12–13 % na 2019+ a 36–37 % na 2010–18 (dnešní plán, Sharpe 0)
1. **Stop dělá z nuly mínus.** Sharpe 0 je nastaven před denním stopem. V 2019+ dny, které sáhly na stop, bez něj končily v průměru na −1,25 sd, se stopem asi na −1,7 sd. Po stopu je tam Sharpe −0,48, v 2010–18 je 0,01. Po dorovnání na nulu 12 → 23 %.
2. **Ztráty a zisky se v 2019+ střídají.** Rozptyl 20denních součtů je jen 0,64 násobku nezávislých dnů (2010–18: 1,20). Bez výhody se pak k +10 % dostaneš zřídka. Po zamíchání dnů 23 → 35 %, v 2010–18 je to 31 %. Čistě náhodné normální dny dají 38 %.

Střídání má v obou půlkách opačné znaménko, takže se na něj nespoléhám. **Štěstí ber jako 31–38 % do roka s opakováním**, ne 13,5 %. Jedno projití proto výhodu dokazuje jen slabě (55 % proti ~35 %).

## Výhrady
- Sharpe je zadaný, ne změřený. Váhy směsi jsou ODHAD.
- Výběr na jedné půlce a test na druhé: obě ladění daly brzdu; velikost fáze 1 vyšla 1,0–1,5 % podle půlky a kritéria. 1,25 % je střed, ne přesné optimum. Závěrečná tabulka návrhu je proto na datech, ze kterých jsem tvar vybíral; čistě mimo vzorek je jen řádek DP.
- Při skutečné vol o 25 % nižší klesne návrh na 39 %. Paper má dnes 0,88 % místo 1,25 % (audit), tedy ještě méně. Opravit násobek na 1,43 a strop páky na 5,7.
- Skluz přes stop je z NQ 2010–2018 (plnění na extrému minuty), na CFD FTMO neměřený. Při 3× horším je denní porušení ~21 % u návrhu i dneška.
- Pauza 3 dny mezi fázemi, konec nákupu 3 měsíce před termínem a poplatek 540 EUR: první dvě ODHAD, třetí z `docs/challenge-do-roka.md`.

## Počty zkoušek
Velikost: 63 pravidel × 2 stopy, 64 konstant a 28 běhů DP, funded 150 + 18 nastavení. Vše se zadaným Sharpe; žádná nová varianta vstupů, N strategie se nemění.

## Soubory
`politika.py` (velikost, mc, mc_funded; teorie 31,25 %, mc 31,0 ± 0,5), `dp.py`, `01`–`12_*.py`, `04_funded_konst.csv`, `09_jednoducha.csv`, `10_srovnani.csv`, `pravidla.md`.
Metoda DP přes více modelů: [Su & Petrik, UAI 2023](https://proceedings.mlr.press/v216/su23a.html) (čten jen abstrakt).

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/S30|S30]]
- **Témata:** [[Mapa/Pojmy/Stop-loss|Stop-loss]] · [[Mapa/Pojmy/FTMO a challenge|FTMO a challenge]] · [[Mapa/Pojmy/Prop firmy|Prop firmy]]
- **Zmiňuje:** [[docs/challenge-do-roka|Jak projít FTMO 2-Step do roka s > 50 % (21. 12. 2026) – ODHAD,…]]
- **Zmiňuje ji:** [[docs/test-s30|Test S30: „Frankfurt + New York“, nový model s pravidly rizika (22.…]] · [[knihovna/vyzkum/2026-12-22-doplnek-oponent|Doplněk k S14f – téma OPONENT (útok + řešení mimo zajeté koleje) –…]]
<!-- /souvisi -->
