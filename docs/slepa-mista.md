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

## Zamítnuté nápady k občasné revizi
Zatím prázdné. Kandidáti na revizi: nápady zamítnuté v MOZEK §5.2 bez testu (např. měnový carry, komodity).
