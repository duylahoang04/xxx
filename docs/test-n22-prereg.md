# N22: předregistrace testu „CLC“ (kontext, místo, potvrzení) z TikToku (23. 12. 2026, před spuštěním na skutečných cenách)

Zadání Duy 23. 12. 2026 16:08: otestovat strategii z [videa @tradingelder](https://vm.tiktok.com/ZN8VoQxx6/). Pravidla jsou z tohoto videa a dalších 18 videí autora.
Kód `scripts/test_n22.py`. ES 1 min 6/2010–11/2025 (rok 12/2025–11/2026 zůstává zavřený), NQ 1 min 6/2010–11/2026 (celé už viděné).

## Co autor říká
- **Kontext:** kde se dnes (přes noc) obchoduje proti včerejší value area. Nad ní jen nákupy, pod ní jen prodeje, uvnitř obraty na krajích.
- **Místo:** včerejší VAH (při růstu nejlepší první návrat), včerejší POC (poslední podpora), při klidu VAL a VAH.
- **Potvrzení:** na místě prodávající tlačí, ale cena už níž nejde (absorpce, vyčerpání), pak převezmou řízení kupující.
- **Stop** těsně za minimem absorpce. Půlka pozice ven na 1R a stop na vstup, zbytek na 2R.

## Náš přepis do pravidel
1. Včerejší profil 9:30–16:00 NY, 70 % objemu, koše 5 bp (stejná funkce jako S26). Noční profil 18:00–9:30.
2. Růst = noční POC i střed noční value area nad včerejším VAH. Pokles zrcadlově. Jinak klid.
3. Hranice platí, když den otevřel nebo cena předtím zavřela na správné straně. Dotyk mezi 9:30 a 15:00, každá hranice nejvýš jednou denně.
4. Potvrzení do 60 minut od dotyku na 5min svíčce: zavře nad maximem předchozí svíčky i nad hranicí, odhad převahy nákupů je kladný, předtím aspoň jedna svíčka s převahou prodejů a minimum od dotyku drží. Když cena propadne hranici o víc než 25 % šířky value area, hranice končí.
5. Vstup na otevření další minuty, stop 1 tick za minimem, 1R / 2R podle autora, konec 15:55. V jedné minutě má přednost stop.
6. Náklady FTMO v podílu z ceny: ES 1,10 bodu při 6 900 (1,6 bp), NQ 1,95 bodu při 25 000 (0,78 bp). Stejné riziko na obchod.

**Poctivě:** skutečný order flow (footprint, heatmapa) pro ES a NQ nemáme a byl by placený. Převahu nákupů odhadujeme z minutových svíček. Autorův cit pro čtení trhu otestovat nejde, jen mechanická verze.

## Zdroj peněz
Podle autora doplácejí prodávající, kteří na podpoře tlačí, uvíznou a musí krýt. To je **chyba lidí**: nic je nenutí ji opakovat a po zveřejnění má slábnout (McLean a Pontiff 2016). Nejbližší předchozí test S26 (návrat do value area na NQ) neprošel, Sharpe −0,01. Slabá odpověď, testuje se na Duyovo přání.

## Kontrola kódu (hotová, bez výsledku na skutečných cenách)
Zamíchané minuty ES 2014–2018 s náhodným znaménkem, 14 losování: −0,013 R ± 0,013 na obchod před náklady, tedy nula, jak má být. U nákupu naslepo −0,057 R kvůli pravidlu „přednost má stop“.

## Laťka (zamčeno), projde jen při 5 z 5, hlavní je ES, NQ se hodnotí zvlášť
1. 6/2010–2018: Sharpe ≥ 0,5.
2. Od 2019: Sharpe ≥ 0,5 a s dvojnásobnými náklady ≥ 0,3.
3. Přidá k S14f (půl na půl, stejná volatilita) aspoň 0,10 v obou obdobích a p < 0,10 za celek (bloky 20 dnů).
4. Okolí 27 nastavení (svíčka 3 / 5 / 10 min, hloubka 15 / 25 / 35 %, okno 30 / 60 / 90 min): střední Sharpe ≥ 0,5 v obou obdobích.
5. Strážce dat: deflated Sharpe ≥ 0,95 na 2019–11/2025.

## Jen popis, nerozhoduje
- Nákup naslepo hned při dotyku (stop 25 % šířky value area): přidává potvrzení něco? Do N jako 2 pokusy.
- Autorova tvrzení: 72 % ziskových dnů, profit factor 3,7.
- **BTC 5 min 2020–12/2026** se skutečným objemem kupujících (Binance), stejné hodiny: naslepo, odhad ze svíček, skutečný poměr. Porovnává se hrubé R na obchod. Do N jako 3 pokusy.
