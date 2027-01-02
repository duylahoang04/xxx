# S13 v2 – Verdikt soudce · 19. 12. 2026
Podklady: podklady.md, 1-/2-obhajce.md, 1-/2-zalobce.md, docs/strategie-s13-prereg.md, docs/test-s13.md, vysledky/s13_souhrn.json,
scripts/test_s13_seance.py, docs/ftmo-futures-pravidla.md. [S] = můj ověřovací výpočet (kód v1 beze změny, ES 1h < 2025-12-01 NY, holdout nečten).

## 0. Ověření sporných čísel [S]
| Spor | Tvrdil | Ověřeno [S] | Závěr |
|---|---|---|---|
| Hrubý Sharpe v1, bp/den, náklad | Žalobce 0,44; 2,0 bp; 1,29 bp | 0,445; 2,00 bp; 1,29 bp (|N| 0,80); 2010–19 0,50, 2020+ 0,37 | Žalobce PRAVDA: náklad sní 65 % hrubého |
| ES hodina 9 (jedn. váha) | Obhájce +0,31 bp, SR 0,43; Žalobce +0,44, t 0,87 | +0,30 bp, SR 0,41, t 1,63 | Obhájce PRAVDA; t < 2 = neprůkazné |
| „Nejlepší hodina 11:00 t 2,2“ | Žalobce | 11:00 = +0,13 bp, t 0,76; nejlepší 12:00 +0,32, t 2,09 | Žalobcovo číslo NEreprodukováno (jiná definice kontraktu); pointa „nejlepší z 24 ≈ šum“ platí |
| Součet 10–15 | Obhájce 1,12 bp | 1,12 bp | PRAVDA |
| Korelace ES–NQ v seanci | oba ODHAD ~0,9 | 0,94 (10–16 ET, denně) | NQ NENÍ nezávislé potvrzení |
| Laťka náhody DSR | Žalobce 0,66 (N 127, 15 let) | SR0 = 0,68 (N 141, 3 795 d); 0,89 (N 141, OOS 2017–11/2025, 2 230 d) | vzorec z scripts/test_s12_prevazovani.py |
Přiznávám kontaminaci: jako soudce jsem viděl hrubé okno 9–15 (jedn. váha) SR 0,71 vs. 10–15 SR 0,60. Proto výběr okna jen kotveným WF.

## 1. Verdikt: test S13 v2 POVOLEN – úzký, jednorázový, zamčený. Jistota, že je to správný postup: ~70 %.
Proč ano: signál má hrubě kladný směr v obou obdobích a obrácený signál je záporný (−0,73); test stojí 0 Kč a sekundy; jasné uzavření má hodnotu.
Proč úzký: obě strany uznaly, že 2010–11/2025 je viděné, ES a NQ jsou skoro totéž (0,94) a hlavní páka je náklad, ne okno.
Podmnožiny signálu (B) a filtr režimu (C) zamítnuty – vznikly po pohledu na výnosy (Obhájce je sám stáhl).
Očekávání předem (ODHAD): šance projít všechna kritéria ≤ 5–10 %; DSR s N 141 chce čistý OOS Sharpe ≈ 0,9. Výchozí závěr: „převažování uzavřeno“.

## 2. ZÁVAZNÝ design (zamknout v docs/strategie-s13v2-prereg.md + sha256 skriptu PŘED během)
Signál, váha z UTC close t−1, vol cíl 10 % (60 d), strop 3×, vynechání dní s rolováním v okně: přesně jako v1. Nic jiného se neladí.
| # | Trh | Vstup (open svíčky) | Výstup (close svíčky) | Okno ET | Role |
|---|---|---|---|---|---|
| E1 | ES | 10:00 | 15:00 | 10:00–16:00 (= v1) | výběr |
| E2 | ES | 9:00 | 15:00 | 9:00–16:00 (vč. otevření 9:30) | výběr |
| E3 | ES | 10:00 | 14:00 | 10:00–15:00 (bez závěrečné aukce) | výběr |
| E4 | ES | 9:00 | 14:00 | 9:00–15:00 | výběr |
| N1–N4 | NQ (1m → celé hodiny) | stejně jako E1–E4 | | | jen potvrzení, nikdy výběr |
Svíčka 16:00 zakázána (FTMO likviduje 16:10 ET). Vstup večer t−1 zakázán (FTMO: „overnight exposure“ – i když spadá do obchodního dne).
- **Výběr (IS):** 2010-06..2016-12, kritérium = čistý Sharpe. **Kotvený WF:** OOS roky 2017, 2018, …, 2025 (do 11/2025); pro rok Y vyber
  nejlepší z E1–E4 podle čistého Sharpe na 2010-06..(Y−1)-12, drž celý rok Y. Spojená OOS řada = hlavní výsledek. Na NQ se použije stejná sekvence oken.
- **Náklad za den (vstup+výstup) × |N|:** ES 1,6 bp (ODHAD, docs/strategie-s13-prereg.md), NQ 2,0 bp (ODHAD, docs/test-s12.md, docs/rychle-kontroly-nq.md).
  Stres 2×: ES 3,2 bp, NQ 4,0 bp. Před zamčením zapsat poplatek FTMO Futures z ftmo.com (zdarma) + 1 tick skluz; náklad se smí jen ZVÝŠIT, nikdy snížit.
- **PBO/CSCV:** matice denních čistých výnosů E1–E4, 2010-06..2025-11, S = 16 bloků (12 870 kombinací).
- **DSR:** vzorec jako S12 (scripts/test_s12_prevazovani.py), N = 141 (127 + v1 + NQ diagnostika ≈ 133, + 8 nových; horní mez, nezmenšovat).
- **Efektivní N (jen hlásit):** N_eff = ρ̄ + (1 − ρ̄)·8, ρ̄ = průměrná párová korelace denních čistých výnosů E1–E4, N1–N4. Do tabulky N projektu zapsat +8.
- **Kritéria (VŠECHNA, na spojené WF OOS řadě ES, pokud není řečeno jinak):**
  K0 brána před WF: nejlepší z E1–E4 v IS 2010-06..2016-12 hrubý Sharpe ≥ 0,5 a čistý ≥ 0,3. Jinak WF nespouštět → konec.
  K1 čistý OOS WF Sharpe ≥ 0,5; 2017–2019 > 0 a 2020-01..2025-11 ≥ 0,3.
  K2 alfa nad long-only ES ve stejném okně a velikosti (jako v1) t ≥ 2,0.
  K3 PBO ≤ 0,30. K4 DSR(N 141) ≥ 0,5 (= „nezamítnuto“, ne „prokázáno“); hlásit i DSR s N_eff.
  K5 obrácený signál < 0; posun o 5 dní < ½ hlavního; zpoždění (váha z t−2) > 0.
  K6 2× náklady ≥ 0,3; bez nejlepšího měsíce ≥ 0,4; žádný kalendářní rok < −6 %.
  K7 FTMO Futures Growth 100k MC (jako v1: cíl 6 %, EOD trailing 3 %, konzistence 40 %, 252 d, blok 20, 20 000 cest) ≥ nulová výhoda + 10 p. b.
  K8 NQ se stejnou sekvencí oken, náklad 2 bp: čistý Sharpe ≥ 0,3 (nutné, ne dostačující – korelace 0,94).
  K9 stabilita: WF vybere stejné okno v ≥ 6 z 9 let.
- **Explorativní (mimo kritéria, nesmí měnit výběr ani vstoupit do v3):** NQ vstup 9:30 (1m), jednotková váha místo vol cíle,
  podmnožiny Cal/Thr, filtr režimu, CFD US500, vstup večer t−1. Každý řádek označit EXPLORATIVNÍ.
- **Stop pravidlo:** selže kterékoli K0–K9 → S13 UZAVŘENA. Žádná v3, žádné „ještě jedno okno/náklad/trh“, holdout se neotevírá.
  Zapsat do journal/chyby.md, docs/POSTUP.md a tabulky N. Prahy se po výsledku nemění (porušení = výsledek neplatný).
- **Holdout 12/2025–11/2026:** jen když projde K0–K9; jednorázově, jedna zmrazená konfigurace (okno, které WF zvolí na datech do 11/2025),
  až po potvrzení Duyem. Předem dané: čistý Sharpe > 0 a žádný FTMO pád (EOD DD 3 %). Projití = jen povolení papírového sledování, ne nákup.

## 3. Povinné změny proti v1
1. 4 okna ES s ekonomickým důvodem místo 1 a výběr jen kotveným WF (v1 neměla výběr ani WF).
2. Brána K0 (hrubý IS ≥ 0,5) – při v1 hrubém 0,44 by test skončil dřív.
3. Laťka čistého Sharpe 0,5 místo 0,4; 2× náklady 0,3 místo 0,2; bez nejl. měsíce 0,4 místo 0,3; nové kritérium „rok < −6 %“.
4. Nově PBO/CSCV, DSR s N 141, měření N_eff, zápis +8 do tabulky N.
5. Náklad: zapsaný zdroj, poplatek FTMO před během, smí jen růst; NQ vlastní náklad 2 bp.
6. NQ povinné potvrzení (K8) místo „jen pro informaci“; stabilita volby (K9).
7. Výslovný zákaz svíčky 16:00 a vstupu večer t−1 (FTMO Futures).
8. Nový skript scripts/test_s13v2.py (v1 a vysledky/s13_souhrn.json se nepřepisují); filtr index < 2025-12-01 po převodu na NY; prereg + hash před během.
9. Výsledek WF hlásit po obdobích 2017–19 / 2020–25; „od 03/2023“ se nepoužívá.

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/S13v2|S13v2]]
- **Témata:** [[Mapa/Pojmy/SP500|SP500]] · [[Mapa/Pojmy/Nasdaq|Nasdaq]] · [[Mapa/Pojmy/Deflated Sharpe|Deflated Sharpe]]
- **Stejný soud:** [[runs/S13v2/1-obhajce|S13v2: 1-obhajce]] · [[runs/S13v2/1-zalobce|S13v2: 1-zalobce]] · [[runs/S13v2/2-obhajce|S13v2: 2-obhajce]] · [[runs/S13v2/2-zalobce|S13v2: 2-zalobce]]
- **Zmiňuje:** [[runs/S13v2/podklady|S13v2: podklady]] · [[docs/strategie-s13-prereg|S13 předregistrace (ZAMČENO 18. 12. 2026, bez soudu – Duy: šetřit…]] · [[docs/test-s13|S13 výsledek (18. 12. 2026): převažování jen během seance na ES –…]] · [[docs/ftmo-futures-pravidla|FTMO Futures: pravidla důležitá pro S12 (ověřeno 18. 12. 2026,…]] · [[docs/strategie-s13v2-prereg|S13 v2 – předregistrace (ZAMČENO 19. 12. 2026 před během)]] · [[docs/test-s12|S12 výsledek (18. 12. 2026): převažování 60/40 na US500 CFD –…]] · [[docs/rychle-kontroly-nq|4 hrubé kontroly na NQ (18. 12. 2026)]] · [[journal/chyby|Deník chyb]]
<!-- /souvisi -->
