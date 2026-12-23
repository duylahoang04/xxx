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

## Stín S30 „Frankfurt + New York“ (od 22. 12. 2026)
`s30_papir.py` se volá na konci `s14_papir.py`. Stáhne minutový DAX (^GDAXI, Yahoo), přehraje S30 podle `docs/strategie-s30-prereg.md` a zapíše `/mnt/project-files/paper/s30_dny.csv`.
Když selže, deník S14f běží dál a chyba se jen vypíše. S14f zůstává základem beze změny (audit 22. 12.: S30 není prokazatelně lepší). Zprávy se blokují podle času New Yorku. Velikost: násobek 1,87 na páku nohy, aby denní vol účtu byla 1,25 % jako v plánu fáze 1.

## Stín S32 (velikost podle síly dne a směru noci, od 22. 12. 2026)
`s32_papir.py` se volá po S30 a zapisuje `/mnt/project-files/paper/s32_dny.csv`: S32 a S14f stejným kódem a se stejným rizikem (1,25 % denní vol). Signály jsou totožné, liší se jen velikost (0,5× až 1,5×).
V testu nesplnila 3 ze 6 podmínek (`docs/test-s32.md`), proto jen sledování. Nic se nepřelaďuje.
