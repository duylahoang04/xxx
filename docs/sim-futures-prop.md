# S14f na futures prop účtech vs. FTMO 2-Step 100k (22. 12. 2026)

**Verdikt: futures firmy nejsou pro S14f lepší. Zůstat u FTMO 2-Step.** Plán napsaný před výpočtem `docs/futures-prop-plan.md`, pravidla `docs/futures-prop-pravidla.md`, kód `scripts/sim_futures_prop.py`.

## Výsledek (S14f se Sharpe 0,86 po nákladech FTMO, dnešní pravidla rizika, 24 měsíců, jeden účet)

| Účet | Projde 1. pokus | Výplata do roka | Poplatky za rok | Čistě za 24 měsíců průměr / medián | Cest v mínusu |
|---|---|---|---|---|---|
| **FTMO 2-Step 100k** | 57 % | 44 % | 981 USD | **+8 662 / +7 335** | 20 % |
| LucidFlex 150K | 42 % | 14 % | 672 | +1 701 / +197 | 50 % |
| LucidFlex 50K | 42 % | 36 % | 404 | +1 337 / +552 | 33 % |
| FTMO Futures Pro 100K | 50 % | 28 % | 1 860 | +570 / −597 | 55 % |
| Topstep 50K | 44 % | 41 % | 1 031 | +438 / −377 | 56 % |
| Topstep 150K | 44 % | 17 % | 2 132 | −530 / −1 990 | 64 % |
| FTMO Futures Growth 50K | 42 % | 35 % | 1 451 | −734 / −1 606 | 70 % |

- **Na nejvyšší počet účtů:** 5× LucidFlex 150K asi 8,5 tis. USD za 24 měsíců, 4× FTMO 100k (strop 400k) asi 34,6 tis. USD. Kopie obchodují totéž, takže padají společně.
- **Drahé náklady:** FTMO +7 518, nejlepší futures (Lucid 150K) +1 252. Levné: +9 767 vs. +1 970.
- **Lépe zvolená velikost nepomůže:** z 75 kombinací velikosti a prahu výplaty má nejlepší futures účet (LucidFlex 150K) po ověření na jiných cestách +1 992 USD.
- **Bez výhody (Sharpe 0):** futures −450 až −5 500 USD, FTMO v průměru +1 018, ale medián −1 264. Jedna výplata tedy není důkaz, že strategie funguje.

## Proč
1. **Limit ztráty je malý.** 150K účet má skutečně jen 4 500 USD, FTMO 100k má 10 000 USD, a to napevno. S14f tam jede 1–3 mikro kontrakty.
2. **Po výplatě zmizí polštář.** U futures firem zůstane dno na počátečním zůstatku, takže účet po výběru stojí těsně nad ním. U FTMO se po výplatě vrací celých 10 %.
3. **Náklady jsou nižší jen trochu.** Poplatek za mikro kontrakt je 0,25–0,305 bodu na stranu. Se spreadem a skluzem (ODHAD 0,5) vyjde 0,75–0,81 bodu proti 0,975 u FTMO.

**Oprava dřívějšího tvrzení:** psal jsem, že futures zvednou Sharpe S14f z 1,23 na 1,35. To počítalo s 0,375 bodu na stranu, což odpovídá velkému kontraktu NQ (jeden má hodnotu asi 556 tis. USD). Na mikro kontraktech je zisk jen asi +0,03.

## Kontrola
- Řada S14f sedí se zamčeným testem na 1e−16. Šance FTMO sedí s dřívějším výpočtem (`politika_s30.py`): první verze ji podhodnotila o 3 body, protože na FTMO použila pravidlo nejlepšího dne, které tam není. Opraveno.
- Nezávislý přepis v čistém Pythonu: Topstep 50K +500 ± 46 vs +438 ± 21, Lucid 50K +1 322 ± 34 vs +1 337 ± 15, FTMO Pro 150K −553 ± 92 vs −375 ± 42.
- Teorie bez výhody: 24,5 %; simulace se zmenšujícím se krokem 35,6 → 30,5 → 27,7 %, blíží se k ní.

**Co výpočet neumí:** přechod na živý účet po pár výplatách, rozšiřování účtu u FTMO, skutečný spread NQ v minutě obchodu (ODHAD), ceny Lucid z neoficiálních webů.

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/FTMO a challenge|FTMO a challenge]] · [[Mapa/Pojmy/Náklady a skluz|Náklady a skluz]] · [[Mapa/Pojmy/Nasdaq|Nasdaq]]
- **Zmiňuje:** [[docs/futures-prop-plan|Simulace S14f podle pravidel futures prop firem – plán (22. 12.…]] · [[docs/futures-prop-pravidla|Futures prop firmy: pravidla ověřená 22. 12. 2026 na stránkách firem]]
- **Zmiňuje ji:** [[docs/ftmo-spready|Spready FTMO z internetu (21. 12. 2026, 11:55 SEČ) – ODHAD, ne…]] · [[runs/S33/doplneni|S33: doplneni]]
<!-- /souvisi -->
