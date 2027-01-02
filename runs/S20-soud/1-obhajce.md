**OBHÁJCE, S20 (S14f na Nikkei NKD, 9:00–15:00 Tokio), 1. kolo**

**1. Nejsilnější argument:** Test stojí 0 nových parametrů, data jsou čistá a zamčená předem. Na druhém trhu s nulovou korelací může jen přidat, protože kritéria 1–4 padnou, když výhoda neexistuje (S19 zlato to dokázalo: −0,02).

**2. Argumenty (tvrzení | číslo | zdroj)**
- Pravidla S14f prošla zamčeným rokem | Sharpe 1,19, 2× náklady 1,11, NQ buy&hold 0,28 | docs/test-s14f-holdout.md
- Na NQ je dlouhé OOS | Sharpe 1,33 (t 3,41), permutace p<0,001, roky 2019–2025 všechny kladné | docs/test-s14f.md
- Prereg nic nedolaďuje | 0 nových parametrů, nákladová zátěž 2× je součástí | docs/strategie-s20-prereg.md, řádky 10–15
- Pozitivní kontrola testu existuje | S19 zlato stejným postupem poctivě selhalo (−0,02, p 0,52) | docs/test-s19.md. Test tedy umí říct NE.
- Data jsou čistá | 3 628 551 minut, 0 duplicit, 2010–2012 předem vyřazeno | prereg, řádky 18–21
- Kritérium 3 chrání diverzifikaci | cíl korelace <0,2. Zlato–NQ mělo 0,006, takže nízká korelace je u nezávislých seancí reálná (test-s19.md).
- Přínos pro challenge | NQ samotné 17 % s malou sázkou, kandidát 55–71 % do roka. Druhý zdroj zvedá Sharpe celku (docs/challenge-do-roka.md). Je to jen KANDIDÁT.

**3. Zdroj peněz (poctivě)**
- Typ výhody: chyba lidí / trend dne (ODHAD). Kdo je na druhé straně, nevíme. Proč nemůže přestat, také nevíme.
- Slabina: S14b zjistila, že mechanismus „pozdní zajišťovatelé“ data nepotvrdila. Pozdní obchody nejsou lepší než ranní (3,6 vs 3,8 bp) a short vydělává 4× méně než long (1,2 vs 4,9 bp) (docs/test-s14b.md, řádek 26).
- Vysvětlení v Tokiu tedy nemáme. Zbývá jen obecný trend dne a studie Baltussen 2021, jejíž zahrnutí Nikkei není ověřeno.
- Čekejte slábnutí po zveřejnění: na NQ 0,99 vs 1,33, na ES po 6/2024 0,21.

**4. Co uznávám**
- Náklad 7,5 bodu na stranu je ~10× vyšší než u NQ, trh je tenčí, NKD v Tokiu je jen proxy OSE (ODHAD).
- Pozitivní signál z NQ je částečně vybraný. DSR 0,82 při N = 121 a 1,19 na holdoutu má interval −0,17 až 2,29.
- ES (podobný trh) v IS prodělal −1,10 a v OOS dal jen 0,76. „Druhý trh“ už jednou slabě potvrdil.
- Ranní seance, volba 15:00 místo 15:30 a nákladový model jsou ODHADy.
- Prereg sám předpovídá Sharpe 0–0,5. Kritérium 1 (>0) je nízká laťka a samotné nestačí. Rozhoduje kritérium 5.

**5. Max. 3 úpravy preregistrace**
1. Do kritéria 1 přidat spodní hranici: Sharpe ≥ 0,3 a t ≥ 1,5 místo „>0“. Jinak projde šum.
2. Kritérium 2 spočítat i v bp (náklad jako % ceny). Nikkei se pohybuje v rozmezí 10 000–40 000, takže fixních 7,5 bodu se v čase mění a u ES to zkreslilo IS.
3. Předem zapsat, že zdroj peněz je ODHAD a že pro výsledek po 2020 (po zveřejnění) se uvede zvlášť. Bez mechanismu nevsázet víc než polovinu NQ velikosti, i když projde.

**6. Co by mě přesvědčilo, že nápad je špatný**
- Čistý Sharpe < 0,3 nebo jedna polovina < 0 (2013–18 / 2019–25).
- Sharpe při 2× nákladech ≤ 0.
- Bootstrap p ≥ 0,10.
- Korelace s NQ ≥ 0,2.
- Portfolio nezvedne šanci projít challenge o aspoň 5 p. b.
- DSR při N = 125 pod ~0,5 se ODHADEM bere jako nepotvrzeno, ne jako zamítnuto.

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/S20|S20]]
- **Témata:** [[Mapa/Pojmy/Nasdaq|Nasdaq]] · [[Mapa/Pojmy/Asijské trhy|Asijské trhy]] · [[Mapa/Pojmy/Korelace|Korelace]]
- **Stejný soud:** [[runs/S20-soud/1-zalobce|S20-soud: 1-zalobce]] · [[runs/S20-soud/podklady|S20-soud: podklady]] · [[runs/S20-soud/verdikt|S20-soud: verdikt]]
- **Zmiňuje:** [[docs/test-s14f-holdout|S14f na zamčeném roce 12/2025–11/2026 (21. 12. 2026) – verdikt:…]] · [[docs/test-s14f|Test S14f: S14 s opraveným vstupem podle studie (21. 12. 2026)]] · [[docs/strategie-s20-prereg|S20 předregistrace: S14f na Nikkei 225 (NKD) v tokijských hodinách…]] · [[docs/test-s19|Test S19: S14 na zlatě na nových datech 2010–2019 (21. 12. 2026) —…]] · [[docs/challenge-do-roka|Jak projít FTMO 2-Step do roka s > 50 % (21. 12. 2026) – ODHAD,…]] · [[docs/test-s14b|Test S14b: „pásmo šumu“ NQ + ES, velikost pro FTMO – NEPROŠLA (7 z…]]
<!-- /souvisi -->
