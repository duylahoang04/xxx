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
Na druhé straně nejspíš obchodníci, kteří v den silného pohybu reagují pozdě nebo jdou proti trendu (ODHAD). Proč nemohou přestat,
nevíme → typ **chyba lidí**, počítat se slábnutím po zveřejnění (McLean & Pontiff 2016: −58 %; S14f 1,33 → 0,99 po 2024, jen 358 dní).
Přelaďování zdroj nemění, jen testuje, zda se „správná“ šířka pásma v čase mění s režimem trhu.

## Počet pokusů
Walk-forward je jeden postup = +1 → **N = 122**. Uvnitř: 9 kombinací × 13 výběrů (rozšiřující okno jen informace, nerozhoduje).
DSR hlásit s N = 122 i N = 130 (ODHAD horní meze).

## Kritéria (rozhoduje období 2013–11/2025, 2020–11/2025 hlásit zvlášť pro Duye)
Pozor: pevná S14f období 2019+ už viděla (audit-s14-vs-studie.md) → 2019+ je pro ni doplněk, ne čisté OOS.
1. Sharpe walk-forward − pevná ≥ **+0,10** a párový stacionární bootstrap (bloky 20) p < 0,10.
2. Rozdíl ≥ **+0,05** v 2013–2018 i v 2019–11/2025.
3. 2× náklady: walk-forward Sharpe ≥ **0,5** a ne horší než pevná při 2× nákladech.
3b. **Náhodná kontrola:** 1 000 běhů s náhodnou kombinací z mřížky každý rok; walk-forward > 90. percentil.
3c. Výběr se změní ve > 50 % let → verdikt „šum“ (hlásit počet změn).
4. Informace: FTMO čas do projití s R1+R2 při 0,50 % denní vol (`scripts/cas_projiti_ftmo.py`) pro obě varianty.
Když 1–3c platí → přelaďování nahradí pevná pravidla v paperu. Když ne → pevná S14f zůstává (přelaďování by jen honilo šum).

## Předpověď předem
Přelaďování nepomůže (DeMiguel a kol. 2009: jednoduché pevné pravidlo poráží optimalizaci mimo vzorek); čekám Sharpe walk-forward
o 0–0,2 nižší než pevná S14f a výběr často skákající mezi kombinacemi.


Soud před testem: `runs/S14g-soud/` (verdikt: upravit a testovat, 5 povinných úprav zapracováno).
