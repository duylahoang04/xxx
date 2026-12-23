# N23: předregistrace testu „Twin Continuation“ z TikToku (23. 12. 2026, před spuštěním s náklady a na letech 2010–2017)

Zadání Duy 23. 12. 2026 18:28: ověřit [video @matfinaps](https://vm.tiktok.com/ZN8qJDMps/) a okopírovat strategii, jestli to jde.
Kód `scripts/test_n23.py`. NQ 1 min 6/2010–11/2026, poměrově navázané kontrakty.

## Co autor ukazuje
Strategie „Twin Continuation“, 1 kontrakt NQ, MultiCharts, 2. 1. 2018–23. 10. 2026: 1 078 obchodů, úspěšnost 68,7 %, zisk 386 075 USD, profit factor 1,74.
V obraze je i kód a seznam 13 obchodů za poslední měsíc. **V jeho seznamu nejsou žádné náklady** (např. 406,5 bodu × 20 = přesně 8 130 USD). Roky před 2018 neukazuje.

## Přepis do pravidel (časy Chicago, autorova 9:01 = konec minuty 9:00)
1. **Průlom swingu:** 15min svíčky od 17:00. Hladina = poslední potvrzený vrchol nebo dno, vyšší (nižší) než 78 svíček před ním i po něm. Vstup přesně na hladině, každá platí jednou, od 17:00 do 15:00.
   Cíl 2 × ATR(14), stop 8 × ATR, jinak konec 15:45.
2. **Ranní momentum:** v 9:00, 9:10 a 9:20, když je cena o 0,6 % nad vyšším z (dnešní otevření, včerejší závěr) nebo o 0,6 % pod nižším z nich. Stop 0,25 % (dnes asi 75 bodů = jeho 1 500 USD), konec 14:50, jednou denně.
3. Vždy jen jedna pozice, přes 15:45 nic nezůstává.

**Shoda:** všech 13 obchodů z videa sedí na minutu i směr, cena nejvýš o 2,5 bodu jinak, žádný navíc. Za celé období ale máme 1 253 obchodů (on 1 078), zisk 334 732 USD (on 386 075), úspěšnost 61,5 % (on 68,7 %)
a pohyby křivky zisku po 14 dnech mají korelaci asi 0,64. Kopie je tedy věrná teď, ve starších letech jen přibližná. Něco (filtr nebo jiný parametr) v obraze vidět není.

## Co jsme už viděli
Při luštění jsme zkusili asi 550 nastavení a vybírali podle **podobnosti s jeho křivkou a tabulkou**, ne podle zisku. Přitom jsme viděli hrubé zisky 2018–2026 (kladné). Výsledek po nákladech a celé roky 2010–2017 jsme nespočítali.
Rozhodují proto roky 2010–2017: autor je neukazuje a my jsme je neviděli.

## Zdroj peněz
Průlom: za swingovým vrcholem a dnem leží stopy, jejich spuštění je nucený příkaz (Osler 2001, ale na měnách). Momentum: zajišťovací obchody dealerů opcí a pákových fondů jdou ve směru dne (Baltussen, Da, Lammers a Martens 2021),
stejný zdroj jako S14f. Obojí je nucený účastník, odpověď je rozumná. Studie ale neměří jeho pravidla.

## Kontrola kódu (hotová)
Zamíchané minuty 2018–2020 s náhodným znaménkem, 12 losování: průlom +0,2 bp ± 1,1 na obchod před náklady, momentum +6,5 ± 5,7 (jen 23 obchodů na losování). Tedy nula v mezích náhody.

## Jak se počítá
Výnos obchodu v % ceny minus náklad FTMO 1,95 bodu při 25 000 (0,78 bp tam i zpět). Velikost podle volatility posledních 20 dnů.

## Laťka (zamčeno), projde jen při 5 z 5
1. 6/2010–2017: Sharpe ≥ 0,5.
2. Od 2018: Sharpe ≥ 0,5 a s dvojnásobnými náklady ≥ 0,3.
3. Přidá k S14f (půl na půl, stejná volatilita) aspoň 0,10 v obou obdobích a p < 0,10 za celek (bloky 20 dnů).
4. Okolí 24 nastavení (svíčky kolem swingu 60 / 69 / 78, práh 0,6 % nebo 1,5 × průměrný pohyb za 60 dnů, stop 0,25 / 0,5 %, start 17:00 / 18:00): střední Sharpe ≥ 0,5 v obou obdobích.
5. Strážce dat: deflated Sharpe ≥ 0,95 na 2019–11/2025. Zóna je už viděná, nejlepší možný verdikt je KANDIDÁT.

## Jen popis, nerozhoduje
Obě části zvlášť, výsledek po letech v % i v USD na 1 kontrakt, obchody po zveřejnění (26. 10.–30. 11. 2026), korelace se S14f. Do N jde 25 pokusů plus výsledek.
