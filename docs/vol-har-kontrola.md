# Předpověď volatility seance NQ (9:30–16:00 NY), jen data do 31. 12. 2018

**Závěr: použít log-HAR (`model="har"`).** Předpovídá jasně lépe než dnešní σ14. Méně často podcení klidné dny, kdy je páka největší.
Počet dní, kdy výnos open→close skončí pod −3σ, ale nesnížil (16 a 16). Rozpětí noci zlepší předpověď jen málo a v praktických mírách nic, proto ho nedoporučuji.

Hodnoceno 1 554 dní NQ (1. 8. 2012 – 31. 12. 2018), které model při odhadu neviděl. Koeficienty: rostoucí okno, start 500 dní, přepočet 1× měsíčně.
Zisk ani Sharpe se nepočítal, žádná varianta strategie, do N nepřibývá nic (N zvýší až strategie, která to použije).

## Přesnost předpovědi (NQ, RV z 5min výnosů)
| Model | QLIKE (méně = lépe) | R² ln RV | R² ln \|open→close\| |
|---|---|---|---|
| (a) σ14 jako dnes | 0,370 | 0,31 | 0,058 |
| (a) σ14 × poměr k seanci | 0,363 | 0,31 | 0,058 |
| (b) EWMA 0,94 × poměr | 0,279 | 0,36 | 0,062 |
| **(c) log-HAR** | **0,178** | **0,59** | **0,128** |
| (d) log-HAR + noc | 0,160 | 0,62 | 0,142 |
| kontrola: EWMA na RV seance | 0,280 | 0,39 | 0,081 |
| kontrola: HAR s pevnými vahami 1/3 | 0,190 | 0,57 | 0,124 |
| kontrola: EWMA na RV + noc | 0,201 | 0,53 | 0,126 |

- R² je čtverec korelace, nezávisí na násobku. σ14 a EWMA jsou z výnosů zavření→zavření, proto řádky „× poměr“ (poměr odhadnut z minulosti).
- HAR proti σ14 × poměr: QLIKE −51 %, t = −8,5 (Newey-West, 21 zpoždění). Lepší v každém roce 2012–2018 a v 70 % dní (proti σ14 jako dnes).
- (d) proti (c): QLIKE −10 %, t = −3,3. HAR proti vahám 1/3: −6 %, t = −3,1.
- Totéž jinde (σ14 × poměr): ES: σ14 0,372 → HAR 0,183 → HAR+noc 0,162. GC: 0,326 → 0,251 → 0,229. Na zlatě ale HAR neporazil σ14 na samotném r² (t = −0,7).

## Praxe: výnos open→close / předpověď, vše na stejné průměrné vol (NQ)
| Míra | σ14 | EWMA | **HAR** | HAR+noc |
|---|---|---|---|---|
| špičatost (normální = 3) | 7,3 | 6,0 | **4,8** | 4,7 |
| dní s výnosem < −3σ | 16 | 18 | **16** | 14 |
| dní, kdy long byl v průběhu < −3σ | 38 | 34 | **24** | 27 |
| průměr nejhoršího 1 % dní (v σ) | −4,15 | −4,03 | **−3,66** | −3,63 |
| kolísání vol mezi čtvrtletími | 0,150 | 0,160 | **0,122** | 0,120 |
| vol v pětině dní s nejnižší předpovědí (má být 1) | 1,34 | 1,15 | **1,00** | 0,97 |
| vol v pětině dní s nejvyšší předpovědí (má být 1) | 0,82 | 0,90 | **1,06** | 1,08 |

HAR − σ14, 95% interval (bootstrap, bloky 20 dní): špičatost −2,5 [−4,6; −0,7]; dny < −3σ 0 [−6; +8]; průběh long < −3σ −14 [−23; −4]; nejhorší 1 % −0,49 [−0,93; −0,05].
Úbytek špatných průběhů potvrdilo zlato (26 → 16, [−17; −2]), ES ne (30 → 28, [−10; +9]). U zlata naopak špičatost s HAR neklesla (6,6 → 8,6, rozdíl není průkazný).

## Pozor při nasazení
1. **HAR se stejným cílem zvedne riziko.** σ_HAR je seance bez noci, medián 0,85 × σ14. Aby vol open→close zůstala jako dnes, místo cíle 2 % dát **1,79 %** a místo 0,5 % dát **0,471 %** (strop páky 4 zachován). Spočteno na celém vzorku 2012–2018.
2. Předpověď je v průměru o 4 % nízká (sm. odchylka výnos/předpověď = 1,04). Přepočtený cíl z bodu 1 to už obsahuje.
3. Páka se mění rychleji: typická denní změna 10 % proti 3 % u σ14. Pozice se přes noc nedrží, takže to nestojí náklady navíc.
4. Špatné dny zůstávají: 9. 6. 2017 −5,1σ (se σ14 −6,7σ), 17. 5. 2017 −4,6σ. Denní limit 3 % musí hlídat i stop, ne jen velikost.

## Předpověď v 10:00
Strategie vstupuje nejdřív v 10:00. Přidání volatility 9:30–10:00 k (d) sníží QLIKE pro 10:00–16:00 z 0,187 na 0,167 (t = −4,3), špičatost se ale nezlepší (4,9 → 5,3). Zatím nepoužívat; v kódu je jako `har_noc_rano10`.

## Postup
- Vzorec: ln RV = konst + b1·ln RV včera + b2·průměr ln RV 5 dní + b3·průměr 22 dní; na konci převod na sm. odchylku výnosu. Poslední odhad (prosinec 2018): b = 0,49 / 0,27 / 0,15. Konstanta je nastavená tak, aby průměr RV/předpověď = 1.
- Do minulosti vstupují jen plné seance (aspoň 380 minut, první bar 9:30) jako ve strategii S14.
- Kontrolní modely nebyly v zadání. HAR s vahami 1/3 jsem přidal až po prvních výsledcích.
- Zdroj výběru modelů: knihovna/vyzkum/2026-12-22-rok2026-ml-ai.md (log-HAR; rozpětí nočních seancí). λ = 0,94 je hodnota RiskMetrics, neladěná.

## Neověřeno
- Dopad na strategii S14 (zisk, šance projít FTMO) – záměrně neměřeno. „Dlouhá pozice open→close“ je jen náhrada, S14 drží jinak dlouho a i short.
- Data po roce 2018 a data CFD US100 (počítáno na futures NQ).
- Dny zpráv (Fed, CPI) nejsou zvlášť ošetřené.

## Soubory
vol.py (funkce), test_vol.py (testy), porovnani.py + porovnani_nw.py (tabulky přesnosti), praxe.py (praktické míry), doplnky.py (přepočet cíle, období), log_*.txt a vysledky_*.json (výstupy), predpovedi_*.csv (denní předpovědi v jednotkách √RV).

## Jak volat
```python
from vol import vol_predpoved, tabulka, vol_rada
s = vol_predpoved(minuty, "2018-12-31")      # jeden den: 0.0194 = 1,94 %; na celé historii trvá asi 4 s
rada = vol_rada(tabulka(minuty), "har")      # backtest: řada pro všechny dny, stejná čísla
paka = min(4, 0.0179 / s)                    # stejná vol open->close jako dnešní min(4, 0.02 / sigma14)
```
`minuty` = minutové bary s indexem UTC a sloupci o, h, l, c, aspoň 500 plných seancí před daným dnem (jinak vrátí NaN).
Testy: 18 prošlo. Přepsání, posunutí ani smazání dat od 9:30 daného dne předpověď nezmění; změna včerejška ano.

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/Nasdaq|Nasdaq]] · [[Mapa/Pojmy/Zlato|Zlato]] · [[Mapa/Pojmy/SP500|SP500]]
- **Zmiňuje:** [[knihovna/vyzkum/2026-12-22-rok2026-ml-ai|Rok 2026: strojové učení a AI pro predikci výnosů a volatility…]]
- **Zmiňuje ji:** [[docs/test-sv1-videa|Test SV1: strategie z videí od Duye (22. 12. 2026) – nic neprošlo,…]] · [[knihovna/neoverene/N19-giskegjerde-10-signalu|N19: TikTok @williamgiskegjerde0, „I tested 10 famous trading…]] · [[knihovna/vyzkum/2026-12-22-doplnek-oponent|Doplněk k S14f – téma OPONENT (útok + řešení mimo zajeté koleje) –…]] · [[knihovna/vyzkum/2026-12-23-presny-predpovidac|Jak postavit přesného předpovídače (23. 12. 2026, zadal Duy 3:48)]] · [[runs/KRONOS-soud/1-obhajce|KRONOS-soud: 1-obhajce]]
<!-- /souvisi -->
