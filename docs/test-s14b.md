# Test S14b: „pásmo šumu“ NQ + ES, velikost pro FTMO – NEPROŠLA (7 z 10, audit bez chyby)

Předregistrace `docs/strategie-s14b-prereg.md` (commit acf28a0, po soudu `runs/S14b-soud/`). Kód `scripts/test_s14b.py` (běh 24 s),
čísla `vysledky/s14b_vysledky.json`, obchody `vysledky/s14b_obchody.csv`. ES.v.0 1m z Databento (21,04 USD). Holdout neotevřen.

## Výsledky (čistě po nákladech, velikost podle studie)
| | IS 2010–18 Sharpe | OOS 2019–11/25 Sharpe (t) | OOS 1. / 2. půlka | 06/2024+ |
|---|---|---|---|---|
| NQ | 0,23 | 1,21 (3,11) | 0,89 / 1,54 | 1,11 |
| ES | **−1,10** | 0,76 (1,96) | 0,59 / 0,94 | 0,21 |
| Portfolio 50/50 | −0,48 | **1,06 (2,78)** | 0,80 / 1,33 | 0,72 |

ES: hrubě 3,4 bp/obchod, čistě 1,6 bp (NQ 5,0 / 4,4). Korelace denních výsledků NQ/ES na OOS 0,68.

| Kritérium | Výsledek | |
|---|---|---|
| 1 ES OOS Sharpe ≥ 0,7 a t ≥ 2 | 0,76, t 1,96 | ❌ (těsně) |
| 2 portfolio Sharpe ≥ 1,0, t ≥ 2,5 | 1,06, t 2,78 | ✅ |
| 3 2× náklady / CFD > 0 | 0,57 / 0,57 (stejná zátěž 6 ticků) | ✅ |
| 4 poloviny > 0 (portfolio i ES) | 0,80 / 1,33; 0,59 / 0,94 | ✅ |
| 5 zpoždění 1 / 5 min > 0 | 0,85 / 0,62 | ✅ |
| 6 permutace p < 0,05 | p < 0,001 (i po dnech, audit) | ✅ |
| 7 DSR ≥ 0,95 (N = 112) | **0,59** (laťka náhody 0,98, potřeba ~1,6) | ❌ |
| 8 FTMO bez limitu ≥ 60 %, +20 p. b., vol 0,3–0,5 % | 99,5 % vs 21,5 %, vol 0,37 % | ✅ |
| 9 mechanismus a+b+c | a) 14:00–15:30 3,6 bp < 10:00–11:30 3,8 bp ❌; b) long 4,9 / short 1,2 ✅; c) horní třetina 7,4 > dolní 0,3 ✅ | ❌ |
| 10 bez 10 nejlepších dnů > 0, nad long-only | 0,54; long-only 0,14 | ✅ |
| 11 audit | bez chyby, která mění verdikt | ✅ |

FTMO (velikost k = 0,45 z IS, denní vol OOS 0,37 %, nejhorší den −2,2 %, max. propad 6,7 %): bez časového limitu projde 99,5 %
(s poloviční výhodou 86,6 %), ale **do 1 roku jen 2,7 % a do 6 měsíců 0,02 %**. Výhoda je malá a pomalá.

## Audit (agent Auditor, nezávisle)
Reprodukce shodná; look-ahead testem zašumění budoucnosti nenalezen; ES časy, rolování (63 rolů, vždy mimo RTH) a reimplementace
30 dnů bez rozdílu. ES IS −1,10 je skutečnost modelu: hrubě +0,81 Sharpe, ale fixní 1,5 ticku při ceně ES 1 100–2 000 = až 6,8 bp/obchod
(ODHAD nákladů; skutečný spread ES ~1 tick). Permutace po obchodech je mírnější, po dnech p = 5e-5, verdikt beze změny.

## Co to znamená
1. Na NQ výsledek S14 drží (stejná čísla), ale **druhý trh ho jen slabě potvrzuje**: ES vydělává méně, v IS po nákladech prodělával
   a po zveřejnění studie (06/2024+) je skoro nula.
2. **Zisk nevzniká tam, kde říká vysvětlení:** obchody ke konci dne nejsou lepší než ranní a short vydělává 4× méně než long.
   Teorie „nucených zajišťovatelů“ tak data nepotvrzují; větší díl může být obecný trend dne.
3. Sharpe 1,06 je při ~112 pokusech projektu na úrovni náhody (0,98). Holdout zůstává zamčený.
4. Pro FTMO: bez termínu by to statisticky prošlo, ale trvalo by roky. To neodpovídá cíli projektu.

Pravidla se nepřelaďují. Případné S14c (nákladový model v bp podle skutečného spreadu, gamma filtr) jen jako nová předregistrace.

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/S14b|S14b]]
- **Témata:** [[Mapa/Pojmy/SP500|SP500]] · [[Mapa/Pojmy/Nasdaq|Nasdaq]] · [[Mapa/Pojmy/FTMO a challenge|FTMO a challenge]]
- **Zmiňuje:** [[docs/strategie-s14b-prereg|S14b předregistrace: „pásmo šumu“ na NQ + ES, velikost pro FTMO…]]
- **Zmiňuje ji:** [[docs/strategie-s14c-prereg|S14c předregistrace: S14 + velikost podle síly dne, dny zpráv,…]] · [[docs/strategie-s19-prereg|S19 předregistrace: S14 na zlatě – test na nových datech 2010–2019…]] · [[runs/S14c-soud/1-obhajce|S14c-soud: 1-obhajce]] · [[runs/S14c-soud/podklady|S14c-soud: podklady]] · [[runs/S19-soud/1-zalobce|S19-soud: 1-zalobce]]
<!-- /souvisi -->
