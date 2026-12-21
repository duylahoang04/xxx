# Paper trading S14 (bod 4 a 5 plánu, 21. 12. 2026)

**Stínový paper trading v cloudu.** Neobchoduje a nepřipojuje se k žádnému účtu.
- `s14_papir.py` po zavření burzy stáhne 1min NQ=F z Yahoo (zdarma), přehraje S14 **stejnou funkcí jako backtest**
  (od 21. 12. 2026 opravená `scripts/test_s14f.den_obchody`, viz docs/test-s14f.md) a zapíše výsledek.
- Kontrola shody s backtestem: na 107 dnech 3–8/2024 (data Databento) rozdíl čistého výsledku medián 0,04 bp, max 0,15 bp
  (rozdíl = náklad počítaný z upravené vs neupravené ceny).
- Velikost: `konfigurace.json`, k = 0,401 (denní vol 0,40 % v IS 2010–2018, stejná metoda jako S14b). Účet = virtuální FTMO 100k.
- Výstupy (sdílená složka projektu): `/mnt/project-files/paper/denik.md` (lidský deník), `s14_dny.csv`, `s14_obchody.csv`, archiv dat `nq_yahoo_1m.parquet`.
- Archiv začíná 23. 11. 2026 jen kvůli 14denní historii pro pásmo šumu; obchody se počítají od 16. 12. 2026 (po konci holdoutu 11/2026).

**Omezení:** Yahoo nedává bid/ask, takže spread FTMO neměří (náklad = ODHAD 1,5 ticku/stranu). Den se skokem > 3 % (rolování na Yahoo) se vynechá.
Skutečný spread a plnění změří až FTMO Free Trial v MT5.

Spuštění: `python3 paper/s14_papir.py` (dnešek) nebo `--dopln` (všechny chybějící dny). Potřebuje numba, scipy, pyarrow.


## Pojistky R1 + R2 (od 21. 12. 2026, Duy schválil)
Sloupce `ucet_R12_pct`, `R1_zasah`, `R2_polovina`: stejné obchody, ale R1 = denní stop −1,5 % účtu (zavřít vše, den končí),
R2 = poloviční velikost, když je účet s pojistkami ≥ 3 % pod maximem. Ověřeno na S14e (`docs/test-s14e.md`).
