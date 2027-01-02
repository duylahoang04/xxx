# Tým 2: výsledek (23. 12. 2026)

Zámek 38194d5 (`docs/test-tym2-prereg.md`), jeden běh `scripts/test_tym2.py`, čísla `vysledky/tym2.json`. **Obě pravidla skládání NEPROŠLA.** Splnila jen podmínku d).

Riziko 0,75 % denně, po nákladech, bez denního stopu. V každém období má každý účet stejné riziko.

| | Sharpe 2011–18 | Sharpe 2019–11/26 | Ročně 2011–18 | Ročně 2019+ | Propad 2019+ | Bez 5 nejlepších dnů v roce 2019+ |
|---|---|---|---|---|---|---|
| S14f | 1,12 | 1,10 | 13,4 % | 13,2 % | −16,4 % | −2,9 % |
| Stejný díl | 0,93 | 1,72 | 11,0 % | 20,5 % | −13,3 % | +3,7 % |
| Přizpůsobivý | 0,86 | 1,69 | 10,2 % | 20,1 % | −13,7 % | +3,0 % |

- Bootstrap p 0,165 a 0,249, potřeba pod 0,05. Modely byly vybrané se znalostí let 2019+, zlepšení je proto nejspíš nadsazené.
- Vypínání modelů podle posledních 12 měsíců nepomohlo.
- Korelace modelů od 2019 jsou 0–0,19. DAX od 2019 nepřidal nic (bez něj 1,75), v letech 2011–18 pomohl (bez něj 0,76).
- S14f měla od 2019 34 ztrátových měsíců z 95. Tým 13 z nich otočil do plusu a 9 dobrých zkazil.

**Mapa mezer (2019+):** průměrný výsledek v násobcích běžného dne modelu.

| Den na Nasdaqu | Podíl | S14f | Twin | S43 | S27 | DAX | Tým |
|---|---|---|---|---|---|---|---|
| klidný | 42 % | −0,22 | −0,04 | −0,06 | +0,01 | +0,01 | −0,12 |
| střední | 26 % | −0,10 | +0,08 | +0,07 | −0,01 | +0,03 | +0,04 |
| velký růst | 16 % | +0,50 | +0,12 | +0,19 | −0,03 | −0,03 | +0,27 |
| velký pokles | 14 % | +0,87 | +0,42 | +0,33 | +0,30 | +0,12 | +0,79 |
| obrat | 2 % | −0,61 | −0,48 | +0,07 | +0,21 | −0,02 | −0,29 |

Mezera, kterou nekryje nikdo, jsou klidné dny. Typ dne je znám až večer.

**Popis po testu:** tým jen z modelů, které už běží nanečisto (S14f, Twin průlom, S43), má Sharpe 0,76 / 1,70. Do N započten jako 1 pokus. Report: https://claude.ai/artifact/WSDyaKLSWAufs9mEm75ZpH (`scripts/report_tym2.py`). V reportu je jedna velikost sázky pro celou historii (podle 2019+), proto tam S14f v letech 2011–18 vychází 14,9 % a tým 11,9 %.

**Závěr:** směr dává smysl, důkaz to není. Rozhodnout mohou jen nové dny nanečisto.

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/Tým|Tým]]
- **Témata:** [[Mapa/Pojmy/DAX|DAX]] · [[Mapa/Pojmy/Paper trading|Paper trading]]
- **Zmiňuje:** [[docs/test-tym2-prereg|Tým 2: modely, které si navzájem kryjí mezery (23. 12. 2026,…]]
- **Zmiňuje ji:** [[docs/tym-stin|Stín „Tým“: S14f + Twin + S43 na jednom účtu nanečisto (zamčeno 23.…]]
<!-- /souvisi -->
