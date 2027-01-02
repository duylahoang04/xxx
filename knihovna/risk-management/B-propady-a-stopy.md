---
titul: Řízení propadu a ztrát – výzkum a použití pro FTMO
datum: 2026-12-21
zdroje_overeno: OpenAlex API (název, rok, časopis, DOI, abstrakt tam, kde byl); jinak [Z PAMĚTI]
stav: ke kontrole (čísla ze studií označená [Z PAMĚTI] nejsou ověřená)
cena: 0 Kč
---
# B – Propady, stopy a „cíl dřív než limit“

Legenda: **[OA]** = existence a abstrakt ověřeny přes OpenAlex 21. 12. 2026; **[Z PAMĚTI]** = čísla/závěry neověřeny, před použitím dohledat; **ODHAD** = počítal jsem sám.

## Tabulka studií
| # | Studie (rok, časopis, DOI) | Zjištění | Data / metoda | Slabiny |
|---|---|---|---|---|
| 1 | Grossman & Zhou 1993, *Math. Finance*, 10.1111/j.1467-9965.1993.tb00044.x [OA] | Kdo nechce ztratit víc než % od maxima bohatství (W ≥ α·M), investuje do rizika úměrně „přebytku“ W − α·M. Podobné CPPI, ale s pohyblivou podlahou. | Teorie, spojitý čas, CRRA užitek | Žádná reálná data; ve spojitém čase bez skoků a poplatků. Pozdější článek (Stat. Prob. Lett. 2005, 10.1016/j.spl.2005.04.060 [OA]) tvrdí, že strategie není vždy optimální. |
| 2 | Cvitanić & Karatzas 1995, *IMA Vol. Math. Appl.*, 10.1007/978-1-4757-2435-6_3 [OA] | Zobecnění na optimalizaci při omezení propadu (maximalizace růstu při limitu drawdownu). Výsledek: riziko se zmenšuje, jak se bilance blíží limitu. | Teorie | Stejné jako výše; ve skutečnosti skoky přes limit. |
| 3 | Kaminski & Lo 2014 („2013“ v OA), *J. Financial Markets*, 10.1016/j.finmar.2013.07.001 [OA – název; abstrakt nedostupný] | [Z PAMĚTI] U náhodné procházky stop-loss přidává pouze „stop-out“ náklad (snižuje výnos); u momentum/režimů s autokorelací může zvýšit výnos a snížit riziko. Přínos je spíš ve snížení rizika než ve zvýšení výnosu. | Model + americké akcie/ETF historicky | Výsledek závisí na existenci momentu/režimu; po poplatcích a slippage menší. |
| 4 | Han, Zhou & Zhu 2016, *J. Financial Economics* „Taming momentum crashes: a simple stop-loss strategy“ [Z PAMĚTI; v OA nenalezeno] | [Z PAMĚTI] Stop-loss −10 % měsíčně na momentum zmenší maximální měsíční ztrátu a zvedne Sharpe řádově o desítky %. Dohledat přesná čísla. | Americké akcie, dlouhý vzorek | Akciové momentum; výsledek může být citlivý na práh; netestováno na futures/FX pro FTMO. |
| 5 | Browne 1999, *Adv. Appl. Probab.* 31, „Reaching goals by a deadline“, 10.1239/aap/1029955147 [OA, abstrakt čten] | Optimální politika pro **maximalizaci pravděpodobnosti dosažení cílové bohatosti k pevnému termínu** (zobecnění Kulldorff–Heath). Nikoli „vždy riskuj maximum“: [Z PAMĚTI] při kladném očekávání je optimum nelineární, riziko roste, když je cíl daleko vzhledem k času, a klesá, když je cíl blízko. | Teorie, n akcií + bezrizikové aktivum | Pevný termín (FTMO ho nemá); dvě hranice (cíl i limit ztráty) tam nejsou přímo – je to analogie. |
| 6 | Přehled (autoři neověřeni): *A review on drawdown risk measures…* 2022, *J. Economic Surveys*, 10.1111/joes.12520 [OA] | Přehled metod výpočtu drawdownu a jeho vlastností (rozdělení, optimalizace). | Přehled literatury | Jen přehled, ne pravidlo. |
| 7 | Moreira & Muir 2017, *J. Finance*, 10.1111/jofi.12513 [OA, abstrakt čten] | Snížení rizika při vysoké volatilitě zvyšuje Sharpe a alfu u trhu, value, momenta, carry atd. | Americká data, dlouhý vzorek | Pozdější kritika (Cederburg a kol. 2020, *JFE*, 10.1016/j.jfineco.2020.04.015 [OA]): mimo vzorek a po nákladech výrazně slabší. |
| 8 | Time-invariant portfolio protection / CPPI (Estep & Kritzman; přehled 2014 *JEDC* 10.1016/j.jedc.2014.05.005 [OA]) | CPPI = riziko × (bilance − podlaha); chrání podlahu, ale při skocích („gap risk“) ji může protnout; v trendu sidewaysu se „rozemele“ [Z PAMĚTI]. | Teorie + simulace | Gap risk je přesně to, co ničí FTMO limit. |

Nenalezeno/neověřeno: konkrétní studie „denní limit ztráty“ jako prop-firm téma – žádná recenzovaná neznám; **NEPOUŽÍVAT jako vědu, jen jako vlastní simulaci níže.**

## Jak to použít pro FTMO (úloha: +10 % dřív než −10 % / −3 % za den)
**Vlastní simulace (ODHAD, Monte Carlo 20 000 drah, skript `sim_cil_vs_limit.py` ve stejné složce):** denní výnos = drift + t-rozdělení (5 stupňů volnosti), nezávislé dny, selhání při zavřeném dni ≤ −3 % nebo bilanci ≤ −10 %, úspěch při ≥ +10 %. Bez poplatků a bez intradenního průběhu (v reálu je to horší).

| roční Sharpe (ODHAD) | denní sd 0,5 % | 0,75 % | 1,0 % | 1,5 % |
|---|---|---|---|---|
| 0 (bez hrany) | 46 % | 41 % | 35 % | 27 % |
| 1 | 87 % | 71 % | 56 % | 39 % |
| 2 | 95 % | 84 % | 70 % | 51 % |

Čtení: **bez hrany je úspěšnost ≤ ~46 %** (hra „férová“ minus denní limit) a čím vyšší riziko, tím hůř (denní limit a ocasy). **S kladnou hranou je nejlepší nižší riziko**: za cenu delšího času (Sharpe 1: ~270 dní při sd 0,5 %, ~74 dní při 1 %). FTMO nemá časový limit, takže čas nestojí nic kromě poplatků a trpělivosti → **Browne s pevným termínem nesedí; bez termínu platí „hrana × nízké riziko“**. Agresivita je výhodná jen při nulové/záporné hraně (loterie), pak se ale cíl dosáhne ~35–45 %, nikoli víc.

**Konkrétní pravidla (návrh):**
1. **Denní stop pod limitem:** vlastní denní stop −1,5 % až −2 % (polovina 3 % kvůli slippage, gapům a otevřeným pozicím vč. plovoucí ztráty); po dosažení zavřít vše a ten den nic. Zdůvodnění: limit se počítá z půlnoční bilance vč. otevřených pozic (viz `docs/ftmo-pravidla-2step-swing.md`).
2. **Riziko na obchod:** 0,25–0,5 % účtu; riziko na obchod × max. současných pozic ≤ 1,5 %. Z tabulky: výběr denního sd 0,5–0,75 % je kompromis rychlost × úspěšnost (ODHAD).
3. **Snížení rizika po ztrátě (deleveraging):** pravidlo „po propadu ≥ 3 % od vrcholu poloviční riziko“ zvedlo úspěšnost v simulaci o ~3–9 b. při Sharpe 1–2 a vyšším riziku (0,75–1 % sd: 71→79 %, 56→64 % při Sharpe 1), ale **vždy prodloužilo čas** (74→149 dní při 1 % sd), a u malé/nulové hrany nepomohlo (u sd 0,3 % při Sharpe 0 zhoršilo 37→23 %). Stoprocentně platí jen v modelu bez autokorelace; **ODHAD**. Nasazovat jen když je hrana prokázaná po nákladech.
4. **Stop-loss u jednotlivého obchodu:** pomáhá, když strategie je trendová/momentum (zde ocasy a režimy; Kaminski–Lo, Han–Zhou–Zhu [Z PAMĚTI]); u mean-reversion/rychlých návratů zvyšuje počet stop-outů a škodí. **Povinný pevný stop vždy** kvůli FTMO (riziko gapu, ne kvůli výnosu).
5. **Zisková zóna:** Grossman–Zhou/CPPI: po dosažení např. +6 % snížit riziko (chránit „podlahu“ bilance). V Browneho logice u blízkého cíle se riziko má *snižovat* (stačí malý zisk), ne zvyšovat. **ODHAD**: po +7 % riskovat 0,25 % na obchod.
6. **Konzistentní pravidlo „nesnažit se dohnat ztrátu“:** sekvence ztrát je normální – při 40 % výhrách a 2R/1R je 8 ztrát v řadě v 10 000 sérií běžných (spočítat v `forward-risk`; zatím **neověřeno**).

## Co chybí a doporučený další krok
- Dohledat a přečíst přesná čísla u č. 3, 4 (SSRN 403 – neobcházet; zkusit autorovy webové stránky, NBER, arXiv).
- Udělat skript s reálnou historií S14 s intradenním průběhem a poplatky (viz `skills/performance-metrics`, `forward-risk`) a ověřit, zda deleveraging + denní stop zvedá výsledek. Jinak ho nepoužívat.
- Do `docs/POSTUP.md` zapsat: zdroje výše, simulace, co se zamítlo (Browne s termínem; CPPI jako primární pravidlo kvůli gapům).

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/Stop-loss|Stop-loss]] · [[Mapa/Pojmy/FTMO a challenge|FTMO a challenge]] · [[Mapa/Pojmy/Propad účtu|Propad účtu]]
- **Zmiňuje:** [[docs/ftmo-pravidla-2step-swing|FTMO 2-Step Swing: oficiální pravidla (ověřeno 18. 12. 2026, 22:55…]] · [[docs/POSTUP|Postup: co jsme udělali a jak jsme k tomu došli]]
- **Zmiňuje ji:** [[knihovna/risk-management/0-souhrn|Risk management: souhrn a návrh pravidel pro FTMO (21. 12. 2026)]]
<!-- /souvisi -->
