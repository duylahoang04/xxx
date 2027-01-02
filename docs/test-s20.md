# Test S20: S14f na Nikkei (NKD, Tokio 9:00–15:00), 2013–11/2025 – verdikt: NEPROŠLO (k1, k2, k4 ✗)

Prereg `docs/strategie-s20-prereg.md` (zámek 0ee7804, soud `runs/S20-soud/`), skript `scripts/test_s20.py`, čísla `vysledky/s20_vysledky.json`.
Strážce: N = 126, DSR 0,00 → NEPROŠLO. Holdout NKD se neotevírá.

| | Hodnota |
|---|---|
| Čistý Sharpe (1,5 ticku/stranu) | **−1,03** (2013–18 −0,87, 2019–25 −1,20) |
| **Hrubý Sharpe (bez nákladů)** | **0,95** |
| Bod nuly | ~0,7 ticku/stranu (0,5 ticku: 0,28; 1 tick: −0,38) |
| Náklad v bp na stranu | 4,2 (2013–18), 2,7 (2019–25) – NQ ~0,25 |
| Korelace s NQ (t, t−1, t+1) | −0,01 / −0,01 / 0,00 ✓ |
| Seance do 15:30 | −1,29 (není „křehké“, ale také ztráta) |
| Podle objemu dne (nízký/střední/vysoký) | −2,26 / −2,64 / 0,28 |

## Co to znamená
- Signál v Tokiu **existuje** (hrubě 0,95, nezávislý na NQ), ale je malý vůči nákladům: NKD je drahý (tick 5 bodů) a tenký.
- Při 1,5 ticku (7,5 bodu) na stranu je čistě ztrátový ve všech obdobích kromě 2020 → neobchodovat.
- Jen informace (nový pokus, ne závěr): kdyby FTMO JP225 měl spread + skluz ≤ ~3 body/stranu, byla by hrubá výhoda použitelná.
  To by se dalo ověřit jen změřením spreadu na FTMO Free Trial a novým předregistrovaným testem (N +1).
## Audit (krátký, vlastní)
Hrubý výnos kladný, čistý záporný o rozdíl odpovídající nákladům (~0,67 obchodu/den × 2 × 1,5 ticku × páka). Dny rolování vyřazeny,
0 dnů se dvěma kontrakty. Rozhodnutí jen v minutách s obchodem, σ jen z obchodovaných minut (soud). Bez dalších nálezů.

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/S20|S20]]
- **Témata:** [[Mapa/Pojmy/Asijské trhy|Asijské trhy]] · [[Mapa/Pojmy/Náklady a skluz|Náklady a skluz]] · [[Mapa/Pojmy/Nasdaq|Nasdaq]]
- **Zmiňuje:** [[docs/strategie-s20-prereg|S20 předregistrace: S14f na Nikkei 225 (NKD) v tokijských hodinách…]]
<!-- /souvisi -->
