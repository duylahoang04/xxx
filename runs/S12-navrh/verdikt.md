# S12 – Verdikt Soudce (návrh předregistrace, před testem) – 18. 12. 2026

**Verdikt: `upravit a pak testovat`** · jistota 75 %

Nápad má poctivý základ (parametry ze studie, nic neladěno, Threshold drží znaménko ve všech obdobích), ale předregistrace
v současné podobě „projde“ i při nulovém efektu: rozhodující kritéria stojí na číslech, která už známe, holdout není fyzicky
zamčený a swap i páka nemají ověřený zdroj. Jako samostatná strategie je pod laťkou projektu (Sharpe ~1,0 po nákladech):
známé 0,93 (jen ES) je ještě **před** CFD swapem.

## Body sporu
| Bod | Vítěz | Ověřené číslo | Soubor |
|---|---|---|---|
| Parametry ze studie, neladěné | Obhájce | „Parametry přesně podle studie … nic neladěno“ | R ř. 5; P ř. 16 |
| Kritérium 2 je už splněné (není test) | Žalobce | OOS-B jen ES Sharpe 0,50 > 0 | R ř. 22; P ř. 39 |
| „Po zveřejnění“ je špatně označené | Žalobce | studie 3/2025 (rev. 1/2026), data studie do 17. 3. 2023 | K ř. 2, 7; P ř. 35 |
| Holdout je zamčený | **Žalobce** | soubor má ES/ZN **2010-06-07..2026-12-17** (8 575 ř.), P ř. 13 tvrdí 2025-11-28 – nepravda; zámek je jen filtr v kódu | S ř. 9; ověřeno čtením parquetu |
| Calendar složka po 2020 mrtvá | obě strany shodně | Cal×wk4 2020–25 −0,02 (t −0,2), po 3/2023 +0,011 (t 0,1) | R ř. 13–14 |
| Swap sedí s dřívějším odhadem | Žalobce | −1,59 USD/noc ÷ ~6 000 (ODHAD ceny) ≈ 9,7 %/rok long vs. „~2,5 %/rok“ | P ř. 26; R ř. 29 |
| Páka 1:15 má zdroj | Žalobce | ve FTMO souboru páka není; jinde „Swing 1:30“ (starší) | F ř. 1–18; docs/nasdaq-prop-a-data.md ř. 8 |
| 1. den měsíce přepíše celou váhu | Žalobce | `w[t-1] = np.sign(cal[t-5])` → plná ±1, ~4,6 % dní | S ř. 49 (můj výpočet ze skriptu) |
| Korelace +0,06 platí pro jen-ES | Žalobce | +0,06 je spočtena pro ES−ZN, ne jen ES | S ř. 63–66 |
| Citace obhájce | Žalobce | obhájce cituje R ř. 120–141 a K ř. 72–101; R má 30 a K 62 řádků (čísla sama sedí) | R, K |
| 2008 není ve vzorku | Obhájce (poctivě) | data od 2010-06, filtr 2008–09 prázdný | S ř. 64 |
| DSR N = 126 má zdroj | Žalobce | N i vzorec ODHAD, pokusy ~4 (R) a ~15 (Q) nesečteny | P ř. 47; R ř. 27 |
| Klidné období nese málo | Žalobce (logika, ne číslo z našich dat) | VIX pod mediánem 3,9 % vs 16,5 % p.a. | K ř. 32 |

Doplňující fakt ze skriptu (můj výpočet, jen ES, bez škálování): vol 6,2 %/rok, průměrná long váha 0,082, short 0,187
→ strategie je v průměru čistě short. Swap ODHAD při páce ~1,6 (10 % / 6,2 %): long ≈ 1,3 %/rok + short ≈ 0,2 %/rok.

## Rozhodnutí sporných otázek
- **Poctivé OOS:** pro nás jsou všechna data 2010-06..2025-11 **známá** (replikace je viděla). Hranice 3/2023 je jen „konec
  vzorku studie“, ne zveřejnění; autoři navíc v revizi 1/2026 tvrdí, že s daty do 2025 je efekt „silnější“ (K ř. 30, bez čísel).
  Opravdu po zveřejnění je jen 3/2025–11/2025 (~9 měsíců). Kritéria na známých datech tedy jen **vyřadí** špatné provedení
  (náklady, zpoždění, FTMO limity), **nedokazují** výhodu. Důkaz = holdout + papírové sledování.
- **Holdout 12/2025–11/2026:** ponechat zamčený, ale fyzicky oddělit. 12 měsíců má SE Sharpe ≈ 1,0 (ODHAD, √(1/1 rok)) →
  potvrdit nemůže, může jen vyvrátit. Proto jasné pravidlo „vyvráceno / nevyvráceno“ a poté papír.
- **Calendar:** ponechat v hlavní variantě přesně podle studie. Vyhodit ho teď by bylo ladění na viděných datech 2020–25.
  Threshold-only jen jako předem daná sekundární kontrola s prahem; přechod na ni = nový pokus.
- **Swap:** jako roční % z nominálu, long a short zvlášť, na pákovaný nominál, kalendářní noci, trojitý den podle MT5;
  hlavní = vyšší z obou známých odhadů, zátěž 2×.

## Povinné úpravy předregistrace (bez nich nepouštět do testu)
1. **Zámek holdoutu:** vyříznout 2025-12-01..2026-12-17 do samostatného souboru, hlavní soubor oříznout na ≤ 2025-11-28,
   do P zapsat počet řádků a SHA-256 obou souborů. Opravit P ř. 13–14.
2. **Názvy období:** „známá data“ 2010-06..2025-11; OOS-B přejmenovat na „po konci vzorku studie“ (2023-03-18..2025-11);
   období 2025-03..2025-11 („po zveřejnění“) vykazovat zvlášť.
3. **Kritérium 2 nahradit:** OOS-B čistý Sharpe ≥ 0,4 **a** dolní mez 90% intervalu (blokový bootstrap 20 dní, 10 000×) ≥ −0,3;
   2020–11/2025 čistý Sharpe ≥ 0,5 ponechat.
4. **Holdout pravidlo:** otevřít jednou po splnění všech kritérií; projde jen při čistém Sharpe ≥ 0 a bez porušení 3 % denní
   a 10 % max. ztráty v simulaci při cílové vol. Jinak `zamítnout`. Projde-li → „nevyvráceno“ a následuje papírové
   sledování ≥ 63 obchodních dní s čistým průměrem > 0 před nákupem FTMO.
5. **Calendar a 1. den:** do P ř. 19–20 výslovně napsat, že 1. den měsíce nahrazuje celou váhu (plná ±1, S ř. 49).
   Předem spočítat rozklad Threshold / Calendar / den +1; pokud Threshold-only za 2020–11/2025 čistý Sharpe < 0,3 → `zamítnout`.
   Varianta jen Threshold = nový pokus (N + 1, vlastní holdout).
6. **Swap:** v MT5 Free Trial ověřit typ swapu, velikost kontraktu a trojitý den US500.cash (datum, snímek). Model:
   swap_USD ÷ cena US500 v daný den × noci × páka × |pozice| podle strany. Do P zapsat oba odhady (9,7 % ODHAD vs 2,5 % z R ř. 29)
   a použít vyšší; vykázat swap v %/rok. Zátěž 2× ponechat.
7. **Páka:** strop páky jen z oficiálního zdroje FTMO s datem (MT5/FAQ); bez něj test neběží. Vypsat rozdělení páky
   (medián, 95. percentil, % dní u stropu) a čistý výnos podle kvartilů 60denní vol / VIX.
8. **FTMO MC (krit. 7) se srážkou:** spustit i s průměrným denním výnosem z OOS-B (místo celého období); +10 p. b. nad nulovou
   výhodou v okně 252 dní musí platit i tam.
9. **Data a čas:** definovat denní bar (settlement vs. 24h close, čas v CET vůči půlnočnímu resetu FTMO), rolování ES/ZN
   a svátky jen jednoho trhu; spočítat korelaci čistých výnosů **jen ES** s ES.
10. **DSR:** N z tabulky skutečných pokusů projektu (S1–S12, 15 z NQ kontrol, ~4 z replikace) se zdrojem každého; dokud
    tabulka chybí, kritérium 8 = nesplněno.

## Pro Duye (bez žargonu)
Nápad je zajímavý a je převzatý ze studie bez úprav, ale všechna čísla, která máme, jsme už viděli, takže samy o sobě nic nedokazují.
Než ho začneme testovat, musíme schovat poslední rok dat tak, aby se na něj nikdo nemohl podívat, a zjistit v MT5 skutečný poplatek
za držení přes noc a páku. Teprve pak se ukáže, jestli vydrží na datech, která nikdo neviděl, a následně na papíře.

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/S12|S12]]
- **Témata:** [[Mapa/Pojmy/SP500|SP500]] · [[Mapa/Pojmy/Holdout|Holdout]] · [[Mapa/Pojmy/Swap a držení přes noc|Swap a držení přes noc]]
- **Stejný soud:** [[runs/S12-navrh/1-obhajce|S12-navrh: 1-obhajce]] · [[runs/S12-navrh/1-zalobce|S12-navrh: 1-zalobce]] · [[runs/S12-navrh/podklady|S12-navrh: podklady]]
- **Zmiňuje:** [[docs/nasdaq-prop-a-data|Nasdaq: prop firmy a data (rešerše 2026-12-17)]]
<!-- /souvisi -->
