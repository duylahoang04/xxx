# Doplněk k S14f – téma INTERNÍ (co už v projektu leží a co bylo dodáno) – 2026-12-22

## 1. Závěr
1. **Nula kandidátů, kteří splní celou bránu.** Dodaná videa, účty a rešerše nejsou zbytečné (daly nám testy S10, S15, S16, S17, S19 a S26), ale nic netestovaného v nich nemá doložený zisk po nákladech FTMO.
2. **Jedno zamítnutí bylo možná předčasné: „Turnaround Tuesday“ (TT, S15).** Na NQ 2019–11/2025 měla čistý Sharpe 0,98 a permutaci p 0,002. Na zahraničních indexech se netestovala kvůli chybějícím datům, a ta už v projektu jsou. Proti mluví neprůkazná alfa (t 1,7) a málo obchodů.
3. U čtyř dohledaných nápadů (plyn, ropa, kulatá čísla, AUD/NZD) důkazy nestačí: dva sní náklady, jeden nejde bez spreadu posoudit, jeden nemá studii.

## 2. Co jsem prošel
- **Repo:** MOZEK, docs (videa, slepá místa, zdroje, testy S10–S32), 32 výtahů videí, ~45 karet, REGISTR a kovaalpha, v5–v7, knihovna/vyzkum. Z knihovna/kvant a z rešerší ml-ai, metodika a risk-challenge jen části o strategiích. Z /mnt/project-files odkazy, strategie, neoverene. Videa jen přes výtahy, znovu jsem je nepouštěl.
- **Web:** dotazy přes `scripts/hledej_studie.py` a běžné hledání (přesný počet jsem nevedl). Hloubka čtení je u každé studie níže.
- Žádný backtest ani nový pohled na výnosy. Čísla S15 jsou z už hotového testu. Krypto vynecháno (vlastní vlákno).
- Spready FTMO pro HK50, JP225, UK100, USOIL a NATGAS jsem veřejně nenašel, veřejný ticker na webu FTMO neposlal žádná data. „GoMarkets“ = [průměry jiného brokera](https://gomarkets.com/en/accounts-and-pricing/spreads), jen pro představu.

## 3. Kandidáti, které jsem dohledával
| Pravidlo | Zdroj (hloubka) | Kdo platí | Hrubě bp/obchod vs náklad | Po zveřejnění | Obch./rok | Klidné dny? | Skrytý ocas | Data | Známka |
|---|---|---|---|---|---|---|---|---|---|
| **TT na zahraničních indexech:** pondělí long pod 40denním průměrem, prodej v úterý | `docs/test-s15.md`; mechanismus [Baltussen, van Bekkum, Da 2019](https://www3.nd.edu/~zda/Indexing.pdf) (části) | tlak indexových produktů, který se druhý den vrací (pro TT jen domněnka) | NQ 55 vs ~3–6 vč. swapu (ODHAD) | Sharpe NQ 1,23 → 0,67 (půlky 2019–2025) | ~15 na trh | neměřeno | ano: long přes noc bez stopu | máme (`data/s29`, `data/s31`) | **C+** |
| IBS totéž: koupit u zavření při IBS < 0,2 | S15; [země-ETF, arXiv 2306.12434](https://arxiv.org/abs/2306.12434) (celé, slabá práce) | totéž | NQ 34 vs ~5–10 (ODHAD) | EWA/EWJ hrubě 0,97/1,59, IVV 0,20; vstup až na open dává ≈ 0 | ~36 | neměřeno | ano | máme | C |
| Převaha 60/40: US akcie vs dluhopisy na futures | [NBER w33554](https://www.nber.org/papers/w33554), naše replikace S12 | penzijní a cílové fondy | – (Sharpe čistě 0,99 za 2010–11/2025) | 0,43–0,50 od 3/2023; zpoždění o den výhodu ruší | denní pozice | korelace s ES +0,06 | střední | máme ES/ZN | C, na FTMO nejde |
| Zemní plyn: short 90 min před až 30 min po zásobách EIA (čt 16:30) | [Prokopczuk a kol. 2021](https://centaur.reading.ac.uk/90003/1/NG_paper_final_round.pdf) (hlavní text) | prémie za nejistotu před zprávou | ~34 hrubě (17,86 %/52), v práci spread ~11; GoMarkets 20–30 (ODHAD) | **po 2014 ~3 %/rok, náklady nepřežije** | 52 | ano, nezávislé | zásoby, mráz | nemáme | D |
| Ropa: ve středu směr 10:30–11:00 ET držet v poslední půlhodině | [Wen a kol. 2023](https://ideas.repec.org/a/aen/journl/ej44-5-xu.html) (abstrakt) | pozdní zpracování zprávy | nenalezeno; GoMarkets 4–5 (ODHAD) | neznámé; komodity celkově OOS R² ≈ 0 (Baltussen 2021) | ~52 | ano, nezávislé | střední | nemáme | C− |
| Kulatá čísla: průraz a kaskáda stopů na FX | [Osler, NY Fed SR125](https://www.newyorkfed.org/medialibrary/media/research/staff_reports/sr125.pdf) (části) | zákazníci se stopy | **0,14–0,37 vs 0,55** | data 1999–2000, novější replikaci jsem nenašel | stovky | nevím | malý | máme | D |
| Divergence AUD/USD–NZD/USD | video VrgCFbHn2mA; [práce EUR o párech](https://thesis.eur.nl/pub/53210/) (části) | nikdo doložený | práce bez nákladů; AUDNZD ~1,6 + komise | – | málo, drží stovky dní | nevím | rozchod páru | HistData zdarma | D |

## 4. Nejlepší stopa: TT-svět (jen návrh pro soud, brána není splněna)
- **Trhy:** UK100, FRA40, AUS200, HK50 jako jeden koš se stejnou vahou. DAX jen informativně, protože na něm autor pravidlo ladil (2016–2026).
- **Vstup:** pondělí od 5. minuty místní seance koupit poprvé, když je cena pod průměrem posledních 40 denních závěrů. **Výstup:** úterý 5 minut před zavřením. Všechno převzato z S15 beze změny, **nic se neladí a nevybírá**.
- **Stop:** pravidlo ho nemá. Na FTMO nutný havarijní stop na úrovni účtu (−2 % účtu, ODHAD); mezera přes noc ho může přeskočit.
- **Velikost:** 0,5 % denní volatility účtu na celý koš (ODHAD), aby propad o 4σ nepřekročil denní limit 3 %.
- **Náklady:** S29 na stranu Francie 0,77 bp, Británie 0,56, Hongkong 2,12 a Austrálie 1,79 (poslední dva ODHAD) + swap long 2–2,6 bp za noc.
- **Kde jednou otestovat:** koš 2010–11/2025. Tahle data už viděl jiný test (S29, jiné pravidlo), pro TT jsou neviděná. Rok 12/2025–11/2026 nechat zamčený; má jen ~15 obchodů na trh, takže sám nic nedokáže.
- **Projde, jen když:** čistý Sharpe koše ≥ 0,5 a t ≥ 2, alfa proti držení stejného koše t ≥ 2, permutace p < 0,05, přežije 2× náklady i bez 10 nejlepších obchodů. Přidat korelaci s S14f (nikdy neměřena).
- **Hlavní slabina:** je to „nákup po poklesu“, tedy příbuzný už obsazeného tématu Nagel, a long akcie. Recenzovanou studii přímo k TT jsem nenašel, jen weby praktiků. Na NQ alfa neprošla a DSR byl 0,49.
- **Osobní pravděpodobnost projití: ~10 % (ODHAD).**

## 5. Zamítnutí, která byla možná předčasná
| Co | Proč se to zahodilo | Co na tom nesedí | Doporučení |
|---|---|---|---|
| TT (S15) | 4/7: alfa, DSR a „FTMO sama za 6 měsíců“ | poslední kritérium nesedí na doplněk; na jiných indexech chyběla data, dnes jsou | jeden test podle kap. 4, nebo zavřít |
| IBS (S15) | 3/7 | totéž, ale permutace p 0,055 a beta 0,33 | nedávat jako druhý pokus, zvedá N |
| Převaha 60/40 (S12) | swap CFD, zákaz noci na FTMO Futures | efekt sám nezmizel; short swap indexů je dnes ~0, S12 počítala 2,5 %/rok, long je dražší (~9,4 %/rok) | na FTMO nechat zavřené; evropská verze (akcie vs Bund) netestována |
| Hongkong (S29), Nikkei (S20) | odhadnutý spread | hrubý Sharpe 1,17 a 0,95; rozhoduje spread (HK ≤ ~4 body, Nikkei ≤ ~3 body). GoMarkets 5,2 a 7 | změřit spread na platformě v hodinách trhu, pak rozhodnout |
| AUD/NZD (video) | „nemáme FX data“ | důvod neplatí, data jsou zdarma | zamítnutí platí, chybí důkaz |
| Komoditní carry | „CFD nemá křivku“ | křivka je vidět ve swapu (UKOIL long +24,6 / short −119,6 bodu) | zamítnutí platí: velká přirážka brokera, jen 3–4 trhy |

## 6. Úplný seznam nápadů
Test: T = testováno, N = ne, Z = zamítnuto bez testu. „?“ = zdroj to neuvádí a já to nedohledal. Známky A–E jsou moje.
| Nápad | Zdroj v repu | Test | Kdo platí | Klidné dny | Náklady | Zn. |
|---|---|---|---|---|---|---|
| Failed auction / value area | videa CGjT1Yi46S8, UTd7PiaOaGc | T S26 0/5 | ? | ano | ok | D |
| Zlato: sweep psychologické úrovně, RR 1:5 | UTd7PiaOaGc | N, diskrece | stopy zákazníků | ? | ok | D |
| VWAP ±2σ → 1σ v konsolidaci | videa IQ Capital | Z, téma vyřadilo vlákno testů | ? | ano | těsné | D |
| MNQ 5min ATR pásmo, long limit | snaP5117MxI | N | ? | ? | plnění limitu | D |
| CRT, Turtle Soup, FVG/ICT, slingshot | z1Z72VJGt08, CUFpKkBnrp8, Yi4ztlZdlj4, b9xQ_Fa7ZIw, Rk2G9E7axXw | N, diskrece | ? | ? | ? | D |
| Hurst breakout 15 min | O4ASr0fh7O8 | N, podobné S14f | – | ne | ok | D |
| VWAP pullback NQ, první test VWAP na ES | wm4A6qo0g3I, XWJlBBikUc0 | N | ? | ? | těsné | D |
| Zlato 18:00 NY na 1 min | h52a9zFp1d8 | N | ? | ? | široký spread po otevření | D |
| ORB / IVB, ORB + gap | 401McJbow6o, videa-quantpad | T S10 | trend | ne | ok | D |
| Value area trend, týdenní value area | nlLGlVJGrtw, SQZjXXNSlcU | N | ? | ne | ok | D |
| Výplatní okna (long 12.–18. dne) | vKh_YJAzh8E | N; výnos 5,15 % vs 8,67 % držení | přítok mezd | ? | swap | D |
| Prodej 0DTE a RUT putů, short VXX | wdvMzTfJ1IE, 7s5HfIapzo8, dWVMJdoST1M | Z, na FTMO nejde | kupci pojištění | ano | – | E |
| Coin-flip vstup s řízením rizika | 10A35tNGm1A | Z, nemá výhodu | nikdo | – | – | E |
| AUD/USD–NZD/USD 4H | VrgCFbHn2mA | Z | nikdo doložený | ? | ok | D |
| COT + týdenní úrovně | n6MVooKK5gg, viwZZwTdHd4, Dr-JiwHJ0FY, TWC6j08Lzjc, JL7XCUJBI64, Z2ciVbTgNdE | N, diskrece | hedgeři | ? | swap | D |
| SPY při TICK < −1000 a RSI < 20 | vbmM_lSrn4I | N, TICK nemáme, téma Nagel | nucení prodejci | ne | ok | C |
| A/D + TICK, fade nižšího TF | 2ARyb9ihbYQ, zZF8XTE05MA | N, chybí data / diskrece | ? | ? | ok | D |
| 52týdenní maximum, 5denní průraz, selhání momentum akcií | J0WT9jAAjDM, q4iYjawfL58, o3h-jT1nvsE | N, akcie a opce | pomalá reakce | ne | swap | D |
| VIX velikost, VWAP vol filtr | GiaMrKrmDu8, BwX76CfqQAI | jen filtry | – | – | – | – |
| Portfolio nekorelovaných strategií | videa-kuchryk | zásada, ne pravidlo | – | – | – | B |
| N-day high, MA 5/50 | videa-kuchryk | N; denní trend mrtvý (S9) | trend | ne | swap | D |
| Mean reversion bez stopu s časovým výstupem | videa-kuchryk | téma Nagel / S15 | likvidita | ne | ok | C |
| Scalping | -FdnU1yVFyQ | Z, nadsázka | nikdo | – | zabijí | E |
| Stat-arb obecně | 65XoXkh6VcY | N, bez pravidel | ? | ? | ? | E |
| OFI, CUSUM, režimové MC | videa-quantpad | nástroje | – | – | – | – |
| Osler: kaskády a kulatá čísla | kovaalpha-ucet | Z (kap. 3) | stopy | ? | **zabijí** | D |
| Overnight→intraday mezi indexy | kovaalpha-ucet | Z, příbuzné vyřadilo vlákno testů | likvidita | ? | zabijí | D |
| Pre-FOMC drift | kovaalpha-ucet | N, 8× ročně (viz doplnek-udalosti) | prémie | ? | ok | D |
| Connors RSI(4) | kovaalpha-ucet | N, rodina IBS | likvidita | ne | swap | C |
| Tři gapy, overnight gap fade, akciové páry | kovaalpha-ucet; Stübinger & Schneider 2019 (propad 68 %) | N, akcie | likvidita | ? | zabijí na CFD | D |
| ORB „stocks in play“ | kovaalpha-ucet; Zenodo 25454711: −0,20 %/obchod | Z | – | ne | zabijí | D |
| Směrová změna, entropie, Kronos, insider | kovaalpha-ucet | N | ? | ? | ? | D |
| IBS / TT | REGISTR N9 | T S15 3/7, 4/7 | likvidita (domněnka) | neměřeno | ok | C / C+ |
| Zlato kanál, USDJPY rozsah | REGISTR N9 | T S16 | ? | ? | ok | D |
| NQ a zlato boti, režimy HMM | REGISTR N14, N16–N18 | T S17, S19, S25 | ? | ? | ok | D |
| Poslední půlhodina, denní TSMOM, měnový carry | kandidati-strategii | T S11, T S9, Z | gamma / trend / riziko | ne | swap | D |
| Přelom měsíce, volatility-managed index | kandidati-strategii | Z / jen škálování | fondy / – | ? | swap | D |
| Filtry H1–H5, F1–F13, VIX/GEX, rozsah rána, AAII | karty, vyzkum | filtry, ne strategie | – | – | – | – |
| Ropa a plyn kolem zásob EIA | vyzkum 2026 | N (kap. 3) | prémie | ano | nezměřené | C− / D |
| USDJPY prvních 30 min Londýna (SSRN 7008318) | vyzkum 2026 | N, jen abstrakt | toky klientů | ? | těsné | C− |
| Nikkei po US dni, US → otevření Asie (SSRN 7091018) | vyzkum 2026 | N, jen abstrakty | opožděná reakce | ? | JP225 nezměřený | C− |
| Drift před BoJ, BoC, ECB; po FOMC | vyzkum 2026 | N, málo událostí | prémie | ? | ok | D |
| Pomalá sezónnost (arXiv 2611.15657) | vyzkum 2026 | N; soubor 0,62, jednotlivě 0,33 a 0,39, slábne | toky | ? | těsné | C− |
| Obrat ranního pohybu na Dow vs 0DTE (SSRN 7124578) | vyzkum 2026 | N, text nedostupný | gamma | ano | ok | C− |
| Zlato/stříbro přes den, Brent–WTI/Šanghaj | vyzkum 2026 | N; komodity zamítla S24 kvůli nákladům | ? | ? | zabijí | D |
| Prémie za volatilitu (VRP) | vyzkum 2026 | Z, viz doplnek-volatilita | kupci pojištění | ano | na FTMO nejde | E |
| LLM kontrarián, PEAD na CFD, zařazení do indexu | vyzkum 2026 | N, akcie | pomalá reakce / fondy | ? | zabijí | D |
| Větší pozice v den výsledků megafirem (S23) | docs | stín, úprava S14f | – | ne | ok | – |

## 7. Zahozené a proč
- **Zemní plyn:** efekt po roce 2014 náklady nepřežije. **Kulatá čísla:** zisk je menší než spread. **AUD/NZD:** žádný důkaz.
- **Overnight→intraday mezi indexy:** u akcií hrubý Sharpe 5,52, u futures „mnohem slabší“ ([CXO o Della Corte a kol.](https://www.cxoadvisory.com/technical-trading/overnightintraday-return-reversal-trading/), sekundární zdroj).
- **Seance komoditních ETF** ([Commodities 2026](https://doi.org/10.3390/commodities5040026), abstrakt): z 207 kombinací zbudou při 2 bp čtyři, žádná průkazná.
- **Celkové varování:** Radev (SSRN 7772040; 19 CFD, 846 variant) našel po nákladech kladný jen krátkodobý obrat, od nuly ale nerozlišitelný. Serfaty (SSRN 7773300): ze 706 testů přežily Bonferroniho 2 a jinde se zhroutily. Obojí podle rešerší v repu.

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/S15|S15]]
- **Témata:** [[Mapa/Pojmy/Swap a držení přes noc|Swap a držení přes noc]] · [[Mapa/Pojmy/Návrat k průměru|Návrat k průměru]] · [[Mapa/Pojmy/Průraz|Průraz]]
- **Zmiňuje:** [[docs/test-s15|Test S15: IBS a Turnaround Tuesday na NQ (Instagram…]]
<!-- /souvisi -->
