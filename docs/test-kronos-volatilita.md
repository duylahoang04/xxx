# Test: Kronos jako předpověď volatility Nasdaqu (23. 12. 2026)

**Verdikt: NEPROŠEL, pro volatilitu ho nepoužívat.** Předregistrace `docs/kronos-volatilita-prereg.md` (zapsána před výpočtem), skript
`scripts/kronos_volatilita.py`, předpovědi `vysledky/kronos_vol_*.csv`. Jedno spuštění, 591 dní 7/2024–11/2026, hodnoceno 471 (prvních 120 na přepočet).

| Model | QLIKE (méně = lépe) | R² | proti HAR | t |
|---|---|---|---|---|
| HAR + noc (náš) | 0,3316 | 0,395 | | |
| Kronos-mini | 0,3775 | 0,291 | +13,8 % (horší) | +2,56 |
| Kronos-small | 0,3617 | 0,303 | +9,1 % (horší) | +1,84 |
| HAR + Kronos-mini (hlavní) | 0,3297 | 0,401 | −0,6 % | −0,47 |
| HAR + Kronos-small | 0,3255 | 0,399 | −1,8 % | −1,48 |

Laťka byla zlepšení aspoň 5 % a t ≤ −2. Kronos o volatilitě něco ví, ale skoro nic navíc proti jednoduchému HAR.
Bez přepočtu volatilitu silně podceňuje (rozdíl ln RV −1,4 až −1,7, tedy zhruba poloviční výkyvy).

**Co test neříká:** nic o směru trhu, o zisku, o modelu base, o dolaďování na našich datech ani o jiném nastavení vzorkování. Jen NQ, jen 30min svíčky.
Do N nepřibývá nic (žádná strategie ani výnos). Test směru jen s novou předregistrací a soudem: kdo je na druhé straně a proč prodělává.
