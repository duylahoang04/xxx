# Číselný model pro Market Pulse (předregistrace 23. 12. 2026, zapsáno před testem na 2019+)

Zadání Duye 3:51: postavit číselný předpovídač. Předpovídá se **šířka možných výsledků za 10 obchodních dní, ne směr**. Žádná strategie, žádný zisk, do N nepřibývá nic.

- **Řady (7):** maximum VIX, výnos 10letého dluhopisu, rozdíly výnosů NQ − ES, zlato − ES, ropa − ES, NVDA − MSFT, NVDA − AAPL. Spread HY vynechán, FRED dává jen 3 roky.
- **Model (`prognozy/ciselny_model.py`):** kolísání z HAR (5, 22, 250 dní) + úroveň VIX + příznak „v období vyjdou výsledky firmy“ (8-K, SEC), tvar Studentovo t odhadnuté z minulosti.
  VIX: výsledky minulých dní vážené podle podobné úrovně VIX (šířka jádra 0,3). 2 % hmoty rovnoměrně jako pojistka. Vše jen z dat do dne předpovědi.
- **Ladění jen na 6/2008–2018** (275 období, 4 varianty): proti nejlepšímu soupeři +0,026 ln p (t 2,9). Vybráno: všechna tři okna, VIX, jádro 0,3.
- **Soupeři:** (1) všechny výsledky za posledních 5 let, (2) vol posledních 60 dní × √10 se Studentovým t(5), u VIX historie 1 roku.
- **Test:** 2019–12/2026, každé druhé období končící týdnem, bez překryvu, jedno spuštění. Skóre: průměr ln pravděpodobnosti přihrádky přes 7 řad (200 přihrádek jako na Metaculus).

**Laťka (musí platit vše):**
1. Model lepší než oba soupeři, Newey-West t ≥ 2 proti každému.
2. V pásmu 80 % leží 76–84 % skutečných výsledků.
3. Lepší než oba soupeři aspoň v 5 ze 7 řad.
4. V letech 2023–2026 rozdíl proti lepšímu soupeři kladný.

**Předem známé meze:** znění výpočtu na Metaculus (začátek a konec období) není bez přihlášení vidět; porovnání s komunitou taky ne. Futures z Yahoo mají skoky při přechodu kontraktu.
Úspěch proti těmto soupeřům neznamená výhru v turnaji ani zisk na burze.

## Výsledek (23. 12. 2026, jedno spuštění po zámku 2e9a1f9): PROŠEL 4/4
| 207 období 2019–12/2026 | ln p (víc = líp) | model je lepší o | t |
|---|---|---|---|
| **model** | **−4,749** | | |
| vol 60 dní | −4,794 | 0,046 | 4,4 |
| historie 5 let | −4,803 | 0,054 | 3,9 |

1. Proti oběma t ≥ 2: ano. 2. V pásmu 80 % leží 79,6 %: ano. 3. Lepší než oba v 7 ze 7 řad: ano. 4. Roky 2023–2026 kladné: ano.
Podle let není lepší vždy: 2021 prohrál s historií 5 let a 2026 těsně s vol 60 dní.

**Co to znamená:** náskok je spolehlivý, ale malý. Skutečnému výsledku dává v průměru asi o 5 % vyšší pravděpodobnost než soupeři. Přesnost bodového odhadu (CRPS) je lepší jen o 0–3 % proti vol 60 dní.
**Co to neznamená:** srovnání s lidmi a boty na Metaculus nemáme, ti mohou být lepší. Směr model nepředpovídá, na burze tím nic nevyděláme.

**Pro bota:** `pro_otazku("NQ-ES", -5, 5)` vrátí 201 hodnot distribuční funkce. Před ostrým použitím: přečíst na Metaculus přesné znění výpočtu, spustit `stahni`
a budoucí dny výsledků firem doplnit do `vysledky_firem.csv` (SEC zná jen minulé).

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/Volatilita|Volatilita]] · [[Mapa/Pojmy/SP500|SP500]] · [[Mapa/Pojmy/Nasdaq|Nasdaq]]
<!-- /souvisi -->
