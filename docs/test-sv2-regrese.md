# Test SV2: lineární regrese slabých signálů (22. 12. 2026) – NEPROŠLO 2/7

Prereg `docs/strategie-sv2-regrese-prereg.md` (zámek 0e6c832), skript `scripts/test_sv2_regrese.py`, čísla `vysledky/sv2_regrese.json`. Nápad z videa Quant Model Tier List.
Tři signály (obrat × VIX, VIX minus skutečná volatilita, trend 12 měsíců) předpovídají další den na 4 amerických indexech. Koeficienty se každý rok učí jen z minulosti. Jeden běh, žádné varianty.

| | 2000–2009 | 2010–11/2026 | 2019–11/2026 | 6/2023–11/2026 |
|---|---|---|---|---|
| Sharpe před náklady | 0,03 | 0,58 | 0,50 | 0,77 |
| **Čistý Sharpe** | **−0,48** | **0,09** | **0,07** | **0,27** |

- **Proč to nejde:** předpověď souvisí s dalším dnem jen nepatrně (korelace 0,017) a model je v 98 % dnů long. Je to držení indexu, za které se na FTMO platí swap. Samotné držení S&P 500 mělo Sharpe 0,73, alfa proti němu je −10 % ročně.
- **K S14f nepomáhá:** spolu 1,06 místo 1,19 (p 0,77), ve dnech ztráty S14f součet −0,6 p. b.
- Zabití: bez 10 nejlepších dnů −0,14. DSR 0,00 (N 234).
- Splněna jen kritéria 2 a 3 (kladný od 2019 a od 6/2023). Bez konstanty je výsledek ještě slabší (0,03).

**Poučení:** spojit slabé signály do regrese výhodu nevytvoří, když žádný z nich sám nestačí na náklady. Obejít to jinými signály by byl další pokus na stejných datech, takže nepokračovat.
Znamená to, že **denní směr velkých amerických indexů regresí s těmito signály nevyděláme**. Neříká to nic o regresi napříč stovkami akcií, kde ji kvanti používají nejčastěji (tu dělá vlákno QUANT RESEARCHER).

Oprava při běhu: první spuštění spadlo na výběru roku v tabulce ještě před jakýmkoli výsledkem, pravidla se neměnila.

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/SV2|SV2]]
- **Témata:** [[Mapa/Pojmy/Volatilita|Volatilita]] · [[Mapa/Pojmy/Náklady a skluz|Náklady a skluz]]
- **Zmiňuje:** [[docs/strategie-sv2-regrese-prereg|Předregistrace SV2: lineární regrese slabých signálů (22. 12. 2026,…]]
- **Zmiňuje ji:** [[docs/test-sv1-videa|Test SV1: strategie z videí od Duye (22. 12. 2026) – nic neprošlo,…]]
<!-- /souvisi -->
