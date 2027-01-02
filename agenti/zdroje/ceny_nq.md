---
tags: [zdroj-agent]
zapnuto: false
---
# Ceny NQ ze souboru

Minutové ceny, které vložíš do složky `agenti/vstup/ceny_nq` jako CSV (export z MetaTraderu nebo TradingView). Můžeš přidávat další soubory, agent je spojí. Na příkazy do MT5 se nehodí, ceny nejsou živé.

Jestli časy v souboru nejsou v pražském čase, změň `pasmo` (`UTC`, `NY`, nebo s posunem, např. `NY+7`).

```json
{
  "druh": "ceny",
  "trh": "NQ",
  "odkud": "slozka",
  "pasmo": "Praha"
}
```
