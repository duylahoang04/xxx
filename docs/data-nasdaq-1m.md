# Minutová data Nasdaq (NQ / QQQ) – poznámky od Duye (17. 12. 2026)

Zdroj: text, který Duy vložil do vlákna backtestů 17. 12. ve 21:00 (Praha). **Neověřeno.** Ceny a podmínky je potřeba ověřit
na oficiálních stránkách, než se cokoli zaregistruje nebo koupí (pravidlo 0 Kč).

## Cesta A: Databento (kredit 125 USD zdarma)
- Schéma `ohlcv-1m` (minutové svíčky), nestahovat `trades` ani `mbo` (drahé).
- Futures Nasdaq-100: dataset `GLBX.MDP3`, symbol `NQ.c.0` (kontinuální přední kontrakt), menší `MNQ.c.0`.
- ETF: dataset `XNAS.ITCH`, symbol `QQQ`.
- Před stažením vždy `client.metadata.get_cost(...)`, stahovat jen když cena sedí. Pak `timeseries.get_range(...)` → CSV.
- Potřeba: Duyova registrace (jen s jeho souhlasem), API klíč do `.env`, povolit host Databento v prostředí.

## Cesta B: FirstRate Data (placené CSV)
- Jednorázový balíček 1m dat, údajně ~30–100 USD, futures back-adjusted. **Placené → jen se souhlasem Duye a předem ověřenou cenou.**

## Na co dát pozor u 1m Nasdaq
1. Časy: API vrací UTC; hlavní seance 9:30–16:00 New York (převádět přes časovou zónu, ne pevný posun).
2. Pre-market / after-hours: předem rozhodnout RTH vs. 23 h futures.
3. Rolování NQ: bez back-adjustace falešné skoky ceny při rolu každé 3 měsíce.
4. Náklady: komise brokera / prop firmy + skluz aspoň 1–2 ticky NQ na stranu.
