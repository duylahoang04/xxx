# S20 předregistrace: S14f na Nikkei 225 (NKD) v tokijských hodinách – druhý nezávislý trh (21. 12. 2026)

Duy 21. 12. 2026: chce druhou nezávislou strategii pro vyšší zisk; schválil zjištění ceny a nákup NKD 1m (13,25 USD, kredit ~44 USD).
DAX/Euro Stoxx zamítnuty: Databento má Eurex až od 3/2025. Postup: soud → zámek → test přes strážce dat → audit.

## Proč
S14f na NQ prošla i zamčeným rokem (Sharpe 1,19). Zisk brzdí malá sázka (FTMO limity); druhý zdroj zisku, který se s NQ nehýbe,
zvedne Sharpe celku a dovolí větší sázku. Tokijská seance je mimo americké hodiny → jiný den, jiní účastníci. FTMO nabízí JP225.

## Pravidla (S14f beze změny, 0 nových parametrů)
`scripts/test_s14f.py` logika cílové pozice: long když cena > max(horní hranice, VWAP), short když < min(dolní, VWAP), jinak plochá.
σ = průměr |close/open−1| za 14 dní po minutách, hranice max/min(open, včerejší close)·(1±σ), páka min(4, 2 %/σ_d14).
Seance **9:00–15:00 Asia/Tokyo** (ODHAD volby: cash seance OSE, od 11/2024 do 15:30 – držíme 15:00 kvůli shodě v čase),
rozhodování **9:30–14:30 po 30 min** (jako NQ: 30 min po otevření až 30 min před koncem), výstup nejpozději 15:00.
Náklad **1,5 ticku (7,5 bodu) na stranu**, zátěž 2× (tick NKD = 5 bodů). Dny rolování vyřazeny, chybějící minuty doplněny poslední cenou.

## Data (kontrola před zámkem, 21. 12.)
`/mnt/project-files/data/s20/nkd_1m_2010_2026.parquet`: 3 628 551 minut, 0 duplicit, 67 kontraktů, 0 dnů se dvěma kontrakty v seanci,
první obchod ≤ 9:05 v 99,9 % dnů. 2010–2012 jen ~45 minut s obchodem z 360 → **vyřazeno**; od 2013 ~230–300 minut z 360,
medián 2 028 kontraktů za seanci (10. percentil 711). NKD v Tokiu je tenčí než OSE → ceny = proxy (ODHAD).
**Všechna data NKD jsou čistá** (nikdy neotevřena) → registr strážce `nkd_1m`.

## Období
Rozhoduje **2013-01 až 2025-11** (~13 let, poloviny 2013–2018 / 2019–11/2025). Holdout 12/2025–11/2026 jen když projdou k1–4.
Strážce: N = 124 + 2 (test + citlivost seance) = **126**.

## Zdroj peněz
Jako S14 (chyba lidí / trend dne, ODHAD): kdo reaguje pozdě na silný pohyb dne, dorovnává ve směru pohybu; proč nemůže přestat, nevíme.
Počítat se slábnutím po zveřejnění (McLean & Pontiff 2016). Intradenní momentum mimo USA: Baltussen a kol. 2021 (JFE,
https://doi.org/10.1016/j.jfineco.2021.04.029) napříč futures – přesné zahrnutí Nikkei neověřeno (ODHAD).

## Kritéria
1. Čistý Sharpe celku **≥ 0,3** a obě poloviny > 0.
2. 2× náklady: Sharpe > 0.
3. Korelace denních výsledků s S14f NQ < 0,2 pro stejný den i pro NQ den t−1 a t+1.
4. Stacionární bootstrap (bloky 20) p < 0,10 pro průměr > 0.
5. Jen když 1–4: portfolio NQ + Nikkei (stejná denní vol na trh, pak škálováno) má Sharpe > NQ samotné a šance projít challenge do roka
   (`scripts/challenge_do_roka.py`, kandidát fáze 1 1,25 % / fáze 2 0,75 %, stop −2 %) ≥ NQ + 5 p. b.
Informace: DSR (N 126 a 150), počet obchodů, long/short, bod nuly v nákladech, výsledek po rocích.

## Předpověď předem
Slabší než NQ: Sharpe 0–0,5 (náklady v bodech ~10× vyšší než NQ, tenčí trh), korelace s NQ ~0.

## Povinné úpravy ze soudu (`runs/S20-soud/verdikt.md`, mají přednost)
- Likvidita: σ a VWAP jen z minut s obchodem; rozhodnutí jen v minutě rozhodnutí s obchodem, jinak pozice beze změny; doplnění poslední
  cenou jen pro ocenění. Výsledky po rocích a po třetinách denního objemu.
- Citlivost: seance 9:00–15:30 (rozhodování do 15:00). Pokles Sharpe o > 0,3 → „křehké“.
- Status: bez známé protistrany a bez DSR ≥ 0,95 (N 126) je S20 i po k1–5 nanejvýš **KANDIDÁT**. Zamčený rok 12/2025–11/2026 se otevře
  jednou, jen když projdou k1–5. Náklady uvést i v bp po polovinách.
