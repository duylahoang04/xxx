# Předregistrace S24: S14f na Dow (YM) a Russell 2000 (RTY) jako samostatné trhy (21. 12. 2026)

Duy 21. 12. 12:55: cílem je najít správný trh a strategii, Nasdaq není priorita. Nákup dat schválen kartou 12:56
(YM 2010–11/2026 + RTY 7/2017–11/2026, 31,61 USD). Komodity zamítnuty předem: náklady 1,3–2 % denního rozpětí (zlato a S&P padly při ~0,8 %),
kontrola zdarma z denních dat 21. 12. (korelace a náklady v docs/POSTUP.md).

## Proč tyto trhy
FTMO je nabízí (US30.cash páka Swing 1:15, US2000.cash 1:9, komise 0; ftmo.com/wp-json/ftmo/symbols 21. 12.).
Náklad 1,5 ticku = 0,41 % (YM) a 0,48 % (RTY) mediánového denního rozpětí 2016–25; NQ 0,22 %, ES 0,85 %, GC 0,83 %.
Denní korelace trhu s NQ: YM 0,81, RTY 0,77 (informace, ne kritérium – hodnotí se každý trh samostatně).

## Zdroj peněz (kdo je na druhé straně)
Stejný jako u S14f podle studie Zarattini/Aziz/Barbon 2024: zajišťování dealerů se zápornou gammou a denní převáhování
pákových ETF ve směru pohybu dne (vynucený tok). Russell: velké pákové ETF (TNA/TZA) → mechanismus by měl platit;
Dow: pákové ETF malé (UDOW/SDOW), opční trh menší → čekáme slabší výsledek. Typ: nucený účastník + chyba lidí.

## Pravidla (S14f beze změny, 0 nových parametrů)
Motor `scripts/test_s20.py` (logika S14f cílové pozice, likviditní úpravy ze soudu S20), časy jako NQ:
seance 9:30–16:00 ET, rozhodování 10:00–15:30 po 30 min, výstup nejpozději 16:00.
σ 14 dní, páka min(4; 2 %/σ_d14), náklad 1,5 ticku/stranu (YM tick 1 bod, RTY 0,1 bodu), zátěž 2×.
Dny rolování vyřazeny.

## Data a zóny (strážce dat, obě sady čisté, nikdy neotevřené)
YM: IS 2010-06–2018, OOS 2019–11/2025, holdout 12/2025–11/2026.  RTY: IS 7/2017–2018, OOS 2019–11/2025, holdout jako YM.
N = 129 + 2 = 131.

## Kritéria (pro každý trh zvlášť, rozhoduje OOS 2019–11/2025)
1. OOS Sharpe (náklady 1×) ≥ 0,5 a obě poloviny (2019–2022, 2023–11/2025) > 0.
2. OOS Sharpe při 2× nákladech ≥ 0,3.
3. Stacionární bootstrap (bloky 20) p < 0,10, s Benjamini–Hochberg korekcí přes 2 trhy.
4. FTMO do roka (`scripts/challenge_do_roka.py` logika, fáze 1 1,25 %, fáze 2 0,75 %, stop −2 %) při 2× nákladech ≥ 50 %.
Jen když 1–4: holdout se otevře jednou (Sharpe > 0 = potvrzeno). Strážce: DSR s N 131.
Informace (ne kritérium): IS Sharpe, korelace denních výsledků s S14f NQ, portfolio NQ + trh, výsledek po rocích, long/short.

## Předpověď předem
YM slabší než NQ (Sharpe OOS 0,3–0,8), RTY nejistý (0–1,0). Pravděpodobnost, že projde aspoň jeden: ~35 % (ODHAD).
