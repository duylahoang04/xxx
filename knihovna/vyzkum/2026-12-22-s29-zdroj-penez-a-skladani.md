# Zdroj peněz (DAX a domácí seance) + skládání nastavení – jen literatura, 22. 12. 2026
Žádná cenová data jsem neotevřel, vlastních variant 0. Čtení: **C** = text (relevantní kapitoly a tabulky), **A** = jen abstrakt, **Ú** = jen úryvek, **R** = převzato z našeho repa.

## A) Kdo platí za intradenní trend na DAX?

**Odpověď do předregistrace (3 věty):**
1. Na druhé straně stojí hlavně drobní obchodníci s pákovými produkty na DAX, kteří během dne sázejí proti pohybu [1, 2]; typ výhody je proto **chyba lidí**, ne prokázaný nucený účastník.
2. V průměru prodělávají, ale hlavně na spreadu emitenta, ne na špatném načasování [1], takže že platí právě nám, je hypotéza; přestat mohou, do protisměru je však tlačí i konstrukce produktu bez jejich úmyslu [2], a nucené toky (zavření zajištění po knock-outu [3], pákové ETF [5]) jsou na DAX nezměřené, nebo zanedbatelné.
3. Počítáme se slábnutím (−58 % po zveřejnění, McLean & Pontiff, R): očekávaný Sharpe ~0,3 (ODHAD: 0,66 × 0,42) a i po úspěchu nejvýš status KANDIDÁT jako S20.

**Síla důkazu:** efekt poslední půlhodiny na DAX **střední** · pásmo šumu na DAX **slabá** · kdo platí **slabá**.

**Ostatní indexy (FTSE, CAC, Euro Stoxx, Nikkei, Hang Seng, ASX):** platí stejná hypotéza „chyba lidí / pomalé dorovnání“, ale plátce tam doložený nemáme vůbec a síla efektu se liší: nejsilnější Euro Stoxx, střední FTSE, CAC a Nikkei, u ASX si studie odporují [6, 10] a na Hang Sengu se efekt nenašel [11].

| Tok na DAX | Co je doloženo | Směr | Verdikt |
|---|---|---|---|
| Drobní v opčních listech (EUWAX 2014, 107 003 obchodů) [1] | po růstu o 0,14 % za 15 min klesnou do 2 h nákupy callů o 36 % a prodeje putů o 55 %; ztráta na spreadu > 1 % vkladu; načasování nad 15 min je mírně **kladné** | proti pohybu, brzdí ho | protistrana ano, plátce neprokázán |
| Knock-out certifikáty [2, 3, 4] | burzovní obrat 2025: 41,2 mld EUR = 54 % všech certifikátů; pákové na indexy 23,6 mld. Zajištění autoři popisují jako statické (forward), po knock-outu má emitent až 3 h na zavření | po knock-outu ve směru pohybu | jediný nucený tok, který by mohl být velký; **velikost nikdo nezměřil** |
| Pákové ETF na DAX [5, 6] | 7 fondů, 468 mil. EUR; vzorec A·x(x−1)·r → **12,5 mil. EUR na 1% pohyb**, tj. ~0,06 % denního obratu FDAX (~21 mld EUR, ODHAD) | ve směru, u konce dne | zanedbatelné |
| Opce ODAX, denní ODAP [7] | září 2026: ODAX 1 003 541, ODAP 73 121 kontraktů (7 %). Vliv gammy doložen jen pro S&P 500 [6]; u akcií z DAX zajištění opcí pohyb posiluje, diskontních certifikátů tlumí [8] | neznámý | nepoužít jako důvod |
| Závěrečná aukce Xetra [9] | 22 % obratu akcií DAX (2025); futures kolem závěru podobnou koncentraci nemají | – | běží až po 17:30, trend dne nevysvětluje |

**Síla efektu (poslední půlhodina, vše hrubě).** Baltussen a kol. [6], futures do 5/2020, β zbytku dne (t) / R² mimo vzorek: DAX 3,42 (6,3) / 0,42 % · Euro Stoxx 4,98 (7,6) / 3,67 % · FTSE 4,28 (7,4) / 2,03 % · CAC 4,07 (6,4) / 0,85 % · Nikkei 2,70 (3,7) / 1,20 % · ASX 1,05 (1,7) / −0,13 % · pro srovnání NQ 6,36 (8,0) / 3,76 %. Na samotném indexu DAX (ne futures) je efekt slabší: 2,05 (3,0) / 0,66 %. Hang Seng ve vzorku není; studie APAC tam momentum nenašla [11]. Li a kol. naopak u Austrálie efekt mimo vzorek našli (R² 1,23 %).

**Důkazy pro**
- Li, Sakkas, Urquhart [10], DAX 2005–2017: Sharpe 0,73 v USD, 0,54 v EUR. Vychází to na ~1,6, resp. ~1,1 bp hrubě na obchod (můj přepočet); naše náklady kolem dokola jsou ~0,7 bp (1,73 b při DAX ~25 000, ODHAD).
- Zarattini a kol. [12], FAQ Q13, **pásmo šumu** na 12 akciových futures 2007–9/2024: 8 nepojmenovaných má Sharpe 0,16–1,09, průměr 0,66, všechny kladné. Autoři názvy skryli, takže DAX (ani to, že jsou všechny mimo USA) nelze potvrdit; náklady futures neuvedeny.

**Důkazy proti**
- Li a kol.: Německo **mimo vzorek nejednoznačné** (R² −0,64 %; jeden test nevýznamný 1,02, druhý významný na 5 % 7,32); bez krize 2007–09 R² jen 0,19 %. Čistý výsledek po nákladech neuvádějí.
- ORB na DAX CFD 2015–6/2026 [13] (blog, nerecenzováno): hrubě +0,116 R (t 2,4), po nákladech 2,5 b **−0,038 R** (t −0,8). Klinger (R): +0,05 R mimo vzorek, náhodná strana −0,01 R.
- Baltussen i Li měří jen poslední půlhodinu. Že trend začíná dřív, opírá Zarattini jen o vlastní pozorování na SPY.
- SPY po zveřejnění (R, abstrakty): Paz Sharpe 0,39; Delgado −0,46 za 9/2025–8/2026.
- Veřejnou replikaci pásma šumu přímo na DAX jsem nenašel.

## B) Skládání místo výběru jednoho nastavení

**Závěr:** skládat ano, ale jako pojistku proti smůle a přeučení, ne jako zdroj zisku. Reálně čekej **+5 až +10 % Sharpe proti průměrnému nastavení** (0,66 → ~0,70; ODHAD) a **méně, než ukáže nejlepší nastavení v backtestu**.

| Zdroj | Co dokládá | Čtení |
|---|---|---|
| Hoffstein, Sibears, Faber 2019 [14] | rovnoměrné rozdělení do N posunutých termínů snižuje štěstí na načasování o 1/N; rozdíly mezi termíny se nemají v čase vracet | A |
| Hoffstein, Faber, Braun 2020 [15] | momentum, 6 termínů: 6,1–7,9 % ročně. Složenina 6,7 % = přesně průměr, volatilita 20,7 vs. 21,0 % → **ubyde náhoda, výnos nepřibude** | C |
| Zarattini, Pagani, Barbon 2025 [16] | 9 oken Donchian na BTC, stejné váhy: Sharpe 1,58; průměr jednotlivých 1,37 (+15 %), ale **až 4. místo z 10**; tabulka bez nákladů | C |
| Hurst, Ooi, Pedersen 2013 [17] | 3 horizonty trendu: 1,26 / 1,43 / 1,52 → složeno 1,79 (+28 % proti průměru); korelace jen 0,4–0,6, hrubě | C |
| Bailey a kol. 2016 [18] | výběr nejlepší z 8 800 variant na náhodných datech: Sharpe 1,27 v minulosti, pravděpodobnost přeučení 55 %. Skládání netestují | C |
| DeMiguel a kol. 2009 [19] | žádný ze 14 optimalizačních modelů neporáží 1/N soustavně mimo vzorek (portfolia, ne parametry) | A |
| Baltas & Kosowski [20] | volba pravidla a odhadu volatility snižuje obrat; **skládání nedokládají, necitovat na to** | A |
| Newfound 12/2019 [21] | vybírat okno podle minulého výkonu nepřineslo soustavné zlepšení proti prostému průměru | C |
| Proti: Valeyre 2025/26 [22] | na trend stačí jeden EMA; složitý koš ukazatelů sám svádí k vybírání | C (úvod, závěry) |

**Výpočet:** Sharpe složeniny ≈ průměrný Sharpe × √(N / (1 + (N−1)·ρ)). Pro mnoho variant: ρ 0,9 → +5 %, ρ 0,8 → +12 %, ρ 0,5 → +41 %. Naše varianty jsou téměř tatáž strategie, takže ρ 0,8–0,9 (ODHAD, ověřit na datech do 2018).

**Co skládání NEopraví:** mizející výhodu (všechny varianty slábnou naráz), náklady (jen o kolik se vzájemně vyruší pokyny), chybný základní nápad, společný režim trhu ani denní limit FTMO v den, kdy se spletou všechny varianty.

### Nastavení dané literaturou (nic nevybírat z dat)
| Rozměr | Hodnoty | Odkud |
|---|---|---|
| Okno pásma | 5, 10, 14, 20, 25, 30, 60, 90 dní (všech 8) | [12] Q6; Sharpe na SPY 1,23–1,50 |
| Šířka pásma | 0,5 až 2,0 po 0,1 (všech 16) | [12] obr. 9; na SPY vrchol 1,5, kraje slabší |
| Čas rozhodnutí | krok 30 min beze změny, posuny 0/5/10/15/20/25 min | krok [12]; princip všech posunů [14]; **počet 6 je naše volba**, literatura ho nedává |
| Váhy | stejné, pozice = průměr cílových pozic | [16], [19] |

- 8 × 16 × 6 = 768 dílčích modelů, ale **jeden** pokus do N. Původní nastavení (14 dní, šířka 1, HH:00/HH:30) spočítat jen jako kontrolu = +1 do N.
- Mřížku neořezávat: vynechat slabé kraje by byl výběr podle výsledku na SPY. Cena: průměr přes šířky je na SPY ~1,25 proti ~1,32 u šířky 1 (odečteno z grafu, ODHAD).
- Pokyny dílčích modelů před obchodem sečíst, náklady počítat z čisté změny pozice.

## Co se nepovedlo ověřit
- Dopad knock-outů na futures DAX: žádná studie. Hongkongská obdoba (Lei, Yick, Ma 2020, Ú) řeší akcie a aukce, ne futures.
- Znaménko gammy dealerů na DAX; pákové ETP a faktorové certifikáty (obrat 6,5 mld EUR, 2025) v součtu pákových fondů chybí.
- Farkas & Váradi: abstrakt říká jen „akciový index“, DAX je z úryvku vyhledávače. Data [1] jsou z roku 2014 a jde o opční listy, ne knock-outy.
- Plné texty DeMiguel, Baltas & Kosowski, Hoffstein 2019, Limkriangkrai (nedostupné) a placené články Concretum.
- **Pozor na únik:** [12], [13] a Klinger obsahují výsledky po roce 2018. Nesmí podle nich nikdo měnit pravidla testu na DAX.

## Zdroje
1. Baule, Frijns, Schlie 2024, J. Futures Markets 44, https://doi.org/10.1002/fut.22536 – C
2. Farkas, Váradi 2021, J. Empirical Finance 63, https://doi.org/10.1016/j.jempfin.2021.07.001 – A
3. Scholz, Baule, Wilkens 2005, Kredit und Kapital 38, https://doi.org/10.3790/ccm.38.1.87 – C (zajištění); Lobe, Röder 2011, https://doi.org/10.3790/kuk.44.2.217 – C (části)
4. BSW, burzovní obraty 2025, https://www.derbsw.de/static/85024da2f522eb0ed53016d656531c25/BSW_Boersenumsaetze_2025_Gesamtjahr_88313de2fe.pdf – C
5. justETF, velikosti fondů 22. 12. 2026: LU0252634307 (176), LU0411075376 (59), DE000A0X8994 (30), LU0292106241 (121), LU0411075020 (57), FR0010869495 (21), FR0010791178 (4 mil. EUR), https://www.justetf.com/en/etf-profile.html?isin=LU0252634307
6. Baltussen, Da, Lammers, Martens 2021, JFE 142, https://www3.nd.edu/~zda/intramom.pdf – C (abstrakt, tab. 4–5, kap. 4.2, B1, C1–C2; zbytek z karty v repu; vzorec pákových ETF podle Cheng & Madhavan)
7. Eurex, statistika 9/2026, https://www.eurex.com/resource/blob/5619300/123b20220f20deb12dc1bbf726359039/data/monthlystat_202609.pdf – C (tabulky). FDAX 741 599 kontraktů; obrat = ODHAD (22 dnů, 25 EUR/bod [Z PAMĚTI], DAX ~25 000)
8. Fischer 2019, Uni Passau B-35-19 (akcie DAX 2006–2013), https://www.wiwi.uni-passau.de/fileadmin/dokumente/fakultaeten/wiwi/dekanat/pdf_Passauer_Diskussionspapiere/BWL/B-35-19_-_How_Dynamic_Hedging_Affects_Stock_Price_Movements_Evidence_from_German_Option_and_Certificate_Markets.pdf – C (části)
9. Deutsche Börse, odpověď IOSCO 14. 8. 2026, https://www.deutsche-boerse.com/resource/blob/5452210/8bc44e3f1a5243573490b78fd61a221b/data/20260814_DBG%20response%20to%20IOSCO%20Consultation%20Report%20on%20Regulatory%20Considerations%20and%20Good%20Practices%20on%20the%20Evolution%20of%20Market%20Liquidity%20During%20the%20Trading%20Day.pdf – C (části)
10. Li, Sakkas, Urquhart 2022, J. Financial Markets 57, https://centaur.reading.ac.uk/95566/ – C (tab. 3–6, B1–B2)
11. Market intraday momentum: APAC evidence 2023 (Limkriangkrai a kol.), Pacific-Basin Finance J., https://doi.org/10.1016/j.pacfin.2023.102086 – A
12. Zarattini, Aziz, Barbon, Beat the Market, SFI 24-97, https://alexandria.unisg.ch/server/api/core/bitstreams/a99aba00-f967-49b3-aceb-f544dc386e0b/content – C (kap. 3–4.4, Q6, Q13, Q14)
13. Blog MQL5, 25. 9. 2026, https://www.mql5.com/en/blogs/post/776235 – C
14. https://doi.org/10.3905/jii.2019.1.070 – A
15. https://new.epsilontheory.com/download/43455 – C (části)
16. https://concretumgroup.com/wp-content/uploads/2026/02/Catching-Crypto-Trends.pdf – C (kap. 4–5)
17. https://images.aqr.com/-/media/AQR/Documents/Insights/Journal-Article/Demystifying-Managed-Futures.pdf – C (tab. 1–2)
18. https://www.davidhbailey.com/dhbpapers/backtest-prob.pdf (verze 2/2015) – C (kap. 5–7)
19. https://doi.org/10.1093/rfs/hhm075 – A
20. https://doi.org/10.1002/9781119599364.ch3 – A
21. https://blog.thinknewfound.com/2019/12/timing-trend-model-specification-with-momentum/ – C (části)
22. https://arxiv.org/abs/2504.10914 – C (části)
- R: Klinger, Paz, Delgado v knihovna/vyzkum/2026-12-22-rok2026-evropa-asie.md; McLean & Pontiff v CLAUDE.md repa.

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/DAX|DAX]] · [[Mapa/Pojmy/SP500|SP500]] · [[Mapa/Pojmy/Asijské trhy|Asijské trhy]]
- **Zmiňuje:** [[knihovna/vyzkum/2026-12-22-rok2026-evropa-asie|Rok 2026: Evropa a Asie (GER40, UK100, EuroStoxx, JP225, Hang Seng,…]]
- **Zmiňuje ji:** [[docs/strategie-s29-prereg|S29 předregistrace: pásmo šumu (S14f beze změny) na DAX a dalších…]]
<!-- /souvisi -->
