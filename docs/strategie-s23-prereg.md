# Předregistrace S23: S14f + větší pozice v den reakce na výsledky velkých firem (21. 12. 2026)

Podnět: Duy 21. 12. 12:29 („pomohly by zprávy firem, např. Nvidia?“), OK k testu 12:32.
Diagnostika 12:35 (docs/POSTUP.md): dny reakce na výsledky 7 největších firem mají velký den S14f 2× častěji (7,4 vs 3,3 %), p 0,34 → hypotéza, ne důkaz.

## Zdroj peněz (kdo je na druhé straně)
Výsledky megafirem (~45 % váhy Nasdaq-100) mění cenu celého indexu. Ten den přichází vynucený tok:
dealeři zajišťující opce (záporná gamma), fondy cílící volatilitu, ETF a indexová arbitráž dorovnávají během dne,
ne najednou → trendový den, který S14f chytá. Typ: nucený účastník + chyba lidí (pomalé vstřebání). Počítat se slábnutím.

## Pravidla (pevná, nic se neladí)
- Základ = S14f s pravidly FTMO (`scripts/ftmo_soulad_s14f.py`, varianta V3: pátek/svátek bez vstupu 15:00+, FOMC flat 13:30).
- Den reakce = seance po zveřejnění výsledků NVDA, AAPL, MSFT, AMZN, GOOGL, META, TSLA (zveřejnění od 12:00 ET → další seance; před 12:00 → tentýž den).
  Kalendář `config/vysledky_firem.csv` (yfinance, staženo 21. 12. 2026, 470 zveřejnění 2010–2/2027).
- V den reakce páka × 1,5 (jedno pevné číslo, zvolené předem bez zkoušení), strop 4× zůstává. Jinak beze změny.
- Jediný nový parametr (1,5) → N + 1.

## Data a zóny (strážce dat)
NQ 1m 2010-06–11/2026. IS 2010–2018, OOS 2019–11/2025, holdout 12/2025–11/2026 – vše už viděné → nejlepší možný verdikt KANDIDÁT.
Čistý test = paper trading (stínová varianta od 22. 12. 2026).

## Kritéria (vše při nákladech 2× = veřejný spread FTMO; S23 vs základ)
1. OOS+holdout 2019–11/2026: Sharpe S23 − základ ≥ +0,03.
2. IS 2010–2018: rozdíl ≥ 0 (stejný směr).
3. Obě poloviny 2019–2022 a 2023–11/2026: rozdíl ≥ 0.
4. Max. propad 2019+ po srovnání na stejnou volatilitu: horší nejvýš o 1 procentní bod.
5. FTMO do roka (plán F1 1,25 % / F2 0,75 %, denní stop −2 %, MC jako docs/challenge-do-roka.md): ne nižší než základ.
6. Strážce dat: zápis do registru, DSR s N z registru.
Prošlo 1–5 → KANDIDÁT, jde do paperu jako stín (rozhodne paper). Neprošlo → do produkce ne; stín v paperu jen jako informace (Duy chce vidět, „jak si povede“).

## Známé slabiny (předem)
- Výběr firem = dnešních 7 největších (zpětný pohled: NVDA/TSLA byly v 2010–15 malé) → IS výsledek nadhodnocený.
- yfinance kalendář může mít chybějící/posunuté dny; kontrola: počet dní ~4 × 7 ročně.
