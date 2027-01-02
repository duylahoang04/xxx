**Obhajoba S14g (walk-forward S14f)**

**Nejsilnější argument:** Test je levný a poctivý. Vybírá jen z minulých dat, na 9 kombinacích, jako jeden postup (N 121 → 122). Odpovídá přímo na Duyovu otázku, jestli režim trhu mění správnou šířku pásma. Odpověď "ne" je užitečná stejně jako "ano". (prereg ř. 3–21)

**Argumenty**
- Mřížka je malá: 2 parametry × 3 hodnoty = 9 kombinací, takže výběr nemá moc prostoru k přeučení (prereg ř. 9–10).
- Má pevné kritérium. Walk-forward musí porazit pevnou S14f při p < 0,10, shodně v 2013–2018 i 2019–11/2025, a při 2× nákladech musí zůstat > 0 (ř. 23–27).
- Předpověď je zapsaná předem: walk-forward bude o 0–0,2 Sharpe horší. Test se tak nedá dodatečně vyložit po svém (ř. 30–32).
- Je tu skutečný důvod to zkoušet. S14f je po zveřejnění studie slabší (0,99 vs. 1,33). OOS roky kolísají od 0,26 do 2,45 (test-s14f.md ř. 15, 26).
- Rok 12/2025–11/2026 zůstává zamčený, holdout se nepoužije (ř. 4).
- Navíc to nic nestojí a mění se jen 2 parametry (≤ 4 podle pravidla jednoduchosti).

**Zdroj peněz:** Přelaďování zdroj nemění. Zůstává trend dne (S14). Typ výhody je zatím "nucený účastník", ale nepotvrzený (prereg ř. 16–18). Zkoumá se jen to, jestli se šířka pásma mění s režimem. Pokud ne, "kdo je na druhé straně" zůstává otevřené a Sharpe 1,33 má DSR jen 0,82 (test-s14f.md ř. 14).

**Co uznávám**
- DSR 0,82 je pod prahem 0,95, takže S14f sama neprošla (6/8).
- DeMiguel 2009 mluví proti optimalizaci. Sám čekám, že test selže.
- Okno 3 roky dává jen ~3 nezávislé "režimy", takže výběr bude šumový.
- Kritérium 4 (FTMO čas) je jen informace, ne rozhodnutí.

**Max. 3 úpravy**
1. Kritérium 1 doplnit o hranici velikosti účinku: walk-forward musí být lepší o aspoň 0,1 Sharpe, ne jen p < 0,10. Zapsat předem.
2. Zapsat, že 9 kombinací a rozšiřující okno se nepočítají jako další pokusy. Rozšiřující okno je jen informace, takže výsledek se nesmí změnit na jeho základě.
3. Hlásit počet změn výběru za rok a roky 2020–11/2025 zvlášť. Jedna věta o tom, jak se zdroj peněz projeví v zamítnutí ("šířka pásma je stabilní → zdroj je trend, ne režim").

**Co by mě přesvědčilo, že nápad je špatný**
- Walk-forward Sharpe ≤ pevná S14f v 2013–11/2025 (p ≥ 0,10).
- Výběr se mění ve více než polovině let.
- Při 2× nákladech je walk-forward ≤ 0.
- Směr se liší mezi 2013–2018 a 2019–11/2025.

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/S14g|S14g]]
- **Témata:** [[Mapa/Pojmy/Režim trhu|Režim trhu]] · [[Mapa/Pojmy/Deflated Sharpe|Deflated Sharpe]] · [[Mapa/Pojmy/Holdout|Holdout]]
- **Stejný soud:** [[runs/S14g-soud/1-zalobce|S14g-soud: 1-zalobce]] · [[runs/S14g-soud/podklady|S14g-soud: podklady]] · [[runs/S14g-soud/verdikt|S14g-soud: verdikt]]
- **Zmiňuje:** [[docs/test-s14f|Test S14f: S14 s opraveným vstupem podle studie (21. 12. 2026)]]
<!-- /souvisi -->
