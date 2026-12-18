# S12 předregistrace (ZAMČENO po soudu 18. 12. 2026): převažování 60/40 fondů, obchod jen US500

Zdroj: Harvey, Mazzoleni, Melone 2025, NBER w33554 (karta `knihovna/karticky/nber-w33554-prevazovani.md`).
Soud nad návrhem: `runs/S12-navrh/` (verdikt „upravit a pak testovat“, 75 %; úpravy 1–10 níže zapracovány, značeno [Ú1]…).
Předběžná replikace (už viděná čísla!): `docs/replikace-nber-prevazovani.md`.

## Co tento test umí a neumí [Ú2]
Všechna data 2010-06..2025-11 jsou pro nás **známá** (replikace je viděla). Konec dat studie je 3/2023, zveřejnění 3/2025.
Test na známých datech umí jen **vyřadit** špatné provedení (náklady, swap, zpoždění, FTMO). Výhodu potvrdí až holdout a papírové sledování.

## Data [Ú1, Ú9]
- Známá data: `/mnt/project-files/data/s12/s12_znama_es_zn.parquet`, 8 027 řádků (ES+ZN), 2010-06-07..2025-11-28,
  SHA-256 `c2ad929c5ffd17782139e21767c5ff7b820f2bce2bbf41a75e9228bacb32da58`.
- **Holdout** (zamčený, kód ho nečte): `/mnt/project-files/data/s12/s12_holdout_es_zn.parquet`, 548 řádků, 2025-12-01..2026-12-17,
  SHA-256 `57433bb6dffb9a179e6a06c3523983a6808fa362946df6936fd0a7be6f752a64`.
- Původ: Databento GLBX.MDP3 ohlcv-1d, `.v.0` zpětně upravené (S9, `docs/test-s9.md`); sloupec `r` = denní výnos bez skoku rolování.
  Denní bar = UTC den (close ≈ 00:00 UTC ≈ 01:00 CET, tj. hodinu po půlnočním resetu FTMO; ODHAD dopadu malý).
  Dny, kdy chybí ES nebo ZN (svátky jen jednoho trhu), vyřazeny.

## Signál (přesně dle studie, nic se neladí) [Ú5]
- Simulované 60/40 ES/ZN. Calendar: rebalance poslední obchodní den měsíce. Threshold: rebalance při |w−0,6| ≥ δ, průměr přes
  δ = 0…2,5 % po 0,1 %. Signál = w − 0,6.
- Váha na další den = průměr( clip(−Thr/1,5 %, ±1) , −sign(Cal) jen v posledních 5 obchodních dnech měsíce, jinak 0 ).
- **1. obchodní den měsíce: celá váha se přepíše na sign(Cal z dne −4)** (reverze; nahrazuje i Threshold část, ~4,6 % dní).
- Rozklad výnosu na Threshold / Calendar / den +1 se vykáže.

## Provedení a náklady [Ú6, Ú7]
- Hlavní: signál z close dne t, vstup na close t, držení do close t+1 (CFD US500 se v tu dobu obchoduje; ODHAD).
- Zátěž zpoždění: vstup o 1 den později.
- Spread US500.cash ODHAD 0,6 bodu/strana (≈ 0,9 bp) × |změna nominálu|.
- Swap: ftmo.com `wp-json/ftmo/symbols` (18. 12. 2026): US500.cash swapLong −159,18, swapShort −12,85, typ „points“, digits 2,
  kontrakt 1 → odhad A: −1,5918 / −0,1285 USD za kontrakt a noc (≈ 8,5 % / 0,7 % ročně z nominálu při ceně ~6 800).
  Odhad B (S9): 2,5 % ročně z nominálu. **Použije se vyšší z obou pro každou stranu** (long ≈ A, short = B), za každou
  kalendářní noc držení, z pákového nominálu. Zátěž 2×. Ověřit v MT5 Free Trial před nákupem.
- **Páka:** strop 15 = `leverageSwing` US500.cash z téhož API ftmo.com (18. 12. 2026). Vykázat medián, 95. percentil a % dní u stropu.

## Velikost pozice
Cílová vol strategie 10 %/rok (60denní realizovaná vol výnosů jednotkové váhy, do dne t−1), strop páky 15.
Citlivost 6 % a 14 % jen ve FTMO MC (nevybírá se).

## Období
Známá data: IS 2010-06..2019-12 · OOS-A 2020-01..2023-03-17 · OOS-B „po konci vzorku studie“ 2023-03-18..2025-11-28
(z toho 2025-03..11 = po zveřejnění, jen vykázat) · holdout 2025-12..2026-12 zamčený.

## Kritéria (všechna, jinak NEPROŠLA; nic se nepřelaďuje)
1. Celé 2010-06..2025-11, hlavní provedení, CFD náklady: čistý Sharpe ≥ 0,7.
2. [Ú3] OOS-B čistý Sharpe ≥ 0,4 a dolní mez 90% intervalu (blokový bootstrap, bloky 20 dní, 10 000×) ≥ −0,3;
   2020-01..2025-11 čistý Sharpe ≥ 0,5.
3. Zpoždění 1 den: celé období čistý Sharpe > 0,3.
4. 2× náklady: celé období čistý Sharpe ≥ 0,5; vykázat break-even násobek nákladů.
5. Hrubý výnos na aktivní den ≥ 3× náklad na aktivní den.
6. Permutace: náhodné přeházení měsíčních bloků vah (10 000×), celé období p < 0,05.
7. FTMO 2-Step MC (denní limit 3 % z půlnočního zůstatku s denním MAE z o/h/l, max. ztráta 10 % statická, cíle 10 % a 6 %,
   min. 4 obchodní dny, blok 20 dní, 20 000 cest; okna 126 a 252 dní): šance ≥ nulová výhoda + 10 p. b. v okně 252 dní.
   [Ú8] Totéž s průměrem výnosu přeškálovaným na OOS-B musí také splnit +10 p. b.
8. [Ú10] DSR ≥ 0,95 s efektivním N = 127 (tabulka pokusů níže).
9. Žádný kalendářní rok se ztrátou > 6 % při cílové vol 10 %.
10. [Ú5] Threshold-only (bez Calendar a dne +1) za 2020-01..2025-11 čistý Sharpe ≥ 0,3.
Navíc vykázat: korelace čistých výnosů s ES, výnos podle kvartilů realizované vol ES. [Ú7, Ú9]

## Holdout a další krok [Ú4]
Otevře se jednou, jen po splnění 1–10. Projde při čistém Sharpe ≥ 0 a bez porušení 3% denní a 10% max. ztráty při vol 10 %.
I pak = jen „nevyvráceno“. Před nákupem ≥ 63 obchodních dní papírového sledování s čistým průměrem > 0.

## Tabulka pokusů projektu (efektivní N) [Ú10]
| Pokus | Efektivní počet | Zdroj |
|---|---|---|
| S1 Shen BTC (varianty) | ~10 | docs/test-shen-2021-2026.md (větev claude/project-thread-m518il) |
| 9 208 kombinací 1m BTC | ~50 (silně korelované; ODHAD) | docs/test-kombinace-2021-2026.md (PR #1) |
| S5 VWAP (32 variant), Hull | ~10 | docs/test-s5-vwap.md, docs/test-hull-suite.md |
| S6 + S8 denní trend | ~10 | docs/test-s6-denni-trend.md, docs/diagnoza-backtestu.md (PR #5) |
| S7 trend+carry | ~10 | docs/test-s7.md |
| S9 30 trhů | ~14 (projekt uvádí N 104 po S9) | docs/test-s9.md (PR #7) |
| S10, S11 | +3 (N 107 po S11) | docs/test-s10.md, docs/test-s11.md (PR #8) |
| Rychlé kontroly NQ | +15 | docs/rychle-kontroly-nq.md |
| Replikace NBER + S12 | +5 | docs/replikace-nber-prevazovani.md, tento soubor |
| **Celkem** | **N = 127** | součet kumulativního N z dokumentů + nové |
