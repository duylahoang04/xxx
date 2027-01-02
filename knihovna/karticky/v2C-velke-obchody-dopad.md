# Vlna 2 – C: Velké obchody a cenový dopad (5 studií)
Hloubka: 2010.01241 a 2201.02983 celé doslova; 2607.01198, 1412.4503, wp26-42 celé, konce jako vytažení.

## Jha a kol. (2020) – Deep Learning for Digital Asset LOBs (arXiv 2010.01241)
Coinbase BTCUSD, 100 ms, 9 dní 2019, TCN síť. Přesnost 71 % (balancované třídy) na **2 s**; „predikovatelnost často až minutu" jen z grafu. Bez poplatků. → ne přímo.

## Çetin, Lin, Livieri (2026) – Large trades are not automatically news (arXiv 2607.01198)
AAPL 2026, 22 dní. Při „těžkých chvostech" toku mají velké obchody **menší** okamžitou informaci; extrémní obchody působí silněji na 300 s (1,2 bp, t 3,3). Bez poplatků. → hypotéza pro filtr adverse selection.

## Danyliv (2022) – Market Impact of Small Orders (arXiv 2201.02983)
Futures (CL, NG, GC, ES…) 2021: dopad lineární s objemem, pravidlo λ ≈ tick/2 (R² 0,997 u CL). → jen odhad nákladů provedení.

## Donier, Bonart (2015) – A million metaorder analysis of market impact on the Bitcoin (arXiv 1412.4503)
MtGox 2011–2013, 1 mil. metaorderů. **Dopad = odmocninový zákon**: I ≈ Y·σ·√(Q/V), Y ≈ 0,9. Platí i při krachu.
Autoři: „statistická arbitráž na BTC pod úrovní poplatků (tehdy 60 bps) není zisková".
→ **Použít pro model slippage v backtestu:** slippage ≈ 0,9 × denní volatilita × √(naše velikost / denní objem).

## Hazen, Jagtiani, Mester (2026) – Large crypto trades and DeFi (Philadelphia Fed WP 26-42)
On-chain velryby (> 50 mil. USD) 2015–2025: po alertu roste účast ostatních během 15–60 min; vliv na volatilitu malý. Bez výnosů. → nanejvýš doplňkový znak.

## Závěr skupiny C
Velké obchody samy o sobě nejsou spolehlivý signál směru. Hlavní přínos: **odmocninový model slippage pro BTC** (Donier & Bonart) do backtestu.

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/Náklady a skluz|Náklady a skluz]] · [[Mapa/Pojmy/Bitcoin|Bitcoin]] · [[Mapa/Pojmy/Volatilita|Volatilita]]
<!-- /souvisi -->
