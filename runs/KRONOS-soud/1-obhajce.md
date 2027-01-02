## Obhajoba: varianta D (nejdřív B, a jen když projde, doučit do dneška)

### 1. Nejsilnější argument
Za asi 45 minut (ODHAD) a 0 Kč zjistíme, jestli doučení přidá něco k log-HAR, a dosavadní test to nezjistil, protože model na volatilitu nikdo neučil.

### 2. Argumenty

| Tvrzení | Číslo | Zdroj |
|---|---|---|
| I nedoučený Kronos vychází po spojení s HAR nepatrně lépe, ale neprůkazně a pod laťkou | QLIKE −1,8 % (small), t −1,48; mini −0,6 %, t −0,47; laťka −5 % a t ≤ −2 | `docs/test-kronos-volatilita.md` ř. 11–14 |
| Model měl slabé podmínky | viděl asi 6 dní, HAR má 22; učil se další svíčku | tamtéž ř. 31 |
| Část chyby je z nastavení | ořez top_p dělá asi 40 % podcenění (40 dní, dodatečná diagnostika) | tamtéž ř. 21–29 |
| Doučení je levné | 1,35 s na krok, 2 000 kroků za 45 min (ODHAD) | `runs/KRONOS-soud/podklady.md` ř. 26–27 |
| Doučování jinde pomohlo, ale u jiného modelu | TimesFM; čten jen výtah | podklady ř. 31–32 |
| D chrání jedinou čistou zónu | PAPER od 1. 12. 2026 | `config/zony_dat.json` ř. 19–22 |

**Proč D:** B je levná brána. Sama nic nepotvrdí, protože na viděných datech je nejvýš „kandidát“ (`docs/strazce-dat.md` ř. 13–14). D přidává potvrzení na budoucích dnech jen tehdy, když je co potvrzovat.

**Navrhované podmínky B (můj návrh):**
- Jeden pokus, hlavní mini, stejná laťka.
- Cíl ln RV.
- Kdy přestat učit, se určí jen na datech do 2023 (např. rok 2023 stranou).
- Hodnotit od 7/2024. Leden až červen 2024 je už v původním tréninku Kronosu (`docs/kronos-volatilita-prereg.md` ř. 7).

**Doučení do dneška:** Vahám neublíží. Vezme ale možnost ověřit model na minulosti, takže zbývají jen budoucí dny, ODHAD 230, asi 11 měsíců (podklady ř. 28–29). Rovnou (C) bychom tak dlouho čekali na recept, o kterém nevíme nic. Po úspěšném B je to rozumné.

**Zdroj peněz:** Žádný. Předpověď volatility neobchoduje, nemá protistranu ani nuceného účastníka. Je to nástroj řízení rizika, ne výhoda, a nesmí se tak prodávat.

**Směr trhu:** Kvůli němu teď nedoučovat. Potřebuje vlastní předregistraci a odpověď na zdroj peněz.

### 3. Co uznávám
- **Největší slabina:** ani dokonalá předpověď nepřinesla S14f průkazný zisk. V letech 2019+ dala Sharpe 1,21 proti 1,06, ale interval rozdílu je −0,07 až +0,38. V letech 2012–2018 vyšla hůř, −0,52 proti −0,28 (podklady ř. 19–24). Strategie tam ovšem neměla co násobit.
- Propad při stejné volatilitě se nezlepšil: 20,6 % proti 19,1 % (ř. 25).
- Šance projít FTMO se neměřila. Užitek pro denní limit je jen neověřená možnost.
- Velký prokázaný krok je log-HAR proti σ14 (QLIKE 0,178 proti 0,370, `docs/vol-har-kontrola.md` ř. 12–15), a ten Kronos nepotřebuje.
- 4,1 milionu parametrů a ODHAD 160 tisíc svíček znamená riziko přeučení. 2 000 kroků je asi 100 průchodů, takže bez včasného zastavení nedávají smysl.

### 4. Co by mě přesvědčilo, že nápad je špatný
- B nezlepší QLIKE proti HAR aspoň o 5 % s t ≤ −2. Pak konec, bez druhého pokusu.
- Simulace FTMO s dokonalou předpovědí proti σ14 zvýší šanci na projití o méně než 2 procentní body (práh je můj návrh). Pak není proč doučovat ani při úspěšném B.
- Doučení zabere víc než půl dne práce nebo bude stát peníze.

**Doporučení soudci:** ano, ale jen jako levný pokus s nízkou prioritou a D s pevnou stopkou. Pokud má Duyův čas nebo čas relace lepší využití, je A obhajitelná, protože očekávaný přínos pro FTMO je malý.

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/Kronos|Kronos]]
- **Témata:** [[Mapa/Pojmy/Volatilita|Volatilita]] · [[Mapa/Pojmy/FTMO a challenge|FTMO a challenge]]
- **Stejný soud:** [[runs/KRONOS-soud/1-zalobce|KRONOS-soud: 1-zalobce]] · [[runs/KRONOS-soud/2-obhajce|KRONOS-soud: 2-obhajce]] · [[runs/KRONOS-soud/2-zalobce|KRONOS-soud: 2-zalobce]] · [[runs/KRONOS-soud/verdikt|KRONOS-soud: verdikt]]
- **Zmiňuje:** [[docs/test-kronos-volatilita|Test: Kronos jako předpověď volatility Nasdaqu (23. 12. 2026)]] · [[runs/KRONOS-soud/podklady|KRONOS-soud: podklady]] · [[docs/strazce-dat|Strážce dat (od 21. 12. 2026)]] · [[docs/kronos-volatilita-prereg|Kronos na Nasdaqu: umí předpovědět volatilitu lépe než náš HAR?…]] · [[docs/vol-har-kontrola|Předpověď volatility seance NQ (9:30–16:00 NY), jen data do 31. 12.…]]
<!-- /souvisi -->
