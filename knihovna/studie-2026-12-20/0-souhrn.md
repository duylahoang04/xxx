---
name: souhrn-6-studii-2026-12-20
description: Souhrn 6 studií (RL, LOB simulátory, LLM agenti) z fotek Duye 20. 12.; co převzít
---
# 6 studií z 20. 12. 2026: souhrn
PDF a text: /mnt/project-files/studie/2026-12-20/ (arXiv / ACL, zdarma). Každou studii přečetl celou jeden agent; karty 1–6 jsou v této složce.

**Verdikt:** žádná z nich nedává strategii pro FTMO. Všechny čísla buď nemají (1–3), nebo jsou bez nákladů a na krátkém vzorku (4–6).

| # | Studie | Co tvrdí | Proč nevěřit / omezení | Co převezmeme |
|---|---|---|---|---|
| 1 | No-Transaction Band | při nákladech neobchodovat malé změny pozice; šířka pásma ~ ∛náklady | jen simulace GBM, Tab. B3 = kopie B1 | pásmo bez obchodování kolem cílové pozice |
| 2 | mbt_gym | simulátor pro RL market making | žádný zisk, žádné náklady | modelovat nevyplnění limitek; ověřit metodu na syntetických datech se známou pravdou |
| 3 | JAX-LOB | GPU replay knihy objednávek | 1 den dat, LOBSTER placený, replay nereaguje na nás | skluz jako funkce velikosti a vol.; stres 1×/2×/3× |
| 4 | HARLF | 26 %/rok, Sharpe 1,2 (2018–24) | nulové náklady, 1 split, ~84 měsíců, zprávy zpětně, firma | sentiment jen jako filtr; bot musí ukládat čas příjmu zprávy |
| 5 | LLM strategy finding | +53 % SSE50 2023 | 100 faktorů bez korekce, únik 2023, tabulky si odporují | všechny LLM kandidáty do N (DSR); levný IC filtr před backtestem; OOS po režimech |
| 6 | TradingAgents | Sharpe 5,6–8,2 (3 akcie, 3 měsíce) | bez nákladů; nezávislá kontrola ACM 2026: nepřekonal buy&hold | pevný počet kol debaty, 3 risk postoje do veta, opakované běhy pro rozptyl |

**Nejcennější pro náš projekt (seřazeno):**
1. Pásmo bez obchodování (studie 1): u S12/S13 náklad snědl 65 % hrubého zisku; měnit pozici jen při velké změně signálu.
2. Skluz závislý na velikosti a volatilitě + stres 3× (studie 3).
3. Každý nápad od LLM/agentů = pokus do N; levný filtr předem (studie 5).
4. Zpravodajský bot: ukládat čas příjmu, sentiment jen filtr ano/ne (studie 4).
5. Tým agentů: opakovat běh vícekrát a hlásit rozptyl verdiktu (studie 6).

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/Náklady a skluz|Náklady a skluz]] · [[Mapa/Pojmy/AI agenti|AI agenti]] · [[Mapa/Pojmy/Kniha příkazů|Kniha příkazů]]
<!-- /souvisi -->
