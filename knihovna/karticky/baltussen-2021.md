# Baltussen, Da, Lammers, Martens (2021) – Hedging Demand and Market Intraday Momentum ⭐ KLÍČOVÁ
- **Citace:** J. Financial Economics 142, 377–403 · https://www3.nd.edu/~zda/intramom.pdf
- **Přečteno:** prvních 40k znaků (abstrakt, úvod, data, tab. 1–3) doslova; tab. 4–12 cíleným vytažením (čísla OVĚŘIT v PDF, hlavně tab. 8 a 11).
- **Typ:** recenzovaná studie, top časopis

## Data a definice
62 futures (17 akciových indexů, 16 dluhopisů, 21 komodit, 8 měn), 12/1974–5/2020, 1min (Tick Data LLC).
- r_ROD = cena(close−30) / cena(včerejší close) − 1 (vše kromě poslední půlhodiny)
- r_LH = poslední půlhodina (cíl). Pravidlo: r_ROD > 0 → long LH, jinak short.
- **NGE (gamma dealerů):** cally Γ·OI·100·P, puty Γ·OI·(−100)·P, součet / tržní hodnota S&P 500.
  Předpoklad: investoři prodávají cally a kupují puty → dealeři long cally, short puty. Jen proxy (bez OTC).

## Hlavní výsledky
- Tab. 2 (akcie): β_ROD 4,18 (t 7,29), R² 2,45 %, **R² OOS 2,88 %**. Dluhopisy 1,90 (5,97); komodity 1,21 (3,63); měny 0,72 (4,57).
  NQ (Nasdaq) 6,36 (t 7,97), R² OOS 3,76 %; ES 6,18 (4,97).
- **Tab. 7 (gamma, 1996–2020):** NGE < 0: β 6,63 (t 4,78), R² 3,58 % · NGE ≥ 0: β 0,82 (t 1,03), R² 0,05 %.
  2 930 dnů se zápornou a 3 158 s kladnou gammou. Efekt roste, čím je gamma zápornější (NGE·rROD −123, t −3,42).
- Tab. 6 (Sharpe bez poplatků): akcie r_ROD 1,73 (úspěšnost 55 %), dluhopisy 1,62, komodity 1,42, měny 0,87.
- Tab. 11: obrat ceny v dalších 1–3 dnech (akcie −29, t −3,16 za 2 dny) → potvrzuje „hedging", ne informace.
- Tab. 5: funguje v 1974–1999 i 2000–2020 (akcie β 5,96 a 3,98).
- Tab. 12: předvídatelnost končí v 16:00 ET (neprotahuje se za close cash trhu).

## Poplatky
„Nepočítáme transakční náklady." Sami píšou: strategie „nemusí být využitelná pro mnoho investorů po nákladech".
S&P futures: kladný čistý Sharpe při nákladu 1 tick (bez čísel).

## Bereme
- Gamma podmínka: obchodovat momentum **jen při záporné gammě dealerů**.
- Pro BTC: gamma z opcí Deribit stejným vzorcem (a alternativně taker-flow metodou Glassnode).
- Nejsilnější efekt je na Nasdaqu (NQ) → kandidát pro škálování na futures.
- **Na BTC netestováno.** Krypto nemá close cash trhu → použijeme 17:00 EST jako Shen 2022.

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/Gamma a dealeři|Gamma a dealeři]] · [[Mapa/Pojmy/Nasdaq|Nasdaq]] · [[Mapa/Pojmy/SP500|SP500]]
- **Zmiňuje ji:** [[docs/strategie-s11-prereg|S11 předregistrace (ZAMČENO po soudu 18. 12. 2026): momentum…]] · [[docs/strategie-s14b-prereg|S14b předregistrace: „pásmo šumu“ na NQ + ES, velikost pro FTMO…]] · [[runs/S11-navrh/1-obhajce|S11-navrh: 1-obhajce]] · [[runs/S11-navrh/1-zalobce|S11-navrh: 1-zalobce]] · [[runs/S11-navrh/2-obhajce|S11-navrh: 2-obhajce]]
<!-- /souvisi -->
