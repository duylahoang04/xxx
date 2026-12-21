# S19 předregistrace: S14 na zlatě – test na nových datech 2010–2019 (21. 12. 2026)

Zadal Duy 21. 12. 2026 (volba „víc nezávislých strategií“, nákup dat zlata 2010–2019 za 11,84 USD schválen).
Postup: soud před testem → zámek commitem → test → audit → verdikt.

## Proč
S14 na zlatě (GC) je jediný známý zdroj zisku, který se s S14 na NQ nehýbe: korelace denních výsledků −0,009, simulace NQ + zlato
2020–11/2025 FTMO do roka 43 % (`docs/sim-s17-nq-zlato-ftmo.md`). Ta data jsme ale už viděli. Data 2010-06 až 2019-10 jsou **nová**,
pravidla na nich nikdy neběžela → čistý test mimo vzorek.

## Pravidla (beze změny ze `scripts/sim_s17_nq_zlato_ftmo.py`, 0 nových parametrů)
S14 „pásmo šumu“ (Zarattini, Aziz & Barbon 2024) na GC: seance COMEX 8:20–13:30 ET, rozhodování 9:00–13:00 po 30 min, σ = průměr
|close/open−1| za 14 dní, vstup nad horní / pod dolní hranicí, výstup při návratu pod max(hranice, VWAP) / nad min(...), konec seance.
Páka min(4, 2 % / σ_d14). Náklad 1,5 ticku (0,10 USD) na stranu; zátěž 3 ticky. Dny rolování vyřazeny. NQ stejným motorem.
Volba oken zlata je ODHAD z 20. 12. (nebyla laděna).

## Zdroj peněz
Stejný jako S14: zajišťovací tok na konci dne (krátké gamma pozice dealerů, pákové a rebalancující fondy) tlačí cenu ve směru pohybu dne;
Baltussen, Da, Lammers & Martens 2021, Journal of Financial Economics, https://doi.org/10.1016/j.jfineco.2021.04.029 (intradenní momentum
napříč futures). Nucený účastník → slábnutí po zveřejnění menší, ale možné (zveřejněno 2021).

## Data a období
Nový vzorek **2010-06-06 až 2019-10-31** (GC Databento, `/mnt/project-files/data/s17/gc_1m_2010_2019.parquet`) = rozhoduje.
2020–11/2025 už viděno = jen informace. Holdout 12/2025–11/2026 zamčený (filtr při čtení). Efektivní N = 119 + 1 = **120**.
Velikost portfolia pro FTMO: k z období 2020–11/2025 (cíl 0,40 % denní vol), použité beze změny na nový vzorek.

## Kritéria (vše na novém vzorku)
1. GC samotné: čistý Sharpe > 0 a obě poloviny (dělení 2015-02-28) > 0.
2. GC při 2× nákladech: Sharpe > 0.
3. Korelace denních výsledků GC a NQ < 0,2.
4. Portfolio ½ NQ + ½ GC: Sharpe > NQ samotné a FTMO MC (100 000 cest, bloky 20, 12 měsíců, denní limit 3 %, max. ztráta 10 %)
   projití ≥ NQ samotné + 5 p. b. (obojí při stejné denní vol 0,40 %).
5. GC: stacionární bootstrap (bloky 20 dnů) p < 0,10 pro průměr > 0.
6. Informace: DSR GC a portfolia při N = 120 a 150; počet obchodů, úspěšnost, nejhorší den.

## Předpověď předem
GC samotné slabé (Sharpe 0,1–0,4, jako 0,41 v 2020–25), korelace s NQ ~0. Portfolio lepší než NQ samotné v Sharpe; zisk ve FTMO
nejistý, protože NQ byl v 2010–2018 slabý (Sharpe 0,25). **Holdout** (portfolio NQ + GC) se otevře jednou, jen když projdou kritéria 1–5.
