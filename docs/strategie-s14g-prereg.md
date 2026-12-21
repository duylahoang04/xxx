# S14g předregistrace: walk-forward S14f – přelaďování po roce jen z minulých dat (21. 12. 2026)

Zadal Duy 21. 12. 2026 10:28: „trh se mění, žádná strategie nevydrží roky, musí se doladit podle toho, jak se trh hýbe; jaký by byl
výsledek 2020–2026 optimálně na základě starších dat“. Rok 12/2025–11/2026 zůstává zamčený (Duy 10:29). Postup: soud → zámek → test → audit.

## Co se testuje
Otázka: **pomáhá pravidelné přelaďování S14f na nedávných datech, nebo vydrží líp pevná pravidla?**
- Pravidla S14f beze změny (`scripts/test_s14f.py`), přelaďují se jen 2 parametry z malé mřížky (9 kombinací):
  - délka okna σ (dny): 7 / **14** / 28 (studie: 14),
  - šířka pásma (násobek σ): 0,75 / **1,0** / 1,25 (studie: 1,0).
- **Walk-forward:** na konci každého roku se vybere kombinace s nejvyšším čistým Sharpe za **poslední 3 roky** (klouzavé okno =
  „aktuálnost“) a ta se obchoduje celý další rok. První výběr z 2010-06–2012 → obchodované roky 2013–11/2025.
- Informace: rozšiřující se okno (vše od 2010) místo 3 let; podíl let, kdy výběr = studie (14, 1,0).
- Srovnání: **pevná S14f** (14, 1,0) na stejných dnech. Velikost, náklady (1,5 ticku/stranu), vyřazení rolů beze změny.

## Zdroj peněz
Stejný jako S14 (trend dne; nucený účastník nepotvrzen, `docs/test-s19.md`/`test-s14b.md`). Přelaďování zdroj nemění, jen testuje,
zda se „správná“ šířka pásma v čase mění s režimem trhu.

## Počet pokusů
Walk-forward je jeden postup = +1 → **N = 122**. Mřížka 9 kombinací je uvnitř postupu (výběr jen z minulých dat).

## Kritéria (rozhoduje období 2013–11/2025, 2020–11/2025 hlásit zvlášť pro Duye)
1. Čistý Sharpe walk-forward > pevná S14f; párový stacionární bootstrap (bloky 20) p < 0,10.
2. Stejný směr v 2013–2018 i 2019–11/2025.
3. 2× náklady: walk-forward > 0.
4. Informace: FTMO čas do projití s R1+R2 při 0,50 % denní vol (`scripts/cas_projiti_ftmo.py`) pro obě varianty.
Když 1–3 platí → přelaďování nahradí pevná pravidla v paperu. Když ne → pevná S14f zůstává (přelaďování by jen honilo šum).

## Předpověď předem
Přelaďování nepomůže (DeMiguel a kol. 2009: jednoduché pevné pravidlo poráží optimalizaci mimo vzorek); čekám Sharpe walk-forward
o 0–0,2 nižší než pevná S14f a výběr často skákající mezi kombinacemi.
