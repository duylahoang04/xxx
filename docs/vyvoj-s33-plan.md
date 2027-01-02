# Plán vývoje S33: model na klidné dny, kdy S14f ztrácí (22. 12. 2026)

Duy 10:37: další model má „doplňovat nedostatky S14f a ne se stejně jako ona chovat“, projít backtestem a přežít pokus o zabití. Duy 10:42: využít co nejvíc agentů a zdrojů, bez utrácení. Zamčeno commitem **před** prvním výpočtem.

## Co má doplněk umět
S14f vydělává, když se trh hodně pohne (9 % dní, +257 p. b.), a prodělává v klidných dnech (77 % dní, −228 p. b.; 2019–11/2026, 1 % denní vol). Chová se jako **koupená** pojistka proti velkému pohybu.
Doplněk je tedy ten, kdo pojistku **prodává**: malý zisk často, ztráta při otřesu. Nezávislost nestačí, musí vydělávat ve dnech, kdy S14f ztrácí.

## Rodiny (každá nejvýš 6 variant, všechny se počítají do N)
| | Nápad | Kdo platí a proč nemůže přestat | Data pro výběr (jen do 31. 12. 2018) |
|---|---|---|---|
| **A** | **Nákup po slabém zavření světových indexů**, držení do dalšího zavření | Kdo musí prodat na konci dne (margin, rizikové limity, pákové fondy), platí za okamžitou likviditu. Odměna roste se strachem na trhu: Nagel 2012 ([NBER 17653](https://www.nber.org/papers/w17653.pdf)); po výprodejích silný noční obrat, po růstech slabý: Boyarchenko, Larsen, Whelan ([NY Fed SR 917](https://www.newyorkfed.org/medialibrary/media/research/staff_reports/sr917.pdf)); poloha zavření v denním rozpětí: Pagonidis 2013, na datech 2009–2019 Pandey a Joshi ([arXiv 2306.12434](https://arxiv.org/abs/2306.12434)) | 13 indexů, které má FTMO, denně 1990–2018 (Yahoo) |
| **B** | Návrat měn a zlata k průměru v klidných nočních hodinách | kdo potřebuje směnit mimo hlavní hodiny | EUR, GBP, JPY 2012–2018, zlato 2010–2018, 1 min |
| **C** | Návrat rozdílu dvou indexů (NQ–ES, YM–ES, RTY–ES, DAX–CAC, DAX–Euro Stoxx) během dne | tok do jednoho indexu přes fondy, arbitráž ho srovná | 1 min 2010–2018 |
| **D** | Návrat uvnitř dne, jen když se čeká klidný den (nízký VIX, úzké rozpětí), mimo Nasdaq | dealeři s kladnou gammou nakupují poklesy a prodávají růsty (Baltussen a kol. 2021) | ES, YM, RTY, DAX, FTSE, CAC 1 min 2010–2018 |

## Varianty rodiny A (pevná čísla ze zdrojů)
IBS = (zavření − minimum) / (maximum − minimum). Nákup na zavření, prodej na dalším zavření, pokud signál netrvá.
A1 IBS < 0,2. A2 = A1 a denní pokles větší než 1 σ (20 dní). A3 = A1 se stálou částkou místo stálého rizika (víc sází, když je trh divoký). A4 RSI(2) < 10, držet do zavření nad průměrem 5 dní (Connors).
A5 = A1, držet do IBS > 0,8. A6 = A1 a navíc short při IBS > 0,8.
Koš: tři regiony (USA, Evropa, Asie) se stejným rizikem, uvnitř regionu rovným dílem. Riziko pozice podle vol za 20 dní.

## Náklady
Dnešní swap FTMO za každou noc (ftmo.com/wp-json/ftmo/symbols, 22. 12. 2026: long 1,0–2,8 bp za noc podle indexu), v pátek 3×; spread a skluz 1,0 bp na stranu (ODHAD), malé trhy (Španělsko, Nizozemsko, Hongkong, Austrálie, Russell) 2,0 bp.
Dividendy se nepočítají (mírně proti nám).

## Kdo postoupí
1. Čistý Sharpe > 0,5 v obou polovinách výběru (do 2004 a 2005–2018; u minutových dat dvě poloviny vzorku), kladný aspoň ve ⅔ trhů.
2. Přidává proti pouhému držení: alfa t ≥ 2,5.
3. **Doplňuje S14f:** ve ztrátových dnech S14f do 2018 kladný součet po nákladech a společný účet má vyšší Sharpe než S14f.
4. Vítěz = nejvyšší horší z obou polovin. Postupuje nejvýš jeden model z rodiny A a jeden z B až D.

Potom soud, předregistrace S33 a **jeden** zamčený běh na 2019–11/2026, pak pokus o zabití a nezávislý přepis. Když nic nepostoupí, řeknu to.
Předpověď (ODHAD): postoupí A1 nebo A2, Sharpe v testu 0,4–0,8. B–D spíš padnou na nákladech.

## Dodatek po rodině A (22. 12., před výpočtem rodiny E)
**Rodina A neprošla:** koš 13 indexů po nákladech A1 −0,65, A2 −0,63, A3 −0,41, A4 0,07, A5 −0,37, A6 −1,53. Po roce 2005 je obrat po slabém zavření jen v USA (18–23 bp) a v Japonsku, v Evropě není. Samotné USA (dodatečný pohled, 4 varianty navíc do N): A1 0,69 za 2005–2018, ale ve ztrátových dnech S14f nevydělává (−0,02 sd) a společný účet zlepší jen 1,16 → 1,24. Nepostupuje.

**Rodina E: obrat nočního pohybu u velkých akcií, tržně neutrální.** Každý den na otevření koupit akcie, které přes noc nejvíc klesly proti ostatním, a prodat ty, které nejvíc vzrostly; zavřít tentýž den. Bez swapu, bez sázky na směr trhu, obchod každý den.
Kdo platí: kdo chce hned po otevření provést příkazy nahromaděné přes noc; market makeři za to chtějí odměnu (Della Corte, Kosowski, Wang: Market Closure and Short-Term Reversal, shrnutí [CXO Advisory](https://www.cxoadvisory.com/technical-trading/overnightintraday-return-reversal-trading/)).
Trhy: americké akcie z nabídky FTMO. Data Yahoo denně, výběr 2005–2018, poloviny 2005–2011 a 2012–2018. Páka na akcie je u FTMO Swing jen 1:1, součet pozic tedy nejvýš 100 % účtu.
Náklad 2 bp na stranu (komise 0,4 bp z ftmo.com + půl spreadu a skluz 1,6 bp ODHAD). Varianty: E1 váha úměrná odchylce noci od průměru; E2 pět nejslabších proti pěti nejsilnějším; E3 = E1 vydělená vol noci za 60 dní; E4 = E3 bez akcií s pohybem nad 3 σ (zprávy).
Slabina předem: otevírací cena z Yahoo je aukce, CFD se plní o chvíli později za horší spread. Výběr akcií je dnešní (přežily), u neutrálního portfolia to vadí méně.

## Výsledky rodin B–E a dodatek s rodinou F (22. 12., před výpočtem rodiny F)
- **B (měny a zlato v noci), C (rozdíl dvou indexů), D (návrat v klidných dnech):** neprošlo nic, 18 variant, všechny po nákladech záporné. Noční návrat měn i nočního rozdílu indexů existuje, ale je menší než náklady. D2 je jen zrcadlo S14f.
- **E (obrat nočního pohybu akcií):** na denních datech E2 čistě 1,64 a E4 1,54, **ale je to klam**. Signál i nákup tam byly za stejnou otevírací cenu. Na minutových datech (signál před otevřením, nákup o minutu později) od roku 2012 čistě −0,1 až −0,9; po 15 minutách nezbyde nic ani hrubě. Zamítnuto.
- Nová data zdarma: minutové ceny všech amerických akcií 1992–3/2026 ([Hugging Face mito0o852/OHLCV-1m](https://huggingface.co/datasets/mito0o852/OHLCV-1m)), licence neuvedena → jen výzkum, do repa se nedávají.

**Rodina F: pohyb jednotlivých akcií, když index stojí.** S14f prodělává, když se nehýbe index. Jednotlivé akcie se ale hýbou i tehdy (výsledky firem, zprávy). Proto pravidlo S14f na akciích, u F2 a F3 očištěné o pohyb trhu (akcie proti SPY).
Kdo platí: kdo na zprávu reaguje pomalu, a velký fond, který musí nakoupit nebo prodat dnes a rozkládá to do celého dne. Velký objem na začátku dne = informace, pohyb pokračuje; malý objem = tlak bez informace, pohyb se vrací (Llorente a kol. 2002). Akcie „ve hře“: Zarattini, Barbon, Aziz 2024 ([SSRN 4729284](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4729284)).
**Výběr bez akcií FTMO:** každý rok 100 akcií s nejvyšším obratem v předchozím prosinci (tedy i ty, které později zkrachovaly), bez fondů a bez titulů z nabídky FTMO. 2005–2018, poloviny do 2011 a od 2012.
Akcie z nabídky FTMO uvidí model až v zamčeném testu 2019–3/2026.
Varianty (5): F1 pásmo šumu S14f na každé akcii; F2 totéž na poměru akcie/SPY; F3 = F2 jen u akcií s objemem prvních 30 minut ≥ 1,5násobek 14denního průměru; F4 = F1 se stejným filtrem objemu;
F5 směr první pětiminutovky, vstup 9:35, stop 10 % ATR(14), držet do konce, 20 akcií s nejvyšším relativním objemem.
Riziko akcie 2 %/σ14, stejným dílem (dělí se nejméně 10), součet pozic nejvýš 100 % účtu. Náklad 2 bp na stranu, SPY 0,5 bp (ODHAD). Kritéria stejná jako výše. Předpověď (ODHAD): F3 nejlepší, čistý Sharpe 0,3–0,8.

**Výsledek F (22. 12.): neprošlo nic.** Čistý Sharpe 2005–2018: F1 −2,72, F2 −9,67, F3 −2,54, F4 −1,00, F5 −0,45. Jediná stopa je F5 (průlom první pětiminutovky u akcií s velkým objemem): hrubě 2,20, od 2012 hrubě 3,15, ale vydělá 1,66 bp na stranu a náklad je 2 bp.
**Dodatek F6 (před výpočtem):** studie tvrdí, že čím větší relativní objem, tím větší zisk. Když to platí, musí zisk na obchod růst s objemem. Zkusím F5 s objemem první pětiminutovky aspoň 1,5×, 2× a 3× průměru (počítá se jako 3 pokusy). Kontroly, které výběr nemění: bez stopu, stop s plněním o 5 bp horším, vstup o minutu později. Pokračuje se jen tehdy, když zisk na stranu roste a u některé hranice přesáhne 4 bp (dvojnásobek nákladu).

**Výsledek F6: neprošlo.** Zisk na stranu roste jen do 1,5× (1,66 → 2,10 → 2,21 → 2,42 bp), pod hranicí 4 bp. Kontroly to potvrdily: 83 % obchodů skončí na stopu, stop s plněním jen o 2 bp horším sebere 40 % zisku, o 5 bp horším všechen, vstup o 5 minut později taky většinu. Zisk stojí na přesném plnění v první minutách po otevření, a to CFD nedá. Rodina F uzavřena (8 pokusů).

## Rodina G: prémie za pojištění proti pohybu (22. 12., před výpočtem)
Rodiny A–F ukázaly totéž: vsadit na klid přes samotnou cenu (nakupovat propady, prodávat růsty) nic nevydělává, protože za to nikdo neplatí. **Za klid platí jen ten, kdo si kupuje pojištění: kupci opcí.** Jejich cena je dlouhodobě vyšší než skutečné pohyby (Carr a Wu 2009, [Variance Risk Premiums](https://doi.org/10.1093/rfs/hhn038); Israelov a Nielsen 2015, Covered Calls Uncovered). Fondy pojištění kupovat musí, proto prémie nemizí jako chyba lidí.
**Omezení předem:** opce ani VIX FTMO nemá. Kdyby rodina prošla, je to model mimo FTMO (vlastní účet), a rozhodnout o tom může jen Duy. Test je zdarma a řekne, jestli ty dveře stojí za to.
Data: denní indexy strategií burzy [Cboe](https://www.cboe.com/us/indices/) (zdarma), od výnosu odečtený úrok z pokladničních poukázek. Do 2018, poloviny do 2004 a od 2005 (G4 a G5 kratší, poloviny podle délky).
Varianty (5): G1 iron condor CNDR; G2 iron butterfly BFLY; G3 prodej putů PUT bez podílu trhu (beta z předchozích 60 dní); G4 totéž týdně WPUT; G5 prodej krátkých futures VIX (XIV, Yahoo) bez podílu trhu.
Náklady (ODHAD): 4 bp za měsíční obnovu, 2 bp za týdenní, G5 5 bp za den obratu 5 %. Kritéria stejná jako u ostatních rodin, navíc ukázat nejhorší den a nejhlubší propad, protože prodej pojištění má malé zisky a velké ztráty.
Předpověď (ODHAD): G3 čistý Sharpe 0,4–0,7, kladné ve dnech, kdy S14f ztrácí; nejhorší den horší než 5 denních odchylek.

**Výsledek G: neprošlo, ale poučné.** Prodej pojištění má přesně ten tvar, který hledáme: ve dnech, kdy S14f ztrácí, vydělává (+0,08 denní odchylky, t 2,5) a korelace je −0,15 až −0,21. Jenže od roku 2011 za něj trh neplatí: čistý Sharpe od 12/2010 je −0,15 (CNDR), −0,41 (BFLY), −0,25 (PUT), −0,74 (WPUT) a −0,34 (VIX). Do roku 2004 byl u CNDR 0,52. Denní data PUT začínají až rokem 2007 a místo XIV (Yahoo ho už nemá) je SVXY.
Dveře „vlastní účet s opcemi“ tedy zatím nestojí za peníze.

## Rodina H: ropa, stříbro a plyn uvnitř dne (22. 12., před výpočtem)
Když klid sám nevydělává, zbývá druhá cesta: zdroj zisku, který s Nasdaqem nesouvisí a vydělává i ve dnech, kdy S14f ztrácí. Komodity byly dřív odmítnuté jen odhadem nákladů, bez testu.
Kdo platí: producenti a spotřebitelé, kteří se musí zajistit hned po zprávě o zásobách, a pomalí účastníci; u ropy je pohyb uvnitř dne doložený (Wen, Gong, Ma, Xu 2021, [Intraday momentum and return predictability: Evidence from the crude oil market](https://doi.org/10.1016/j.econmod.2020.03.004)).
Data: minutové ceny fondů USO, SLV a UNG 2006–2018 (stejný zdroj jako F), 9:30–16:00 New York. Poloviny do 2012 a od 2013.
Varianty (5): H1 pravidla S14f na ropě, H2 na stříbře, H3 na plynu, H4 ropa jen ve středu po zprávě EIA (směr 10:30–10:35, vstup 10:35, držet do 16:00, bez týdnů s pondělním svátkem), H5 průměr H1–H3 stejným rizikem.
Náklad na stranu (ODHAD): ropa 3 bp, stříbro 3 bp, plyn 10 bp. Kritéria stejná. Předpověď (ODHAD): H1 hrubě 0,5–1, čistě pod 0,5.

**Výsledek H (22. 12.):** podle zamčených nákladů neprošlo nic, ale **ropa je první nezávislá stopa**: hrubý Sharpe 1,44 (do 2012 1,28, od 2013 1,60), korelace s S14f 0,05. Při nákladu 3 bp na stranu zbude 0,27, při 2 bp 0,66 a s S14f dohromady 1,49 proti 1,25, při 1,5 bp 0,86 a dohromady 1,62. Stříbro hrubě 1,10 (čistě −0,17), plyn −1,80, středeční EIA −0,33.
O ropě tedy rozhoduje skutečný náklad na FTMO, a ten neznáme (3 bp byl ODHAD). Laťka: spread a skluz dohromady nejvýš 2 bp na stranu.
**Dodatek H6–H8 (před výpočtem):** ověřit ropu na jiných datech a v jejích domácích hodinách. Data HistData (WTI a Brent, minutově, 11/2010–2018). H6 WTI 9:30–16:00 (kontrola H1 na skutečné ropě), H7 WTI v domácích hodinách burzy NYMEX 9:00–14:30, H8 Brent 9:30–16:00. Objem v datech není, VWAP se počítá stejnou vahou každé minuty. Pravidla S14f beze změny. Potvrzeno jen tehdy, když H6 i H8 mají hrubý Sharpe aspoň 1 a při 2 bp aspoň 0,5.

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/S33|S33]]
- **Témata:** [[Mapa/Pojmy/Swap a držení přes noc|Swap a držení přes noc]] · [[Mapa/Pojmy/Zprávy a události|Zprávy a události]] · [[Mapa/Pojmy/Návrat k průměru|Návrat k průměru]]
- **Zmiňuje ji:** [[docs/strategie-s33-prereg|S33 předregistrace: ropa WTI uvnitř dne (zamčeno 23. 12. 2026 před…]] · [[docs/test-s33|S33: hledání modelu, který doplní S14f (22. 12. 2026)]] · [[runs/S33/podklady|S33: podklady]]
<!-- /souvisi -->
