# Jak backtest lže: kontrolní seznam před každým testem

Účel: projít před každou předregistrací a po každém testu. Každý bod má otázku, jak ho poznat, a co děláme my.
Zdroje: Bailey & López de Prado 2014 (deflated Sharpe, https://doi.org/10.3905/jpm.2014.40.5.094),
Bailey, Borwein, López de Prado 2016 (PBO, https://doi.org/10.21314/jcf.2016.322),
Harvey, Liu, Zhu 2016 (t > 3 při mnoha pokusech, https://doi.org/10.1093/rfs/hhv059),
McLean & Pontiff 2016 (slábnutí po zveřejnění), DeMiguel a kol. 2009 (jednoduchost, https://doi.org/10.1093/rfs/hhm075),
Masters (MCPT, `docs/mcpt-permutacni-test.md`). Konkrétní příklady z našich testů jsou v `journal/chyby.md`.

| # | Jak backtest lže | Jak to poznat | Co děláme |
|---|---|---|---|
| 1 | **Pohled do budoucnosti** (look-ahead): signál používá cenu, která v okamžiku rozhodnutí ještě nebyla známá (close baru, denní high/low, VWAP celého dne) | Posunout signál o 1 bar dopředu: když výsledek zkolabuje, byl tam únik. Zašumět budoucí data: výsledek se nesmí změnit | Test zpoždění 1 a 5 min, test zašumění budoucnosti v auditu |
| 2 | **Přeučení** (ladění parametrů, dokud to nevyjde) | Hodně parametrů, ostrý vrchol v mřížce, IS výrazně lepší než OOS | Předregistrace zamčená commitem, ≤ 3–4 parametry, mřížka citlivosti |
| 3 | **Mnoho pokusů** (vybereme nejlepší z mnoha) | Počet všech zkoušených variant v projektu | Počítadlo N, deflated Sharpe, laťka náhody (dnes ~1,0 při N ≈ 113) |
| 4 | **Podcenění nákladů**: spread, komise, skluz, swap, rolování | Hrubý zisk na obchod vs náklad na obchod; když je poměr < 3×, je to křehké | Náklady 1× a 2×, CFD přirážka, nejdřív kontrola hrubý zisk vs náklady |
| 5 | **Nereálné plnění**: limitka „vyplněná“ na přesné ceně, stop bez skluzu, obchod na ceně, kterou nešlo koupit | Vstupy na high/low baru, stopy při gapu | Vstup na open dalšího baru, stres skluzu stopu 5/20/50 bp |
| 6 | **Chyby dat**: rolování futures, časová pásma (CME Chicago vs NY), letní čas, díry, duplicitní bary | Skoky ceny v den rolování, obchody mimo seanci | Dny rolování vynechány, kontrola časů v auditu, datový strážce |
| 7 | **Survivorship bias**: testujeme jen to, co dnes existuje (akcie z dnešního indexu) | Univerzum podle dnešního složení | U akcií nutné historické složení indexu (u futures NQ/ES nehrozí) |
| 8 | **Krátký vzorek / jeden režim** | Málo let, málo obchodů, výsledek z jednoho období | Poloviny OOS zvlášť, výsledek bez 10 nejlepších dnů, víc trhů (šíře) |
| 9 | **Výsledek stojí na pár dnech** | Bez 10 nejlepších dnů zmizí | Kritérium „bez 10 nejlepších dnů > 0“ |
| 10 | **Únik z holdoutu**: podívali jsme se na data, která měla být schovaná, a pak upravili pravidla | Holdout otevřený víc než jednou | Poslední rok zamčený, otevřít jen jednou při splnění všech kritérií |
| 11 | **Beta místo výhody**: strategie jen drží trh, který rostl | Regrese na buy & hold, alfa t | Srovnání s long-only, alfa t |
| 12 | **Chybná velikost / páka**: velikost počítaná z budoucí volatility, nebo páka, kterou broker nedovolí | Vol z dat včetně dneška | Volatilita jen z minulých dní, limit páky podle FTMO |
| 13 | **Pravidla prop firmy chybí**: denní limit počítaný z close místo z equity během dne | Nejhorší propad během dne vs na close | Denní limit 3 % z equity včetně otevřené ztráty |
| 14 | **Slábnutí po zveřejnění** | Výsledek po datu publikace studie | Zvlášť období po publikaci (u S14 06/2024+) |
| 15 | **Náhoda vypadá jako výhoda** | Permutační test, náhodné vstupy jako kontrolní skupina | Permutace po dnech, MCPT, Monte Carlo proti strategii bez výhody |
| 16 | **Chyba v kódu** | Druhá nezávislá implementace dá jiné číslo | Nezávislý audit (agent auditor), reprodukce na 30 náhodných dnech ručně |

**Pravidlo:** dokud test neprojde body 1–16, výsledek není důkaz. I pak je to jen důkaz z minulosti; skutečnou kontrolou je paper trading.

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/Holdout|Holdout]] · [[Mapa/Pojmy/Permutační test|Permutační test]] · [[Mapa/Pojmy/Stop-loss|Stop-loss]]
- **Zmiňuje:** [[docs/mcpt-permutacni-test|Monte Carlo permutační test (MCPT) podle neurotrader888 / Masters]] · [[journal/chyby|Deník chyb]]
- **Zmiňuje ji:** [[docs/audit-s14-podle-seznamu|Audit S14/S14b podle docs/jak-backtest-lze.md (21. 12. 2026,…]] · [[docs/kalendar-zprav|Kalendář zpráv USA 2010–2026 (bod 3 plánu, 21. 12. 2026)]] · [[docs/risk-management|Risk management projektu (21. 12. 2026, návrh v1)]] · [[docs/strategie-s14c-prereg|S14c předregistrace: S14 + velikost podle síly dne, dny zpráv,…]] · [[runs/S14c-soud/podklady|S14c-soud: podklady]]
<!-- /souvisi -->
