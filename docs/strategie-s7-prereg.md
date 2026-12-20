# S7 předregistrace: trend + carry s cílovou volatilitou, robustní test se „miliony scénářů“

Zapsáno 17. 12. 2026 21:35 PŘED testem. Pravidla a návrh: `docs/quant-playbook-s7.md`. Žádost Duye: „miliony scénářů,
upravovat pomalu různé scénáře“ + rozhodnutí „portfolio cesta k Sharpe 2“ (složka OOS ≥ 0,7).

**Princip:** scénáře slouží k měření **robustnosti a pravděpodobnosti projití**, ne k vybrání nejlepší kombinace.
Vítěz se nevybírá podle maxima, ale podle **středu stabilní oblasti** (plató). Každá varianta se počítá do N pro DSR.

## Data
BTCUSDT a ETHUSDT perp Binance, denní svíčky z 1m dat (close 00:00 UTC), skutečný 8h funding. IS 2021-01–2023-12, OOS 2024-01–2026-11.
Holdout trh: SOLUSDT perp (pokud jsou data; jinak jen BTC/ETH a uvést to).

## Fáze A: předregistrovaná S7 (1 pokus)
Přesně podle `quant-playbook-s7.md` část B: signál = průměr sgn(výnos 20, 60, 120 dní); funding filtr ×0,5 při funding proti pozici > 2× průměr 90 dní;
velikost = signál × (σ_cíl/√2 na trh) / σ_EWMA(poločas 20 d), páka portfolia ≤ 2×; rebalanc denně 00:05 UTC, jen pokud změna pozice > 10 % (snížit obrat);
uzavřít a znovu otevřít každých 25 dní; vlastní denní stop 2,5 %; žebříček DD (−2 % → ×0,8, −4 % → ×0,6, −6 % → flat a pauza 1 den).
σ_cíl (denní) = riziková úroveň / 2,33 pro úrovně **1 %, 1,5 %, 2 %** (karta rizika zatím nerozhodnuta → počítat všechny tři).

**Náklady (jako S6):** taker 0,055 % + 1 bp skluz na vstup i výstup; stop a vynucené uzavření +5 bp; funding skutečný.
Stres náklady: skluz stopů 20 a 50 bp.

## Fáze B: citlivost („upravovat pomalu“) – mřížka kolem S7
| Parametr | Hodnoty |
|---|---|
| sada horizontů | (10,40,80), (20,60,120), (30,90,180), (20,60), (60,120,240) |
| poločas EWMA | 10, 20, 40 |
| funding práh | žádný filtr, 1,5×, 2×, 3× |
| práh rebalancu | 0 %, 10 %, 25 % |
| riziková úroveň | 1 %, 1,5 %, 2 % |
| long/short | long+short, long-only |
= 5×3×4×3×3×2 = **1 080 variant** na trh, počítat na IS i OOS.

Výstupy: (1) heatmapy OOS Sharpe po dvojicích parametrů; (2) podíl variant s OOS Sharpe > 0 a ≥ 0,7; (3) **PBO metodou CSCV** (S = 16 bloků);
(4) DSR předregistrované varianty s N = celkový efektivní počet pokusů projektu (raw ~9 250 + 1 080; efektivní N odhadnout z korelace výnosů variant);
(5) jestli je S7 (výchozí bod) uvnitř plató, nebo na hraně. **Žádná varianta z mřížky se nestává novou strategií bez nové předregistrace a nového holdoutu.**

## Fáze C: miliony scénářů pro prop challenge
Pro S7 (fáze A) a pro medián plató z fáze B:
- **Blokový bootstrap** denních výnosů (bloky 20 dní; citlivost 10 a 40) – **1 000 000 cest** na kombinaci firma × riziková úroveň.
- Firmy a pravidla: HyroTrader 2-Step (10 % + 5 %, denní 5 % statický, max 10 %, min 4 dny, 30 dní bez uzavřeného obchodu), FTMO 2-Step, Propr – podle `docs/prop-firmy.md` (pravidla jen odtud, s datem ověření).
- Intradenní equity pro denní limit: vnitrodenní minimum z 1m dat (bootstrap přenáší celé dny včetně jejich vnitrodenní cesty).
- **Strategie bez výhody** (stejné obchody, výnosy náhodně přeznaménkované / signál permutovaný): stejný 1 000 000 cest.
- **Analytická kontrola:** pravděpodobnost dotyku horní (cíl) a dolní (max ztráta) bariéry pro Brownův pohyb s driftem μ a volatilitou σ z OOS:
  $P(\text{cíl dřív}) = \dfrac{1-e^{2\mu a/\sigma^2}}{e^{-2\mu b/\sigma^2}-e^{2\mu a/\sigma^2}}$ (a = vzdálenost k max ztrátě, b = k cíli; pro μ→0 dává a/(a+b)). Pozn.: ignoruje denní limit a pravidlo 30 dní → jen hrubá kontrola. Rozdíl MC vs vzorec > 5 p. b. = hledat chybu.
- **Stres:** vložit skutečné dny 12. 3. 2020, 19. 5. 2021, 9. 11. 2022, 10. 10. 2025 náhodně do cest (1× za cestu) → pravděpodobnost projití se stresem.
Výstup: pravděpodobnost projití, medián dní do projití, pravděpodobnost porušení denního / max limitu, vše ± 95% interval, pro každou úroveň rizika.

## Kritéria úspěchu (předem)
Složka projde, když: OOS Sharpe ≥ 0,7 na BTC i ETH; DD ≤ 8 %; DSR ≥ 0,9; permutační p < 0,05; PBO < 0,3; S7 leží v plató (≥ 60 % sousedních variant má OOS Sharpe ≥ 0,5);
pravděpodobnost projití 2-Step ≥ 40 % a ≥ 15 p. b. nad strategií bez výhody; se stresem ≥ 30 %.
Doporučená úroveň rizika = nejvyšší pravděpodobnost projití při pravděpodobnosti porušení max limitu ≤ 20 %.

## Výstupy
`docs/test-s7.md` (česky, jednoduše + tabulky), `vysledky/s7_*.csv|json`, kód `scripts/test_s7*.py`, chyby do `journal/chyby.md`, postup do `docs/POSTUP.md`.
