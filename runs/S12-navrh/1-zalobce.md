# S12 – Žalobce (návrh předregistrace, před testem)
Zkratky zdrojů: P = docs/strategie-s12-prereg.md · R = docs/replikace-nber-prevazovani.md · K = knihovna/karticky/nber-w33554-prevazovani.md ·
Q = docs/rychle-kontroly-nq.md · F = docs/ftmo-pravidla-2step-swing.md · S = scripts/test_nber_prevazovani.py

## 1. Největší riziko
Rozhodující kritéria jsou nastavena na čísla, která už známe, a jediné skutečné OOS okno (OOS-B, 2,7 roku) je statisticky příliš slabé, aby cokoli rozhodlo – předregistrace tak ukáže „prošlo“ i při nulovém efektu.

## 2. Útoky: tvrzení | číslo | zdroj
- **Kritéria nejsou předem:** celý IS, OOS-A i OOS-B jsme už viděli; ES-only: 0,93 celé / 0,68 (2020–25) / 0,50 (po 03/2023) | R ř. 21–22; P ř. 4–5 přiznává. Kritérium 2 „OOS-B Sharpe > 0“ je tedy už splněné (0,50) → není to test.
- **Síla OOS-B:** SE Sharpe ±0,6 na 2,7 roku; při pravém Sharpe 0 projde „Sharpe > 0“ s ≈ 50 % (z = 0) | R ř. 22; P ř. 38 (výpočet ODHAD).
- **„Po zveřejnění“ je špatně označené:** studie je z března 2025 (K ř. 3), ale OOS-B začíná 2023-03-18 (konec jejich vzorku, K ř. 8). Skutečně po zveřejnění je jen 2025-03..11 ≈ 9 měsíců | P ř. 35; K ř. 3, 8. Pozn. 32 (po 2015/2025 „silnější“) nemá čísla a protiřečí našim 0,43–0,50 | K ř. 30.
- **Holdout je k ničemu:** 12 měsíců → SE Sharpe ≈ 1,0 (ODHAD, √(1/0,92)); podmínka „čistý průměr > 0“ projde při nulovém efektu ≈ 50 % | P ř. 35, 49.
- **Hodně z vzorku je vzorek studie:** 2010–03/2023 leží uvnitř 1997–2023 studie (IS + OOS-A nejsou OOS) | K ř. 8; P ř. 35. Navíc δ a okno dní autoři vybrali z celého vzorku | K ř. 35.
- **Polovina signálu je mrtvá:** váha = (Thr + Cal)/2; Cal×týden4 po 2020 t −0,2, po studii +0,011 (t 0,1) → polovina váhy přidává jen náklad a vol | R ř. 13–14; P ř. 19; S ř. 47.
- **Threshold = napůl krátkodobý návrat/momentum** (autoři D.8 nečetli my) a efekt klesá v klidu: VIX pod mediánem 3,9 % p.a. vs 16,5 % | K ř. 32, 46.
- **Cílení vol 10 % obrací efekt:** 60denní vol strategie páku zvedne v klidu (kde je hrana nejslabší, 3,9 %) a sníží v krizi (16,5 %); strop 15× znamená, že při vol strategie < 0,67 % (10 %/15) se páka zvedne na 15 | P ř. 31; K ř. 32. Rozdělení páky nikde není předepsáno.
- **Swap neodpovídá dřívějšímu číslu:** long −1,59 USD/noc na 1 index; při US500 ≈ 6 000 (ODHAD, cena není v souborech) ≈ 2,7 bp/noc ≈ 9,7 % ročně z nominálu long, ale R uvádí ~2,5 %/rok z S9 (faktor ≈ 4) | P ř. 26–27; R ř. 29. Swap se navíc počítá na pákovaný nominál.
- **Páka 1:15 nemá zdroj:** v souboru FTMO pravidel (18 řádků) žádná páka není | P ř. 31; F celý.
- **CFD ≠ ES futures:** výnosy US500.cash se modelují výnosy ES (carry, bazis, dividendy, jiné hodiny) | P ř. 10; spread 0,6 bodu je ODHAD | P ř. 25.
- **Časování a „den“:** P nedefinuje, zda denní bar je RTH nebo 24h (Q ř. 3 u NQ použil RTH close); vstup na close t předpokládá výpočet ZN+ES 15 min před uzavřením a FTMO denní reset je 00:00 CE(S)T | P ř. 13, 24; F ř. 8. Zátěž +1 den (krit. 3, práh jen > 0,3) je mírná, protože reverze má dno za 2–4 dny | P ř. 27; K ř. 22.
- **Rolování ZN (ODHAD z oboru):** ZN se rolluje kolem konce měsíce – přesně v okně týdne 4, kde je Calendar signál; P neuvádí, jak jsou rolovací dny ošetřeny (Q je u NQ vynechal) | P ř. 13, 19; Q ř. 3.
- **Kód (S) – look-ahead jsem nenašel:** w[t] používá výnos dne t a vstup na close t (S ř. 17–20, 47–51). Ale: (a) 1. den měsíce **přepíše celou váhu** (i Threshold část) na sign(Cal[−4]) (S ř. 49), P ř. 19 to neříká jednoznačně; (b) `posl` používá `True` na poslední řádek a koncové dny po `dropna` (svátky jen jednoho trhu) posouvají „poslední den“ (S ř. 12, 7); (c) `p.index < 2025-12-01` (S ř. 9) naznačuje, že soubor může obsahovat holdout, ale P ř. 13 říká, že končí 2025-11-28 – ověřit.
- **DSR:** N = 126 bez zdroje; „var. SR mezi pokusy ≈ (1+SR²/2)/T“ je vzorcová chyba odhadu jednoho Sharpe, ne rozptyl mezi pokusy; počty pokusů jinde: ~4 (R ř. 27) a ~15 (Q ř. 4, 53), jejich souhrn není spočten | P ř. 47.
- **Výběr tématu:** S12 je dvanáctý nápad a vybrán z „top 5 témat“ pro silný paper (ODHAD počtu prověřených nápadů ≥ 11) – publikační zkreslení nejde do DSR | K ř. 1; Q ř. 1.

## 3. Co uznávám
- Parametry jsou ze studie, neladěné (R ř. 5; P ř. 16); Thr. znaménko drží ve všech obdobích (−0,13 až −0,58) | R ř. 16.
- Nízká korelace s ES +0,06 (u varianty ES−ZN) a náklad spreadu je malý: obrat 0,21/den × ~0,9 bp ≈ 0,5 % ročně (ODHAD) | R ř. 24.
- Kritéria 6, 7, 9 a zátěž 2× jsou rozumné a přísnější než dřív; zákaz přeladění platí; ES-ZN jako diagnostika je správně oddělen | P ř. 37–52.

## 4. Co by mě přesvědčilo (požadavky na test)
1. OOS-B: nepodmiňovat „> 0“, ale 90% interval Sharpe (bootstrap bloků) s dolní mezí > −0,3 a bod. odhad ≥ 0,4; zvlášť uvést 2025-03..11.
2. Holdout: pravidlo předem jako interval, ne „průměr > 0“; nebo ho přiznat jako nepoužitelný k rozhodnutí a rozhodovat jen z OOS-B + FTMO MC.
3. Rozklad čistě: jen Threshold vs Calendar vs den +1 (P ř. 52 je „jen diagnostika“ – musí být před rozhodnutím); zdůvodnit, proč nehrát jen Thr, pokud Cal t < 1.
4. Vol-target: vypsat rozdělení páky, podíl dní u stropu 15 a výnos strategie podle VIX/vol kvartilů; porovnat s konstantní pákou.
5. Spočítat swap ročně (kalendářní noci, středeční násobek, % z nominálu při skutečné ceně) a sladit s R ř. 29; ověřit zdroj páky 1:15 oficiálně.
6. Popsat denní bar (RTH/24h), ošetření rolování ZN/ES a svátků; ověřit max. datum parquet souboru.
7. DSR: zdokumentovat N a rozptyl Sharpe mezi pokusy z reálného seznamu pokusů projektu (S1–S12 + 15 + 4), jinak DSR nezapočítávat jako splněné.
8. Ověřit v kódu/P, zda 1. den měsíce přepisuje i Threshold část, a sjednotit popis.

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/S12|S12]]
- **Témata:** [[Mapa/Pojmy/SP500|SP500]] · [[Mapa/Pojmy/Deflated Sharpe|Deflated Sharpe]] · [[Mapa/Pojmy/FTMO a challenge|FTMO a challenge]]
- **Stejný soud:** [[runs/S12-navrh/1-obhajce|S12-navrh: 1-obhajce]] · [[runs/S12-navrh/podklady|S12-navrh: podklady]] · [[runs/S12-navrh/verdikt|S12-navrh: verdikt]]
- **Zmiňuje:** [[docs/strategie-s12-prereg|S12 předregistrace (ZAMČENO po soudu 18. 12. 2026): převažování…]] · [[docs/replikace-nber-prevazovani|Replikace NBER w33554 (převažování 60/40) na ES + ZN – 18. 12. 2026]] · [[knihovna/karticky/nber-w33554-prevazovani|Harvey, Mazzoleni, Melone (2025/2026) – The Unintended Consequences…]] · [[docs/rychle-kontroly-nq|4 hrubé kontroly na NQ (18. 12. 2026)]] · [[docs/ftmo-pravidla-2step-swing|FTMO 2-Step Swing: oficiální pravidla (ověřeno 18. 12. 2026, 22:55…]]
<!-- /souvisi -->
