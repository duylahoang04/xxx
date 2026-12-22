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
