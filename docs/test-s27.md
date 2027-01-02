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

## Dodatek: rok 12/2025–11/2026, jeden běh beze změny pravidel (22. 12. 2026)
Duy vybral „Ano, jednou a beze změny pravidel“. Čtení výsledku zamčeno předem v `docs/strategie-s27-rok2026-prereg.md` (ca7e262), kód `scripts/test_s27_rok2026.py`,
výsledky `vysledky/s27_rok2026.json`. Motor nejdřív zopakoval celou původní řadu 2019–11/2025 beze změny, druhý samostatný výpočet dal stejných 5 nocí i hrubý součet −0,78 %.

| V %, S14f při 1 % denní volatility | 12/25 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | Celkem | Sharpe |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| S14f | −0,6 | −7,7 | 1,4 | 4,6 | −0,6 | 0,1 | 4,4 | −0,1 | 2,0 | −0,2 | 5,9 | 3,9 | **13,1** | 1,06 |
| S27 | 0 | 0 | 0 | 0,3 | −0,6 | 0 | −1,5 | 0 | 0 | 0 | 0 | 0,9 | **−0,8** | −0,44 |
| Spolu | −0,6 | −7,7 | 1,4 | 4,9 | −1,2 | 0,1 | 2,9 | −0,1 | 2,0 | −0,2 | 5,9 | 4,8 | **12,3** | 0,98 |

- **Jen 5 nocí za rok** (3 ziskové). Podle předem daného bodu 4 (méně než 10 nocí) je to bez závěru. Zároveň platí i bod 2 (čistý výnos ≤ 0); body se překrývaly
  a prereg neřekl, který má přednost. Kód dal přednost bodu 4. Verdikt S27 zůstává NEPROŠLA.
- **Pro náš účel S27 nestačí bez ohledu na zisk:** záporná gamma byla jen 11 dní z 251 a v lednu, který S14f pokazil rok, ani jednou. Je to strategie pro krizové roky
  (76 nocí v roce 2022, 0 v roce 2024, 6 v roce 2025). Ztrátové měsíce S14f v klidném trhu opravit nemůže.
- Od 2019 do 11/2026: S14f 1,05, součet 1,16, ztrátových měsíců 34 místo 36 z 95. Celé to stojí na letech 2020 a 2022.
- Odhad „asi 20 nocí ročně“ byl průměr zkreslený rokem 2022.

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/S27|S27]]
- **Témata:** [[Mapa/Pojmy/Gamma a dealeři|Gamma a dealeři]]
- **Zmiňuje:** [[docs/strategie-s27-prereg|Předregistrace S27: obrat po dni s nízkou gammou dealerů (NQ), 22.…]] · [[docs/strategie-s27-rok2026-prereg|Předregistrace: S27 na roce 12/2025–11/2026, jeden běh beze změny…]]
- **Zmiňuje ji:** [[docs/navrh-s27-tlak-zajisteni|Návrh S27: „tlak zajištění“ (opční tok), 22. 12. 2026]] · [[docs/slepa-mista|Registr slepých míst]]
<!-- /souvisi -->
