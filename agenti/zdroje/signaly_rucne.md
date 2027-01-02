---
tags: [zdroj-agent]
zapnuto: false
---
# Signály vložené ručně

Zdarma a odkudkoliv, i z X: zkopíruj text do souboru `.md` nebo `.txt` ve složce `agenti/vstup/signaly_rucne`, jeden signál na řádek, s datem a pražským časem na začátku:

`2027-01-04 15:45 NQ long`

Ve strategii se signál jmenuje `zdroj_signaly_rucne` (1 nákup, -1 prodej, 0 zavřít).

```json
{
  "druh": "signaly",
  "odkud": "slozka",
  "pasmo": "Praha",
  "slova": {
    "nakup": ["long", "buy", "nákup"],
    "prodej": ["short", "sell", "prodej"],
    "zavrit": ["close", "flat", "zavřít"]
  }
}
```
