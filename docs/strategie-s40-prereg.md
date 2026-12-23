# Předregistrace S40: předpověď počasí a zemní plyn, 22. 12. 2026

Duy 22. 12. 2026 12:25: „nechci, abys stavěl okolo něčeho, co už nám vyšlo, ale zbrusu novou věc“. Všechny dosavadní testy stály na ceně.
Tady je vstupem jiná informace: jak se od včerejška změnila předpověď počasí v USA.

## Zdroj peněz
- **Co se děje:** zhruba polovina denní poptávky po plynu v USA závisí na topení a chlazení (ODHAD). Když se předpověď ochladí, čeká se větší spotřeba a cena roste.
  Že cena na změny předpovědí reaguje, popisuje Hsu, Park, Zhu 2026 (SSRN 7411255). **Že reakce trvá několik dní, žádná studie, kterou máme, nedokládá.** To je naše hypotéza.
- **Kdo je na druhé straně (ODHAD):** výrobci a zásobníky, kteří se zajišťují podle plánu, a obchodníci, kteří novou předpověď berou jako šum a prodávají proti ní.
  Typ výhody: pomalé vstřebání informace, tedy chyba lidí. Kdo má lepší model počasí, může ji brát dřív než my.
- Nejslabší místo: účastníci s placenými předpověďmi vidí totéž o hodiny dřív. My obchodujeme až asi 18 hodin po běhu modelu.

## Data
- Počasí: NOAA GEFS, volná data. Vývoj: GEFSv12 reforecast, běh 00Z, průměr 3 členů, 25. 5. 2010–31. 12. 2019. Test: provozní GEFS, průměr celého souboru, běh 00Z, 24. 9. 2020–21. 12. 2026.
  Zpracované řady: `/mnt/project-files/data/s40/`, vyrábí je `scripts/s40_data.py`. Test před během ověří otisky dat (SHA-256 v `scripts/test_s40.py`) a že nechybí ani jeden běh.
- **Čas vydání:** poslední soubor běhu 00Z je v archivu asi v 6:10 UTC (ověřeno na 10. 12. 2020, 5. 10. 2022, 15. 1. 2024 a 21. 12. 2026). Obchoduje se o půlnoci UTC, tedy skoro o 18 hodin později.
- **Slabina vývoje:** reforecast je zpětný přepočet novějším modelem. V letech 2010–2019 takhle dobrou předpověď nikdo neměl, takže vývoj není důkaz obchodovatelnosti. Provozní předpovědi 2020–2026
  existovaly v reálném čase, tam tahle námitka neplatí. Průměr celého souboru má méně šumu než 3 členy (odchylka revize 6,3 proti 11,7), pravidlo se tím nemění, protože se dělí vlastní odchylkou.
- Cena: `/mnt/project-files/data/s9/s9_upravene.parquet`, trh NG, denní výnos očištěný o přechod mezi kontrakty, závěr = půlnoc UTC.
- Cena NG 2020–2026 už v projektu použitá byla (S9, bez počasí). **Vztah předpovědi a ceny v letech 2020–2026 nikdo neviděl.** Nejlepší možný verdikt je proto KANDIDÁT.

## Pravidla (pevná)
1. **Denostupně:** pro 12 největších metropolí USA |teplota − 65 °F|, vážené počtem obyvatel, pro platné dny 1–14.
2. **Revize:** dnešní součet pro 13 platných dnů minus včerejší součet pro tytéž dny.
3. **Signál:** součet revizí za 5 dní, vydělený jejich směrodatnou odchylkou (250 dní, aspoň 60, končí včera) krát √5, oříznutý na −2 až 2.
4. **Pozice:** signál × 1 % / σ20 plynu, nejvýš 3× účet. Plus = long. Otevírá se na závěru dne, kdy běh vyšel, drží do dalšího závěru. Bez stopu.
5. **Náklady (ODHAD):** 5 bp na stranu z každé změny pozice a z obou stran každého přechodu na další kontrakt. Mikro kontrakt MNG má krok 0,001 USD = 1 USD, při ceně kolem 3,6 asi 3 bp
   (https://www.cmegroup.com/markets/energy/files/getting-started-with-micro-henry-hub-natural-gas.pdf); zbytek je poplatek a skluz.

Volné parametry: 3 (5 dní, ořez 2, 14 dní předpovědi).

## Co ukázal vývoj (2010–2019)
Prohlédnuto 7 variant: součet za 1, 3 a 5 dní krát (celý rok, říjen–březen) a návrat nevysvětlené části pohybu. Hrubý Sharpe celý rok 0,10 / 0,67 / **0,76** (t 2,4), zima 0,33 / 0,97 / 0,89, návrat −0,09.
Vybráno 5 dní a celý rok: nejvyšší t z celoročních variant a obě poloviny stejné (0,84 / 0,69). S náklady podle pravidla 5 je Sharpe jen 0,50, při dvojnásobku 0,24, o den později 0,33. Bez 10 nejlepších dnů zbude z 63 % jen 8,5 %, polovinu zisku udělal rok 2018.
**Chyba, kterou jsme našli:** první výpočet měl neúplné středeční běhy a ukazoval Sharpe až 1,5. Po doplnění dat spadl na čísla výše.

## FTMO předem
Na FTMO (NATGAS.cash) se tohle obchodovat nedá: swap dnes stojí asi 0,47 % za noc u longu a na vývojových datech by z výsledku udělal Sharpe −0,7 (ODHAD spreadu 28 bp za otevření a zavření).
Test tedy odpovídá na otázku, jestli má smysl hledat výhodu v nové informaci, případně na vlastním futures účtu. Na challenge odpověď nedá.

## Kritéria (OOS 1. 12. 2020–17. 12. 2026, všechna)
1. Čistý Sharpe ≥ 0,5 a obě poloviny (do 11/2023, od 12/2023) > 0.
2. Hrubý výnos t ≥ 2.
3. Při 2× nákladech Sharpe > 0.
4. **Mechanismus:** čistý Sharpe lepší než u 95 % náhodných kruhových posunů signálu o 60 a více dní (10 000×, seed 1).
5. Bez 10 nejlepších dnů i bez nejlepšího roku je součet výnosů pořád > 0.
6. DSR ≥ 0,95 (strážce dat; navíc se vypíše s N = 300, protože jiná vlákna mají vlastní registry).

Prošlo 1–5 = KANDIDÁT na sledování dopředu bez peněz, **bez korekce na počet pokusů** (tu dělá jen kritérium 6). Prošlo méně = konec, žádné varianty, žádné ladění na 2020–2026.
Jen informace: roky, zima, součet za 3 dny, vstup o den později, FTMO se swapem, výsledek po odečtení 5denní cenové hybnosti plynu.

## Předpověď předem (ODHAD)
Čistý Sharpe 0,0 až 0,7, šance na KANDIDÁTA asi 20 %, na všech 6 kritérií pod 3 %.

## Soud
Jedno kolo žalobce (`runs/S40-soud/1-zalobce.md`). Zapracováno: otisky dat, kontrola úplnosti, čas vydání, přiznané slabiny, 7 variant v registru, kritérium bez nejlepšího roku.
Nezapracováno: test na stejných 3 členech. Kdo by to obchodoval, měl by k dispozici průměr celého souboru. Srovnání s vývojem tím není čisté a výsledek se tak musí číst.
