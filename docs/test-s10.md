# Test S10: ORB + velký noční gap na NQ – NEPROŠLA (2 ze 6 kritérií)

Předregistrace `docs/strategie-s10-prereg.md` (commit 1f699a1), kód `scripts/test_s10_orb_gap.py` (běh 8 s),
výsledky `vysledky/s10_vysledky.json`, obchody `vysledky/s10_obchody.csv`. Data NQ 1m RTH 2010-06..2025-11,
holdout 2025-12..2026-11 **neotevřen**. Náklady 1,5 ticku/strana + 2 ticky na stop, riziko 1 %.

## Výsledky
| | n | win (hrubě) | mean R hrubě | mean R čistě | t | 95% CI R | Sharpe | Sharpe 2× nákl. |
|---|---|---|---|---|---|---|---|---|
| H0 vše IS 2010–18 | 1 895 | 46,8 % | −0,047 | −0,102 | −5,1 | −0,14..−0,06 | −1,84 | −2,79 |
| **H1 gap IS** | 759 | 50,5 % | +0,025 | −0,025 | −0,8 | −0,09..+0,04 | −0,29 | −0,84 |
| H0 vše OOS 2019–25 | 1 646 | 53,2 % | +0,052 | +0,040 | 1,9 | −0,00..+0,08 | 0,72 | 0,50 |
| **H1 gap OOS** | 674 | 52,7 % | +0,049 | +0,037 | 1,1 | −0,03..+0,10 | 0,43 | 0,29 |

Kvintily gapu (hranice z IS), win rate: IS 43,8 / 43,8 / 44,9 / 50,9 / 50,4 % (Spearman p = 0,00004);
OOS 51,8 / 48,9 / 60,3 / 51,1 / 54,0 % (p = 0,10, bez monotonie).

| Kritérium | Výsledek | |
|---|---|---|
| 1 IS replikace efektu gapu | p = 0,00004, win 44 → 51 % | ✅ |
| 2 OOS mean R > 0, t ≥ 2, CI nad 0 | +0,037 R, t 1,1, CI přes 0 | ❌ |
| 3 OOS Sharpe ≥ 0,5, při 2× nákladech > 0 | 0,43 / 0,29 | ❌ |
| 4 permutace filtru (OOS) p < 0,05 | p = 0,53 (filtr nepřidá nic proti náhodným dnům) | ❌ |
| 5 zpoždění 1 a 5 min: R > 0 | +0,031 / +0,060 | ✅ |
| 6 FTMO 6 měs. ≥ 10 p. b. nad nulou | 3,9 % vs 1,9 % (5 let bez limitu: 52 % vs 30 %) | ❌ |

## Co to znamená
- Efekt z videa **se na NQ zopakoval statisticky** (velký gap = vyšší win rate ve vývojových datech),
  ale **ne ekonomicky**: i nejlepší dny jen ~+0,025 R hrubě, po nákladech ztráta.
- V OOS 2019–2025 filtr nepomáhá vůbec (permutace p 0,53). Kladné OOS je u všech ORB stejně (H0), tedy režim
  trhu 2019–25 (silné trendy Nasdaqu), ne gap. **H0 OOS nevybírat dodatečně** – IS 2010–18 je jasně ztrátový (t −5,1);
  byl by to přesně výběr podle OOS, před kterým varuje neurotrader888 i naše diagnóza.
- Video počítalo bez nákladů; 1:1 cíl s mediánem rizika ~ desítky bodů dává náklady ~0,05 R, které výhodu sežerou.
- Efektivní počet pokusů projektu teď ≈ 106.

Doporučení: ORB na indexech uzavřít. Pokračovat dalším kandidátem z `docs/kandidati-strategii.md`
(momentum poslední půlhodiny NQ+ES, Baltussen 2021) se stejným postupem (předregistrace → test → permutace → FTMO MC).

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/S10|S10]]
- **Témata:** [[Mapa/Pojmy/Nasdaq|Nasdaq]] · [[Mapa/Pojmy/Náklady a skluz|Náklady a skluz]] · [[Mapa/Pojmy/Permutační test|Permutační test]]
- **Zmiňuje:** [[docs/strategie-s10-prereg|S10 předregistrace: ORB (open range breakout) jen ve dnech s velkým…]]
- **Zmiňuje ji:** [[docs/strategie-s12-prereg|S12 předregistrace (ZAMČENO po soudu 18. 12. 2026): převažování…]] · [[runs/S11-navrh/1-obhajce|S11-navrh: 1-obhajce]] · [[runs/S11-navrh/1-zalobce|S11-navrh: 1-zalobce]] · [[runs/S11-navrh/2-zalobce|S11-navrh: 2-zalobce]] · [[runs/S11-navrh/podklady|S11-navrh: podklady]]
<!-- /souvisi -->
