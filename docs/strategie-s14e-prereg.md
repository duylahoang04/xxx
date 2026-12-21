# S14e předregistrace: risk pravidla (překryv) na S14 (21. 12. 2026)

**Test pojistky, ne výhody.**

Zadal Duy 21. 12. 2026 1:24 („dej to do předregistrace se soudem a otestuj to“). Pravidla jsou z `docs/risk-management.md` v1,
sladěná s rešerší `knihovna/risk-management/0-souhrn.md` (PR 17). Postup: soud před testem → zámek commitem → test → audit → verdikt.
Strategie (vstupy, výstupy, posuvný stop), data, období (IS 2010–2018, OOS 2019–11/2025), náklady 1,5 ticku/stranu, vyřazení dnů rolu
a holdout (12/2025–11/2026, nenačítá se) **přesně jako S14 základ** (`scripts/test_s14d.py`, `beh(D)`). Velikost k na denní vol 0,40 % IS.

## Co je testováno: jedna pevná sada 3 pravidel (žádné ladění, hodnoty z rešerše)
- **R1 vlastní denní stop −1,5 %** účtu: když součet hotových obchodů dne + nejhorší bod otevřeného obchodu ≤ −1,5 %, obchod se zavře
  na −1,5 % mínus skluz 1 tick × expozice a do konce dne se neobchoduje. (Zdroj: pod-fondy, rešerše C; FTMO denní limit 3 %.)
- **R2 snížení rizika na ½** při propadu ≥ 3 % od maxima účtu; plné riziko až po návratu nad tuto hranici.
  (Grossman & Zhou 1993, Mathematical Finance, https://doi.org/10.1111/j.1467-9965.1993.tb00092.x)
- **R3 pauza** při ztrátě ≥ 5 % od startu účtu: do konce sledovaného okna se neobchoduje. (Rešerše C, pod-fondy.)
Volné parametry: 3 (−1,5 %, 3 %, 5 %). Efektivní N = 118 + 1 = **119** (jedna sada, jeden pokus).

## Zdroj peněz
Překryv nevytváří výhodu, jen mění, kolik z ní přežije. Zdroj zůstává S14 (intradenní momentum, nucení zajišťovatelé a pákové ETF;
Baltussen a kol. 2021). Riziko pravidla bez výhody nic nezachrání (rešerše, souhrn).

## Měření (OOS; IS pro kontrolu směru)
- **Challenge MC** (jako dosud: 100 000 cest, bloky 20 dnů, okno 252 dnů, cíl 10 % + 6 %, denní limit 3 %, max. ztráta 10 %):
  P(projití do 12 m), P(porušení limitu), P(pauza R3). R2 v cestě: v dnech pod hranicí se použije denní řada při ½ velikosti.
- **Financovaný účet MC** (12 měsíců, bez cíle, stejné limity): P(ztráta účtu), průměrný výnos, 5% kvantil výnosu.
- Historická řada OOS: Sharpe, max. propad, nejhorší den, počet dnů s R1, počet dnů pod −3 %.

## Kritéria (sada „prošla“, když platí všechna)
1. Financovaný účet: P(ztráta účtu za 12 m) klesne aspoň o 25 % relativně proti základu.
2. Challenge: P(porušení limitu do 12 m) klesne aspoň o 25 % relativně.
3. Challenge: P(projití do 12 m) neklesne o víc než 1 p. b.
4. OOS Sharpe s R1 neklesne o víc než 0,10; průměrný výnos financovaného účtu neklesne o víc než 20 % relativně.
5. Stejný směr kritérií 1–2 na IS a při 2× nákladech.

## Předpověď předem
R1 zasáhne zřídka (nejhorší den základu −1,79 %); R2 a R3 sníží porušení i projití. Čekám splnění 1–2 a možné selhání 3
(nižší riziko = pomalejší cíl). Pravidla nic nepřidají k Sharpe.

## Povinné úpravy ze soudu (`runs/S14e-soud/verdikt.md`, mají přednost)
1. Financovaný MC: k1 a k4 s R3 vypnutou (R1+R2); R3 hodnotí jen challenge (P(pauza), k3), ve financovaném jen výpis.
2. Kontrola reprodukce: projití OOS základu 3,0 % ± 0,3 p. b. a nejhorší den −1,79 %; jinak test bez výsledku.
3. k1 a k2 musí mít stejný směr i v OOS_1 a OOS_2.
4. Vypsat i absolutní rozdíly (p. b.) a počet dnů pod −3 % v historii. Má-li základ v OOS historii < 1 takový den → verdikt „doplnit důkaz“, ne „prošla“.
5. R1, R2, R3 každé zvlášť jen informativně.
6. Verdikt neříká nic o vhodnosti S14 pro FTMO.

**Holdout se neotevírá** (překryv nemění signál; holdout zůstává pro strategii). Výsledek do `docs/test-s14e.md`.
