# Registr slepých míst

Vlákno „Hledat naše slepá místa“ (Duy 21. 12. 2026): nezávislý oponent celého projektu. Strategie stranou, řeší cíl, provoz, peníze, data
a způsob práce. Nejdřív syrová fakta, potom závěry v MOZEK.md. Každý běh jiná oblast a nejvýš jedno zjištění.
Zapisují se i nápady zamítnuté bez testu, aby šlo zpětně zjistit, jestli jsme něco nezahodili předčasně.
Žádné nové testy na viděných datech NQ bez předregistrace a souhlasu Duye.

| # | Datum | Oblast | Co předpokládáme | Proč to může být špatně | Nejlevnější ověření | Stav |
|---|---|---|---|---|---|---|
| 1 | 21. 12. 2026 | Soukromí | Repo `xxx` je soukromé (MOZEK §7) | GitHub ho vede jako veřejné, otevře se i bez přihlášení, včetně přepisu chatu. „Veřejná“ kopie je naopak soukromá. | Otevřít repo v anonymním okně | POTVRZENO, viditelnost rozhodne Duy (22:43 stále veřejné). V historii větví a PR nenalezen žádný klíč ani heslo (hledáno podle vzorů). |
| 2 | 21. 12. 2026 | Cíl | Projitá challenge ukáže, že AI trading není slop | Signál S14f je pravidlo z veřejné studie a paper v něm žádnou AI nevolá. Úspěch by potvrdil studii. Plán (PLAN.md, fáze 2) chtěl, aby Claude rozhodoval nad historickými dny, jenže model minulost zná z tréninku, takže takový test je zkreslený. Platí jen rozhodnutí zapsaná předem do budoucna. | Stínový zápis: před otevřením burzy AI napíše normálně / polovina / vynechat a proč, čas potvrdí commit. Srovnat s čistou S14f. Měsíce výhodu nedokážou, ukážou jen hrubou škodu. | BĚŽÍ od 22. 12. 2026 (vybral Duy), pravidla `docs/ai-rozhoduje-prereg.md` |
| 3 | 22. 12. 2026 | Data | Historická opční data zdarma nejsou | Denní GEX a DIX od 5/2011 jsou veřejně ke stažení (podmínky omezují soustavné stahování). GEX předpovídá velikost dalšího pohybu i nad rámec VIX. | Jeden předregistrovaný test návrhu S27 | OTESTOVÁNO 22. 12. 2026: S27 neprošla 6/8 (`docs/test-s27.md`), mechanismus ale drží. Rok 2026: jen 5 nocí, −0,8 % → jako doplněk nestačí, uzavřeno |
| 4 | 22. 12. 2026 | Informace | Výhoda se hledá v ceně | Všech víc než 30 testů mělo na vstupu jen cenu, objem nebo opce. Jinou informaci nikdo nezkusil. | Předpovědi počasí NOAA proti ceně plynu | OTESTOVÁNO (S40): efekt se na nových letech zopakoval (0,76 → 0,75), ale 4/6 a na FTMO ho sní swap |
| 5 | 22. 12. 2026 | Hřiště | Důkaz, že AI umí vydělat, musí přijít z tradingu | Sharpe 1 se za 4 měsíce od náhody nepozná. V turnajích předpovědí se dovednost pozná za sezonu a je to zdarma. | Účast bota na Metaculus | Bot připravený a vypnutý, rozhoduje Duy |
| 6 | 22. 12. 2026 | Provoz | Paper měří totéž, co backtest | Backtest má data očištěná o přechod mezi kontrakty, paper surová z Yahoo. Přechod 14. 12. skočil o 1 % uprostřed seance a pojistka (3 %) ho nechytila. | Porovnat NQ=F s indexem ^NDX po minutách | POTVRZENO: obchod 16. 12. (−45 bp) by na správných datech nevznikl. Oprava v PR 55, bez ní se to v březnu zopakuje. |

## Zamítnuté nápady k občasné revizi
Kandidáti na revizi: nápady zamítnuté v MOZEK §5.2 bez testu (např. měnový carry, komodity).
- 22. 12. 2026: pozice spekulantů (COT) na komoditách, čekaný čistý Sharpe jen 0,2–0,3 (ODHAD). Trojúhelníky swapů na FTMO, nejlepší vychází −2,6 % ročně. Příplatek za extrémní počasí na plynu, zisk dělá přechod mezi kontrakty.
