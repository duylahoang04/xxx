# v7 Poznatky ze série TikTok @zscored (17. 12. 2026)

Zdroj je **neověřený** (TikTok). Duy ho poslal jako podnět. Citované studie existují, ale jejich přesná čísla jsem znovu neověřoval (ODHAD).
Citované práce:
- mikrostruktura: Lillo & Farmer 2004, Lillo, Mike & Farmer 2005, Sato & Kanazawa 2023, Bouchaud a spol. 2004, Tóth a spol. 2011, Cont, Kukanov & Stoikov 2014, Wyart a spol. 2008
- oceňování a volatilita: Breeden & Litzenberger 1978, Merton 1974, GJR 1993, Nelson 1991, Bekaert & Wu 2000, Brunnermeier & Pedersen 2009
- toky a omezení: Coval & Stafford 2007, Baltussen, Da, Lammers & Martens 2021, Greenwood & Sammon 2025
- Taleb, Dynamic Hedging 1997
- Topstep 2025 (topstep.com/our-program, čteno jen přes sekundární weby):
  - 16,8 % challenges prošlo,
  - 51,8 % lidí prošlo aspoň jednou,
  - 33,3 % funded dostalo výplatu,
  - 0,71 % express traderů se dostalo na live účet.

## Co přebíráme
1. **Order flow vysvětluje současný pohyb, ne další.** Předvídatelnost toku se zaplatí ve spreadu. Proto je order flow jen kontext a filtr režimu. Souhlasí s naším testem 9 208 kombinací.
2. **Výhoda žije u nucených účastníků.** Postup v 5 krocích je povinný pro každý nápad:
   1. Kdo musí obchodovat a kdy?
   2. Jakou to nechává stopu?
   3. Platí to po nákladech, na nových datech a v různých režimech?
   4. Jaká struktura velikosti pozice přežije předčasný vstup?
   5. Počítej s tím, že výhoda časem zmizí.

   Kandidáti u BTC: likvidace (pokles OI), extrémní funding, expirace Deribitu (pá 08:00 UTC), expirace a roll CME, toky do spotových ETF, konec měsíce.
3. **Malý vzorek je šum.** Denní trend dává málo obchodů, takže je potřeba víc trhů (BTC + ETH + …).
4. **Ruina je konečný stav.** Optimalizujeme šanci, že účet přežije, ne průměr. Prop limity jsou absorpční hranice.
5. **Vždy porovnat se strategií bez výhody.** Hráč bez výhody, který neplatí poplatky, projde Topstep 50k asi ve 28 % případů (simulace autora), reální lidé v 16,8 %. Naše MC proto musí ukázat i nulovou strategii se stejnými pravidly a riziky.
6. **Pravidla firmy vybírají strategii.** Firmu volit podle toho, jak její pravidla sedí na strategii, a ověřit to simulací pro každou firmu zvlášť. Hull padl na 5% denním limitu, S6 na pravidle 30 dní bez obchodu.
7. **Stop nedefinuje riziko.** Velikost pozice musí přežít nejhorší historický hodinový pohyb bez porušení denního limitu. Stopy nedávat na kulatá čísla.
8. **Po propadu roste volatilita víc** (GJR). Volatilitu měřit rychleji (EWMA). Stres test: 12. 3. 2020, květen 2021, FTX 11/2022.
9. **Skryté riziko v chvostu.** Vysoká úspěšnost s drobnými zisky může být skrytý prodej pojištění. U každé strategie ukázat nejhorší den a stav trhu, ve kterém prodělává.
10. **Motivace prodejců.** Žádné placené kurzy, signály ani resety (pravidlo 0 Kč). Poplatek prop firmě až po papírovém obchodování.

## Dodatek 17.12. 12:45: heatmapy (Bookmap) a market maker
Zdroj: stejná TikTok série (@zscored), neověřeno. Ověřitelné odkazy z ní:
- Donier & Bouchaud 2015, "Why do markets crash? Bitcoin data offers unprecedented insights", PLoS ONE (graf „support price" před pádem BTC v dubnu 2013).
- Nanex: příklad s 20 000 akciemi Fordu (likvidita zrušena na 6 burzách během ~3 ms).
- Podíl obchodů mimo burzu v USA 50,6 % v roce 2025: ODHAD, neověřeno.

Co si bereme:
11. Zdi v heatmapě nejsou závazek. Stejnou barvu má skutečná poptávka i jeden účastník, který příkaz ruší a znovu zadává. BTC se obchoduje na mnoha burzách, takže žádná jedna kniha nevidí celý trh. Heatmapu jako vstupní signál nepoužijeme.
12. Market maker je „krátký volatilitu": když roste volatilita, likvidita mizí. Pro nás to znamená vyšší skluz u stopek právě při prudkých pohybech. V S6 v2 proto stres test se skluzem u stopek 5 / 20 / 50 bp.
13. Rychlostí nikdy nevyhrajeme (mikrosekundy proti ~250 ms člověka). Proto denní časový rámec, kde rychlost nehraje roli.
