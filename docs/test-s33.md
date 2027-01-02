# S33: hledání modelu, který doplní S14f (22. 12. 2026)

**Výsledek: neprošlo nic. Do paperu nejde žádný nový model, základ zůstává S14f.** Zkusil jsem 53 variant v 8 rodinách na datech do 31. 12. 2018. Data od 2019 zůstala pro všechny tyhle nápady neotevřená.

| Rodina | Nápad | Nejlepší po nákladech | Proč ne |
|---|---|---|---|
| A | nákup po slabém zavření indexů (13 trhů) | 0,69 jen USA | jinde nefunguje, ve ztrátových dnech S14f nula |
| B | návrat měn a zlata v noci | záporné | vydělá 0,15–0,9 bp, stojí asi 1,4 bp |
| C | návrat rozdílu dvou indexů | −0,53 | hrubě 1,12, náklady dvou nohou ho sežerou |
| D | sázka na návrat v klidných dnech | záporné | prodělává i bez nákladů |
| E | obrat nočního pohybu velkých akcií | nejvýš 0,04 od 2012 | na denních datech 1,64, ale to byl klam: stejná cena jako signál i nákup |
| F | jednotlivé akcie uvnitř dne (100 největších každý rok) | −0,45, při velkém objemu do 0,6 od 2012 | stojí na přesném plnění stopu v prvních minutách |
| G | prodej opcí jako pojištění (Cboe, VIX) | 0,33, od 12/2010 záporné | tvar je správný, ale trh za něj přestal platit |
| H | ropa, stříbro a plyn uvnitř dne | **ropa 0,61–0,80 při 1,3 centu** | na FTMO je spread 8 centů, tam −0,95 |

## Co z toho plyne
1. **Sázka na klid sama nevydělává.** Rodiny B, C a D to zkoušely přes cenu, G přes opce. Ztráta S14f v klidných dnech není chyba k opravě: pásmo šumu má podobnou ztrátu i na náhodné ceně bez výhody (zjištění vlákna HLAVNÍ CHAT). Je to cena za velké dny.
2. **Pohyb uvnitř dne pokračuje i jinde než na Nasdaqu** (ropa hrubě 1,44, stříbro 1,10), ale vydělat na něm jde jen tam, kde je obchod levný. Na FTMO jsou to US100, US30, GER40 a UK100.
3. Doplněk má mít vlastní zdroj zisku a zvednout společný účet. Podmínka „vydělávej v klidných dnech“ ho nenajde.

## Ropa: jediná stopa, odložená
Pravidla S14f beze změny na třech řadách (USO 2007–2018, WTI a Brent 12/2010–2018): hrubý Sharpe 1,37 až 1,54, korelace s S14f 0,03 až 0,05. Slabiny: WTI bez 10 nejlepších dnů 0,07, při 2 centech na stranu 0,20.
Soud rozhodl data od 2019 **neotvírat** (`runs/S33/verdikt.md`), protože na FTMO se to obchodovat nedá. Návrh podmínek je v `docs/strategie-s33-prereg.md`, kód testu v `scripts/test_s33.py`.

Postup a zámky jednotlivých rodin: `docs/vyvoj-s33-plan.md`. Počet pokusů N = 265.

## Dodatek 23. 12. 2026: rozhodující test ropy na 2019–11/2026 (Duy: „Ano, jeden test“)
**Verdikt: NEPROŠLA, 1 ze 6 podmínek.** Zámek 98e9743, jeden běh, `vysledky/s33_test.json`. N = 278 (jen registr téhle větve).

| | do 2018 | 2019–11/2026 |
|---|---|---|
| Hrubý Sharpe | 1,37 | **−0,38** |
| Po nákladech, 1,3 centu (velký kontrakt) | 0,61 | **−1,17** |
| Po nákladech, 2,0 centu (mikro kontrakt) | 0,20 | −1,59 |
| Propad | −18 % | −69 % |

Výhoda zmizela i bez nákladů, takže levnější účet nepomůže. Brent sám vychází stejně (−1,19). Korelace s S14f 0,00, společný účet je horší než S14f sama (−0,37 proti 1,26). Hodiny dat sedí na zprávu EIA, přepis od nuly (`runs/S33/prepis_od_nuly.py`) potvrzuje, že hrubý zisk od 2019 není.
WTI ze zdroje končí 11/2023, potom je použitý Brent. Ropa je tím uzavřená: žádné přelaďování ani obrácení směru.

**Poučení:** soud měl pravdu, že výhoda vybraná z 53 variant je slabá. Tři řady (USO, WTI, Brent) vypadaly jako tři důkazy, ale je to jeden trh ve stejných letech, tedy jeden důkaz.

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/S33|S33]]
- **Témata:** [[Mapa/Pojmy/Náklady a skluz|Náklady a skluz]] · [[Mapa/Pojmy/FTMO a challenge|FTMO a challenge]] · [[Mapa/Pojmy/Korelace|Korelace]]
- **Zmiňuje:** [[runs/S33/verdikt|S33: verdikt]] · [[docs/strategie-s33-prereg|S33 předregistrace: ropa WTI uvnitř dne (zamčeno 23. 12. 2026 před…]] · [[docs/vyvoj-s33-plan|Plán vývoje S33: model na klidné dny, kdy S14f ztrácí (22. 12. 2026)]]
<!-- /souvisi -->
