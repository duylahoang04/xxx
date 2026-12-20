# S13 v2 – předregistrace (ZAMČENO 19. 12. 2026 před během)

Zdroj designu: závazný verdikt soudce `runs/S13v2/verdikt.md` (soud: podklady, 2 kola obhájce/žalobce, soudce opus).
Kód: `scripts/test_s13v2.py`, sha256 začíná `47b67e002be9d83d`. Po zamčení se nemění prahy, okna ani náklady (porušení = výsledek neplatný).

- **Signál:** S12 (NBER w33554) beze změny, váha z UTC close t−1, cíl vol 10 % (60 d), strop 3×, dny s rolováním v okně vynechány.
- **Okna (ET, celé hodiny, svíčka 16:00 a vstup večer t−1 zakázány – FTMO Futures):** E1 10–16 (= v1), E2 9–16, E3 10–15, E4 9–15.
  NQ N1–N4 stejná okna jen jako potvrzení, nikdy pro výběr.
- **Data:** ES.v.0 1h (`/mnt/project-files/data/s12f/es_zn_1h.parquet`), NQ 1m (`/mnt/project-files/data/nq_1m_2010-2026_adj.parquet`), vše < 2025-12-01 NY.
- **Náklad za den (vstup+výstup) × |N|:** max(podlaha, body/cena): ES max(1,6 bp; 0,6 bodu), NQ max(2,0 bp; 0,75 bodu)
  = 2 ticky skluz + poplatek 5 USD/RT. Poplatek FTMO Futures na ftmo.com (trading-objectives-and-rules, forbidden-trading-practices, faq) **nenalezen** → ODHAD.
  Proti verdiktu je náklad vyšší (cenově závislý tick), nikdy nižší. Stres 2×.
- **Výběr:** IS 2010-06..2016-12 podle čistého Sharpe. Kotvený WF: pro rok Y = 2017..2025 (do 11/2025) nejlepší z E1–E4 na datech do konce Y−1.
- **Kritéria (všechna):** K0 nejlepší IS hrubý ≥ 0,5 a čistý ≥ 0,3 (jinak WF neběží) · K1 čistý OOS WF ≥ 0,5, 2017–19 > 0, 2020–25 ≥ 0,3 ·
  K2 alfa t vůči long-only ≥ 2 · K3 PBO (CSCV 16 bloků) ≤ 0,30 · K4 DSR(N 141) ≥ 0,5 · K5 obrácený < 0, posun 5 d < ½, zpoždění > 0 ·
  K6 2× náklady ≥ 0,3, bez nejlepšího měsíce ≥ 0,4, žádný rok < −6 % · K7 FTMO Futures MC (6 %, EOD trailing 3 %, konzistence 40 %) ≥ nula + 10 p. b. ·
  K8 NQ stejná sekvence oken čistý ≥ 0,3 · K9 stejné okno ≥ 6 z 9 let.
- **Stop pravidlo:** selže kterékoli K → S13 uzavřena, žádná v3, holdout se neotevírá. Projití → holdout jednou, jen po souhlasu Duye; i pak jen papírové sledování.
- **Tabulka N:** +8 (E1–E4, N1–N4) → N projektu 141.
