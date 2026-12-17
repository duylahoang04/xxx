# Test S7 „trend + carry s cílovou volatilitou“ – miliony scénářů (17. 12. 2026)

Předregistrace `docs/strategie-s7-prereg.md` (commit 7970fb5), pravidla `docs/quant-playbook-s7.md` část B. Po výsledcích nic neměněno.
Kód `scripts/test_s7.py` (upřesnění zapsaná před výsledky jsou v hlavičce), čísla `vysledky/s7_souhrn.json`, `s7_mrizka.csv` (1 080 variant),
`s7_heatmapy.csv`, výpis `s7_vypis.txt`. Celkem proběhlo **~55 milionů simulovaných cest challenge** (1 000 000 na každou kombinaci).

## Verdikt
**S7 neprošla. Splnila 1 z 9 kritérií** (jen propad). Je slabší než S6: cílová volatilita z předregistrace drží pozice malé
(medián páky ~0,11×), takže výnos je jen 1–1,7 % ročně. Šance na projití challenge je nejvýš ~15,6 %, strategie bez výhody má 5,7 %.

| Kritérium (předem) | Výsledek | Splněno |
|---|---|---|
| OOS Sharpe ≥ 0,7 na BTC i ETH | BTC 0,08–0,23, ETH 0,51–0,63 | ❌ |
| Max DD ≤ 8 % | 6,25–6,85 % | ✅ |
| Deflovaný Sharpe ≥ 0,9 | 0,33 (efektivní N = 2,07 + 100); s raw N 10 330: 0,18 | ❌ |
| Permutační p < 0,05 | 0,18 | ❌ |
| PBO < 0,3 | 0,90 | ❌ |
| S7 v plató (≥ 60 % sousedů OOS Sharpe ≥ 0,5) | 0 % ze 8 sousedů | ❌ |
| 2-Step ≥ 40 % | max 15,62 % (riziko 2 %, HyroTrader) | ❌ |
| ≥ 15 p. b. nad strategií bez výhody | +9,90 p. b. | ❌ |
| Se stresem ≥ 30 % | 9,69 % | ❌ |

Doporučená úroveň rizika (nejvyšší šance při porušení max. limitu ≤ 20 %): **2 %**. Ani tak ale nestačí.

## Fáze A: S7 přesně podle pravidel (BTC + ETH perp, náklady a funding)
| Riziko | IS Sharpe 2021–23 | OOS Sharpe 2024–26 | BTC OOS | ETH OOS | OOS výnos/rok | Max DD | Nejhorší den |
|---|---|---|---|---|---|---|---|
| 1 % | 0,12 | 0,26 | 0,08 | 0,51 | 1,04 % | 6,25 % | -2,46 % |
| 1,5 % | 0,13 | 0,37 | 0,19 | 0,63 | 1,68 % | 6,37 % | -2,46 % |
| 2 % | 0,13 | 0,36 | 0,23 | 0,62 | 1,72 % | 6,85 % | -2,46 % |

- Permutační test (1 000 náhodných posunů signálu): p = 0,18.
- Holdout SOL (riziko 1 %): celé 2021–26 Sharpe 0,48, OOS 2024–26 -0,16.
- Stres skluzu stopů (riziko 1 %): 20 bp → OOS Sharpe 0,28, 50 bp → 0,25. Stopů je málo, takže skluz moc nevadí.
- Pravidlo 30 dní je vyřešené: nejdelší mezera bez uzavřeného obchodu je 20 dní (S6: 77 dní).

## Fáze B: 1 080 variant kolem S7 („upravovat pomalu“)
- OOS Sharpe > 0 má 93,1 % variant, **≥ 0,7 nemá žádná** (medián 0,29).
  Trend je tedy slabě kladný téměř ve všech nastaveních, ale nikde silný.
- **PBO = 0,90**: v 90 % rozdělení dat by „nejlepší varianta z minulosti“ byla v budoucnu podprůměrná. Vybírat nejlepší nastavení nemá smysl.
- Efektivní počet nezávislých variant je jen 2,07, protože všechny varianty jsou si velmi podobné (stejný trend, jiné měřítko).
- Sousedé S7 mají OOS Sharpe 0,12–0,36. S7 neleží na hraně, plató je ale nízké.
- Průměrný OOS Sharpe po dvojicích parametrů je v `vysledky/s7_heatmapy.csv`. Delší horizonty a long-only jsou o něco slabší.

## Fáze C: miliony scénářů (1 000 000 cest na řádek, blokový bootstrap 20 dní z OOS 2024–26)
| Riziko | Firma | Projití 2-Step | Bez výhody | Rozdíl | Se stresem | Medián dní fáze 1 | Porušení max. limitu | Nestihne za 2 roky |
|---|---|---|---|---|---|---|---|---|
| 1 % | HyroTrader | 7,79 ± 0,05 % | 3,45 % | 4,34 p. b. | 4,50 % | 490 | 3,53 % | 88,68 % |
| 1 % | FTMO | 7,79 ± 0,05 % | 3,45 % | 4,34 p. b. | 4,50 % | 490 | 3,53 % | 88,68 % |
| 1 % | Propr | 7,76 ± 0,05 % | 3,42 % | 4,34 p. b. | 5,31 % | 300 | 27,34 % | 64,90 % |
| 1,5 % | HyroTrader | 14,74 ± 0,07 % | 5,38 % | 9,36 p. b. | 8,98 % | 459 | 5,36 % | 79,90 % |
| 1,5 % | FTMO | 14,74 ± 0,07 % | 5,38 % | 9,36 p. b. | 8,98 % | 459 | 5,36 % | 79,90 % |
| 1,5 % | Propr | 14,45 ± 0,07 % | 5,24 % | 9,22 p. b. | 10,23 % | 267 | 35,33 % | 50,21 % |
| 2 % | HyroTrader | 15,62 ± 0,07 % | 5,72 % | 9,90 p. b. | 9,69 % | 456 | 6,26 % | 78,10 % |
| 2 % | FTMO | 15,62 ± 0,07 % | 5,72 % | 9,91 p. b. | 9,69 % | 456 | 6,26 % | 78,12 % |
| 2 % | Propr | 15,25 ± 0,07 % | 5,51 % | 9,74 p. b. | 10,91 % | 260 | 38,30 % | 46,45 % |

„Medián plató“ (varianta vybraná jen z IS, horizonty 60/120/240, poločas 40, rebalanc 25 %) měl OOS Sharpe ≈ 0, a proto šanci stejnou jako bez výhody:
| Riziko | Firma | Projití | Bez výhody |
|---|---|---|---|
| 1 % | HyroTrader | 2,48 % | 2,50 % |
| 1 % | FTMO | 2,93 % | 2,96 % |
| 1 % | Propr | 2,91 % | 2,94 % |
| 1,5 % | HyroTrader | 4,09 % | 4,15 % |
| 1,5 % | FTMO | 4,47 % | 4,53 % |
| 1,5 % | Propr | 4,39 % | 4,45 % |

- Bloky 10 / 40 dní (HyroTrader, riziko 2 %): 17,67 % / 13,69 %.
- Stres dny při riziku 1 % (long BTC+ETH, denní stop 2,5 %): 12. 3. 2020 -2,55 %, 19. 5. 2021 -2,55 %,
  9. 11. 2022 -1,51 %, 10. 10. 2025 -0,92 %. Žádný den > 4 %, denní limit 5 % se nikdy neporušil.
- **Hlavní důvod neúspěchu: čas.** Ve ~78–89 % cest strategie za 2 roky nedosáhne cíle 10 %. Při driftu 0,003 % denně trvá +10 % průměrně ~3 000 dní.
- **Kontrola vzorcem bariéry:** vzorec (bez časového limitu) dává fázi 1 77,5 %, MC s limitem 730 dní 16,2 %.
  Rozdíl > 5 p. b. jsem prověřil: Brownův pohyb se stejným driftem a volatilitou dává bez limitu 80,1 % (≈ vzorec) a s limitem 730 dní 19,6 % (≈ MC).
  Rozdíl tedy způsobuje časový limit, nejde o chybu.

## Co to znamená (jednoduše)
1. Denní trend na kryptu je slabě kladný v 93 % nastavení, takže nejde o náhodu jednoho parametru. Je ale **malý**:
   Sharpe ~0,3 je pod hranicí, kterou by dala náhoda při tolika pokusech.
2. Cílová volatilita z pravidel (riziko / 2,33) dělá pozice tak malé, že cíl 10 % trvá roky. Kdyby se pozice zvětšily,
   vzrostl by i propad. Pro challenge je potřeba výrazně silnější výhoda, ne jiné nastavení.
3. S7 vyřešila pravidlo 30 dní (nejdelší mezera 20 dní místo 77), ale výnos klesl.
4. Další krok k cíli: přidat **šíři** (víc nezávislých trhů, například NQ/ES z Databento 2010–2026, kde jsou čistá data) nebo jinou
   složku s vlastní výhodou. Na samotném kryptu jsme během dvou dnů vyčerpali hlavní kandidáty.
