# Test S16: zlato (kanál 175 h) a USD/JPY (denní rozsah) z Instagramu – obě NEPROŠLY

Předregistrace `docs/strategie-s16-prereg.md` (commit 9578e14, zamčeno před stažením dat), kód `scripts/test_s16_zlato_jpy.py`,
výsledky `vysledky/s16_vysledky.json`. Data Databento GC.v.0 + 6J.v.0 **hodinová** (1,28 USD; minutová 27,66 USD = nad limit),
zpětně upravená poměrem při rolování. Fill na open další hodiny; stop/cíl uvnitř hodiny podle high/low, při dotyku obou horší případ
(proto mírně konzervativní, ODHAD). Holdout 2025-12+ neotevřen.

| | Instagram tvrdí | IS 2016–20 | **OOS 2021–11/2025** | ziskové roky |
|---|---|---|---|---|
| Zlato: win / PF | 58 % / 1,39, 10 z 11 let | 49 % / 0,98 | **51 % / 1,00**, Sharpe 0,01 | 4 z 10 |
| USD/JPY: win / PF | 46 % / 1,22, 10 z 11 let | 45 % / 1,03 | **45 % / 1,08**, Sharpe 0,43 (t 1,0) | 6 z 10 |

| Kritérium | Zlato | USD/JPY |
|---|---|---|
| 1 Sharpe ≥ 0,5, t ≥ 2 | ❌ 0,01 | ❌ 0,43, t 1,0 |
| 2 2× náklady > 0 | ❌ −0,35 | ❌ −0,32 |
| 3 obě poloviny > 0 | ❌ −1,09 / 1,10 | ✅ 0,42 / 0,44 |
| 4 permutace p < 0,05 | ❌ 0,27 | ✅ 0,002 |
| 5 zpoždění > 0 | ✅ 0,17 | ✅ 0,34 |
| 6 DSR ≥ 0,95 | ❌ 0,01 | ❌ 0,05 |
| 7 FTMO 6 m +10 p. b. | ❌ 1,2 % vs 1,2 % | ❌ 7,9 % vs 4,2 % |
| **Celkem** | **1/7** | **3/7** |

## Co to znamená
- **Zlato:** žádná výhoda; zisk z reelu (PF 1,39) se nezopakoval. Kladné jen 2024–2025 (silný růst zlata).
- **USD/JPY:** malá skutečná výhoda ve směru (p 0,002), ale hrubě jen ~3 bp na obchod; dvojnásobné náklady ji smažou.
- Tvrzení „10 z 11 let ziskových“ u obou **nesedí** (u nás 4/10 a 6/10) → známka C. Pozor: my máme hodinová data, autor minutová;
  hrubá výhoda je ale tak malá, že to verdikt nezmění (ODHAD).

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/S16|S16]]
- **Témata:** [[Mapa/Pojmy/Zlato|Zlato]] · [[Mapa/Pojmy/Holdout|Holdout]] · [[Mapa/Pojmy/Náklady a skluz|Náklady a skluz]]
- **Zmiňuje:** [[docs/strategie-s16-prereg|S16 předregistrace: Instagram @danielbuilds.ai – kanálový průraz…]]
- **Zmiňuje ji:** [[knihovna/neoverene/REGISTR|Registr neověřených zdrojů]] · [[runs/S28-soud/podklady|S28-soud: podklady]]
<!-- /souvisi -->
