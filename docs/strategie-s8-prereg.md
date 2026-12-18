# S8 „Vítěz S6 beze změny na Nasdaqu 2010–2026“, předregistrace

Sepsáno 17. 12. 2026 ve 22:30 (Praha), **před testem**. Po výsledcích se pravidla nemění.

## Proč (z diagnózy `docs/diagnoza-backtestu.md`)
- S6 (MA50 long+short, stop 2×ATR20) je jediná strategie s kladným výsledkem po nákladech na BTC i ETH, ale měla jen
  ~3 roky čistých dat a dva silně korelované trhy. Chyba rozsahu Sharpe za 3 roky je ±0,6, takže nic nepotvrdila ani nevyvrátila.
- NQ 1m 2010–11/2026 (Databento) jsme **ještě na nic nepoužili**. Pravidla S6 přeneseme **beze změny jediného čísla**.
  Je to čistý test mimo vzorek na 16 letech a na trhu, který FTMO nabízí (US100).
- Je to **1 nový pokus** (žádný výběr variant, žádné ladění).

## Pravidla (převzatá z S6, mění se jen to, co trh vynucuje)
- Data: `data/nq_1m_adj.parquet` (NQ.c.0, poměrově zpětně upravené rolování), `c_raw` = skutečná cena pro ticky.
- Den = obchodní seance CME: od 18:00 do 17:00 New York (18:00 NY ≈ 00:00 Praha, tedy stejný den jako počítá denní ztrátu FTMO). Jen po–pá.
- Signál MA50: long, když close seance > SMA50; výstup, když close < SMA50. Short zrcadlově. Opačný signál = výstup a hned vstup opačně.
  Po stopu znovu vstup, pokud stav stále platí. Signál na close seance, obchod na první minutě další seance.
- Stop: vstup ± 2 × ATR(20) seancí do předchozí seance, pevný, kontrola na minutách.
- Velikost: notional = equity × riziko / vzdálenost stopu, max 2× equity. Riziko 1 %, po ztrátě 0,5 %, po zisku zpět 1 %,
  po 2 ztrátách po sobě ten den nic nového.
- Náklady (ODHAD, specifikace FTMO US100 není ověřená):
  - každá strana 1,5 ticku NQ (0,375 bodu) na skutečné ceně, u stopu navíc 2 ticky,
  - financování CFD 2,5 % ročně z notional za každou seanci v pozici (1/252), long i short (ODHAD přirážky FTMO ke swapu;
    futures řada už obsahuje úrok, takže přirážka je to, co CFD stojí navíc).
  - Pro informaci i varianta bez přirážky (futures). O verdiktu rozhoduje varianta s přirážkou.

## Hodnocení (vše předem)
- Celé období 2010-08 až 2026-11 je mimo vzorek. Pro stabilitu i poloviny 2010–2017 a 2018–2026.
- Benchmark pro informaci: držení NQ (buy and hold) se stejnou průměrnou pákou.
- Permutace: 1 000 kruhových posunů signálu o náhodný počet seancí (60 až n−60).
- Deflovaný Sharpe: N = 102 (S7 způsob: efektivní N rodiny + 100 za předchozí korelované pokusy), rozptyl Sharpe z 9 IS výsledků S6.
- Monte Carlo FTMO 2-Step: 100 000 cest, blokový bootstrap 20 seancí z celého období. Fáze 1 +10 %, fáze 2 +5 %, denní ztráta
  5 % z počátečního zůstatku podle vnitrodenní equity, max. ztráta 10 % statická, min. 4 obchodní dny.
  Okna: 126 seancí na obě fáze (≈ 6 měsíců, Duyův časový rámec) a 1 260 (≈ neomezeně). Úrovně rizika 0,5 / 1 / 1,5 / 2 / 3 %
  (jen velikost, ne signál). Ke každé úrovni strategie bez výhody (denní výnosy posunuté o −průměr).

## Kritéria úspěchu (S8 projde jen při splnění všech)
1. Sharpe celé období ≥ 0,5 (s přirážkou).
2. Sharpe > 0 v obou polovinách.
3. Max DD účtu ≤ 8 % při riziku 1 %.
4. Permutační p < 0,05.
5. Deflovaný Sharpe ≥ 0,9.
6. Nejlepší úroveň rizika: projití FTMO 2-Step do 126 seancí ≥ 40 % a o ≥ 15 p. b. víc než bez výhody.

Když S8 neprojde, denní trend na jednom trhu končí a další krok je šíře (víc nezávislých trhů) nebo jiný zdroj výhody.
