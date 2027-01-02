# Paper trading S14 (bod 4 a 5 plánu, 21. 12. 2026)

**Stínový paper trading v cloudu.** Neobchoduje a nepřipojuje se k žádnému účtu.
- `s14_papir.py` po zavření burzy stáhne 1min NQ=F z Yahoo (zdarma), přehraje S14 **stejnou funkcí jako backtest**
  (od 21. 12. 2026 opravená `scripts/test_s14f.den_obchody`, viz docs/test-s14f.md) a zapíše výsledek.
- Kontrola shody s backtestem: na 107 dnech 3–8/2024 (data Databento) rozdíl čistého výsledku medián 0,04 bp, max 0,15 bp
  (rozdíl = náklad počítaný z upravené vs neupravené ceny).
- Velikost: `konfigurace.json`, k = 0,401 (denní vol 0,40 % v IS 2010–2018, stejná metoda jako S14b). Účet = virtuální FTMO 100k.
- Výstupy (sdílená složka projektu): `/mnt/project-files/paper/denik.md` (lidský deník), `s14_dny.csv`, `s14_obchody.csv`, archiv dat `nq_yahoo_1m.parquet`.
- Archiv začíná 23. 11. 2026 jen kvůli 14denní historii pro pásmo šumu; obchody se počítají od 16. 12. 2026 (po konci holdoutu 11/2026).

**Omezení:** Yahoo nedává bid/ask, takže spread FTMO neměří (náklad 0,975 bodu/stranu = změřený spread FTMO 1,45/2 + skluz 0,25 ODHAD). Přechod na další kontrakt (4× ročně, skok asi 1 %) se pozná proti indexu ^NDX a starší ceny se přepočtou; nalezené přechody jsou v `/mnt/project-files/paper/rolovani.csv`, archiv zůstává surový. Den se skokem > 3 % se vynechá.
Skutečný spread a plnění změří až FTMO Free Trial v MT5.

Spuštění: `python3 paper/s14_papir.py` (dnešek) nebo `--dopln` (všechny chybějící dny). Potřebuje numba, scipy, pyarrow.


## Pojistky R1 + R2 (od 21. 12. 2026, Duy schválil)
Sloupce `ucet_R12_pct`, `R1_zasah`, `R2_polovina`: stejné obchody, ale R1 = denní stop −1,5 % účtu (zavřít vše, den končí),
R2 = poloviční velikost, když je účet s pojistkami ≥ 3 % pod maximem. Ověřeno na S14e (`docs/test-s14e.md`).

## Oprava 22. 12. 2026 (audit, Duy schválil 00:14)
- Náklad 0,375 → **0,975 bodu/stranu** (`konfigurace.json`, platí pro všechny sloupce).
- Režim challenge: velikost `lev × k_challenge` (1,427), aby denní vol 2019–11/2026 byla 1,25 % jako v plánu. Dřív strop 4× srážel na 0,88 %. Páka teď až 5,7× (limit FTMO Swing 1:15).
- Srovnávací čísla z `scripts/paper_ocekavani.py`: 4,1 bp/obchod, úspěšnost 40,1 %, Sharpe 1,02 (S14f + pravidla FTMO).
- Dny 16.–21. 12. přepočítány stejným modelem, původní deník je v `/mnt/project-files/paper/zaloha-2026-12-22/`. Režim challenge a pojistky jsou u 16.–18. 12. dopočtené zpětně.
- Hlídá to `tests/test_papir.py` (nezávislý přepis výpočtu na umělých datech).

## S30 a S32 vypnuté (22. 12. 2026)
Duy 10:37: do paperu jde jen model, který projde testem a přežije pokus o zabití. S30 (nastejno se S14f) ani S32 (3 ze 6 podmínek) to nesplnily, proto se nepočítají.
Skripty `s30_papir.py` a `s32_papir.py` zůstávají jen kvůli dohledatelnosti výsledků.

## Stín S43 (od 23. 12. 2026, Duy schválil 3:21)
Upravený model vantxr (`docs/test-s43.md`), výjimka z pravidla výše, protože testem neprošel. `s43_papir.py` volá `s14_papir.py` na konci, výsledky jsou v `/mnt/project-files/paper/s43_dny.csv`.
Podmínky konce jsou v `docs/test-s43.md`, skript je hlásí sám. Hlídá ho `tests/test_s43_papir.py`.

## Stín Twin (od 24. 12. 2026, Duy schválil 23. 12. v 19:03)
Strategie z TikToku @matfinaps ve dvou verzích (kopie a malý stop), taky výjimka, testem neprošla (`docs/test-n23.md`). `twin_papir.py` volá `s14_papir.py` na konci, výsledky jsou v `/mnt/project-files/paper/twin_dny.csv` a `twin_obchody.csv`.
Pravidla sledování a kdy se rozhodne: `docs/twin-stin.md`. Zavírá až ve 22:45, takže výsledek dne někdy přibude další večer; den bez řádku S14f (zkrácená seance) se v grafu přičte k dalšímu. Hlídá ho `tests/test_twin_papir.py`.

## Denní report s grafy (od 23. 12. 2026, Duy 3:22)
`python3 paper/report_papir.py` po `s14_papir.py`. Stránka: https://claude.ai/artifact/JjsuoE12jhoBkEnkKzwcak (stejný odkaz každý den, aktualizuje naplánovaná úloha ve 22:17).
- Šablona `report_sablona.html`, hotová stránka `/mnt/project-files/paper/report.html`, uložené dny `/mnt/project-files/paper/report/DEN.json` (den se počítá jednou, pro přepočet soubor smaž).
- Účet S14f je režim challenge (`P.ucet_ch`, dny do 22. 12. přepočtené na dnešní velikost), S43 riskuje 0,5 % na obchod. Časy a ceny obchodů se kontrolují proti deníku, hlídá to `tests/test_report_papir.py`.

## Velikost „Střed“ (od 23. 12. 2026, Duy 16:16)
Režim challenge má denní vol **0,75 %** (`k_challenge` 0,8564) a denní stop **−1,5 %** v obou fázích, `docs/risk-plan-challenge.md`. Dřív 1,25 % a −2 %.
Nový sloupec `CH_k` říká, s jakou velikostí byl den zapsaný. Starší řádky v deníku se nemění, report a souhrn je přepočtou (`ucet_ch`). Základní účet S14f (0,40 %) zůstává.

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/FTMO a challenge|FTMO a challenge]] · [[Mapa/Pojmy/Paper trading|Paper trading]] · [[Mapa/Pojmy/Náklady a skluz|Náklady a skluz]]
- **Zmiňuje:** [[docs/test-s14f|Test S14f: S14 s opraveným vstupem podle studie (21. 12. 2026)]] · [[docs/test-s14e|Test S14e: risk pravidla jako pojistka na S14 (21. 12. 2026)]] · [[docs/test-s43|Test S43: upravený model vantxr (jen silné dny) – NEPROŠLA, 3 z 5…]] · [[docs/test-n23|N23: „Twin Continuation“ z TikToku @matfinaps (23. 12. 2026)]] · [[docs/twin-stin|Stín „Twin“: sledování nanečisto vedle S14f (zamčeno 23. 12. 2026)]] · [[docs/risk-plan-challenge|Jak zmenšit riziko propadu a zvednout šanci na FTMO (23. 12. 2026)]]
<!-- /souvisi -->
