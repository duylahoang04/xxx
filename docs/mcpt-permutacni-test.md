# Monte Carlo permutační test (MCPT) podle neurotrader888 / Masters

Zdroj: video neurotrader888 „4 kroky vývoje strategie“ (přepis vložil Duy 18. 12. 2026), repo
https://github.com/neurotrader888/mcpt (MIT, převzato do `vendor/mcpt/`), kniha T. Masters (2020).
Stav: **neověřený zdroj, nic netestováno.** Hodnocení podle protokolu neověřených zdrojů: B (originál
existuje, metoda je z recenzované knihy statistika, náš test zatím ne).

## Co video říká (4 kroky)
1. **In-sample excelence** – strategie musí být na trénovacích datech výborná a ne zjevně přeučená.
2. **In-sample permutační test** – zamícháme svíčky (zachová se začátek, konec, průměr, volatilita, šikmost,
   špičatost, korelace mezi trhy), na každé permutaci **znovu celou optimalizaci**, 1 000×.
   p = podíl permutací, kde vyšel stejně dobrý nebo lepší výsledek. Autor chce p < 1 %.
3. **Walk-forward test** – přeoptimalizace každých 30 dní na posledních 4 letech, výsledek na neviděných datech.
4. **Walk-forward permutační test** – permutují se jen data po prvním tréninku, walk-forward se zopakuje
   (200×+). 1 rok: p ≤ 5 %, 2+ roky: p ≤ 1 %.
Příklad: Donchian breakout na BTC 1h 2016–19 prošel krokem 2 (p 0,3 %), ale krokem 4 ne (p 22 %).
Rozhodovací strom (přeučený) krokem 2 neprošel.

## Co máme a co je nové
| Máme | MCPT přidává |
|---|---|
| Permutace v S6/S7: kruhový posun signálu vítěze vůči výnosům | Testuje **celý postup výběru** (optimalizace se opakuje na každé permutaci), takže měří zkreslení z dolování dat bez vzorce |
| DSR a PBO (analytická korekce na počet pokusů) | Neparametrická kontrola, nezávislá na předpokladu normality |
| Zamčený poslední rok (holdout) | Krok 2 vyřadí špatný nápad **dřív**, než sáhneme na validační data → šetří je |

## Slabiny, které musíme ošetřit, než to použijeme
- Permutace **ničí shlukování volatility** → u strategií s cílovou volatilitou (S6, S7, S9) je test příliš
  optimistický. Varianta: blokové míchání (bloky ~20 dní) nebo míchání v rámci režimů volatility.
- V ukázkách nejsou **náklady** (poplatky, spread, swap, slippage) → u nás vždy s náklady.
- p počítat jako (k+1)/(n+1), ne k/n (u 0 lepších permutací jinak vyjde nesmyslné p = 0).
- Počet pokusů projektu (efektivně ~104) se tím nesnižuje; MCPT doplňuje DSR, nenahrazuje ho.
- Výpočet je drahý (1 000 × optimalizace); s naším enginem (S6 ~ vteřiny) to jde, minutové strategie ne.

## Pomůže projít challenge?
Přímo ne: nenachází výhodu, jen rychleji a levněji odhalí, že výhoda není. Nepřímo ano: méně spálených
dat a méně falešných nadějí. Návrh: dát MCPT krok 2 jako povinné síto do společného testovacího enginu
pro každý další nápad (např. momentum poslední půlhodiny NQ+ES). Spustit jen se souhlasem Duye.

## Související video: „4 pravidla backtestu“ (přepis vložil Duy 18. 12. 2026, autor neuveden)
Hodnocení C: reklama na placený kurz, tvrzení „18 % za minulý měsíc“ a odkaz na Renaissance bez důkazu.
Obsah: citlivost parametrů (heatmapa), walk-forward, zátěžové testy (2× poplatky, 3× slippage, 2008/2020),
Monte Carlo přeházením pořadí obchodů. Vše už děláme (S6–S9, pravidla v7) kromě jedné věci:
- **Test zpoždění vstupu** (signál proveden o 1 bar / 1–5 dní později). Pokud výsledek zpoždění nepřežije,
  výhoda je křehká. Levné, přidat do enginu jako povinný řádek.
Pozor: přeházení pořadí obchodů nemění celkový výsledek, jen rozptyl propadu, a ignoruje závislosti mezi
obchody → u FTMO (denní limit) lepší blokový bootstrap denních výnosů, jak už děláme.

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/Permutační test|Permutační test]] · [[Mapa/Pojmy/Volatilita|Volatilita]] · [[Mapa/Pojmy/Přeučení|Přeučení]]
- **Zmiňuje ji:** [[docs/jak-backtest-lze|Jak backtest lže: kontrolní seznam před každým testem]]
<!-- /souvisi -->
