# S50: nový model na akciích (23. 12. 2026)

**Verdikt: žádné z 28 pravidel nesplnilo laťku předem zapsanou v `docs/vyvoj-s50-plan.md`. Model blízko Sharpe 2 po nákladech jsme nenašli.** Výběr jen na 2005–2018, roky 2019–3/2026 zůstaly při výběru zavřené. **Doplnění 23. 12.: J1 dostala jeden test na 2019–3/2026 a neprošla (čistě −0,44).**

| Rodina | Nejlepší | Hrubě | Čistě | Proč ne |
|---|---|---|---|---|
| V: víc slabých signálů na 500 akciích, držení dny až týdny | V3 | 0,67 | 0,53 | pod laťkou 0,7, na FTMO drahé držení |
| G, H: akcie uvnitř dne | G4 / H3 | 2,40 / **2,62** | 0,55 / 0,19 | zisk 3–4 bp na stranu = velikost nákladů |
| **I, J (J1 pak na 2019–3/2026 neprošla, `docs/test-j1.md`): šíře trhu jako signál pro index** | **J1** | 1,48 | **1,13** | k S14f přidá jen 0,04–0,07, vydělává ve stejných dnech |
| K: klidné dny | K1 | 0,47 | 0,25 | správný tvar, slabá výhoda |

**Nejlepší nález J1:** z 500 akcií spočítat, kolik jich roste a kolik klesá, a podle toho držet S&P 500 a Nasdaq do zavření. Nestojí na jednom trhu (na rozdíl od S14f funguje i na S&P 500) a drží jen přes den. Neověřeno: data od 2019, zpoždění plnění, dny zpráv.

## Prop firmy s akciemi (ověřeno 23. 12. 2026)
- **FTMO** ([symboly](https://ftmo.com/en/symbols/)): 60 akciových CFD, komise 0,004 %, páka Swing 1:1, swap např. u AAPL −7,75 centu long a −6,13 centu short za noc.
- **Trade The Pool** ([podmínky](https://tradethepool.com/program-terms/)): 0,5 centu za akcii, min. 0,75 USD za příkaz; swing účty 2–40 tis. USD, cíl 15 %, max. ztráta 7 %, denní 3 %; pozice musí vydělat aspoň 10 centů na akcii; automat jen „beta“, obecné podmínky ho podle výtahu zakazují.
- **Ment Funding** ([web](https://mentfunding.com/)): páka 2:1, přes noc ano ve swing programu, max. ztráta 6 %; komise a roboti neuvedeni. **PropShopTrader** ([web](https://propshoptrader.com/equities)): 2:1, přes noc ne, komise neuvedena.

## Šance projít FTMO do půl roku (`scripts/s50_pul_roku.py`, ODHAD)
Tvar dnů a nejhorší bod dne ze S14f od 2019, výnos snížený na opatrný Sharpe 0,8. Rok při 1,25 % souhlasí s dřívější simulací (51 % / 63 %).

| Denní volatilita (obě fáze) | Půl roku, jeden pokus | Půl roku s opakováním | Průměrně pokusů | Bez výhody, s opakováním |
|---|---|---|---|---|
| 1,25 % | 24 % | 25 % | 1,3 | 10 % |
| 1,75 % | 34 % | 43 % | 1,6 | 23 % |
| **2,00 %** | 37 % | **50 %** | 1,7 | 30 % |
| 2,50 % | 37 % | 58 % | 1,9 | 38 % |

- Se Sharpe 2 by to bylo i při dnešní velikosti jen kolem 54 %. Do půl roku rozhoduje víc velikost než model.
- Větší velikost znamená víc propadlých pokusů a poplatků. Přidání J1 (společný Sharpe asi +0,05) změní šanci jen o jednotky procent.

**S14f + S43 (jiné vlákno, `docs/test-s43.md`):** korelace 0,19, společně 1,38 proti 1,06, ale rozdíl není prokázaný (p 0,13) a S43 svým testem neprošla. Po stejné opatrné srážce (0,8 / 1,06) vychází společný Sharpe asi 1,04.
Šance do půl roku s opakováním je pak asi 33 % při 1,25 % a **57 % při 2 %** (řádek Sharpe 1,07 ve skriptu, tvar dnů ze S14f, ODHAD). To je lepší partner než J1.

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/S50|S50]]
- **Témata:** [[Mapa/Pojmy/FTMO a challenge|FTMO a challenge]] · [[Mapa/Pojmy/Náklady a skluz|Náklady a skluz]] · [[Mapa/Pojmy/Swap a držení přes noc|Swap a držení přes noc]]
- **Zmiňuje:** [[docs/vyvoj-s50-plan|S50: akciový model z více slabých signálů (plán před výpočtem, 23.…]] · [[docs/test-j1|Test J1 „šíře trhu“ na 2019–3/2026: NEPROŠLA 0/6 (23. 12. 2026)]] · [[docs/test-s43|Test S43: upravený model vantxr (jen silné dny) – NEPROŠLA, 3 z 5…]]
<!-- /souvisi -->
