# FTMO Futures: pravidla důležitá pro S12 (ověřeno 18. 12. 2026, 23:20 Praha)

Zdroj: https://ftmo.com/en/futures/trading-objectives-and-rules a https://ftmo.com/en/futures/forbidden-trading-practices/

- **Zákaz držení přes konec seance:** „You must not carry any open position or active resting order past the end of the
  permitted trading day. Positions … open at session close are automatically liquidated … **Any strategy that relies on or
  benefits from overnight market exposure is prohibited.**“
- Obchodní den = 18:00 ET až 16:10 ET dalšího dne (FTMO definice).
- Účty Growth / Pro, 50k/100k/150k. Např. Growth 50k: cíl 3 000 USD (6 %), max. drawdown EOD trailing 2 000 USD (4 %),
  v Evaluation bez denního limitu; Pro má tvrdý denní limit (1 000 / 1 500 / 2 000 USD podle velikosti).
- Konzistence v Evaluation: nejlepší den ≤ 40 % zisku. Max. 5 kontraktů (mini) / 50 micro. Měsíční předplatné, CME data, ES/MES, ZN aj.
- Nesmí se otevírat pozice do 2 % od cenového limitu CME.

## Dopad na S12
S12 drží pozici close → close (přes noc). To na FTMO Futures **nejde** (zákaz výslovný). Na FTMO CFD jde, ale swap výhodu sní
(`docs/test-s12.md`). Jediná cesta u FTMO = efekt **uvnitř seance** (např. vstup 9:30 → výstup 16:00 ET, nebo 18:00 → 16:00
ET, pokud FTMO podpora potvrdí, že to není „overnight exposure“). Ověřit na hodinových datech, jakou část výnosu tvoří den vs. noc.

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/FTMO a challenge|FTMO a challenge]] · [[Mapa/Pojmy/Swap a držení přes noc|Swap a držení přes noc]]
- **Zmiňuje:** [[docs/test-s12|S12 výsledek (18. 12. 2026): převažování 60/40 na US500 CFD –…]]
- **Zmiňuje ji:** [[docs/prop-firmy-vice-uctu|Prop firmy: boti, více účtů, kopírování mezi účty (21. 12. 2026)]] · [[runs/S13v2/1-obhajce|S13v2: 1-obhajce]] · [[runs/S13v2/1-zalobce|S13v2: 1-zalobce]] · [[runs/S13v2/podklady|S13v2: podklady]] · [[runs/S13v2/verdikt|S13v2: verdikt]]
<!-- /souvisi -->
