# Podklady soudu S13 v2 (návrh optimalizované verze, před testem)
Zadání Duye (18. 12. 23:29): „S13 projít znova plnohodnotně, s pořádným soudem, ať se to optimalizuje.“
- docs/strategie-s13-prereg.md + docs/test-s13.md (S13 v1 NEPROŠLA 1/7, ES 10–16 ET čistě 0,16)
- docs/strategie-s12-prereg.md + docs/test-s12.md (S12, vč. diagnostiky den vs. noc a námitek Gemini)
- knihovna/karticky/nber-w33554-prevazovani.md (studie)
- docs/ftmo-futures-pravidla.md, docs/ftmo-pravidla-2step-swing.md
- scripts/test_s13_seance.py, scripts/test_s12_prevazovani.py
- Data: ES+ZN denní (/mnt/project-files/data/s12/s12_znama_es_zn.parquet), ES+ZN 1h (/mnt/project-files/data/s12f/es_zn_1h.parquet),
  NQ 1m (/mnt/project-files/data/nq_1m_2010-2026_adj.parquet), S9 30 trhů denně (/mnt/project-files/data/s9/). Holdout ≥ 2025-12-01 zamčený.
Otázka soudu: jak S13 „optimalizovat“ POCTIVĚ (co se smí ladit, jak walk-forward, PBO/CSCV, počet pokusů, jaké trhy: ES/NQ/YM/RTY,
okna seance, CFD vs. Futures), a jestli to má vůbec smysl po v1 = 0,16. Výstup = konkrétní návrh testu a kritéria.
