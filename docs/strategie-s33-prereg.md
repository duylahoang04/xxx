# S33 předregistrace: ropa WTI uvnitř dne (zamčeno 23. 12. 2026 před během)

Duy 22. 12. 10:37: najít model, který doplní S14f, nechová se stejně, projde testem a přežije pokus o zabití. Vybráno jen na datech do 31. 12. 2018 (`docs/vyvoj-s33-plan.md`, rodina H). Ropu od 2019 minutově v tomto projektu ještě nikdo neviděl.

## Model (žádný parametr laděný na ropě)
Přesně pravidla S14f, jen na ropě WTI: 9:30–16:00 New York, kontrola každých 30 minut od 10:00 do 15:30, pásmo šumu = průměrný pohyb od otevření za 14 dní, výstup na pásmu nebo VWAP, na konci dne bez pozice.
Velikost 2 % / σ14, páka nejvýš 4. VWAP bez objemu (data objem nemají). Dny s mezerou přes 25 % nebo cenou pod 10 USD se vynechají.

**Kde se to dá obchodovat:** ne na FTMO CFD. Tam má USOIL spread 8 centů (4,5 bp na stranu, měřeno 22. 12. na veřejné stránce FTMO), při tom by model prodělával. Jen mikro kontrakt MCL na burze NYMEX.
**Náklad na stranu:** 1,3 centu na barel = půl ticku spreadu 0,5 + poplatek 0,5 ([Lucid, MCL 0,50 USD na stranu](https://support.lucidtrading.com/en/articles/11508978-approved-products-and-commissions)) + skluz 0,3 (ODHAD). Přísná varianta 2,0 centu.

**Zdroj peněz:** nucený účastník. Prodejci opcí na ropu a pákové fondy (UCO, SCO) musí do konce dne dorovnat zajištění ve směru pohybu; čím větší pohyb, tím víc. Doložené na desítkách futures trhů včetně komodit
([Baltussen, Da, Lammers, Martens 2021](https://www3.nd.edu/~zda/intramom.pdf)), na ropě zvlášť [Wen a kol. 2021](https://doi.org/10.1016/j.econmod.2020.03.004) a [Wen a kol. 2023](https://doi.org/10.5547/01956574.44.4.zwen). Přestat nemohou, zajištění je podmínka jejich obchodu.

## Co víme z dat do 2018
| Data | Období | Hrubě | Při 1,3 c | Poloviny | Při 2,0 c |
|---|---|---|---|---|---|
| fond USO | 2007–2018 | 1,44 | **0,73** (t alfy 2,54) | 0,67 / 0,79 | ~0,36 |
| WTI HistData | 12/2010–2018 | 1,37 | 0,61 | 0,54 / 0,69 | 0,20 |
| Brent HistData | 12/2010–2018 | 1,54 | 0,80 | 0,80 / 0,79 | 0,40 |

Korelace s S14f 0,03 až 0,05. Společný účet se stejným rizikem 1,52 proti 1,25 (USO), 1,31 proti 1,19 (WTI). Ve dnech ztráty S14f kolem nuly (+0,01 denní odchylky).
Domácí hodiny burzy 9:00–14:30 vyšly podobně (0,71, t 2,05). Hlavní je verze 9:30–16:00, protože jen ta splnila všechny podmínky plánu.
Stejná pravidla na stříbře po nákladech −0,17, na plynu −1,80. Z 51 variant ve vývoji S33 prošla jen tahle.

## Doplněno 23. 12. 2026 před zamčením, výsledek od 2019 nikdo neviděl
- **Kdo rozhodl:** Duy 23. 12. 1:24 na kartě „Ano, jeden test“. Soud 22. 12. doporučil data neotvírat, dokud nebude futures účet a změřený náklad. Jeho podmínky splněné nejsou, rozhodnutí je Duyovo.
- **Data:** HistData má WTI jen do 1. 12. 2023. Od 12/2023 do 11/2026 se proto použije Brent ze stejného zdroje (stejná pravidla, stejné centy). Brent byl ve vývoji jako kontrolní řada. V druhém čtvrtletí 2023 chybí v datech část hodin,
  takové dny vypadnou pravidlem 90 % minut. Hodiny sedí: největší pohyb ve středu je každý rok 2019–2026 v 10:30 New York (zpráva EIA).
- **Dva náklady:** 1,3 centu odpovídá velkému kontraktu CL (poplatek brokera 0,99 USD na 1 000 barelů, zbytek půl ticku a skluz), tedy velkému účtu. Pro mikro kontrakt MCL vychází spíš 2,0 centu: broker 0,39 USD ([NinjaTrader](https://ninjatrader.com/pricing/)),
  burza a clearing asi 0,70 USD (z výtahu vyhledávače, neověřeno), půl ticku 0,5 centu, skluz 0,3 (ODHAD). Kritéria 1 a 3 proto hlídají obojí. Vývoj měl při 2,0 centu Sharpe jen 0,20.

## Kritéria (2019-01 až 2026-11). Musí projít všechna
1. Sharpe po nákladech (1,3 c) aspoň 0,5.
2. Kladný v obou polovinách (2019–2022, 2023–11/2026).
3. Kladný i při 2,0 c na stranu.
4. Společný účet S14f + ropa (stejné riziko, váhy z minulých 60 dní) má Sharpe aspoň o 0,10 vyšší než S14f a párový blokový bootstrap (20 dní, 4 000×) p < 0,10.
5. Korelace denních výnosů s S14f pod 0,20.
6. Vstup i výstup o minutu později: Sharpe aspoň 0,3.

**Rozhodnutí předem:** projde všechno → pokus o zabití (jiná data USO a Brent, náklady, bez nejlepších dnů, náhodné signály, přepis od nuly) a teprve pak paper. Neprojde cokoli → konec, žádné přelaďování hodin, nákladů ani trhu.
**Jen informace:** průměr ve ztrátových dnech S14f, WTI a Brent zvlášť, roky, 9:00–14:30, Brent, USO do 3/2026, náklad FTMO, bez 10 nejlepších dnů, rok 2020 zvlášť, DSR s N z registru.

## Co mluví proti
Od roku 2011 by bez 10 nejlepších dnů zbylo asi 0,25 (verze 9:00–14:30). Model je tak trochu S14f na jiném trhu, ne nový druh výhody. Náklad v centech je při levné ropě velký. Rok 2020 měl záporné ceny.
Předpověď (ODHAD): Sharpe 0,2 až 0,7; všech 6 podmínek projde s pravděpodobností 15 až 20 %.
