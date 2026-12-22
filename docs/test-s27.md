# Test S27: obrat po dni se zápornou gammou dealerů (NQ), 22. 12. 2026

**Verdikt: NEPROŠLA, 6 z 8 kritérií.** Zatím nejslibnější druhý zdroj zisku vedle S14f, ale stojí na málo nocích a laťku náhody nepřekonala.
Předregistrace `docs/strategie-s27-prereg.md` (zámek 9565671), soud `runs/S27-soud/` (1 kolo), kód `scripts/test_s27.py`,
testy na umělých datech `tests/test_s27_motor.py`, výsledky `vysledky/s27_vysledky.json`. Test běžel jednou.

| Kritérium | Výsledek | |
|---|---|---|
| 1. OOS Sharpe ≥ 0,5 a obě poloviny > 0 | **0,88** (1,26 / 0,22) | ano |
| 2. IS 2012–2018 Sharpe > 0 | 0,21 | ano |
| 3. OOS při 2× nákladech ≥ 0,3 | 0,83 | ano |
| 4. Gamma přidává proti stejnému pravidlu bez ní | alfa t 1,93, OOS kladná | ano |
| 5. Mechanismus | sklon −0,27 při záporné gammě, −0,03 při kladné, p 0,007; OOS −0,31 / −0,03 | ano |
| 6. Doplněk S14f | korelace 0,12, součet 1,18 vs samotná S14f 1,05 | ano |
| 7. FTMO | šance do roka 54,8 vs 53,0 %, ale porušení na cestu 1,98 vs 1,78; nejhorší noc −2,29 % | **ne** |
| 8. DSR ≥ 0,95 (N 134) | 0,34; laťka náhody Sharpe 1,02 | **ne** |

## Proč tomu ještě nevěřit
- **Málo událostí:** 140 nocí v OOS, ale jen asi 30 oddělených epizod (mezera > 10 dní). Po epizodách t 1,7.
- **Pár nocí nese zisk:** bez 5 nejlepších nocí zbude polovina zisku, bez 10 nejlepších šestina.
- **Krize:** bez období 20. 2. – 30. 4. 2020 klesne hrubý Sharpe z 1,01 na 0,66, od roku 2023 je jen 0,29. V letech 2017 a 2024 nebyl žádný obchod.
- **Data:** historie GEX se zpětně opravuje. Se signálem o další den starším je Sharpe 0,64.

Tyhle kontroly jsou jen popis hotového výsledku (nezávislý druhý kód: 147 nocí, hrubý Sharpe 1,01 místo 0,93; liší se vyřazením zkrácených seancí a kalendářem).
Nic se podle nich neladí.

## Co jsme se naučili
Obrat není obecný: při kladné gammě skoro není, při záporné ano. Sedí to na model zajišťování a vysvětluje to, proč starší
kontrola „obrat po −2σ“ bez gammy po roce 2020 zmizela. Je to hypotéza, ne důkaz.

## Konec podle předregistrace
Žádné varianty (práh, držení, filtr). Do paperu ani provozu nesmí. Potvrdit by ji mohla jen nová data, a těch přibývá asi 20 nocí ročně.
