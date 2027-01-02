**Soud S14g – Žalobce, 1. kolo (jen čtení, nic nezapsáno)**

**Duplicita:** není. MOZEK.md ř. 193 plánuje walk-forward jako krok 1, ale žádný test ještě neběžel. Podklady jsou ve stavu „soud před testem“.

**Největší riziko:** 3letý Sharpe z 9 korelovaných kombinací je skoro čistý šum. Prereg přitom sám čeká, že přelaďování nepomůže (ř. 31). Test tedy nejspíš jen potvrdí to, co už víme, a přidá další pokus do N.

**Díry**
1. **Čistý Sharpe S14f v 2010–18 je jen 0,46** (docs/test-s14f.md ř. 8). Okno 3 roky = cca 750 dní a roční Sharpe 0,5 má v takovém okně standardní chybu zhruba 0,58 (ODHAD, √(1/3)). Rozdíly mezi sousedními kombinacemi (např. 14 vs. 28 dní) jsou menší než tato chyba, takže výběr je téměř náhodný. Prereg to nikde nekvantifikuje.
2. **Mřížka je pevně spojená se studií.** Prostřední hodnoty 14 a 1,0 jsou zároveň pevná S14f, tedy to, co už se na datech osvědčilo. Neexistuje žádná kontrola typu „náhodný výběr z mřížky“. Bez ní se neprokáže, že rozhoduje přelaďování, a ne jen malá mřížka kolem dobrého středu.
3. **Srovnávací základ je zkreslený.** Pevná S14f vznikla opravou po pohledu na data a OOS 2019+ už jednou viděla (1,33; roky 2022–2024 mají 1,94 až 2,45, 2019 jen 0,26 a 2025 0,42, ř. 26). Pevná varianta tak dostává neférovou výhodu. Walk-forward ji musí přeskočit na stejných dnech, takže p < 0,10 bootstrapu je pro něj těžká laťka. To je dobře, ale prereg nezmiňuje, že výsledek 2019+ není čistý OOS.
4. **N = 122 je podhodnocené.** Uvnitř postupu je 9 kombinací × 13 roků výběru a navíc varianta s rozšiřujícím se oknem. Prereg počítá +1. Je potřeba aspoň vypsat počet vyhodnocených konfigurací a DSR přepočítat. DSR je už teď 0,82 (< 0,95, test-s14f ř. 14).
5. **Zdroj peněz** („nucený účastník nepotvrzen“, ř. 17) není odpověď na otázku „kdo je na druhé straně“. Přelaďování ho nemění, takže pravidlo z CLAUDE.md formálně nesplňuje.
6. **Kritéria 2 a 3 nejsou přesně definována.** Chybí: co je „stejný směr“ při rozdílu 0,01? A který zbytek se bere při 2× nákladech?

**Co uznávám:** předregistrace je poctivá. Používá jen minulá data, má malou mřížku (9 kombinací), pevné srovnání, zamčený holdout a předem napsané čekání na neúspěch. Dobře ošetřuje i 2× náklady.

**Povinné úpravy (max 5)**
1. Spočítat a zapsat skutečný počet konfigurací a přepočítat DSR.
2. Přidat kontrolu „náhodný výběr z mřížky v každém roce“ (např. 1000 běhů). Walk-forward musí porazit medián této kontroly, ne jen pevnou S14f.
3. Hlásit rozptyl Sharpe v 3letém okně (bootstrap interval) a počet změn výběru. Při více než polovině let bez změny nebo při překryvu intervalů verdikt „šum“.
4. Uvést, že 2019+ je u pevné S14f už viděné. Rozhodovat podle 2013–2018 (OOS pro obě varianty), 2019+ brát jen jako doplněk.
5. Přesně definovat kritérium 2 (minimální rozdíl) a kritérium 3. Zdroj peněz přepsat poctivě jako „nepotvrzen, chyba lidí → slábnutí po zveřejnění“.

**Co by mě přesvědčilo:** walk-forward Sharpe > pevná i > medián náhodného výběru z mřížky ve 2013–2018 i 2019+. Navíc p < 0,10 a DSR přepočtené s poctivým N.

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/S14g|S14g]]
- **Témata:** [[Mapa/Pojmy/Deflated Sharpe|Deflated Sharpe]] · [[Mapa/Pojmy/Holdout|Holdout]] · [[Mapa/Pojmy/Náklady a skluz|Náklady a skluz]]
- **Stejný soud:** [[runs/S14g-soud/1-obhajce|S14g-soud: 1-obhajce]] · [[runs/S14g-soud/podklady|S14g-soud: podklady]] · [[runs/S14g-soud/verdikt|S14g-soud: verdikt]]
- **Zmiňuje:** [[MOZEK|MOZEK]] · [[docs/test-s14f|Test S14f: S14 s opraveným vstupem podle studie (21. 12. 2026)]]
<!-- /souvisi -->
