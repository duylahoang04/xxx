# S14d předregistrace: D = S14 bez posuvného stopu, A2 = varianta A s opravenou velikostí (21. 12. 2026)

Zadal Duy 21. 12. 2026 1:15 („jak budou vypadat data bez stop lossu… zkus ještě to A… soud, audit na konci, býk a ďáblův advokát“).
Návrh pro soud; po soudu povinné úpravy, pak **zámek commitem před během**. Postup: soud před testem → test → nezávislý audit →
Býk ∥ Ďáblův advokát → verdikt. Základ, data, období, náklady a holdout přesně jako S14c (`docs/strategie-s14c-prereg.md`).

## D – bez posuvného stopu (hold do 16:00)
Vstup přesně jako S14 (první překročení pásma šumu v rozhodnutích 10:00–15:30). Po vstupu **žádný výstup podle VWAP / hranice pásma**,
pozice se drží do 16:00 (close 15:59). Jeden obchod denně. Žádný jiný stop. Velikost jako základ.
- Předpověď předem: horší Sharpe a hlubší nejhorší den než základ (Kaminski & Lo 2014: u momentum strategií stop pomáhá,
  https://doi.org/10.1016/j.finmar.2013.07.001). Odpovídá na Duyovu otázku „co bez stopu“.
- Zdroj peněz: stejný jako S14 (intradenní momentum, nucení zajišťovatelé a pákové ETF; Baltussen a kol. 2021). Žádný nový.

## A2 – varianta A s opravenou normalizací expozice
Stejná pravidla jako A v S14c (prahy třetin x z IS: 0,005386 a 0,008765, násobky 1,5/1,0/0,5), jen konstanta c se zvolí tak, aby
**průměrná efektivní expozice po páce** min(4, lev·k·c·násobek) na obchodech IS = průměrná efektivní expozice základu (oprava chyby
z `journal/chyby.md` 21. 12.).
- **Kontaminace:** A2 je druhý pokus na stejném nápadu a stejných datech (IS i OOS už viděny). Rozhodnout proto může **jen holdout**
  12/2025–11/2026: otevře se jednou, a jen když A2 splní kritéria 1–7 níže.
- Zdroj peněz: jako A (nucený účastník: objem zajištění roste s velikostí pohybu).

## Počet pokusů
Efektivní N = 116 + 2 = **118**. DSR hlásit pro N = 118, 150, 500; rozhoduje N = 150.

## Kritéria (každá varianta zvlášť proti základu)
1. Zlepšení čistého Sharpe proti základu: D na OOS, A2 na IS; párový stacionární bootstrap (bloky 20 dnů) p < 0,10 (A2: p < 0,05).
2. Zlepšení stejného znaménka na druhém vzorku.
3. 2× náklady a samostatná zátěž CFD (+3 ticky vstup i výstup): OOS Sharpe > 0.
4. Obě poloviny OOS > 0.
5. FTMO MC (NQ, k z IS na denní vol 0,40 %): projití do 12 měsíců ≥ základ + 10 p. b.
6. DSR ≥ 0,95 při N = 150.
7. Bez 10 nejlepších dnů OOS > 0; zpoždění vstupu 1 a 5 min: OOS > 0.
8. A2 navíc: poměr efektivní expozice proti základu na IS 0,95–1,05 (musí vyjít z konstrukce).
9. D navíc (informace): úspěšnost, výhra/ztráta, nejhorší obchod, nejhorší den účtu, počet dnů s propadem ≥ 3 % (FTMO limit).

**Holdout:** jen pro A2 a jen při splnění 1–8; musí mít Sharpe > 0 a max. propad FTMO velikostí < 10 %. Pro D se neotevírá
(D je odpověď na otázku, ne kandidát).

## Povinné úpravy ze soudu (`runs/S14d-soud/verdikt.md`, mají přednost)
1. **D nemá verdikt prošla/neprošla.** Předpověď předem: OOS Sharpe D < 1,21 a nejhorší den účtu hlubší než u základu. Hlásí se oboustranně.
2. D se porovná i se základem „jen první obchod dne“ (se stopem S14), aby se oddělil vliv stopu od počtu obchodů.
3. Velikost D: rozhoduje k základu (stejná velikost); pro informaci i vlastní k na denní vol 0,40 %.
4. A2: FTMO (krit. 5) při vlastním k na denní vol 0,40 % na IS; hlásí se podíl obchodů na stropu 4×.
5. Předpověď předem: **A2 nejspíš selže na DSR** (Sharpe nezávisí na velikosti); kritérium 8 je jen kontrola konstrukce.
6. Holdout pro A2 jen při splnění 1–8 **a** Sharpe A2 > základ a ≥ 0,5 na holdoutu (podmínka úspěchu); po otevření nic neladit.
7. DSR i pro N = 200; výsledky 06/2024–11/2025 pro D i A2.
8. Žádné další varianty na těchto datech. Audit znovu spočítá základ.

## Po testu (povinně)
Nezávislý audit kódu a čísel (agent auditor-backtestu) a pak paralelně Býk a Ďáblův advokát se stejnými podklady.
Výsledek do `docs/test-s14d.md`, `docs/POSTUP.md`, chyby do `journal/chyby.md`.
