# S13 předregistrace (ZAMČENO 18. 12. 2026, bez soudu – Duy: šetřit limit): převažování 60/40, jen během seance, ES

Původ: S12 (NBER w33554) + diagnostika `docs/test-s12.md` „den vs. noc“ na NQ (explorativní, NQ už viděné → NQ jen kontrola).
**Konfirmační trh = ES** (data ještě neviděná: hodinové ES+ZN, Databento ohlcv-1h, `/mnt/project-files/data/s12f/`).
Postup podle nezávislého hodnocení (ChatGPT, Duy 18. 12.): stejná pravidla, žádné ladění, benchmarky, zátěže.

- **Váha:** přesně S12 (`docs/strategie-s12-prereg.md`, sekce Signál), z denních ES/ZN UTC close dne t−1 (s12_znama).
- **Obchod:** dne t vstup na open hodinové svíčky 10:00 ET, výstup na close svíčky 15:00 ET (= 16:00). Nic přes noc (FTMO Futures).
- **Náklad:** ODHAD 1,6 bp za den (vstup + výstup, 1 tick + poplatky) × |váha|; zátěž 2×.
- **Velikost:** cílová vol 10 % (60denní, do t−1), strop 3× (ODHAD; FTMO Futures max. 5 mini).
- **Období:** 2010-06..2025-11. Holdout 12/2025–11/2026 se nečte.
- **Kritéria (všechna):**
  1. ES čistý Sharpe ≥ 0,4 celé; ≥ 0,3 za 2020–11/2025.
  2. Alfa nad long-only ES ve stejném okně (regrese denních výnosů) t ≥ 2.
  3. Obrácený signál čistý Sharpe < 0; signál posunutý o 5 obchodních dní Sharpe < polovina hlavního.
  4. Zpoždění (váha z t−2) čistý Sharpe > 0.
  5. 2× náklady čistý Sharpe > 0,2.
  6. Bez nejlepšího měsíce čistý Sharpe ≥ 0,3.
  7. FTMO Futures Growth 100k MC (cíl 6 %, EOD trailing DD 3 % do zamčení na počátečním kapitálu, konzistence ≤ 40 %, 252 dní,
     blok 20, 20 000 cest): ≥ nulová výhoda + 10 p. b.
- NQ stejným kódem jen pro informaci (už viděno). Výsledek nesplní-li 1–7 = NEPROŠLA, bez přelaďování.
