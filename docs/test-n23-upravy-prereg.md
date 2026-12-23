# N23U: předregistrace pěti úprav průlomu swingu (23. 12. 2026, před spuštěním)

Duy 23. 12. 2026 18:52: „jak bys tuto strategii upravil k tomu, aby byla profitabilní?“
Základ N23 (`docs/test-n23.md`) od roku 2018 vydělává, v letech 2010–2017 prodělává. Prodělává jen průlom swingu (Sharpe −0,54), ranní momentum je v plusu v obou obdobích a je skoro naše S14f. Upravuje se proto jen průlom.

## Úpravy, každá má důvod a jednu běžnou hodnotu, nic se neladí
| | Úprava | Proč by mohla pomoct |
|---|---|---|
| A | jen když je volatilita 20 dnů nad mediánem posledního roku | v klidu je málo spuštěných stopů a náklad je větší díl pohybu |
| B | jen ve směru trendu (závěr proti průměru 200 dnů) | trendy pokračují (Moskowitz, Ooi a Pedersen 2012) |
| C | jen americká seance 8:30–15:00 Chicago | v noci je málo peněz na trhu, průlom častěji selže |
| D | bez cíle, konec 15:45, stop 4 × ATR | průlomy vydělávají na několika velkých dnech, cíl 2 × ATR je usekne |
| E | stop 2 × ATR, stejně jako cíl | původní stop 8 × ATR dělá málo ztrát, ale velké |
| F | dvě nejlepší z A–E dohromady, vybrané **jen podle NQ 2010–2017** | |

## Úspěch (zamčeno)
Po nákladech FTMO na Nasdaqu Sharpe ≥ 0,5 v letech 2010–2017 **a** ≥ 1,0 od roku 2018, **a** stejná úprava zlepší průlom i na S&P v obou obdobích. S&P je kontrola: úprava, která pomůže jen na jednom trhu, je nejspíš náhoda.
I úspěch by byl jen kandidát, protože všechna data jsou už viděná. Do N jde 12 pokusů.

## Popis
Kolik by průlom přidal k S14f při čtvrtině a polovině rizika.
