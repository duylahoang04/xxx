# Jak zmenšit riziko propadu a zvednout šanci na FTMO (23. 12. 2026)
Zadání Duy 23. 12. 2026 12:04. Mění se jen velikost sázky, signály S14f zůstávají a počet pokusů N se nemění (383).
Skript `scripts/risk_challenge.py` (pravidlo výběru commitnuté před výpočtem: 9ce6d50), čísla `vysledky/risk_challenge.json` a `vysledky/risk_dodatek.json`.
„Vol“ = plánovaná denní volatilita v % účtu. „Směs“ = vážený průměr přes Sharpe 0 / 0,5 / 0,86 / 1,1 / 1,3 (15 / 25 / 30 / 20 / 10 %, ODHAD z `docs/pravidla-rizika-s30.md`).

## Závěr
1. Hlavní páka na propad je **menší sázka**. FTMO 2-Step nemá časový limit, takže za menší riziko se platí jen čekáním.
2. **Návrh: fáze 1 z 1,25 % na 1,00 % vol**, zbytek plánu S30 beze změny (fáze 2 1,00 %, denní stop −2 %, polovina velikosti ≤ 2 % před cílem, nejvýš 2 pokusy).
3. **Financovaný účet z 0,75 % na 0,50 % vol**: zavření účtu do roka 3,2 → 0,2 % (Sharpe 0,86), 18 → 2,6 % (bez výhody); průměrný výsledek 8,7 → 6,4 % ročně.
4. Těsnější denní stop ani brzdy po propadu nepomohly.
5. Druhá nezávislá strategie pomůže, když má po nákladech Sharpe aspoň ~0,5. S43 má v backtestu ~1,0, ale teprve běží nanečisto.

## Velikost (S14f, denní stop −2 %, brzda před cílem)
| Fáze 1 / fáze 2 | První pokus vyjde, Sharpe 0,86 | Sharpe 0,5 | Medián měsíců | Do 24 měsíců, 2 pokusy, směs 2010–19 / 2020–26 | Skutečné starty 2020–24: prošlo / padlo z 59 | Skutečné starty 2010–19 z 115 |
|---|---|---|---|---|---|---|
| 1,25 / 1,00 (dnešní plán) | 63 % | 43 % | 8 | 74,8 / 72,6 % | 50 / 9 | 60 / 55 |
| **1,00 / 1,00** | **67 %** | **46 %** | **10** | **74,8 / 70,1 %** | **55 / 4** | **70 / 44** |
| 0,75 / 0,75 | 76 % | 53 % | 15 | 67,0 / 60,6 % | 54 / 2 | 81 / 31 |

„První pokus vyjde“ = do 36 měsíců. Zbytek do počtu startů nestihl skončit do 2 let. Starty se překrývají, nejsou to nezávislé pokusy.
Bez časového limitu a při stálé velikosti v obou fázích (Sharpe 0,86, jeden pokus): 0,5 % vol 93 % za ~26 měsíců, 0,75 % 80 % za 15, 1,0 % 68 % za 10, 1,25 % 60 % za 7, 1,5 % 47 % za 5.
Samotné štěstí bez výhody dá 19–25 % na jeden pokus.

## Co vybralo pravidlo a proč to neplatí celé
Z 192 nastavení vyhrálo na 2010–19 1,00 / 1,00 % bez brzdy se stopem −1,5 % (směs 74,8 %). Na 2020–26 dalo jen 60,7 % proti 72,6 % u dnešního plánu, takže **ověřením neprošlo**.
Důvod je stop −1,5 %: v letech 2020–26 zavíral dny, které se pak vrátily. Se stopem −2 % má stejná velikost 68–70 %.
Návrh 1,00 / 1,00 / −2 % je tedy úsudek po výpočtu, ne vítěz pravidla. V měřítku „do 24 měsíců se 2 pokusy“ je o 0–2,5 p. b. horší než dnešní plán, v šanci prvního pokusu o 3–5 p. b. lepší.
Při větším skluzu stopu (0,5 % účtu) vychází lépe i do 24 měsíců: 70,5 proti 68,1 %.

## Propad
- Největší propad od vrcholu při stálé 1 % vol: S14f −25,8 % (2010–19) a −18,9 % (2020–26); S14f + S43 −17,2 a −14,7 %. Limit FTMO −10 % se počítá od startu, ne od vrcholu.
- Účet na −6 % (dnešní plán, Sharpe 0,86): šance klesne z 64 na 36 %, bez výhody z 19 na 8 %. Třetina úspěšných pokusů byla někdy pod −6 %. Proto pauza a kontrola, ne konec.

## Druhá strategie (S14f 0,86, korelace 0,19, stejné riziko, dnešní plán)
| Sharpe druhé strategie | Do 24 měsíců, 2 pokusy |
|---|---|
| 0 | 70,5 % |
| 0,25 | 78,3 % |
| 0,5 | 84,9 % |
| 0,75 | 90,3 % |
| 1,0 | 94,1 % |
Samotná S14f má 81,9 %. Při Sharpe 0–0,25 druhá strategie šanci sníží.

## Meze
- Sharpe 0,86 je ODHAD po zveřejnění studie a nákladech, ne jistota. Bez výhody žádné nastavení nepomůže.
- Bloky 20 dnů z historie: dlouhé špatné období (2010–19) zachytí hlavně skutečné starty, kde padlo 38–48 %.
- Simulace „bez limitu“ počítá s tím, že výhoda vydrží roky.
