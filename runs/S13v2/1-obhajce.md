# S13 v2 – Obhájce (poctivá obhajoba + návrh testu) · 19. 12. 2026
Nová čísla = moje krátká diagnostika na známých ES 1h datech < 2025-12-01 (jednotková váha S13, bp/den, hrubě, nic nezapsáno) → označeno [D].

## 1. Nejsilnější argument
S13 v1 NEBYLA replikace nálezu, který ji vyvolal: nález byl NQ 9:30–16:00, náklad 2 bp, celé okno (docs/test-s12.md, tab. den vs. noc: seance čistě 0,60),
v1 testovala ES 10:00–16:00 (docs/strategie-s13-prereg.md) a první půlhodina otevření chybí. Přesto studie má mechanismus (penze/TDF
rebalancují mechanicky, w33554 s. 26) a hrubý efekt jsme na našich datech replikovali (S12 hrubě 0,89, docs/test-s12.md).
Test „jedna varianta, jeden trh, 1/7“ nevyvrací mechanismus, jen jedno provedení. Rozumný druhý pokus s malou mřížkou a poctivým
korigováním stojí pár sekund výpočtu a 0 Kč; chybu 1. druhu hlídá PBO/DSR + zamčený holdout.

## 2. Argumenty (tvrzení | číslo | zdroj)
- Efekt existuje hrubě | S12 hrubý Sharpe 0,89 (replikace studie 1,11 bez nákladů) | docs/test-s12.md; kartička NBER s. 37–39
- Nezávisí na pár krizích | bez top 5 měsíců 0,70–0,75; kladný Sharpe 15 z 16 let | docs/test-s12.md (kontroly Gemini)
- Seance nese většinu | NQ: 80 % zisku v seanci; 2020–25 hrubě 0,82 vs. noc −0,01 | docs/test-s12.md (explorativní, NQ viděné)
- Provedení v seanci jde na FTMO Futures (noc zakázána), swap odpadá | S12 CFD čistě 0,15 hlavně kvůli swapu 3,7 bp/den | docs/ftmo-futures-pravidla.md, test-s12.md
- v1 se neliší jen trhem: ES hodiny 9 (9:00–10:00 ET, vč. otevření) vs. 10–15 [D] | +0,31 bp/den (Sharpe 0,43) vs. součet 10–15 = +1,12 bp/den; v1 první hodinu vynechala | scripts/test_s13_seance.py (hr 10–15)
- Pozdní zlepšení | v1 od 03/2023 čistě 0,83 | vysledky/s13_souhrn.json (sharpe_po_03_2023)
- Hodinový profil je šum, ne jasný vzor [D] | hodiny 0–23 mezi −0,23 a +0,32 bp, bez jasné seance vs. noci → NEobhajuji „seance je speciální“, jen „efekt se netestoval na stejném okně“
- Dobře navržená pojistka | v1 kritéria 3 (obrácený signál −0,73) splněno → signál není pouhé beta | s13_souhrn.json

## 3. Navržený design testu (S13 v2, PŘED během zamknout jako prereg + soud)
Ladit nejvýše 3 věci, každá s ekonomickým důvodem; ostatní z w33554 beze změny (δ 0–2,5 %, 60/40, vol cíl 10 %, strop 3×):
 A) Okno vstupu: {10:00 ET (v1), 9:00 hodinová svíčka (obsahuje otevření 9:30)}; výstup vždy close 15:00 svíčky (FTMO liquidace 16:10). Důvod: fondy MOC/open flow.
 B) Podmnožina signálu: {plný S12, Calendar+den 1 (poslední 5 dní + 1. den), jen Threshold}. Důvod: studie sama (Cal 0,89 hrubě vs. Thr 0,14, test-s12.md) a mnohem méně obchodních dní = méně nákladů.
 C) Filtr režimu: {žádný, realizovaná vol ES 20 d nad mediánem známým k t−1}. Důvod: tab. 6 panel C studie, nízké tření 3,9 % vs. 16,5 % p.a.
Mřížka 2×3×2 = 12 konfigurací (+ 1 = v1, už provedena). Žádná další (δ, vol cíl, strop, hodiny výstupu) se nesmí ladit.
Trhy: ES jako hlavní (MES stejná řada). NQ jen kontrola (viděné; NQ 1m máme, ale NIKDY jako důkaz). YM/RTY nemáme v datech → nekupovat (0 Kč; ODHAD placené Databento) → mimo.
Walk-forward: rolling IS 60 měsíců → OOS 12 měsíců, krok 12 (OOS roky 2015–2025, ≈ 11 ročních bloků), volba = nejlepší IS čistý Sharpe, spojená OOS řada, náklad 1,6 bp (ODHAD) a zátěž 2×.
PBO/CSCV: matice denních čistých výnosů 12 konfigurací × celé období, S = 16 bloků, 12 870 kombinací, PBO ≤ 0,30 (Bailey–López de Prado).
DSR: N pokusů = 12 + v1 + S12 + diagnostika oken NQ ≈ 16 (ODHAD, rozumí se doplnit poctivě; efektivní N menší kvůli korelaci konfigurací).
Provedení: FTMO Futures (MES/ES, intraday) jako hlavní; CFD US500 jen kontrolně (spread 0,9 bp ODHAD, swap odpadá při zavření před rolováním dne; ověřit v MT5 Free Trial).
Kritéria (všechna): (1) WF OOS čistý Sharpe ≥ 0,5 a 2020–11/2025 ≥ 0,3 (při 15 letech SE Sharpe ≈ 0,26 → Sharpe 0,5 ≈ t 1,9; 0,4 z v1 je statisticky neprůkazné);
(2) PBO ≤ 0,30; (3) DSR(N≈16) ≥ 0,5; (4) alfa nad long-only t ≥ 2; (5) obrácený signál < 0, posun o 5 dní < ½, zpoždění > 0;
(6) 2× náklady > 0,2; bez nejlepšího měsíce ≥ 0,3; (7) FTMO MC jako v1 ≥ nula + 10 p. b.; (8) vítězná konfigurace stejná (nebo sousední) ve ≥ 7 z 11 IS oken.
Holdout 12/2025–11/2026: jen jedna zmrazená konfigurace, jen při splnění 1–8, jednorázově.

## 4. Co uznávám
- v1 čistě 0,16, alfa t 0,56, zpoždění −0,39, 2× náklady −0,13, FTMO MC 16,4 % vs. 13,7 % (s13_souhrn.json): jasně nepodpořeno.
- Hrubý výnos S12 je 4,4 bp/den při nákladu 3,7 bp; na futures chybí jen swap, ale seance zkracuje expozici (test-s12.md). Break-even malý.
- Nález NQ 0,60 je po prohlédnutí dat (N+1) a NQ není dnes důkaz; ES hodiny 9–15 se v mřížce prolínají se známými daty → žádný „čistý“ OOS před holdoutem.
- Hodinový profil [D] je bez struktury; vítěz mřížky může být šum. Všechna data 2010–2025 jsou už viděná (v1, S12), takže WF/PBO jen vyřadí, nepotvrdí.
- Studie sama: 1961–97 efekt nula (kartička, tab. 4); po 2015 nemá tabulku; low-friction polovina vydělá málo.
- ES 1h nemá minutové rozlišení: přesný vstup 9:30 nelze, jen svíčka 9:00–10:00.

## 5. Co by mě přesvědčilo, že je to špatné
- PBO > 0,5 nebo WF OOS Sharpe < 0,3, nebo nejlepší konfigurace se mění každé okno (kritérium 8 selže).
- Žádná z 12 konfigurací nemá čistý Sharpe > 0,3 už v IS 2010–19, nebo v WF se OOS Sharpe po 2020 blíží 0.
- Zisk zmizí při zpoždění / posunu 5 dní / 2× nákladech, nebo je >50 % zisku z jednoho roku.
- Hrubý Sharpe vítěze < 0,5 (pod ním náklady 1,6 bp/den vždy sní zisk).
- Rozdíl ES vs. NQ zůstane nevysvětlený (např. NQ okno 10:00–16:00 také ~0,2 = nález byl jen první půlhodina/náhoda).
Doporučení: testovat (levné, vše na zamčených datech), ale počítat s ~25 % šancí na projití (ODHAD) a předem připravit závěr „převažování uzavřeno“.

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/S13v2|S13v2]]
- **Témata:** [[Mapa/Pojmy/SP500|SP500]] · [[Mapa/Pojmy/Přeučení|Přeučení]] · [[Mapa/Pojmy/Holdout|Holdout]]
- **Stejný soud:** [[runs/S13v2/1-zalobce|S13v2: 1-zalobce]] · [[runs/S13v2/2-obhajce|S13v2: 2-obhajce]] · [[runs/S13v2/2-zalobce|S13v2: 2-zalobce]] · [[runs/S13v2/podklady|S13v2: podklady]] · [[runs/S13v2/verdikt|S13v2: verdikt]]
- **Zmiňuje:** [[docs/test-s12|S12 výsledek (18. 12. 2026): převažování 60/40 na US500 CFD –…]] · [[docs/strategie-s13-prereg|S13 předregistrace (ZAMČENO 18. 12. 2026, bez soudu – Duy: šetřit…]] · [[docs/ftmo-futures-pravidla|FTMO Futures: pravidla důležitá pro S12 (ověřeno 18. 12. 2026,…]]
<!-- /souvisi -->
