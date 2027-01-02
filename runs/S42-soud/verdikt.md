## Verdikt S42: `zamítnout`, cesta (c) nespouštět. Jistota 80 %

Druhé kolo nechci, rozhodnutí by nezměnilo. Nic jsem nespouštěl, data jsem neotevřel.

**Proč ne ani (b):**
1. **Zdroj peněz chybí.** `CLAUDE.md` říká „bez odpovědi netestovat“. Nucený účastník je doložen jen pro posledních 30 minut dne. Obhájce přiznává, že neumí doložit, proč protistrana nemůže přestat.
2. **Výsledek by nic nezměnil.** I po úspěchu na ES, YM a RTY zůstávají dvě překážky:
   - **Kritérium 7:** potřeba ~1,73, viděno 0,84. Podlaha laťky je při N = 304 asi 1,00 (můj výpočet ze `strazce_dat.py`), takže 0,84 nestačí ani s delšími daty.
   - **Kritérium 6:** p < 0,10 chce zlepšení asi o 0,25 Sharpe, vychází asi 0,14 (ODHAD).
3. **Slepá část je skoro hod mincí.** Kdyby efekt byl skutečný a stejně silný jako u Kruegera (t 2,1), t ≥ 2 vyjde asi v 54 % (ODHAD). Neúspěch by tedy nic nevyvrátil.

Cena N důvodem není: 304 → 307 zvedne laťku asi o 0,001 Sharpe.

## Kdo vyhrál které body
| Bod | Vítěz | Ověřené číslo | Soubor |
|---|---|---|---|
| Zdroj peněz | žalobce | jen posledních 30 minut | prereg ř. 19–20 |
| Cena testu | obhájce | laťka +0,001 až +0,002 | `strazce_dat.py` ř. 112 |
| Hrubý signál na NQ, jiný než S10 | obhájce | 0,88 / 1,20 / 1,51; S10 −0,047 R | `REGISTR.md`, `test-s10.md` |
| Kritérium 5 není slepé | oba | dnešní náklad bere 0,25 (1,51 − 1,26), vyjde asi +0,6 (ODHAD) | `REGISTR.md` ř. 57–59 |
| Kritérium 3 není slepé | oba | t 2,4 už známe; betu nikdo nespočítal | `REGISTR.md` ř. 60 |
| Náhodný směr | žalobce | kód má 50/50 | `test_s42.py` ř. 68 |
| Čistá hranice | žalobce | náklad proti NQ: ES 2,1×, YM 1,2×, RTY 6,3× (v bp) | `ftmo-spready.md` |
| Zdvojené minuty | žalobce | S24 je maže, S42 ne | `test_s24.py` ř. 19 |
| RTY až od 7/2017 | oba | sedí | `zony_dat.json` |

## K otázkám
- **Kritéria 3 a 5:** obě patří mezi informace. U pětky vždy uvést i −1,25 (FTMO) a −0,45 (futures).
- **Náhodný směr:** správně je stejný podíl longů, jinak se růst trhu počítá jako informace. Zkreslení čekám malé (ODHAD).
- **Čistá hranice:** nutná. Bez ní může projít pravidlo, které po nákladech nevydělá. Splnit ji by bylo těžké: i na levnějším NQ berou náklady 0,44 Sharpe.
- **Záznam s `commit: null`:** podle kódu není porušení. Zóna IS zámek nevyžaduje a null má vždy. Skript pak spadl na zámku OOS, dřív než došlo na `nacti()`. Chybí záznam OOS i soubor `vysledky/s42*`. N to nezvedá. Záznam nemazat, vysvětlit v `docs/POSTUP.md`.

## Povinné kroky
1. V preregu a v `MOZEK.md` (ř. 165) zapsat „zamítnuto soudem před testem“. N zůstává 304, zamčený rok zavřený, žádné varianty.
2. Návrat jen s recenzovaným dokladem, kdo ráno prodělává a proč nemůže přestat, a s předem zapsaným rozhodnutím, které výsledek změní.

**Kdyby Duy přesto chtěl (b), před zámkem:**
- Spouštět jen ES, YM a RTY, NQ část oddělit. Doplnit zdroj peněz.
- Informace = (směr − průměrný směr na trhu) × (L − S)/2. Hranice: t ≥ 2,0, obě období kladná (do 2018 jen ES a YM), aspoň 2 ze 3 trhů.
- Zároveň čistý Sharpe ≥ 0,5 na průměru tří trhů, 2019–11/2025, přísná verze.
- V kódu nejdřív `SD.zamek(P)`, smazat zdvojené minuty, zastavit při datu po 30. 11. 2025, přísnou verzi ověřit druhým kódem na NQ 2019.
- **Neúspěch v čemkoli** = konec bez variant. **Úspěch** = jen právo spustit NQ část, nejvýš KANDIDÁT. Paper ani zamčený rok se neotevírá.

**Neověřeno:** Kruegerova čísla znám jen z preregu. `docs/diagnoza-backtestu.md` v repozitáři chybí, měřítko jsem vzal z `MOZEK.md` ř. 61–62.

## Pro Duye
Tenhle test nedoporučuji spouštět, protože ať dopadne jakkoli, strategie se k tobě do zkušebního obchodování nedostane. Na Nasdaqu od roku 2019 po nákladech vydělávala, ale na naši laťku je to málo a nikdo neumí říct, kdo ty peníze ráno prodělává. Zůstaň u S14f; kdybys test přesto chtěl ze zvědavosti, je skoro zadarmo a podmínky jsou sepsané výš.

(Cesty jsou od `/home/user/xxx/`; prereg = `docs/strategie-s42-prereg.md`, `REGISTR.md` je v `knihovna/neoverene/`, `.py` ve `scripts/`, `zony_dat.json` v `config/`, ostatní `.md` v `docs/`, `MOZEK.md` v kořeni.)

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/S42|S42]]
- **Témata:** [[Mapa/Pojmy/Nasdaq|Nasdaq]] · [[Mapa/Pojmy/Náklady a skluz|Náklady a skluz]] · [[Mapa/Pojmy/SP500|SP500]]
- **Stejný soud:** [[runs/S42-soud/1-obhajce|S42-soud: 1-obhajce]] · [[runs/S42-soud/1-zalobce|S42-soud: 1-zalobce]] · [[runs/S42-soud/podklady|S42-soud: podklady]]
- **Zmiňuje:** [[knihovna/neoverene/REGISTR|Registr neověřených zdrojů]] · [[docs/test-s10|Test S10: ORB + velký noční gap na NQ – NEPROŠLA (2 ze 6 kritérií)]] · [[docs/ftmo-spready|Spready FTMO z internetu (21. 12. 2026, 11:55 SEČ) – ODHAD, ne…]] · [[docs/POSTUP|Postup: co jsme udělali a jak jsme k tomu došli]] · [[MOZEK|MOZEK]] · [[docs/strategie-s42-prereg|Předregistrace S42: ranní směr podle VWAP na NQ (pravidlo z účtu…]]
- **Zmiňuje ji:** [[docs/strategie-s43-prereg|Předregistrace S43: upravený model vantxr (NQ, 9:35 podle VWAP, jen…]]
<!-- /souvisi -->
