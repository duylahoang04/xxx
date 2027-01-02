# Test S14f: S14 s opraveným vstupem podle studie (21. 12. 2026)

Prereg `docs/strategie-s14f-prereg.md` (zámek bc248db), kód `scripts/test_s14f.py`, výsledky `vysledky/s14f/`. N = 121. Holdout zamčený.

| | S14 (původní) | **S14f (opravená)** |
|---|---|---|
| OOS 2019–11/2025 čistý Sharpe | 1,21 (t 3,10) | **1,33 (t 3,41)** |
| IS 2010–18 čistý / hrubý | 0,24 / 1,04 | 0,46 / 1,18 |
| OOS výnos/rok (páka do 4×, cíl 2 % vol) | 17,6 % | 19,3 % |
| OOS max. propad | 15,1 % | 16,0 % |
| 2× náklady / CFD | – | 1,16 / 1,16 |
| Zpoždění 1 / 5 min | – / 0,88 | 1,10 / 0,95 |
| Permutace p | <0,001 | <0,001 |
| DSR (N 107 → 121) | 0,73 | 0,82 |
| Po zveřejnění studie (6/2024+, 358 dní) | 1,12 | 0,99 |
| FTMO 6 m (velikost 0,5 % denní vol) | 0 % | 0 % |
| FTMO bez časového limitu (5 let) | 85 % | 91 % (bez výhody 1 %) |
| **Kritéria** | 6/8 | **6/8** (neprošlo 7 DSR ≥ 0,95 a 8 FTMO 6 m) |

## Co to znamená
- Oprava pomohla všude (IS i OOS, náklady, zpoždění), ale verdikt se nemění: **6/8, NEPROŠLA** podle zamčených kritérií.
- DSR 0,82: s 121 pokusy je Sharpe 1,33 stále možné vysvětlit štěstím s pravděpodobností ~18 %.
- FTMO 6 m = 0 % je dáno zamčenou malou velikostí (0,5 % denní vol ≈ 3,6 %/rok výnos), ne směrem strategie.
  Bez časového limitu projde 91 % vs. 1 % bez výhody.
- Po zveřejnění studie mírně slabší (0,99 vs. 1,33): v souladu se slábnutím publikovaných výhod.
- Roky OOS: 2019 0,26 · 2020 1,35 · 2021 1,06 · 2022 1,94 · 2023 2,45 · 2024 2,20 · 2025 0,42.

## Co jsme změnili
- Paper trading od 21. 12. 2026 počítá podle S14f (`paper/s14_papir.py`).
- S14f nahrazuje S14 jako základ pro další varianty.

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/S14f|S14f]]
- **Témata:** [[Mapa/Pojmy/Holdout|Holdout]] · [[Mapa/Pojmy/FTMO a challenge|FTMO a challenge]] · [[Mapa/Pojmy/Deflated Sharpe|Deflated Sharpe]]
- **Zmiňuje:** [[docs/strategie-s14f-prereg|S14f předregistrace: S14 s opravenou logikou vstupu podle studie…]]
- **Zmiňuje ji:** [[docs/test-s14f-holdout|S14f na zamčeném roce 12/2025–11/2026 (21. 12. 2026) – verdikt:…]] · [[docs/test-s14g|Test S14g: walk-forward S14f (21. 12. 2026) – verdikt: PEVNÁ S14f…]] · [[paper/README|Paper trading S14 (bod 4 a 5 plánu, 21. 12. 2026)]] · [[runs/KRONOS-soud/podklady|KRONOS-soud: podklady]] · [[runs/S14g-soud/1-obhajce|S14g-soud: 1-obhajce]]
<!-- /souvisi -->
