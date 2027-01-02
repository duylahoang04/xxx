## Obžaloba S42

**Největší riziko:** celý test nemůže skončit úspěchem a jeho „slepá“ kritéria mohou vypadat jako potvrzení nápadu, který po nákladech nevydělá víc, než už víme.

Cesty jsou od `/home/user/xxx/`. „Prereg“ = `docs/strategie-s42-prereg.md`, „kód“ = `scripts/test_s42.py`.

### 1. Zdroj peněz: neprokázán
| Tvrzení | Číslo | Zdroj |
|---|---|---|
| Nucený účastník je doložen pro jinou hodinu | jen posledních 30 minut, ráno je ODHAD | prereg ř. 19–20 |
| „Chyba lidí“ po nákladech u nezávislého zopakování mizí (blog, nerecenzováno) | hrubě +0,131 R, čistě 0 | prereg ř. 23–24 |
| Na NQ před 2019 po nákladech prodělává | hrubě 0,88, FTMO −1,25, i levné futures −0,45 | `knihovna/neoverene/REGISTR.md` ř. 57 |

Kdo prodělává a proč nemůže přestat, návrh neříká.

### 2. Spustit? Celý ne. Nejvýš kritérium 1, a jen když z jeho úspěchu něco plyne
| Kritérium | Stav před spuštěním | Zdroj |
|---|---|---|
| 7 (DSR) | skoro jistě neprojde: máme 0,84, potřeba ~1,73 | prereg ř. 10, 15 |
| 6 (doplněk S14f) | pravděpodobně neprojde: 1,34 vs 1,28, p 0,38 | ř. 12 |
| 2, 4 | prakticky viděné: 0,84 proti 0,5; 0,40 proti 0,3 (čísla jsou ze základní verze, přísná se nepočítala) | ř. 10–11 |
| 3 | není slepé, viz níže | |
| 5 | není skutečný test, viz níže | |
| 1 | jediné nové | |

Kritéria musí projít všechna a autor sám dává < 1 % (ř. 57). Cena běhu je N +4 (ř. 41), tedy vyšší laťka pro další testy. Do paperu se podle pravidla z 22. 12. nedostane nic, co neprojde.

**Kritérium 3** regresuje výnos na pohyb dne. Pravidlo jde long i short, takže beta bude nejspíš malá a alfa se přiblíží prostému průměru, jehož t 2,4 už známe (ř. 10; ODHAD, betu nikdo nespočítal).

### 3. Kritérium 5 není poctivá zkouška
Náklady tvoří na 2010–2018 rozdíl 0,88 − (−1,25) = 2,13 Sharpe. Prereg říká, že index byl 5–10× níž (ř. 49). Po přepočtu tak zbude náklad asi 0,2–0,4 a čistý Sharpe **asi +0,45 až +0,65** (ODHAD, hrubé číslo je ze základní verze). Projde, i kdyby byl poměr jen asi 2,5×. Předpověď 55 % (ř. 57) tomu neodpovídá. Kritérium vzniklo po zhlédnutí −1,25 a mění hlavně znaménko kvůli jinému předpokladu o nákladech. Patří mezi informace.

### 4. Chyby v návrhu a kódu
1. **Kritérium 1 je hrubé** (kód ř. 96–98, `infop`). Může projít i u neobchodovatelného pravidla, což je přesně Krueger: informace t 2,1, po nákladech nula. Čisté Sharpe cizích trhů (ř. 94, 98) o ničem nerozhoduje.
2. **„Náhodný směr“ je 50/50** (ř. 68). Pokud pravidlo častěji kupuje v rostoucím trhu, drift se započte jako „informace“. Správné srovnání je náhodný směr se stejným podílem longů. Velikost zkreslení neznám, čekám malou (ODHAD).
3. **„Slepé“ trhy nejsou nezávislé.** Jsou to stejné dny jako u už viděného NQ. U S14 korelace NQ/ES byla 0,68 (`docs/test-s14b.md` ř. 13). Tři indexy nejsou tři důkazy.
4. **RTY má před 2019 jen od 7/2017** (`config/zony_dat.json`, rty_1m). „Do 2018“ je proti ES a YM skoro prázdné a společný průměr mění složení.
5. **Chybí odstranění zdvojených minut.** `test_s24.py` ř. 19 ho u YM a RTY má, `nacti()` v S42 (ř. 34–45) ne. Jestli v souborech duplicity jsou, jsem neověřil, data jsem neotevíral. Před zámkem doplnit.
6. **Klidné dny:** prereg chce |pohyb| < 1σ (ř. 54), kód bere |pohyb| < 0,5 A (ř. 105). Jen informace, ale text nesedí.
7. **Kontrola kódu je úzká** (ř. 125–129): jen rok 2019, jen hrubá základní verze. Přísná verze, náklady a kritéria se neověřují.

K zápisu: registr už má `otevreni es_1m IS` pro S42 s `commit: null` (`vysledky/registr_pokusu.jsonl` ř. 109). Podle kódu ř. 93 se tím data nenačetla, ale soudce by o tom měl vědět.

### Co uznávám
- Ve směru a vstupu jsem pohled do budoucnosti nenašel: signál je z minuty 9:34, vstup na 9:35 a A je posunuté o den (ř. 53, 59–60).
- Náklady v kódu (ř. 10–11) sedí s preregem.
- Pravidlo je cizí, neladěné, se 4 převzatými parametry.
- Na NQ od 2019 vydržela základní verze zpoždění (0,68) i odebrání 10 nejlepších dnů (0,64).

### Co by mě přesvědčilo
1. Spustit jen kritérium 1 a předem zapsat, co z výsledku plyne.
2. Úspěch = t ≥ 2 proti náhodnému směru se stejným podílem longů **a zároveň** čistý Sharpe ≥ 0,5 na průměru ES, YM, RTY od 2019.
3. Teprve potom paper na NQ se změřeným skluzem (teď 1 tick je ODHAD) a doložené zlepšení proti S14f s p < 0,10.

Bez bodu 1 navrhuji nespouštět nic.

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/S42|S42]]
- **Témata:** [[Mapa/Pojmy/Náklady a skluz|Náklady a skluz]] · [[Mapa/Pojmy/Nasdaq|Nasdaq]] · [[Mapa/Pojmy/SP500|SP500]]
- **Stejný soud:** [[runs/S42-soud/1-obhajce|S42-soud: 1-obhajce]] · [[runs/S42-soud/podklady|S42-soud: podklady]] · [[runs/S42-soud/verdikt|S42-soud: verdikt]]
- **Zmiňuje:** [[docs/strategie-s42-prereg|Předregistrace S42: ranní směr podle VWAP na NQ (pravidlo z účtu…]] · [[knihovna/neoverene/REGISTR|Registr neověřených zdrojů]] · [[docs/test-s14b|Test S14b: „pásmo šumu“ NQ + ES, velikost pro FTMO – NEPROŠLA (7 z…]]
<!-- /souvisi -->
