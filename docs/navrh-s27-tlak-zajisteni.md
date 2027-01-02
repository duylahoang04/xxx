# Návrh S27: „tlak zajištění“ (opční tok), 22. 12. 2026

**Stav: otestováno 22. 12. 2026, neprošla 6/8 (`docs/test-s27.md`).** Níže je původní návrh; platná pravidla po soudu jsou v `docs/strategie-s27-prereg.md`.

## Co jsme přehlédli
V dokumentech stálo, že historická opční data zdarma nejsou, a gamma hypotéza proto zůstala netestovaná. Denní řada je přitom veřejně ke stažení:
[SqueezeMetrics DIX/GEX](https://squeezemetrics.com/monitor/dix), 5/2011 až dnes, 3 934 dnů bez mezer. GEX = odhad gammy dealerů na S&P 500 z opcí,
DIX = podíl shortů mimo burzu (stopa skrytých nákupů, tedy order flow). Dnešní hodnota byla k dispozici večer téhož dne.

**Omezení:** je to odhad, ne skutečné pozice dealerů. Jde o S&P 500, ne Nasdaq. Historie se zpětně opravuje.
[Podmínky](https://squeezemetrics.com/monitor/terms) zakazují soustavné stahování do vlastní databáze bez písemného svolení, takže soubor není v repu ani ve sdílené složce.
Pro denní provoz je nutné svolení nebo vlastní výpočet.

## Co je ověřené (velikost pohybu, ne zisk)
S&P 500 do 11/2025. GEX seřazen podle percentilu za posledních 252 dní, pohyb = |výnos| dalšího dne.

| GEX | další den průměrně | poměr k pohybu, který čekal VIX |
|---|---|---|
| nejnižší pětina | 1,21 % | 0,77 |
| prostřední pětina | 0,64 % | 0,58 |
| nejvyšší pětina | 0,42 % | 0,45 |

I po započtení VIX a nedávné volatility GEX přidává informaci: 2012–18 t −4,4, 2019–25 t −7,0, 2023–25 t −4,3 (Newey-West, 10 zpoždění).
Říká to, **jak moc** se trh pohne, ne kam.

## Model
1. **Zajišťování zesiluje pohyb.** Dealer s gammou G musí po pohybu r obchodovat −G·r, dopad na cenu je λ: `r = ε / (1 + λG)`, ε = pohyb bez zajišťování.
2. **Přestřelená část:** `x = r − ε = −λ·G·r`. Při záporné gammě má stejný směr jako pohyb.
3. **Přestřelení se vrací:** `E[r další den] = −φ·x = φ·λ·G·r`. Při záporné gammě tedy obchod proti včerejšku.
4. **Riziko dalšího dne z opcí:** `σ̂ = VIX/√252 · exp(a + c·(q − ½))`, q = percentil GEX, c vyšlo −0,5 až −0,7.
5. **Velikost:** `w ∝ E[r]/σ̂²`, zlomek Kellyho se stropem podle limitů FTMO.

Model jde vyvrátit: po dnech s nízkou gammou musí být obrat silnější než po dnech s vysokou gammou. Když není, mechanismus neplatí.

## Pravidla k předregistraci (3 parametry)
- Signál: GEX z předchozího večera v nejnižší pětině za 252 dní. (GEX z dneška v čase vstupu ještě neznáme.)
- Vstup v 15:59 New York proti směru dne, výstup další den v 15:59. Bez vstupu v pátek a před svátkem (pravidlo FTMO o gapech a trojitý swap).
- Velikost podle σ̂ na cílovou volatilitu.
- Odhad ~50 vstupů ročně nebo méně. Náklady: spread a skluz ~0,7 bp, swap long ~2,3 bp za noc, dohromady ~3 bp.
  Sharpe 0,6 při denní volatilitě ~1,6 % znamená ~14 bp na obchod (ODHAD), náklady ho tedy samy nezabijí jako u S26.

## Kdo platí
Nucený účastník: dealeři musí zajišťovat hned a za každou cenu. Platí za okamžitou likviditu, my ji dodáme přes noc a neseme riziko mezery.

## Co mluví pro a proti
- **Pro:** Baltussen a kol. 2021: momentum konce dne jen při záporné gammě (β 6,63 vs 0,82) a obrat trhu v dalších dnech.
  [Barbon a kol. 2021](https://www.alexandria.unisg.ch/server/api/core/bitstreams/5a99db31-0d37-4f86-9502-8cb0f3bff4fe/content): na akciích se v průměru 82 % tlaku vrátí do dalšího otevření.
- **Proti:** naše rychlá kontrola „obrat po dni −2σ“ na NQ fungovala do 2019 a po roce 2020 zmizela. S27 přidává jen podmínku gammy. Většina obratu může proběhnout
  už přes noc. GEX se zápornou hodnotou je jen v 9 % dnů. Obrat zisku může být jen odměna za riziko pádu (chvost).
- **Doplněk k S14f:** S14f jde s pohybem během dne, S27 proti němu přes noc. Nízkou korelaci ale musí ukázat test.
- **Odhad předem:** spíš neprojde. Data NQ už jsme viděli, takže nejvýš KANDIDÁT.

## Zvážené a zamítnuté cesty
| Cesta | Proč ne |
|---|---|
| Směr podle DIX (order flow) | Sám poskytovatel píše, že [DIX od roku 2022 ztratil velkou část předpovědní síly](https://mailer.squeezemetrics.com/w/SIIFYZqc14gv41SmeSjRYw?_2023-12-17). Nezávislou studii jsme nenašli. |
| Order flow v řádu sekund (OFI) | Pohyb vysvětluje, ale nepředpovídá ho na dobu, kterou zvládneme obchodovat (Cont, S-testy na BTC). |
| Obrat během dne při vysoké gammě | Studie ho vidí, ale zmizí asi do hodiny a pohyby jsou malé. S26 podobný obrat zabily náklady. |
| GEX jako filtr S14f | Další ladění S14f na viděných datech. V S25 obyčejný filtr volatility výsledek zhoršil (1,13 vs 1,33). |
| Noční drift 2–3 h ráno | Autoři z NY Fed v 7/2026 píšou, že v letech 2021–25 [zmizel](https://libertystreeteconomics.newyorkfed.org/2026/07/the-disappearing-overnight-drift/). |

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/S27|S27]]
- **Témata:** [[Mapa/Pojmy/Gamma a dealeři|Gamma a dealeři]] · [[Mapa/Pojmy/Volatilita|Volatilita]] · [[Mapa/Pojmy/Swap a držení přes noc|Swap a držení přes noc]]
- **Zmiňuje:** [[docs/test-s27|Test S27: obrat po dni se zápornou gammou dealerů (NQ), 22. 12. 2026]] · [[docs/strategie-s27-prereg|Předregistrace S27: obrat po dni s nízkou gammou dealerů (NQ), 22.…]]
- **Zmiňuje ji:** [[runs/S27-soud/podklady|S27-soud: podklady]]
<!-- /souvisi -->
