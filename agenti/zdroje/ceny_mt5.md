---
tags: [zdroj-agent]
zapnuto: false
---
# Ceny přímo z MetaTraderu 5

Živé minutové ceny z programu MT5 na tomhle počítači. Zdarma, stačí demo účet. Program musí být spuštěný a přihlášený.

`symbol` je název u brokera, na FTMO `US100.cash`. `trh` nech `NQ`, aby seděl ke strategii S14f. Čas serveru FTMO je o hodinu víc než Praha. Kdyby neseděl, agent to ohlásí v Přehledu.

```json
{
  "druh": "ceny",
  "trh": "NQ",
  "odkud": "mt5",
  "symbol": "US100.cash",
  "pasmo": "Praha+1"
}
```
