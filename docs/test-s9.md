# Test S9: stejný trend na 30 trzích (18. 12. 2026), výsledek: NEPROŠLA

Předregistrace `docs/strategie-s9-prereg.md` (commit d3bbd9b, zamčeno před výpočtem). Kód `scripts/test_s9_trhy.py`,
diagnostika `scripts/s9_diagnostika.py`, data `scripts/stahni_databento_s9.py` + `scripts/s9_priprav.py` (3,10 USD z kreditu).
Výstupy `vysledky/s9_*.csv/json`. Období hodnocení 2011-07 až 2025-11 (14,8 roku). **Zamčený poslední rok se neotevřel**
(žádná varianta nesplnila kritéria 1–4).

## Portfolio (verdikt: CFD náklady 1,5 ticku/strana + přirážka financování 2,5 % ročně, ODHAD)
| | A = pravidla S6 | B = TSMOM (Moskowitz a kol. 2012) |
|---|---|---|
| Sharpe celé období | **−0,72** | **−0,54** |
| 1. / 2. polovina | −0,99 / −0,51 | −0,57 / −0,50 |
| Deflovaný Sharpe | 0,00 | 0,00 |
| Permutace p | 0,049 | 0,20 |
| Max. propad | 13,7 % (vol 1,2 %) | 75 % (vol 13,6 %) |
| FTMO 2-Step do 6 měsíců (nejlepší vol) | 2,6 % (bez výhody 6,2 %) | 3,3 % (bez výhody 6,7 %) |
| Kritéria 1–4 | 1 ze 4 (jen permutace) | 0 ze 4 |

Permutace A „prošla“ jen proto, že posunuté signály jsou ještě horší (medián −1,14): náklady trestají častější obchodování, nejde o výhodu.

## Jednotlivé trhy (informace)
Po korekci Benjamini–Hochberg (FDR 10 %, 30 trhů) **neprošel žádný trh** v žádné variantě. Nejlepší bez korekce:
B NQ Sharpe 0,47 (p 0,03, obě poloviny kladné), B NG 0,34, B ES 0,29; A SI 0,20. To je přesně počet „dobrých“ trhů, který čekáme
náhodou (30 × 5 % ≈ 1,5). Vybrat NQ by byl výběr ze šumu.

## Diagnostika nákladů (bez vlivu na verdikt)
| Portfolio Sharpe | A | B |
|---|---|---|
| CFD (verdikt) | −0,72 | −0,54 |
| futures bez přirážky | −0,10 | 0,41 |
| hrubě bez nákladů | 0,04 | 0,42 |

- **A nemá výhodu ani před náklady** (0,04). Denní MA50 se stopem nefunguje ani na šíři trhů.
- **B má hrubou výhodu ~0,4**, což odpovídá tomu, co literatura a trendové fondy ukazují pro roky 2011–2025 (slabší než v článku 1985–2009).
  Kontrola motoru: ES držení Sharpe 0,73, vol 17 %, B má vol na trh ~40 % podle návrhu.
- **Přirážka CFD 2,5 % ročně z notional zabije trendy na trzích s nízkou volatilitou**: TSMOM drží 2leté dluhopisy (vol ~1,5 %) s pákou ~27×,
  takže přirážka stojí ~67 % ročně (ZT Sharpe 0,44 → −2,52). U FTMO by se trend dal obchodovat jen na volatilních trzích a se skutečnými swapy.
- I bez přirážky je 0,41 hluboko pod laťkou ~1,0, kterou FTMO do 6 měsíců potřebuje (`docs/diagnoza-backtestu.md`).

## Co z toho plyne
1. Klasický denní trend (S6 i TSMOM) **není cesta k projití FTMO do 6 měsíců**, ani na 30 trzích.
2. Hrubá výhoda TSMOM existuje, ale je malá (~0,4) a náklady CFD ji sežerou. Bez časového limitu by Sharpe 0,4 dával jen ~50 % (ODHAD z laťky).
3. Další krok podle `docs/kandidati-strategii.md`: jiný zdroj výhody (intradenní momentum poslední půlhodiny na NQ/ES, Baltussen 2021),
   nebo ověřit skutečné swapy FTMO pro TSMOM jen na volatilních trzích (to by byl nový pokus, N roste).

## Odchylky od předregistrace
- Před během jsem pro kontrolu motoru vypsal Sharpe 4 trhů (ES, CL, 6E, ZN). Pravidla už byla zamčená, nic se neměnilo.
- Nezávislý Auditor nebyl spuštěn: verdikt platí i bez nákladů (A 0,04, B 0,42 < 0,8), takže chyba v nákladech ho nezmění.
