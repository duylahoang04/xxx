---
tema: S14 navazující studie (intradenní moment trhu, noise area)
datum: 2026-12-21
autor: Quant researcher
hloubka_cteni: Zarattini-Aziz-Barbon (SFI 24-97) přečteno z PDF (tabulky 1,2,5,6, sekce 4.1-4.5, FAQ Q12,Q13,Q19, závěr, ne celých 40 stran); ostatní jen abstrakt/výpis OpenAlex
hledani: 6 (OpenAlex x4, WebSearch x2); SSRN a sciencedirect nečteny (403/blok)
---
## Závěr
Hlavní zdroj výhody je dealerský delta-hedging (negativní gamma zesiluje trend) a rebalancing; vše z čísel studie je na SPY 2007-2024, takže se s naším OOS překrývá. Z primárního PDF vyplývá, že S14 už VWAP stop (max/min pásmo, VWAP) používá; nové je jen RSI/gamma, NR4 a VIX. Nezávislý audit „Beat the Market Revisited“ (SSRN 2026) a OOS test na SPY (SSRN 7290621) existují, ale jsou nečitelné (403), takže jejich závěr neznám.

## Studie
| Studie | Zdroj | Co říká | Hrubé bp / Sharpe | Čtení |
|---|---|---|---|---|
| Gao, Han, Li, Zhou 2018 JFE „Market intraday momentum“ | doi 10.2139/ssrn.2440866 (OpenAlex) | 1. půlhodina predikuje poslední půlhodinu; silnější při vysoké vol, vysokém objemu, makro zprávách [Z PAMĚTI – ověřit čísla] | [Z PAMĚTI] ~R² 1,6 % | abstrakt |
| Baltussen, Da, Lammers, Martens 2021 JFE „Hedging demand and market intraday momentum“ | sciencedirect S0304405X21001598 | moment posledních 30 min vysvětlen hedgingem (gamma) dealerů a lev. ETF; silnější při negativní gamma [Z PAMĚTI – ověřit] | n/a | jen název |
| Zarattini, Aziz, Barbon 2024 „Beat the Market“ SPY | alexandria.unisg.ch (PDF) / SFI 24-97 | noise area; stop = max(horní pás, VWAP): Sharpe 0,61 -> 1,24 (Tab. 2); finál 2007-04/2024 Sharpe 1,33, IRR 19,6 %, MDD cca -25 % (závěr; MDD ze sekundárního CXO) | 12 bp/den, t 5,3 (Tab. 5-6) | části |
| tamtéž, filtry | Tab. 5, 6, sekce 4.1, 4.5 | NR4 (užší den než 3 předchozí): 22 bp, Sharpe 3,2, n 660; úterý/pondělí 9 bp, středa 18 bp; VIX>40 Sharpe 3,5; RSI(5) včerejška beta -3,25 p=0,001 | viz | části |
| tamtéž, robustnost | FAQ Q12,Q13 | 33 futures 2007-09/2024: průměrný Sharpe 0,60, portfolio 1,65; lookback 90 d / násobek 1,5 dává Sharpe 1,50/1,55 vs 1,35 (autoři varují: ne optimální) | | části |
| „Beat the Market“ Revisited, nezávislá replikace a audit | SSRN 7323419 (2026) | neznámo, 403 | ? | nepřečteno |
| OOS evaluace na SPY | SSRN 7290621 (2026) | neznámo | ? | nepřečteno |
| Pre-registrovaný audit intradenních signálů, 0DTE, ES | Zenodo (2026, Empirical Audit… SPY) | neověřeno, hobby/neprověřený zdroj | ? | jen abstrakt |
| Replikace TradingView (hobby) | CXO Advisory, sekundární | „horší než ve studii, Sharpe nízký, margin cally“ | ? | sekundární |
| APAC ETF 2023; Čína futures 2019; Bitcoin 2021 | OpenAlex | efekt jen v části trhů (Čína, Japonsko), BTC ano | ? | abstrakt |
| Makro zprávy a intradenní moment 2026 (IREF) | OpenAlex | moment silnější při makro oznámeních | ? | abstrakt |

Slábnutí po zveřejnění: nenašel jsem žádné číslo. Náš vlastní post-06/2024 Sharpe 1,12 je jediný údaj.

## Kandidáty na zlepšení (nic netestuji; ke každému nový soud a předreg.)
Pozn.: Variantu A (síla dne) a B (zprávy) už jsme zkusili; C = stop v zisku bez efektu.

**K1. NR4 velikost 1,5x (nebo filtr)**
- Pravidlo: když je včerejší rozsah high-low nejmenší ze 4 posledních dní (NR4), pozice 1,5x, jinak 1x. 1 nový parametr (násobek 1,5; pevně, neladit).
- Zdroj: Zarattini a kol., Tab. 5 (22 vs 12 bp, t 5,1; n 660 z 2620).
- Kdo platí: lidé/dealeři po „stlačeném“ dni podhodnotí následný breakout; „chyba lidí“ = počítat se slábnutím (McLean-Pontiff -58 %).
- Efekt ODHAD: +0,1 až +0,2 Sharpe, ale s A je to dvojí velikost (korelace, nutno kombinovat jedním váhovým pravidlem).
- Riziko přeučení: střední; 1 z 6 vzorů autorů, vybrán výsledkem (N+6). Testovat na IS 2010-18 jako nezávislý vzorek.

**K2. RSI(5) včerejška (proxy gamma): vstup jen/víc když RSI(5) < 50**
- Pravidlo: velikost 1,25x při RSI(5)<50 včera, 0,75x při >=50. Parametr: práh 50 (pevný, ne ladit).
- Zdroj: Zarattini a kol. sekce 4.5 (beta -3,25, p 0,001) + Baltussen a kol. 2021 (hedging, gamma) [jen název].
- Kdo platí: dealeři v negativní gamma nuceně hedgují ve směru trendu (nucený účastník) = nejlepší ekonomický důvod ze všech.
- Efekt ODHAD: malý, +0,05 až +0,15 Sharpe. Gamma proxy je hrubý, slabost: RSI je i funkce síly dne (překryv s A).
- Riziko: nízké–střední (jeden práh); autoři sami říkají, že je to hypotéza, a je z jejich vzorku.

**K3. Náklad-bezpečný měsíční filtr: preferovat VIX při otevření > mediánu (jen velikost 1,25x/0,75x)**
- Pravidlo: velikost podle VIX_open vs. 250denní medián. 1 parametr (lookback 250 fixně).
- Zdroj: Zarattini a kol. sekce 4.1 (Sharpe roste s VIX; ale Q19: bez vztahu u shortů, p 0,91, tedy nekonzistentní) a Gao a kol. 2018 [Z PAMĚTI]. Naše velikost už dělí vol dne, takže zčásti už v modelu.
- Kdo platí: rizikový příplatek, zajišťovatelé platí za pojištění ve stresu.
- Efekt ODHAD: nejistý, může být nulový (viz A: velké pohyby ve vol dnech mají nižší páku). Nejslabší kandidát.
- Riziko: vyšší (režim 2020-2024).

Nedoporučuji: den v týdnu (středa 18 bp, ale t rozdíl vs jiné dny není testován = data mining; autoři sami uvádějí riziko).

## Zahozeno
- Pásmo 90 dní / násobek 1,5: autoři optimum zveřejnili ex post; přidává 2 parametry, náš DSR by klesl.
- ES/další futures jako rozšíření: Q13 uvádí průměr 0,60 na instrument, ale to je audit pro N, ne zlepšení S14 (ES jako druhý trh stále hodnotné, samostatný test S14b).
- Zenodo audit, TradingView: neověřitelné zdroje.
- Krypto 24h varianty: jiná mikrostruktura, BTC náklady 5,5 bp/stranu.

## Otevřené otázky
1. Obsah SSRN 7323419 a 7290621: co zjistily o slábnutí? Stáhnout z autora/ResearchGate nelze přes SSRN (403); zkusit jméno v Google Scholar/arXiv.
2. Přesné bp/obchod Gao a kol. 2018 a Baltussen 2021: ověřit z NBER/webu autora.
3. Naše S14 už používá VWAP-stop; kontrola, že jde o max(pásmo, VWAP) dle Tab. 2 (ne jen pásmo).
4. Holdout 12/2025-11/2026 zůstává zamčený.

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/Gamma a dealeři|Gamma a dealeři]] · [[Mapa/Pojmy/SP500|SP500]] · [[Mapa/Pojmy/VWAP|VWAP]]
- **Zmiňuje ji:** [[knihovna/vyzkum/2026-12-21-s14-souhrn|Jak zlepšit S14 – souhrn rešerše (21. 12. 2026)]]
<!-- /souvisi -->
