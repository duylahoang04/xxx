# Vlna 2 – K: Win rate, meta-labeling, perps data (5 zdrojů)
Hloubka: 2310.14973 celé doslova; ostatní ~40k znaků doslova, zbytek výtah.

## Nousiainen (2021, diplomová práce) – Meta-labeling na ES
Donchian + Random Forest filtr. Přesnost 0,555 vs základ 0,557 → filtr přidal ~2 p.b. hit rate; Sharpe 7–13 nevěrohodný; parametry laděny na testu; bez nákladů. → varování.
## Deng (2026, arXiv 2612.08107) – Meta-labeling medium-term
34 US ETF/akcií, 30min svíčky, test 2025–26 mimo vzorek. Meta-model zvedá přesnost nad základní míru o **+0,4 až +5,2 p.b.** Bez backtestu a nákladů.
→ **Realistické očekávání: meta-labeling zvedne win rate o ~2–5 p.b., ne o 20.**
## Kim, Park (2025) – Návrh funding rate (teorie)
Funding je 8h průměr. Bez dat.
## Giagkiozis, Said (2024, Ledger) – OI vs objem na perps
Na ByBit/OKX v 60–76 % minut **OI nesedí s objemem** → data OI z těchto burz nespolehlivá. Kraken/HTX sedí. → kontrola kvality dat před použitím OI.
## Chen, Ma, Nie (2024) – DEX perps a volatilita
Neočekávaný objem, OI a likvidace souvisí se stejnodenní volatilitou (R² 0,6). Nepredikuje. → filtr režimu.

## Závěr K
Win rate se dá zvednout filtrem, ale typicky o pár p.b. a riziko je, že klesne očekávaný zisk. Měřit **očekávání na obchod po nákladech**, ne win rate samotný.

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/Náklady a skluz|Náklady a skluz]] · [[Mapa/Pojmy/Funding a perpetuals|Funding a perpetuals]] · [[Mapa/Pojmy/Volatilita|Volatilita]]
<!-- /souvisi -->
