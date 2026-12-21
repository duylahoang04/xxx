---
name: risk-management-souhrn
description: Souhrn risk managementu (věda + pod-fondy + slavní manažeři) a návrh pravidel pro FTMO
---
# Risk management: souhrn a návrh pravidel pro FTMO (21. 12. 2026)
Podklady: A-velikost-pozice.md, B-propady-a-stopy.md, C-pod-fondy.md, D-slavni-manazeri.md (4 agenti, zdroje zdarma, OpenAlex/arXiv/volné články).
Čísla označená [Z PAMĚTI] nebo ODHAD nejsou ověřená z plného textu.

## Co je opravdu podložené výzkumem
1. **Zlomek Kelly, ne plný Kelly** (MacLean, Thorp, Ziemba 2010/11): nad 2× Kelly je růst nulový či záporný; s nejistým Sharpe sázet zlomek.
2. **1/N a jednoduchost poráží optimalizaci mimo vzorek** (DeMiguel, Garlappi, Uppal 2009) – sedí s naším pravidlem ≤ 3–4 parametry.
3. **Vol targeting hlavně ořezává extrémní ztráty**, Sharpe zvedá jen u rizikových aktiv (Harvey a kol. 2018); po nákladech a mimo vzorek se zisk zmenšuje (Cederburg a kol. 2020 [Z PAMĚTI]).
4. **Kontrola propadu** (Grossman & Zhou 1993): riziko úměrné vzdálenosti od podlahy – teoretický základ pro „snížit riziko po ztrátě“.
5. **Stop-loss pomáhá u trendových strategií, škodí u návratu k průměru** (Kaminski & Lo 2014 [Z PAMĚTI]).

## Co jsou jen anekdoty přeživších
Pravidla PTJ (5:1, nepřikupovat ke ztrátě), Druckenmiller (velké sázky podle přesvědčení), Universa (tail hedge), čísla Millennia 5 % / 7,5 % (jen z druhé ruky). Logická, ale nedokázaná daty.

## Simulace agentů (ODHAD, t-rozdělení, nezávislé dny, bez nákladů)
- Bez výhody projde FTMO (+10 % dřív než −10 % / −3 % za den) nejvýš ~33–46 % – to je laťka náhody.
- Se Sharpe 1: denní vol 0,5 % → ~87 % projití, 1 % → 56 %. Bez časového limitu vyhrává **nízké riziko + skutečná výhoda**.
- 8 % ročního rizika: ~12 % šance za rok narazit na denní limit; 10 %: ~25 %. Nad ~10 %/rok se šance projít už nezlepšuje.

## Návrh pravidel pro náš trading (ODHAD, ověřit v Simulátoru prop firmy na skutečných dnech S14)
| Pravidlo | Hodnota | Zdroj myšlenky |
|---|---|---|
| Cílové riziko účtu | 6–8 % ročně (≈ ⅒–⅛ Kelly při Sharpe 0,6) | Kelly zlomek, simulace A |
| Riziko na obchod | 0,25–0,5 % účtu | B, C, D |
| Vlastní denní stop | −1,5 % (stop u brokera, ne jen v hlavě) | pod-fondy C, simulace B |
| Snížit riziko na ½ | po −3 % od vrcholu | Grossman–Zhou, pod-fondy |
| Konec pokusu | −5 % od startu → pauza, revize | pod-fondy |
| Korelované obchody | NQ + ES = jedno riziko | Dalio, C |
| Zakázáno | přikupovat ke ztrátě, „odvetné“ obchody po stopu | PTJ, C |
Riziko řízení nic nezachrání, když strategie nemá výhodu: pořadí zůstává strategie s výhodou → pak tato pravidla.

## Další krok
Přepočítat pravidla blokovým bootstrapem na skutečných denních výnosech S14 (vysledky/s14_dny.csv, bez holdoutu) a vybrat 1 sadu předem (předregistrace, max 3 parametry).
