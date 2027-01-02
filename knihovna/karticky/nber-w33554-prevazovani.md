# Harvey, Mazzoleni, Melone (2025/2026) – The Unintended Consequences of Rebalancing ⭐ KLÍČOVÁ
- **Citace:** NBER Working Paper 33554, březen 2025, rev. leden 2026 · http://www.nber.org/papers/w33554 · PDF od Duye (76 s.)
- **Přečteno:** celý hlavní text (s. 1–45) a přílohy A–C; příloha D jen proletěna (nadpisy tabulek D.1–D.14, D.8/D.12 nečteny).
  Čísla níže jsou ze stránek **článku** (ne PDF). Typ: working paper, **není recenzovaný** (s. 1). Autor Mazzoleni z Capital Group.

## Data
- ES (E-mini S&P) a TY (10Y T-note) futures, Bloomberg nearby, **10. 9. 1997 – 17. 3. 2023**, denně, 6 226 obs. (Příl. A, tab. 1).
- Roll: z 1. na 2. kontrakt na konci měsíce před expirací (Příl. A). Dlouhá řada 1961–2023: French akcie + GSW 10Y (tab. 4, s. 34).

## PŘESNÁ definice signálu (Příl. B s. 52–53, sekce 1.2 s. 9–14)
Simulované 60/40 portfolio ES/TY. Váha akcií: w(t+1) = w·(1+R_ES) / [w·(1+R_ES) + (1−w)·(1+R_TY)]. Signál = w − 60 %.
- **Calendar:** rebalance jen poslední obchodní den měsíce, jinak váha driftuje. Signál = (w − 0,60) v čase t, tedy zhruba
  0,24 × (výnos ES − výnos TY od posledního konce měsíce) (pozn. 13, s. 14). **Měsíc-do-dneška, ne celý minulý měsíc.**
- **Threshold:** rebalance, když odchylka ≥ δ; signál = průměr přes δ = 0 %…2,5 % po 0,1 % (rov. 2, s. 12). Vrchol t-stat kolem δ≈2 % (obr. 2, s. 11).
- Predikuje **XA výnos příštího dne = R_ES − R_TY** (rov. 1, 4). Znaménko záporné: akcie nad cílem → prodej akcií, nákup dluhopisů.
- Kalendářní složka se používá jen v **posledních 5 obchodních dnech měsíce** („week4“, s. 14; t-stat vrcholí v posledních 4 dnech, obr. 3 s. 13;
  poslední den sám slabší – fondy obchodují rozprostřeně).

## Velikost efektu
- Tab. 1 (s. 17), XA, sloupec 1: Threshold −0,414 (SE 0,115, t≈3,6); Calendar×week4 −0,303 (SE 0,081, t≈3,7); momentum +0,0023 (t≈3,8); adj. R² 2,4 %.
- 1 SD signálu → XA −20 bp (Threshold) / −19,2 bp (Calendar) za den (s. 18). Jen akcie (tab. 3, s. 32): −15,9 / −16,9 bp, **ES samotné t≈3,1 (Thr.) a 3,5 (Cal×wk4)** (výpočet z koeficientů/SE). Dluhopisy +4,1 / +2,3 bp (t≈3,1 / 2,8).
- Reverze: dno po 2–4 dnech, zpět do ~15 dnů (obr. 4, s. 22). Tj. držet 1 den (nebo 2–4).
- **Strategie (s. 37–39, tab. 6):** long ES / short TY nebo opačně; váha = průměr (−Threshold/1,5 %) a sign(−Calendar) v posledním týdnu;
  **1. obchodní den nového měsíce** váha = sign(Calendar z dne −4) (reverze). Jinak 0 (Calendar část).
  Hrubě **10,2 % p.a., vol 9,17 %, Sharpe 1,11, šikmost 5,23**; alfa 9,4–9,6 % (t>4). Čistě „Sharpe kolem 1“ (jen věta, s. 39, bez tabulky nákladů; odkaz na Harvey et al. 2018).
- Přepočet (**ODHAD**, moje): 10,2 % / 252 ≈ 4 bp na den v průměru přes všechny dny; efekt je soustředěný do pár dní měsíce a do velkých pohybů.

## Robustnost a stabilita
- Tab. 4 (s. 34): 1961–1997 efekt **nula** (Thr. −0,016, Cal×wk4 −0,028); 1997–2023 −0,37 / −0,26. Autoři vysvětlují růstem TDF, PPA 2006, odlivy penzí (s. 33).
- **Po 2015 / 2020 NENÍ žádná tabulka.** Pozn. 32 (s. 35): po prodloužení do 2025 jsou výsledky „ještě silnější“ – **bez čísel, nelze ověřit**.
- Strategie: GFC 2008–09 a COVID 3/2020 hlavní přínos; bez nich Sharpe 0,90 (s. 39). Šikmost 5,2 = dominují ocasy.
- **Tab. 6 panel C (s. 38): „nízké tření“ půlka (VIX pod mediánem) jen 3,9 % p.a. vs 16,5 % ve vysokém.** Klidné roky (např. 2012–19) tedy nesou málo; efekt roste s VIX/MOVE.
- Kontroly: momentum, VIX, MOVE, EPU, ADS, sentiment, krátkodobý reversal, EoM reversal (Graziani) – signál zůstává (tab. 1, D.10, D.11).
- Falešný test: Russell Value/Growth bez efektu (tab. 5, s. 36); R1K/R2K ano (t≈3,4, 2006–2023). Mezinárodní akcie ano (tab. D.14).
- Počet pokusů: δ a okno dní vybrány z celého vzorku (pozn. 10: polovina vzorku „podobně“). Data mining riziko střední; hypotézy předem (2 %, konec měsíce).

## Instrumenty a náklady
- ES + TY (10Y T-note; u nás ZN je totéž, CME). Náklady: studie **žádné bp neuvádí**; Sharpe čistě „blízko 1“. Při změnách váhy 2 nohy ES+ZN.

## Kdo platí
Penze, TDF, balancované fondy mechanicky rebalancují (CFTC hedgeři, ANcerno penze, ICI fondy, obr. 5 s. 26). Autoři odhadují **cena ~8 bp ročně, 16 mld. USD** (s. 19–20).
Platí je ti, kdo musí obchodovat na pevné dny (mandát), ne za informaci. Pozor: s. 28 – penze **vědí**, že je front-runnují; „alpha desk“ to řeší → riziko přeplnění.

## Limity / future work (autoři)
Front-running není bez rizika (timing a velikost nejistá, s. 39); účinek se bude zvětšovat s růstem TDF (s. 20); optimalizace rebalancingu mimo rozsah; náhodné termíny snižují náklad na 0,6 bp (s. 20).
Moje slabiny: (1) bez čísel po 2015; (2) Sharpe táhne vol; (3) Threshold signál je napůl momentum/autokorelace (nelinearita pomáhá, D.8 nečteno).

## Naše proxy (docs/rychle-kontroly-nq.md) – shoda: ČÁSTEČNÁ
- Správně: kalendářní okno konce měsíce (dny −2..0 ≈ week4) a obrácené znaménko. Chybí: **dluhopisová noha** (signál je akcie MÍNUS dluhopis), **Threshold složka** (a ta je v tab. 1 silnější než Calendar), **měsíc-do-dneška** (naše „silný měsíc“ možná = celý minulý měsíc – ověřit v kódu), **den +1 jako reverze** (my měřili samotný den +1: nic, ale paper obchoduje sign dne −4).
- Použili jsme NQ (ne ES) – efekt v paperu je pro S&P/Russell 1000; NQ není testováno. Náš pokles 37 bp (t 2,3) → 9 bp (t 0,3) po 2020 je ve shodě s „klidné období = slabý efekt“, **ale není to test paperu**.
- Pozor: efekt 4 dny × ~20 bp/SD je mnohem menší než „hrubě 4 bp/obchod × náklad 2 bp“ po filtru – je třeba počítat čistě.

## Přesný recept na naše ověření (data: ES i ZN dluhopisy nemáme; v /mnt/attach/project-files/data je jen NQ 1m; ZN denní z Databento nebo FRED)
1. Denní close ES a ZN (1997–2025; Databento kredit, nebo ES z NQ proxy + ZN z FRED DGS10 přes duraci jen pro signál – ODHAD).
2. Calendar: w=0,6; w ← w(1+rES)/(w(1+rES)+(1−w)(1+rZN)); reset na 0,6 poslední obchodní den měsíce; signál = w−0,6.
3. Threshold: stejný drift, reset při |w−0,6|≥δ, δ=0…2,5 % po 0,1 %, průměr.
4. Regrese XA(t+1) na signály + momentum; replikace tab. 1 na 1997–2023 (cíl: Thr. ≈ −0,41, Cal×wk4 ≈ −0,30). Pak **podvzorky 2010–19, 2020–25 (zamknout poslední rok)**.
5. Obchod: váha dle s. 37 (Thr./1,5 % + sign Cal v posledním týdnu + den +1), ES+ZN round-trip náklad ODHAD ~1–2 bp na nohu. Metrika: Sharpe čistý, bez 2008 a 3/2020, v „nízkém VIX“ půlce.
6. FTMO: ES/ZN jako CFD možná jen na MT5 – ověřit nabídku; swing OK, denní limit 3 % (vol 9 %/rok je bezpečná, ocasy ne).

## Hloubka čtení
Celý hlavní text a Příl. A–C; příloha D (robustnost) jen nadpisy. Čísla z tab. 1, 3, 4, 5, 6 přečtena přímo.

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/SP500|SP500]] · [[Mapa/Pojmy/Paper trading|Paper trading]] · [[Mapa/Pojmy/Převažování portfolií|Převažování portfolií]]
- **Zmiňuje:** [[docs/rychle-kontroly-nq|4 hrubé kontroly na NQ (18. 12. 2026)]]
- **Zmiňuje ji:** [[docs/replikace-nber-prevazovani|Replikace NBER w33554 (převažování 60/40) na ES + ZN – 18. 12. 2026]] · [[docs/strategie-s12-prereg|S12 předregistrace (ZAMČENO po soudu 18. 12. 2026): převažování…]] · [[runs/S12-navrh/1-zalobce|S12-navrh: 1-zalobce]] · [[runs/S12-navrh/podklady|S12-navrh: podklady]] · [[runs/S13v2/1-zalobce|S13v2: 1-zalobce]]
<!-- /souvisi -->
