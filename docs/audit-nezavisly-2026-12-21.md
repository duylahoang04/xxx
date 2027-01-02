# Nezávislý audit projektu (21. 12. 2026 večer, jiný model než autor)

Zadání (Duy 21:20): projít celý projekt nezávisle a říct, co předchozí model mohl udělat špatně.
**Rozsah:** MOZEK, dokumenty a kód S14f (test, holdout, „zabíjení“, challenge, paper), registr pokusů, deník chyb. S14f jsem napsal znovu od nuly
z minutových dat (`scripts/audit_nezavisly_s14f.py`, čísla `vysledky/audit_nezavisly_s14f.json`). Kód ostatních strategií (S1–S13, S15–S26) jsem
nepřepočítával, jen četl výsledky. Všechno je na už viděných datech, žádná nová varianta, N se nemění.

## Verdikt
Výpočet je správně, výklad je místy příliš sebejistý. S14f je rozumný kandidát, ne prokázaná výhoda.
Vlastní kód dal stejná čísla: 2019–11/2025 Sharpe 1,326, zamčený rok 1,193. Pohled do budoucnosti jsem nenašel.
Zisk není jen růst Nasdaqu: beta −0,04, alfa t 3,1 (2019+).

## Nálezy podle závažnosti
1. **Titulní čísla mají příliš nízké náklady.** Model 0,375 bodu/stranu, změřený spread FTMO 1,45 = 0,725/stranu ještě bez skluzu.

   | Náklad na stranu | 2019–11/2026 | po zveřejnění studie (6/2024–11/2026) |
   |---|---|---|
   | 0,375 (model) | 1,33 | 0,99 |
   | 0,725 (spread) | 1,18 | 0,91 |
   | 0,975 (+ skluz 0,25, ODHAD) | **1,08** | **0,86** |
   | 1,725 (+ skluz 1,0) | 0,76 | 0,69 |

2. **„OOS“ a „POTVRZENO“ jsou silná slova.** Studie používá SPY 5/2007–4/2024, takže většina našeho OOS se s ní kryje (test-s14.md to říká, MOZEK už ne).
   Data po studii: 2,5 roku, Sharpe 0,86, 90% interval −0,16 až 1,69. Laťka holdoutu „Sharpe ≥ 0,5 za rok“ by prošla i strategii bez výhody asi ve 31 % případů.
3. **Šance na challenge stojí na nejlepším období.** Fáze 1 1,25 % / fáze 2 0,75 % denní vol, stop −2 %, do roka s opakováním:
   historie 2019+ s nákladem 0,975 → 58 %; data po zveřejnění → 45 %; Sharpe 0,6 → 36 %; bez výhody → 15 %.
   Projití challenge proto samo nedokazuje výhodu a neprojití ji nevyvrací (hypotéza v MOZEK §2 je postavená moc tvrdě).
4. **Paper „režim challenge“ má jinou velikost než plán.** Násobek 2,5 × k 0,401 a strop páky 4 dávají na 2019+ denní vol 0,88 %, ne 1,25 %.
   Simulace strop 4 nemá (max. 5,7×, nad 4× v 11 % dní). S velikostí z paperu vychází do roka 44 % místo 58 %.
   Paper také dál počítá náklad 0,375 a srovnává se s čísly staré S14 (4,4 bp, 40,5 %).
5. **100 obchodů v paperu výhodu neověří.** Je to asi půl roku; strategie se Sharpe 1 skončí v plusu v 75 % případů, strategie bez výhody v 50 %.
   Paper ověří provedení (náklady, chyby), ne zisk. K t = 2 je při Sharpe 1 potřeba asi 4 roky.
6. **Jeden trh, hodně pokusů.** ES 0,76, zlato 0,22, Dow 0,04, Russell −0,71, Nikkei −1,03 (čistě, původní náklady). Za 6 dní 26 strategií, hodně z nich na NQ.
7. **Drobná chyba:** po zkráceném dni se bere zavírací cena o den starší. Týká se 31 dnů; zamčený rok 1,19 → 1,14, jinde beze změny závěru.
8. **Chybí automatické testy výpočtu.** `tests/` hlídá jen strážce dat; chybu vstupu (S14 → S14f) by zachytil krátký test.
9. **MOZEK si odporuje:** N 113/128/133, kredit Databento 99/69/57/12 USD, zamčený rok „zamčený“ i „spotřebovaný“, simulace NQ + zlato (S17, 43 %) dál v tabulce,
   i když ji S19 vyvrátil. Cíl „6 měsíců“ nesedí s odhadem 18–21 měsíců.

## Kde byl předchozí model naopak moc přísný
- **Test „nejhorší cena minuty“ (Sharpe −1,40)** není realistický: každý obchod by musel chytit extrém minuty. Bod zlomu 2019+ je asi 3,6 bodu na stranu,
  změřený spread je 0,73. Provedení je potřeba změřit, ale „největší riziko“ to podle čísel není.
- **Slabá léta 2010–18** dělá hlavně pevný náklad v bodech při nízké ceně NQ. Hrubý Sharpe je 1,20; s dnešním poměrným nákladem (0,7 bp na obchod) 0,96.
  Tehdy byl náklad skutečný, ale pro budoucnost je důležitější dnešní poměr (ODHAD: spread FTMO roste s cenou).

## Doporučení
1. V paperu opravit velikost challenge, náklad na 0,975 bodu a srovnávací čísla (před prvními výsledky, ne po nich).
2. Doplnit test výpočtu: vlastní kód vs. S14f na pár dnech.
3. Změřit skluz na Free Trial, 20–30 obchodů. To je nejlevnější chybějící informace.
4. Rozhodovat o challenge jako o sázce s cenou ~540 EUR a šancí zhruba 35–60 %, ne jako o důkazu.
5. Druhou strategii hledat s jiným zdrojem zisku; filtry na S14f už ne (souhlas se sebereflexí).
6. Uklidit MOZEK: jedna tabulka stavu, staré údaje pryč.

## Reel @nishantaqc (24. 10. 2026) – používáme to?
Tři projekty do životopisu pro kvantové firmy, ne strategie. Povrch volatility: ne (S14f opce nepoužívá, historická opční data jsou placená).
Režimy trhu: zkoušeno jako S25 (HMM), 0/4. Backtester po událostech: částečně, den jde po minutách v čase, plní až další minutu a počítá náklady; chybí bid/ask a skluz.
Známka B: obsah správný, „Comment LIST“ je sběr kontaktů.

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/Paper trading|Paper trading]] · [[Mapa/Pojmy/Holdout|Holdout]] · [[Mapa/Pojmy/Režim trhu|Režim trhu]]
- **Zmiňuje:** [[docs/test-s14|Test S14: intradenní momentum „pásmo šumu“ na NQ – NEPROŠLA (6 z…]]
- **Zmiňuje ji:** [[knihovna/neoverene/REGISTR|Registr neověřených zdrojů]]
<!-- /souvisi -->
