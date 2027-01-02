# S12 – 1. kolo: Obhájce (návrh předregistrace, před testem)

## 1. Nejsilnější argument
Jediný signál projektu, který replikuje publikovaný efekt s předem danými parametry (nové pokusy ~4) a dává čistý Sharpe 0,93 (jen ES) na 15 letech při korelaci s ES +0,06 – a předregistrace už je zpřísněná proti známým číslům (docs/replikace-nber-prevazovani.md ř. 136, 138, 141; docs/strategie-s12-prereg.md ř. 5).

## 2. Argumenty (tvrzení | číslo | zdroj)
| Tvrzení | Číslo | Zdroj |
|---|---|---|
| Efekt je v publikaci silný a hypotéza předem daná | Thr. −0,414 (t≈3,6), Cal×wk4 −0,303 (t≈3,7) | karta ř. 72 |
| Strategie ve studii | 10,2 % p.a., vol 9,17 %, Sharpe 1,11 hrubě | karta ř. 77 |
| Naše replikace ES−ZN čistě, 2010–11/2025 | Sharpe 0,99 (6,9 %/rok) | replikace ř. 135 |
| Totéž jen ES (obchodovatelné u FTMO) | 0,93 celé; 1,15 (2010–19); 0,68 (2020–25) | replikace ř. 136 |
| Threshold složka drží znaménko ve všech obdobích | −0,326 / −0,435 / −0,13 / −0,58 | replikace ř. 125–128 |
| Nezávislost na trhu | korelace s ES +0,06 | replikace ř. 138 |
| Mechanismus = nucená poptávka, ne informace | cena ~8 bp/rok, 16 mld. USD | karta ř. 93 |
| Efekt vznikl až po růstu TDF; 1961–97 nula, tedy konzistentní s příčinou | −0,016 / −0,028 vs −0,37 / −0,26 | karta ř. 82 |
| Tail je přínos pro FTMO (šikmost kladná) | šikmost 5,23 | karta ř. 77 |
| Kritéria jsou přísnější než známé výsledky (ne laděná na ně) | Sharpe ≥0,7 celé, ≥0,5 za 2020–25, 2× náklady ≥0,5 | prereg ř. 38–41 |
| Zámek: OOS-B po zveřejnění rozhoduje; holdout od 12/2025 zamčený, otevře se jednou | 2023-03-18..2025-11 | prereg ř. 35, 49 |
| Zbytečně nekonzervativní není ani náklad: zátěž 2× spread i swap + zpoždění 1 den | kritéria 3, 4 | prereg ř. 24, 28, 40–41 |
| Falešný test ve studii prošel (Russell Value/Growth bez efektu) | tab. 5 | karta ř. 86 |
| Dřívější selhání NQ proxy nevyvrací S12: proxy neměla dluhopis ani Threshold | shoda „ČÁSTEČNÁ“ | karta ř. 100–101; rychle-kontroly ř. 94–96 |
| FTMO pravidla jsou v MC zachycena správně | 3 % denní z půlnočního zůstatku, 10 % statická, 10 %/6 %, 4 dny, bez časového limitu | ftmo-pravidla ř. 71–76 |

## 3. Co uznávám
- Po zveřejnění slábne: ES−ZN 0,43, jen ES 0,50 na 2,7 roku, SE Sharpe ±0,6 → statisticky neprůkazné (replikace ř. 135–136, 141). Kritérium 2 „OOS-B Sharpe > 0“ je proto slabá laťka: proti nule SE ±0,6 projde i náhoda. Totéž kritérium 2 (≥0,5 za 2020–25) se překrývá s OOS-A, který je ještě ve vzorku studie (prereg ř. 35).
- Calendar složka po 2020 mizí: +0,011 (t 0,1) po zveřejnění, −0,02 (t −0,2) za 2020–25 (replikace ř. 127–128). Zbývá jen Threshold, který je zčásti krátkodobý návrat (replikace ř. 142, karta ř. 98).
- Klidné období nese málo: půlka s VIX pod mediánem 3,9 % p.a. vs 16,5 % (karta ř. 84). Kritérium 9 (ztráta roku ≤6 % při vol 10 %) ve spojení s cílem 10 % v klidu může vyjít jako „nezisková“, ne jako ztráta.
- Náklady jsou ODHAD: 1 bp/noha v replikaci (script ř. 6), spread 0,6 b ≈ 0,9 bp, swap −1,59/−0,13 USD (prereg ř. 25–27). Studie nákladové číslo neuvádí (karta ř. 90). Swap long/short je asymetrický (−159,18 vs −12,85 points) a v MC se musí použít obě strany zvlášť.
- Hlavní provedení vstupuje na close téhož dne (prereg ř. 23); odchylku „ODHAD malá“ nemáme změřenou – kritérium 3 to jen zčásti kryje.
- Replikace už vzorek viděla (Sharpe 0,93–0,99), takže IS/OOS-A nejsou čisté; čisté je jen OOS-B + holdout (prereg ř. 5).
- Efekt závisí na GFC/COVID; bez nich ve studii Sharpe 0,90 (karta ř. 83), u nás bez 3/2020 0,95 (replikace ř. 138) – bez 2008 jsme nezkoušeli (data začínají 2010-06, tedy 2008 v našem vzorku není; script ř. 64 filtr 2008–09 je prázdný).
- Kritérium 8: N=126 i vzorec rozptylu jsou ODHAD (prereg ř. 47) – DSR nelze brát tvrdě.

## 4. Co by mě přesvědčilo, že nápad je špatný (měřitelné)
1. OOS-B čistý Sharpe < 0 NEBO čistý průměr ≤ 0 (jak už je v prereg ř. 39); navrhuji přidat: dolní mez 80% intervalu (bootstrap bloky 20 dní) OOS-B ≥ −0,5, jinak „neprůkazné“, ne „prošlo“.
2. Čistý Sharpe celé období < 0,7 po CFD nákladech (swap + spread) – tj. pokles z 0,93 o víc než 0,23 na samých nákladech.
3. Sharpe při zpoždění o 1 den ≤ 0,3 (kritérium 3) – znamenalo by, že efekt žije v intradenní okně, které nepoznáme.
4. Break-even náklad < 2× odhadu (kritérium 4) nebo hrubý výnos na aktivní den < 3× náklad (kritérium 5).
5. Permutační p ≥ 0,05 (kritérium 6) – navrhuji navíc permutovat i bloky podle týdne měsíce, aby se zachovala kalendářní struktura (jinak test měří spíš tail než signál).
6. Šance projít FTMO 2-Step v okně 252 dní jen < +10 p. b. oproti nulové výhodě (kritérium 7).
7. Threshold-only (bez Calendar) čistý Sharpe za 2020–25 < 0,3 – to je diagnostika k doplnění, protože Calendar je mrtvý a nesmí se maskovat průměrem (nyní je v „Jen diagnostika“, prereg ř. 52, ale bez prahu).

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/S12|S12]]
- **Témata:** [[Mapa/Pojmy/SP500|SP500]] · [[Mapa/Pojmy/Swap a držení přes noc|Swap a držení přes noc]] · [[Mapa/Pojmy/Holdout|Holdout]]
- **Stejný soud:** [[runs/S12-navrh/1-zalobce|S12-navrh: 1-zalobce]] · [[runs/S12-navrh/podklady|S12-navrh: podklady]] · [[runs/S12-navrh/verdikt|S12-navrh: verdikt]]
- **Zmiňuje:** [[docs/replikace-nber-prevazovani|Replikace NBER w33554 (převažování 60/40) na ES + ZN – 18. 12. 2026]] · [[docs/strategie-s12-prereg|S12 předregistrace (ZAMČENO po soudu 18. 12. 2026): převažování…]]
<!-- /souvisi -->
