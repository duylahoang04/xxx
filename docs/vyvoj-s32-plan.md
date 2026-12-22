# Plán vývoje S32: jak zlepšit S14f, aniž bychom ladili na Nasdaqu (22. 12. 2026)

Duy 22. 12. 10:04: „pracuj na S14f… máš volnou ruku… zvýšit ziskovost… lepší výsledek než tvůj původní kolega“. Zamčeno commitem **před** prvním výpočtem variant.

## Proč takhle
Nasdaq 2010–11/2026 jsme viděli celý a zkusili na něm desítky úprav (N = 201). Vybrat z dalších úprav tu nejhezčí na Nasdaqu by dalo hezké číslo a žádný zisk.
Proto se zlepšení **vybírá na jiných trzích**, kde pásmo šumu před náklady taky vydělává (S20, S22, S29), a Nasdaq od 2019 ho uvidí až jednou na konci.

## Stupně
1. **Cizí trhy (výběr):** DAX (úplná data), CAC, FTSE, Hongkong, Austrálie, Nikkei, zlato, 12/2010–11/2025. Každý trh stejné riziko (vol za 60 dní), náklad 0,35 bp na stranu jako NQ.
   Varianta postupuje, když je Sharpe koše vyšší než základ s p < 0,10 (párový blokový bootstrap, bloky 20 dní) **a** zlepší aspoň 5 ze 7 trhů.
2. **Nasdaq do 2018 (potvrzení):** Sharpe po nákladech vyšší než S14f. ES a Dow do 2018 jen jako informace.
3. **Složení:** všechny varianty, které prošly 1 i 2, se spojí (velikosti se násobí, strop páky 4×), nejvýš 3. Spojení musí v kroku 1 i 2 porazit základ. Nic dalšího se nevybírá.
4. **Nasdaq 2019–11/2026:** vlastní předregistrace S32, jeden běh. Když nic nepostoupí, S32 se nespouští a napíšu, že zlepšení není.

## Varianty (8, víc se nepřidá; každá zvedá N)
Násobek velikosti se určí při vstupu a drží se do výstupu.
| Kód | Pravidlo | Zdroj | Kdo to platí |
|---|---|---|---|
| V1 | výstup až pod VWAP (short nad VWAP), ne už pod hranicí pásma | Maróy 2025, výstupy podle VWAP (jen abstrakt, [fórum](https://forums.bearbulltraders.com/topic/4002-improvements-to-intraday-momentum-strategies-using-parameter-optimization-and-different-exit-strategies/)) | méně zbytečných výstupů, méně nákladů |
| V2 | velikost = pohyb od včerejšího zavření / denní vol (σ14), mezi 0,5 a 1,5 | S14c-A; Baltussen a kol. 2021 ([PDF](https://www3.nd.edu/~zda/intramom.pdf)) | zajišťování dealerů a pákových fondů roste s velikostí pohybu |
| V3 | 1,5× když je součet posledních 5 denních výnosů záporný, jinak 0,5× (= RSI5 pod 50) | [Zarattini a kol. 2024](https://www.alexandria.unisg.ch/handle/20.500.14171/122124), část 4.5 | po poklesu mají dealeři spíš zápornou gammu |
| V4 | 1,5× po nejužším dni ze čtyř (NR4), jinak 1× | tamtéž, tab. 5 | lidé podcení další průraz |
| V5 | velikost = rozpětí prvních 30 minut / průměr 14 dní, mezi 0,5 a 1,5 | Gao a kol. 2018 (silnější při vyšší volatilitě a objemu) | nucené toky v živých dnech |
| V6 | 1,5× když obchod jde směrem nočního gapu, jinak 0,5× | Liu a Tse 2017 (noční výnos předpovídá konec dne na 12 indexech) | opožděné zajištění noční zprávy |
| V7 | kontrola každých 15 minut | citlivost pravidla ze studie | – |
| V8 | kontrola každých 60 minut | citlivost pravidla ze studie | – |

Čísla 0,5 / 1,5 / 5 / 14 jsou pevná a neladí se. Předpověď (ODHAD): projde V2, možná V1 nebo V5; čekaný zisk Sharpe +0,05 až +0,20.

## Dodatek po stupni 1 a 2 (22. 12., před dalším výpočtem)
Prošly V2 (p 0,0005, 6 ze 7 trhů) a V6 (p 0,044, 5 ze 7), obě i na Nasdaqu do 2018. Spojení V2+V6 prošlo také (p 0,0075).
**Úprava kvůli FTMO, ne kvůli výnosu:** součin obou násobků sahá od 0,25 do 2,25, tedy 9násobný rozdíl velikostí. FTMO zakazuje „substantially larger position sizes“ proti ostatním obchodům
([zakázané praktiky](https://ftmo.com/en/forbidden-trading-practices/)). Součin proto ořežu na stejné meze 0,5 až 1,5 (rozdíl nejvýš 3×). Kód `C` ve skriptu.
Tahle verze platí pro S32, i kdyby na cizích trzích vyšla o něco hůř, pokud pořád splní stupeň 1 a 2. Když nesplní, použije se samotná V2. Počet prohlédnutých variant 10.
