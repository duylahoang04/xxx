# S13 v2 – Žalobce (Ďáblův advokát), 19. 12. 2026
Postoj: „optimalizovat S13 po neúspěchu v1“ je špatný nápad, dokud čísla neukážou opak. Čte se jen známá data < 2025-12-01.

## 1. Největší riziko
Nulový signál, který hledáme znovu. v1 měla čistý Sharpe 0,16 (alfa t 0,56, 1/7 kritérií). „Optimalizace“ po neúspěchu
= hledání parametrů, které z 0,16 udělají 0,4+ na stejných datech. Takový výsledek bude náhoda, ne zjištění.
Zbývá jen holdout 12/2025–11/2026 (~0,9 roku, SE Sharpe ≈ 1,0) – nic nepotvrdí a po otevření je spálený.

## 2. Útoky (tvrzení | číslo | zdroj)
1. Malý vzorek/náhoda | 3 795 dní = 15 let, SE čistého Sharpe ≈ 0,26 → v1 0,16 je 0,6 SE od nuly; hrubý SR 0,44 (vlastní výpočet nad scripts/test_s13_seance.py, známá data) | vysledky/s13_souhrn.json
2. Počet pokusů | N = 127 před S13; laťka náhody pro 1 pokus-ze-127 ≈ SR 0,66 (S12: DSR 0,02) a S13 je pokus 128. Každá další varianta ho zvedá | docs/strategie-s12-prereg.md (tabulka), docs/test-s12.md
3. Optimalizace na viděných datech | ES 2010–11/2025 je už „viděné“ v1; NQ viděné před S13 (nález 0,60 vznikl po prohlédnutí dat, N+1) | docs/test-s12.md (den vs. noc), docs/strategie-s13-prereg.md
4. Nález NQ 0,60 vs. ES 0,16 | stejný signál, silně korelované trhy, rozdíl 0,44 ≈ 1,7 SE = typický rozptyl při výběru nejlepšího z N, ne důkaz „specifické pro NQ“ (ODHAD korelace ES–NQ v seanci ~0,9, neměřeno) | docs/test-s13.md
5. Náklady | hrubě 2,0 bp/den, náklad 1,29 bp/den (|váha| průměr 0,80 × 1,6 bp) → náklad = 65 % hrubého zisku; 2× náklady → −0,13; skutečný náklad je ODHAD 1,6 bp, ne měřený | vlastní výpočet, vysledky/s13_souhrn.json
6. Režim | po 03/2023 SR 0,83 vs. 2020–25 0,13 vs. 2010–19 0,18 → efekt skáče mezi obdobími; „od 2023“ je výběr okna po pohledu na data | vysledky/s13_souhrn.json
7. Zveřejnění studie | NBER w33554 popisuje efekt jako noční/kalendářní; po zveřejnění zisk obvykle klesá (McLean–Pontiff, ODHAD 30–50 %). Naše replikace hrubě 0,89 platí pro CFD close→close, ne pro seanci | docs/test-s12.md, knihovna/karticky/nber-w33554-prevazovani.md
8. Zdroj zisku je jinde | v S12 80 % zisku „v seanci“ vyšlo z NQ 1m a 2010–19 noc hrubě 0,50 / seance 0,86 – seance není izolovaný efekt, je to rozklad už viděné řady | docs/test-s12.md
9. Pravidla FTMO | Futures: zákaz držení přes konec seance (obchodní den do 16:10 ET), max. 5 mini, EOD trailing DD 3–4 %; v1 FTMO MC 16,4 % vs. nula 13,7 % (+2,7 p. b., potřeba +10) | docs/ftmo-futures-pravidla.md, vysledky/s13_souhrn.json
10. Šance vs. náhoda | i při výhodě +10 p. b. by signál s pravým SR ~0,3 prošel challenge s ~15–20 % (ODHAD z MC v1: nula 13,7 %); z toho zaplacený měsíční poplatek ≈ očekávaná ztráta | vysledky/s13_souhrn.json

## 3. Jediný přijatelný design (jinak p-hacking)
a) Nic se neladí na ES 2010–11/2025. v1 se nepřepisuje; v2 = NOVÁ hypotéza s předem danou důvodovou ekonomikou, ne „vylepšení“.
b) Smí se měnit jen to, co mělo zdůvodnění PŘED pohledem na výnos: (i) okno vstup/výstup z mikrostruktury (např. pevné 3 varianty: 10–16, 9:30–16, 10–15:30 ET),
   (ii) velikost pozice (cílová vol – nemění znaménko). NESMÍ se ladit váhy S12, prahy 1,5 %, kalendář, okna 60 dní.
c) Max. 6 pokusů celkem (3 okna × ES/NQ; YM/RTY jen jako kontrola, ne výběr). Všech 6 se zapíše do tabulky N (127 → 133+). Vítěz podle IS (2010–19) VŠE, výběr se nesmí dívat na 2020+.
d) Walk-forward kotvený: IS 2010–2016 → výběr okna, OOS 2017–2019 a 2020–11/2025 bez změn; žádný parametr se po výběru nehýbe. Test výběru: PBO (CSCV, 16 bloků) ≤ 0,30 nad 6 variantami.
e) Laťky: čistý Sharpe OOS ≥ 0,5 (nižší laťku 0,4 v1 jsem neuznal jako bezpečnou), DSR ≥ 0,95 s N ≥ 133 → vyžaduje hrubý SR ≳ 1,0, což v1 (0,44) nedává; alfa t ≥ 2 nad long-only; 2× náklady ≥ 0,3; zpoždění o den > 0; bez nejlepšího měsíce ≥ 0,4;
   rok se ztrátou > 6 % = konec; náklad změřit z reálných spreadů/FTMO poplatků (ne ODHAD).
f) Replikace na nezávislém trhu NEBO čase: výběr na ES, potvrzení na NQ/YM bez ladění (stejné znaménko, SR ≥ 0,3 u ≥ 2 ze 3). Holdout otevřít jednou, až po a–f.
g) Zastavovací pravidlo: jedno neúspěšné v2 = S13 uzavřena, žádné v3.

## 4. Co uznávám
- v1 byla čistá: předregistrace, holdout nedotčen, výsledek přiznán (1/7). Žádné přelaďování se nestalo.
- Hrubý SR 0,44 a 2,0 bp/den jsou kladné ve všech obdobích (2010–19 0,50, 2020+ 0,37) → signál není nulový, jen neplatí po nákladech.
- Cena testu je malá (skript 3 s, 0 Kč) – smysl má jen jako levná kontrola, ne jako hledání.

## 5. Co by mě přesvědčilo
- Skutečný náklad ≤ 0,8 bp/den (např. MES, limit vstup) → čistý SR by byl ~0,3 i bez změny signálu, bez ladění.
- Potvrzení stejného znaménka na NQ/YM/RTY a v 2010–19 i 2020+ (dvě období ≥ 0,3 čistě).
- DSR ≥ 0,95 při N ≥ 133 a PBO ≤ 0,30.
- Doporučení: bez toho neotevírat limit na plný soud; jen jednorázový levný test 6 pokusů podle bodu 3, jinak S13 zavřít.

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/S13v2|S13v2]]
- **Témata:** [[Mapa/Pojmy/Nasdaq|Nasdaq]] · [[Mapa/Pojmy/SP500|SP500]] · [[Mapa/Pojmy/Deflated Sharpe|Deflated Sharpe]]
- **Stejný soud:** [[runs/S13v2/1-obhajce|S13v2: 1-obhajce]] · [[runs/S13v2/2-obhajce|S13v2: 2-obhajce]] · [[runs/S13v2/2-zalobce|S13v2: 2-zalobce]] · [[runs/S13v2/podklady|S13v2: podklady]] · [[runs/S13v2/verdikt|S13v2: verdikt]]
- **Zmiňuje:** [[docs/strategie-s12-prereg|S12 předregistrace (ZAMČENO po soudu 18. 12. 2026): převažování…]] · [[docs/test-s12|S12 výsledek (18. 12. 2026): převažování 60/40 na US500 CFD –…]] · [[docs/strategie-s13-prereg|S13 předregistrace (ZAMČENO 18. 12. 2026, bez soudu – Duy: šetřit…]] · [[docs/test-s13|S13 výsledek (18. 12. 2026): převažování jen během seance na ES –…]] · [[knihovna/karticky/nber-w33554-prevazovani|Harvey, Mazzoleni, Melone (2025/2026) – The Unintended Consequences…]] · [[docs/ftmo-futures-pravidla|FTMO Futures: pravidla důležitá pro S12 (ověřeno 18. 12. 2026,…]]
<!-- /souvisi -->
