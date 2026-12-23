# Spready FTMO z internetu (21. 12. 2026, 11:55 SEČ) – ODHAD, ne vlastní měření

| Symbol | FTMO spread | Zdroj | Náš model v testech | Poměr |
|---|---|---|---|---|
| US100 (NAS100) | **1,48 bodu** (≈ 0,74 b/stranu) | [propspread.com/live](https://www.propspread.com/live), 15min průměr, 21. 12. 10:55 UTC (mimo US seanci) | 1,5 ticku = 0,375 b/stranu | ~2× |
| US100 | ~1,7 bodu průměr, širší v evropské seanci | [GitHub TTrades bot](https://github.com/robinvandschang-png/TTrades-mechanical-bot) (bez data) | | ~2,3× |
| US100 | 1,66 (Raw účet) | [fxverify.com](https://fxverify.com/tools/prop-firm-spreads/ftmo-2509) (bez data) | | ~2,2× |
| XAUUSD | **42,5 ¢**, 47,59 USD/lot round turn vč. komise | propspread.com/live, 21. 12. | 0,15 USD/stranu | ~1,6× |
| JP225 | ~10 (jednotka a datum neuvedeny) | souhrn vyhledávání, propfirmmatch/fxverify | 7,5 b/stranu (NKD) | ~0,7× (neověřeno) |
FTMO spready oficiálně nezveřejňuje (živě jen v MT5/na stránce symbolů); indexy bez komise, páka Swing 1:15 (`ftmo.com/wp-json/ftmo/symbols`, 21. 12.).

## Co to znamená (ODHAD)
- **US100:** náklady ~2× náš model; s rezervou na skluz 2,5×. S14f 2019–11/2026: Sharpe 1,31 → 1,15 (2×) → 1,07 (2,5×) → 1,00 (3×).
  Šance projít challenge do roka (fáze 1 1,25 % vol, stop −2 %): 69 % → **61 %** → **58 %** → 54 %. Pod laťkou 1,1 b/stranu → OK.
- **Zlato:** 1,6× model → S22 (0,22 při 1×, −0,44 při 2×) ≈ nula. Zlato na FTMO nepoužitelné.
- **Nikkei:** bod nuly ~3,5 b/stranu; FTMO ~5 b/stranu (neověřené) → stále ztráta. Nepoužitelné, dokud měření neukáže ≤ 3 body.
## Vlastní měření (Duy, webová platforma FTMO, Free Trial 200K)
| Čas (Praha) | Bid / Ask US100.cash | Spread |
|---|---|---|
| 21. 12. 2026 20:15 (14:15 NY) | 27 797,33 / 27 798,78 | **1,45 bodu** (≈ 0,73 b/stranu) |
| 21. 12. 2026 21:32 (15:32 NY, hned po posledním vstupním čase) | 27 824,58 / 27 826,03 | **1,45 bodu** |
Sedí s veřejnými čísly a s naším testem 2× nákladů. Spread je stabilní i v rozhodovací čas (21:30). Měření spreadu je tím hotové. Skluz zatím neměřen.

Ověřit vlastním měřením v MT5 v 10:00–15:30 ET (spread i skluz tržních příkazů) před nákupem challenge.

## Živé spready přímo od FTMO (22. 12. 2026, 14:45–14:53 Praha, medián, bp na stranu bez skluzu)
Zdroj: veřejná stránka [ftmo.com/en/symbols](https://ftmo.com/en/symbols/), bez přihlášení, `scripts/ftmo_spready_zapis.js`. Měřeno před otevřením americké burzy, v seanci se může lišit.

| Levné | Střední | Drahé |
|---|---|---|
| GER40 0,22 · US30 0,25 · UK100 0,30 · US100 0,33 · US500 0,41 | AUS200 0,56 · XAUUSD 0,60 · JP225 0,83 · EU50 1,02 | HK50 1,6 · US2000 2,0 · UKOIL 3,8 · XAGUSD 4,0 · USOIL 4,8 · COFFEE 5,3 · SOYBEAN 7,9 · COCOA 14 · XPTUSD 16 · WHEAT 18 · XPDUSD 32 |

**Kontrola v americké seanci (22. 12., 19:35–19:36 Praha, 5 odečtů, medián, bp na stranu):** USOIL 7,2 centu = 4,3 · UKOIL 6,4 centu = 3,4 · US100 1,45 bodu = 0,26 · US30 0,21 · US500 0,41 · GER40 0,26 · XAUUSD 0,59 · XAGUSD 6,4.
Ropa je tedy drahá i v seanci a závěr S33 platí. Vzorek je krátký, jen jeden den a jedna minuta.

## Kde je FTMO levné a co nám tam zbude (23. 12. 2026)
Náklad tam i zpět = celý spread + komise. Spread: denní medián z 22. 12. (indexy, zlato, ropa, stříbro), měny a krypto jen noční odečet 23. 12. 1:29 Praha. Komise a swapy: `ftmo.com/wp-json/ftmo/symbols`; u měn (5 USD/lot) a krypta (0,065 %) FTMO nepíše, zda je to na stranu, nebo tam i zpět. U krypta počítáno na stranu, u měn tam i zpět (ODHAD). Denní pohyb = průměr |změny závěr–závěr| za 12 měsíců (Yahoo).

| Trh | Tam i zpět, bp | USD na pozici 100 tis. | Podíl z denního pohybu |
|---|---|---|---|
| US100 | 0,56 | 6 | 0,5 % |
| GER40 | 0,48 | 5 | 0,6 % |
| US30 | 0,46 | 5 | 0,7 % |
| XAUUSD | 1,5 | 15 | 1,1 % |
| JP225 | 1,7 | 17 | 1,2 % |
| US500 | 0,8 | 8 | 1,2 % |
| UK100 | 0,9 | 9 | 1,6 % |
| AUS200 | 1,1 | 11 | 1,9 % |
| AUDUSD, USDJPY, EURUSD, GBPUSD | 0,6–0,8 | 6–8 | 2,0–2,4 % |
| EU50, HK50 | 1,7 / 2,9 | 17 / 29 | 2,2 / 3,1 % |
| USOIL, UKOIL, XAGUSD, US2000 | 9 / 7,2 / 10,7 / 3,5 | 90 / 72 / 107 / 35 | 2,8–3,8 % |
| BTC, ETH | 13–17 | 130–170 | asi 8 % |
| COFFEE, SOYBEAN, WHEAT, XPT | 11–46 | 110–460 | 6–22 % |

**Přepočet pravidel S14f se skutečným spreadem** (`scripts/naklady_ftmo.py`, plus skluz 0,1 bp na stranu ODHAD; jen data do 11/2025, která už pravidla viděla, žádný nový pokus, N beze změny). Bez pravidel FTMO (pátek, FOMC), proto je US100 o něco výš než v testu FTMO (1,08–1,2).

| Trh | Hrubý Sharpe | Čistý celé období | Čistý od 2019 | Při 2× nákladech | Snese bp/stranu |
|---|---|---|---|---|---|
| US100 | 1,43 | 1,18 | **1,28** | 0,94 | 2,2 |
| GER40 | 0,72 | 0,47 | 0,37 | 0,22 | 0,9 |
| JP225 | 0,98 | 0,43 | 0,06 | −0,12 | 1,7 |
| US30 | 0,55 | 0,25 | 0,16 | −0,05 | 0,6 |
| HK50 | 1,17 | 0,21 | 0,19 | −0,73 | 2,0 |
| XAUUSD | 0,64 | 0,04 | −0,07 | −0,55 | 0,9 |
| UK100 | 0,24 | −0,16 | −0,46 | −0,57 | 0,2 |
| AUS200 | 0,27 | −0,36 | −0,50 | −0,98 | 0,3 |
| US2000 | 0,24 | −0,87 | −1,21 | −1,94 | 0,4 |

US100 + GER40 stejným dílem: 1,19 od 2019 proti 1,25 samotného US100 (stejná metoda). Další trhy výsledek zhorší.
**Závěr:** levné je sedm trhů, vydělává s jistotou větší než náhoda jen US100. Nízký spread je podmínka, ne zdroj zisku. Nikkei byl dřív zamítnut s příliš vysokým nákladem (−1,03); se skutečným spreadem je od 2019 na nule, zůstává zamítnutý.
**Peníze:** S14f na FTMO 2-Step, opatrný Sharpe 0,86: průměr +8,7 tis. USD za 24 měsíců na účet 100k po poplatcích, asi 34,6 tis. USD na strop 400k; 20 % cest v mínusu, první rok medián −0,6 tis. USD (`docs/sim-futures-prop.md`).
