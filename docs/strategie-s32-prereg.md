# S32 předregistrace: S14f s velikostí podle síly dne a směru noci (22. 12. 2026)

Duy 22. 12. 10:04: zvýšit ziskovost S14f, volná ruka. Zamčeno **před** prvním výpočtem na Nasdaqu od 2019. Výběr proběhl na 7 cizích trzích a Nasdaqu do 2018 (`docs/vyvoj-s32-plan.md`, `vysledky/s32_vyvoj*.csv`).

## Model
Signály, časy, výstupy, náklady i pravidla FTMO (pátek, svátek, Fed) přesně jako S14f. Mění se jen velikost, určí se při vstupu a drží do výstupu:
- **síla dne:** |cena / včerejší zavření − 1| / σ14, mezi 0,5 a 1,5,
- **směr noci:** 1,5 když obchod jde směrem nočního gapu, jinak 0,5,
- násobek = součin obou, oříznutý na 0,5 až 1,5; páka celkem nejvýš 4.

Nové volné parametry: žádný laděný, dvě pevné meze (0,5 a 1,5). Kód `scripts/s32_motor.py`, kódy V2 + V6 + C.

**Zdroj peněz:** nucený účastník. Zajišťování dealerů a pákových fondů roste s velikostí pohybu dne ([Baltussen a kol. 2021](https://www3.nd.edu/~zda/intramom.pdf)); kdo drží pozici proti noční zprávě, zavírá ji během dne
(Liu a Tse 2017, noční výnos předpovídá konec dne na 12 indexech). Nemůžou přestat, protože zajištění musí dorovnat ještě týž den. Obrana proti „jen jiná páka“: Sharpe na průměrné velikosti nezávisí.

## Kritéria (Nasdaq 2019-01 až 2026-11, náklad 0,35 bp na stranu; S14f = stejný kód bez násobku). Musí projít všechna
1. Sharpe S32 − S14f ≥ +0,05 a párový blokový bootstrap (20 dní, 4 000×) p < 0,10.
2. Vyšší Sharpe v obou polovinách (2019–2022, 2023–11/2026).
3. Vyšší nebo stejný Sharpe po zveřejnění studie (6/2024–11/2026).
4. Vyšší Sharpe i při 2× nákladech a při nákladech stálých v bodech (0,975 bodu).
5. Max. propad při stejné volatilitě (1 % denně) není větší než u S14f.
6. Challenge do roka s opakováním, nová pravidla rizika, po srážce: aspoň o 2 p. b. víc. Srážka: S14f na Sharpe 0,86, S32 na 0,86 + polovinu naměřeného rozdílu.

**Rozhodnutí předem:** všechno projde → S32 je nový návrh základu a běží v paperu rovnocenně s S14f; o přechodu rozhodne Duy. Neprojde cokoli → S14f zůstává, S32 nejvýš stín a žádné přelaďování.
Nasdaq od 2019 je pro S14f viděný a V2 je příbuzná S14c-A (tam OOS 1,21 → 1,33), proto nejvýš **KANDIDÁT**. V6 na Nasdaqu od 2019 nikdo neviděl.

**Jen informace:** roky, měsíce, V2 a V6 zvlášť, zpoždění 1 a 5 minut, bez 10 nejlepších dnů, rozložení velikostí, S32 pravidlo i na DAX (výběr na DAX už proběhl, takže přikrášlené), DSR.

## Co mluví proti
Násobek zvětší nejlepší dny, takže zisk bude ještě soustředěnější. Efekt na cizích trzích se od 2019 zmenšil (0,40 → 0,57 proti 1,04 → 1,37). Dvě varianty z osmi prošly na hladině 10 %, V6 po korekci na 8 pokusů sama neprojde.
Předpověď (ODHAD): Sharpe 2019–11/2026 o 0,05 až 0,20 vyšší; všech 6 kritérií projde s pravděpodobností 40 %. N +10 (vývoj) +1 (test).
