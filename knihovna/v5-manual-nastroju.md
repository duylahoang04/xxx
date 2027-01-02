# Manuál nástrojů order flow a option flow (BTC, Nasdaq, S&P 500)

Samostudium 16. 12. 2026, 12:34–13:01 (Prague). Jde jen o to, jak nástroje fungují a jak se nastavují.
Strategie se tu netestují.

Značky: **[E]** = doloženo (nastavení, vzorec, číselný příklad v dokumentaci). **[C]** = tvrzení autora bez dat.
Pozor: skoro všechny praktické zdroje jsou od prodejců softwaru (Bookmap, ATAS, SpotGamma, NinjaTrader).
Žádný z nich neukazuje backtest. Jsou to návody, ne důkaz, že nástroj vydělává.

---

## A. Order flow (co dělají market a limit příkazy)

### A1. Footprint (cluster) graf
- **Co měří:** objem v každé cenové úrovni svíčky, rozdělený na nákupy (market buy = agresor kupec) a prodeje.
- **Režimy (ATAS) [E]:** Volume, Trades, Bid×Ask (nejvíc informací), Delta. Obsah: Volume and Delta, Centered Delta atd.
- **Nastavení (TradingView) [E]:** výška řádku Auto = 0,2 × ATR(14), nebo ručně (výchozí 100 ticků).
  Value Area 70 %, POC zapnuto. Výchozí práh imbalance 300 %, stacked imbalance = 3 úrovně po sobě.
- **Data [E]:** TradingView umí přesnou stranu agresora jen na BINANCE, COINBASE, BITSTAMP, HYPERLIQUID a CME/CBOT.
  Jinak odhaduje stranu ze směru ceny. U hodně obchodovaných kryptoměn narazí na strop 3 mil. ticků
  a CVD pak vychází jinak. **Pro nás: BTC data brát přímo z Binance/Bybit s příznakem agresora.**
- **Pozor [E]:** footprint se přepočítává (repaint). Auto řádky mění výstup alertů.

### A2. Imbalance a stacked imbalance
- **Vzorec [E]:** porovnává se **diagonála**: bid na úrovni vs. ask o úroveň výš.
  Imbalance, když max(buy, sell) > (práh/100) × min(buy, sell).
  ATAS výchozí 150 %, TradingView 300 %. Příklad ATAS: 116 bidů vs. 26 asků = 446 %.
- **Čtení [C]:** 3 a více imbalance nad sebou (stacked) = silnější. Později fungují jako podpora/odpor.
- **Znaky otočky [C]:** opačná imbalance na maximu/minimu dne, mizení imbalance po trendu,
  POC svíčky se posouvá proti trendu. Velký objem bez imbalance = boj, ne signál.

### A3. Delta a CVD (kumulativní delta)
- Delta = market nákupy − market prodeje ve svíčce. CVD = součet delt v čase.
- **Kombinace [C]:** CVD má potvrdit průraz (cena roste a CVD roste). Divergence (cena nové maximum, CVD ne) = slabost.
- **BTC specifikum:** CVD spotu a perpu se může rozcházet. Kdo vede, čtu v dávce B2 (níže).

### A4. Absorpce a icebergy
- **Absorpce [C]:** hodně market příkazů narazí do limitů a cena se nehne. Icebergy = skrytý objem,
  který se po vybrání znovu doplňuje na stejné ceně.
- Bookmap nezveřejňuje, jak icebergy detekuje. Nástroj je placený doplněk (Global+ plán).
- **Pozor (Bookmap sám) [C]:** „iceberg neznamená vždy otočku“. Může jít o průběžnou akumulaci.
- **Futures vs. krypto [C]:** futures (ES, NQ) jsou na jedné burze, takže knihu vidíš celou.
  BTC je rozdrobený přes desítky burz, jedna kniha je jen výsek trhu.

### A5. Heatmapa a DOM
- DOM = kniha teď. Heatmapa = kniha v čase (Bookmap). Ukazuje, kde limity stály a kde zmizely (spoofing).
- Žádný zdroj nedává číselné prahy. Vše [C].

### A6. Kontext: VWAP, volume profile, market profile
- **NinjaTrader postup (6 kroků) [C]:**
  1. Kontext: VWAP ±1/2 SD a týdenní profil.
  2. Trh v rovnováze se vrací k VWAP. Trend jede po pásmech.
  3. HVN (vysoký objem) = přijetí ceny, LVN (nízký objem) = rychlé průchody a otočky.
  4. CVD potvrzuje průraz.
  5. Obchoduje se u okrajů (VAH/VAL, pásma), ne uprostřed (POC/VWAP = chop).
  6. Kontrola zpráv a příběhu dne.
- **Market Profile (CBOT) [E pro definice]:** Value area 70 %, initial balance = první hodina,
  trend day = rozšíření > 2× IB. Viz `karticky/v3U-market-profile-likvidita.md`.

---

## B. Option flow (co dělají opce a dealeři)

### B1. GEX, zero gamma, walls
- **Vzorec [E]:** call Γ·OI·100, put Γ·OI·(−100). Dollar GEX = Γ·pozice·násobitel·spot²·0,01.
- **Předpoklad [C]:** dealeři jsou long cally a short puty. To nikdo neví jistě. OptionMetrics to upravuje modelem.
- **Čtení (SpotGamma TRACE) [C]:** „cena rychle projíždí přes neutrální/negativní gamma a zastaví se u silné pozitivní“.
  Pozitivní gamma = dealeři prodávají růst a kupují pokles = nižší volatilita. Negativní = zesilují pohyb.
- **Call/Put Wall:** SpotGamma je definuje dvakrát různě (podle celkového OI a podle největší net gamma). **Nejasné.**
- **Hedge Wall [C]:** nad ní nižší realizovaná volatilita.
- Čtyři režimy GEX × DOOD (OptionMetrics) viz `karticky/v3T-gex-praxe.md`.

### B2. HIRO (SpotGamma)
- **Co měří [E jako definice]:** součet delta notional z každého opčního obchodu = odhad, kolik musí dealeři hedgovat.
  Kladné = tlak nahoru. Výpočet je proprietární a část obchodů se filtruje jako „hedgované“.
- **Postup (checklist) [C]:** alert → čekat, až tok „utichne“ → hledat otočku. Hlavně 0DTE tok = nestabilita.
- **Rozpor ve vlastním návodu:** FAQ říká, že cena jde za HIRO (sledovat). Strategie „Basic“ říká
  fade po utichnutí s úspěšností „70 %“ bez metody. Kdy co platí, návod neříká.
- Historie jen 5 dní. Jen americké akcie/indexy, pro BTC nic.

### B3. TRACE (SpotGamma)
- Heatmapa SPX 9:30–16:00 ET, aktualizace po 10 minutách. Pozice dealerů jsou model.
- **Charm [C]:** ke konci dne (po ~15:00 ET) opce ztrácí hodnotu, dealeři kupují/prodávají futures, cena se „lepí“ (pinning).
- Chybí převod SPX → ES (basis). Musíme si ho spočítat sami.

### B4. BTC opce (Deribit)
- **Expirace 08:00 UTC [E].** CME BTC futures se vyrovnávají 15:00 UTC [E].
- Max pain: „smíšené výsledky“, **žádný zdroj nedal úspěšnost**. Příklad: max pain 76k, spot ~85k (Decrypt).
- Zdroje se **neshodují ve znaménku** dealerské gammy na BTC. Na Deribitu kupují i prodávají opce hlavně retail a fondy.
- DVOL = BTC „VIX“, používá se jako filtr volatility.

---

## C. Jak se nástroje kombinují (souhrn)

| Vrstva | Nástroj | Otázka | Zdroj |
|---|---|---|---|
| 1. Režim dne | GEX/zero gamma, DVOL/VIX, typ dne (IB) | Bude den klidný (návrat) nebo trendový? | SpotGamma, OptionMetrics, CBOT |
| 2. Úrovně | VWAP ±SD, VAH/VAL/POC, call/put wall, LVN | Kde má smysl něco dělat? | NinjaTrader, SpotGamma |
| 3. Spoušť | footprint imbalance, delta/CVD, absorpce | Co dělají agresoři právě teď u úrovně? | ATAS, Bookmap |
| 4. Čas | Open NY (ES/NQ), 08:00 UTC Deribit, konec dne (charm) | Kdy se tok mění? | SpotGamma, Deribit |

Všechny tyto kombinace jsou [C]. Studie (vlna 2–4) ukázaly, že order flow předpovídá BTC jen na
sekundy, a po poplatcích to nevydělá. Nástroje proto mají smysl jako **filtr režimu a místa vstupu**,
ne jako samostatný signál.

## Zdroje (přečteno celé, není-li uvedeno jinak)
- Bookmap: iceberg orders (blog 10/2025), absorption page, learning-center index (jen názvy lekcí, videa nečtena).
- ATAS: Footprint settings (help 72000606631), Footprint modes (blog 2024), Imbalance (blog 2019).
- TradingView: Volume footprint charts – complete guide (support 43000726164).
- SpotGamma: HIRO User Guide PDF (12/2025), TRACE User Manual PDF (7/2024), HIRO checklist, HIRO how-to,
  „Using HIRO + SG levels for ES/SPY“ (jen 1 věta, video nečteno).
- NinjaTrader: order-flow layout (Merritt Black). Decrypt: Deribit expirace. Deribit: čas expirace.

---

## D. BTC deriváty: open interest, funding, likvidace, CVD spot vs. perp

### D1. Open interest (OI)
- [E] OI = hodnota otevřených pozic. Roste při otevírání, klesá při zavírání i likvidaci.
- [C] Rostoucí OI = do trhu jde nové riziko, **směr neznámý** (každý long má svůj short).
- [E] Pozor na jednotky: OI v dolarech roste s cenou, i když se počet kontraktů nemění.
- [E] CryptoQuant „leverage flush“: denní změna OI pod −2σ (365denní okno). V 12/2026 to bylo zhruba −6,2 % (~1 mld USD).

### D2. Funding
- [E] Většinou každých 8 h (Coinbase každou hodinu). Kladný = longy platí shortům.
- [E] CryptoQuant od 2020: medián denního fundingu 0,0059 %, záporný 18 % dní, nad 0,037 % = top 5 %.
  Pozor: CryptoQuant uvádí denní průměr, BloFin 8h sazbu. **Před použitím prahu ověřit jednotku.**
- [E] Náklad: 0,05 % třikrát denně ≈ 4,5 % měsíčně z nominálu. Na prop účtu by to sežralo cíl.
- [C] Pravidla BloFin (bez dat): při ±0,05 % a rostoucím OI zmenšit long o 30–50 %, při ±0,1 % nové pozice neotvírat.

### D3. Cena × OI (4 kvadranty, BloFin) [C]
| Cena | OI | Význam |
|---|---|---|
| ↑ | ↑ | nové páky do longu, hlídat funding |
| ↑ | ↓ | zavírání shortů / vybírání zisku, slabší přesvědčení |
| ↓ | ↑ | nové shorty nebo uvěznění longisti, riziko likvidací |
| ↓ | ↓ | odpákování, možné vyčerpání |

### D4. Data k tomu (CryptoQuant, 30denní medián po události, od 2020) [E, test prodejce]
| Situace | Počet | Medián 30 d | Kolikrát nahoru |
|---|---|---|---|
| všechny dny | 2 412 | +1,5 % | 55 % |
| flush, jakýkoli funding | 47 | +0,8 % | 53 % |
| flush po přeplněných longách (7d funding > 0,01 %) | 17 | +3,9 % | 65 % |
| flush při fundingu ≤ 0,01 % | 30 | −1,3 % | 46 % |
| nárůst OI nad 2σ | 53 | −2,1 % | 42 % |
Čtení: flush sám o sobě nic nedává. 17 případů je moc málo na závěr. Horizont 30 dní, ne intraday.

### D5. Likvidace a heatmapy
- [E] Likvidace se spouští podle **mark price**, ne poslední ceny. Burzy hlásí likvidační příkazy různě,
  veřejný feed max. 1 update/s na trh, události mohou chybět.
- [E] Likvidační heatmapa = **model** s předpokládanou pákou, ne záznam skutečných likvidací.

### D6. CVD spotu vs. perpu
- [E] TradingView skript počítá „CVD“ jen jako objem × směr svíčky (přibližně), normalizuje −1..1.
  Bez backtestu, bez výchozího okna.
- **Kdo vede (spot nebo perp), žádný z těchto zdrojů nedokládá.** Musíme ověřit sami na datech Binance
  (máme 1m data spot i futures).

### D7. Jak to kombinovat (BloFin, iTechGuides) [C]
Funding a OI jsou **filtry a úprava velikosti pozice**, ne spoušť vstupu. Spoušť dává cenová struktura
a order flow. Chyby, před kterými zdroje varují: „vysoký funding = jistá otočka“ (neplatí, vydrží týdny),
short jen kvůli fundingu, data z jedné burzy = celý trh.

---

## E. ES a NQ (S&P 500 a Nasdaq futures): order flow v praxi

### E1. Tvrdá fakta o kontraktech [E] (ATAS ES/NQ)
| | ES | MES | NQ | MNQ |
|---|---|---|---|---|
| Tick | 0,25 b. = 12,50 $ | 1,25 $ | 0,25 b. = 5 $ | 0,50 $ |
| Bod | 50 $ | 5 $ | 20 $ | 2 $ |
- Globex: neděle–pátek 18:00 → 17:00 ET, pauza 17–18 ET. NYSE zveřejňuje closing imbalance od 15:50 ET.
- Příklad rizika: stop 5 bodů na ES = 250 $/kontrakt, stop 20 bodů na NQ = 400 $. Malý účet = mikra (MES, MNQ).

### E2. Nastavení
- Delta = objem na asku − objem na bidu. Příklad ATAS: 800 − 500 = +300 [E].
- Imbalance: diagonála jako u BTC. NinjaTrader: „většina používá 3:1 a víc“ [C, netestováno].
  ATAS příklady z jedné svíčky: 5,3×, 5,9×, 4,1× [E, ale bez prahu].
- **Kotvy musí sedět dohromady [C]:** začátek CVD, VWAP i profilu buď celý Globex, nebo jen RTH (9:30–16:00 ET).
  Míchání dává jiná čísla.
- Velké obchody: filtr podle seance, co sedí v RTH, v noci plete [C].
- Data: footprint potřebuje ticky s příznakem strany od burzy. CQG ho nepoužívá (Sierra Chart přes Phidias) [C].

### E3. Pravidla čtení [C]
- Jedna velká hodnota ve footprintu nestačí, vždy objem + reakce ceny (ATAS).
- Divergence delty „sama o sobě otočku neznamená“ (ATAS).
- Failed break: počkat, až se znovu získaná zóna udrží, první odraz nestačí.
- NinjaTrader sám: „žádný nástroj spolehlivě nepředpovídá směr“.

### E4. ES vs. NQ [C]
NQ má ostřejší švihy a tenčí knihu, mizející offery umí rozjet růst i bez objemu. ES je hladší a hlubší.
NQ nevybírat jen kvůli nižší hodnotě ticku.

### E5. Příklady obchodních plánů ATAS (jeden den, bez úspěšnosti) [E]
Absorpce 1,4 : 1, divergence 1,37 : 1, failed auction 5 : 1. Přepočítal jsem, čísla sedí. Nejsou to statistiky.

---

## F. Opce: Nasdaq vs. S&P 500

- **Koncentrace [E, SpotGamma 7/2026]:** top 10 firem = 49 % NDX vs. 39 % S&P 500. Nasdaq tedy víc tahá pár megacapů
  (jejich výsledky = pohyb celého indexu).
- **Volatilita [E, SpotGamma 7/2026]:** spread VXN − VIX +11,8 (90. percentil od 2001).
  Od březnových minim do červnových maxim NDX +35 %, SPX +19 %. Data jsou 5–7 měsíců stará.
- **Zero gamma [C, FlashAlpha]:** NDX/QQQ přepíná do negativní gammy rychleji než SPX/SPY, když tech vede pokles.
- **0DTE [C]:** SPX/SPY má výrazně větší podíl 0DTE než QQQ/NDX. Číslo nikdo neuvádí.
- **Vypořádání [C]:** měsíční NDX opce AM (otevírací cena v pátek), týdenní PM. QQQ fyzicky. Mění, kdy se „pin“ projeví.
- **Hedging [C]:** gamma QQQ se hedguje hlavně v QQQ a NQ, ne v jednotlivých akciích.
- **Nejasnost:** FlashAlpha uvádí GEX vzorec jednou s 0,01 (na 1% pohyb) a jinde bez. Jednotky vždy kontrolovat.
- **Chybí:** převod úrovní SPX → ES a NDX/QQQ → NQ (basis). Medium návod nešel otevřít. Spočítáme sami:
  ES ≈ SPX + basis (úrok − dividendy do expirace), poměr se dá vzít z živých cen. ODHAD, ověřit na datech.

## Zdroje k E a F
ATAS: ES order flow trading (blog 9/2026), NQ futures order flow guide (blog 10/2026). NinjaTrader: Footprint charts (5/2026).
Phidias: Order flow trading (10/2026, prop firma s promo). FlashAlpha: QQQ GEX guide (5/2026), NDX & RUT gamma (6/2026).
SpotGamma: Why Nasdaq volatility is breaking away (7/2026). Vše od prodejců, vše přečteno celé, obrázky ne.
CryptoQuant leverage flush (11/2026), BloFin funding+OI (9/2026), iTechGuides OI/funding/likvidace (11/2026),
TradingView skript BTC spot vs perp CVD (jen popis, kód ne).

---

## G. Kdo vede cenu BTC: spot, nebo futures?
- [E] Frino a kol., *Journal of Futures Markets* 45(4), 2025 (data po 1 s, information share):
  „futures obecně vedou spot, ale vedení se den ode dne mění“. Při makro překvapeních a mintování Tetheru roste podíl futures.
  Výsledek závisí na tom, kterou spotovou burzu vybereš. Čten jen abstrakt.
- [E] arXiv 2506.08718 (2025): spot vs. CME futures, futures spíš vedou, ve vysoké volatilitě smíšené.
  BTC kapitoly (3.3–3.5) se nepodařilo přečíst, čteno asi 64 z 92 stran.
- **Perpy (Binance/Bybit) žádná z těchto studií netestuje.** Že perp CVD vede spot, je zatím jen hypotéza.
  Ověřit na našich 1m datech spot + futures (Binance), až Duy dovolí testy.

---

## H. BTC opce: jak poznat, na které straně jsou dealeři
- **Klasický GEX (akcie) předpokládá:** investoři cally prodávají a puty kupují. Glassnode říká, že na kryptu to neplatí [C].
- **Glassnode „taker-flow GEX“ [prodejce]:** dealer = protistrana takera. Pozice dealera = zrcadlo kumulovaného
  taker toku po strikech a expiracích, z Deribitu, po 10 min [E jako popis]. Metodika je zamčená, žádný backtest.
  Placené (Professional plán).
- **Pro nás použitelné zdarma:** Deribit API dává obchody se stranou agresora → stejný princip si spočítáme sami.
  ODHAD, zda to bude přesné, nevíme, protože nevidíme, kdo je skutečně market maker.
- **Studie Alexander a kol. (arXiv 2109.02776) [E]:** Deribit 2017–7/2021, 3,4 mil. obchodů, tlak kupujících
  (Bollen–Whaley). ATM opce hýbe hlavně obchodování volatility, OTM i směrově informovaní.
  Podíl krátkých opcí (1–7 dní) vzrostl z 19 % (2018) na 38 % (2021). GEX netestuje. Výsledky čteny jen ze shrnutí.
- **OPEX u S&P [C, SpotGamma 2021]:** do expirace menší denní rozpětí, týden po ní největší. Jen graf, bez statistiky.
- **0DTE studie NYU (Dalvi & LaFond 2026) [E]:** zavedení denních expirací SPY/QQQ/IWM zvýšilo podíl 0–1DTE o 3,3–3,6 p.b.
  a podíl market makerů ~+10 p.b. O OPEX ani o znaménku gammy nic.

---

## I. Jak si option flow BTC spočítat zdarma (Deribit API)
- [E] `public/get_last_trades_by_currency` (kind=option, max 1000 obchodů na dotaz, stránkování přes has_more).
  Bez přihlášení. Pole `direction` = **strana takera** (buy = taker koupil), dále `iv`, `index_price`, `amount` (v BTC),
  `block_trade_id`, `liquidation`, `combo_id`. Strike, expirace a typ se čtou z názvu (např. BTC-24APR26-72000-C).
- [E] Varianta „_and_time“ má v dokumentaci rozpor (Public vs. scope trade:read). Ověřit.
- [E] Bloky: `public/get_block_rfq_trades`, mohou být publikovány se zpožděním, takže starší data se doplňují.
- Jak stavět taker-flow GEX (náš postup, ODHAD): znaménko +1/−1 podle takera × velikost → součet po strikech.
  Dealer = protistrana: gamma dealera ≈ −Σ(znaménko × BS gamma × amount × S² × 0,01). Pozor na combo nohy a duplicity bloků.
- Hloubka historie dokumentace neuvádí. **Z tohoto vlákna je Deribit blokovaný (403)**, z vlákna na prostředí
  „mf-millionaire-trading“ by měl jít. Ověřit tam.

---

## J. VWAP a volume profile: existují čísla?
- **Hledal jsem statistiky** (jak často cena dojde na pásmo VWAP, jak často se vrací na „naked POC“, jak se chová HVN/LVN).
  **Veřejně je nikdo nepublikuje.** Skripty na TradingView mají metodu, ale čísla jen v grafu.
- [E, s výhradou] EdgeTools (TradingView, 2026): 5,8 mil. konfigurací VWAP mean-reversion na 27 ETF (SPY, QQQ…),
  Bonferroniho korekce, 101 632 „přežilo“, 91 % z nich návrat k průměru, 3,3× víc shortů než longů.
  Typické nastavení: VWAP okno ~71 barů, odchylka ~2,75σ, držení ~50 barů. **In-sample, hrubě bez nákladů,
  korelované signály nemodelované.** Není to důkaz, jen mapa, kde hledat.
- **Dobrá metoda pro naše vlastní měření** (Market_Logic_India, open-source): u každé úrovně (předchozí POC, VAH/VAL,
  naked POC, max/min dne, AVWAP, HVN/LVN) počítat dotyky jako „odraz/průraz“ trojitou bariérou v ATR,
  min. 20 dotyků na typ, Wilsonův 95% interval, náklady 0,10R. „Drží“ jen když dolní mez > 50 %.
  Přesně takhle budeme úrovně ověřovat na BTC/ES, až budou testy povolené.
- ATAS NQ případ: nastavení Absorption Ratio 350, Days Look Back 90, Speed of Tape 3 s. Jen 1 obchod.

---

## K. Kdy order flow na BTC číst (časy a burzy)
- [E, z druhé ruky] Kraken BTC hodinová data 2016–2025 (MDPI Risks): 13:00–21:59 UTC (37,5 % dne) nese **50,6 %**
  denní realizované variance (2022–25), dříve 38,4 %. Nejvolatilnější hodina = otevření NY (15:00 UTC v zimě, 14:00 v létě).
  **Řídit se newyorskými hodinami, ne pevným UTC.** Zlom v listopadu 2021, ne při spuštění ETF.
- [E] Víkend: volatilita ~0,6× a objem ~0,45× pracovního dne (2024–25). Podíl víkendu na objemu 16 % (Kaiko 2024, rekordní minimum).
  Ve dnech, kdy má NYSE svátek, klesá podíl US hodin z 55,7 % na ~42 %.
- [E] Kaiko 2024: fixing ETF 15–16 h NY má >6,7 % denního objemu, druhá nejrušnější hodina po 15:00 UTC.
  Binance má špičku při otevření USA, Coinbase při fixingu.
- [E, z druhé ruky] Kim & Hansen (UNC, arXiv 2607.09426, 2026): Binance perpy 2021–24, v prvních 10 s každé čtvrthodiny
  (:00, :15, :30, :45) +26 % obchodů, +32 % objemu. Předpověď směru 56,6 %, ale hrubě jen 0,51 bp vs. taker poplatek 5 bp.
  Opět: vidět jde, vydělat po poplatcích ne.
- [E] CME BTC futures: od 29. 5. 2026 obchodování 24/7. OI na CME (~103k BTC) v 8/2026 pod Binance (~148k BTC).

---

## L. Initial balance (IB) a anchored VWAP
- **IB [E]:** standard = první hodina RTH (9:30–10:30 ET). Graf 5–30 min.
- [E] NinjaTrader (NQ, 8/2024–2/2025, 6 měsíců, N neuvedeno): IB se prorazí **jen jednou stranou v 82,17 %** dní.
  ES 15min opening range: oboustranný průraz >80 % v Q1 2024, ale 68 % za celý rok 2024. Čísla se mění, počítat max. z posledního roku.
- Četnost rozšíření 1,5× a 2× IB **nikdo nepublikuje**. Skript „IB Base Rates“ to umí spočítat (0,5× a 1×), čísla nejsou veřejně.
- **Anchored VWAP [C] (Shannon, TrendSpider):** kotvit na swing low/high, výsledky, průraz, FOMC, začátek roku/kvartálu.
  Nad AVWAP = kupci mají kontrolu, pod = prodejci. Brát jako pásmo, ne přesnou čáru. Víc kotev = zóna souhlasu.
  **Žádná čísla úspěšnosti.** Pro BTC (24/7) je kotva na čas otevření NY nebo na událost (expirace 08:00 UTC, FOMC).

---

## M. Volatilita jako nástroj režimu (skew, term structure, VIX)
- **25Δ risk reversal:** rozdíl IV callu a putu při deltě 25. **Pozor na znaménko:** CME = call − put
  (záporné = puty dražší), Anchorage = put − call (kladné = puty dražší). Před srovnáním čísel vždy ověřit.
- [E, CME] 5. 2. 2026: RR −19,34 (nejzápornější od 2022), 25Δ put IV 95 % vs. průměr 2025 46 %. Pak BTC ~60k = dno korekce ~50 %.
- **Term structure:** contango = delší expirace dražší (klid), backwardation = krátké dražší (strach).
  [E, Cboe] VIX futures v contangu >80 % času od 2010. [C, Cboe] backwardation **není spolehlivý signál k prodeji**,
  trh se po ní často rychle vrátil (2008, 2011, 2018, 2020).
- [E, Anchorage 6/2026] BTC (Deribit) poměr IV 30D/7D pod 1,0 ve 49 % obchodních dní 2026 vs. 19–21 % v předchozích letech.
  IBIT (ETF opce) měl dražší puty v 77,5 % dní od spuštění.
- **Jak kombinovat [C]:** skew a term structure jsou filtr režimu (klid / strach), stejně jako GEX. Spoušť ne.
- Nečteno: DVOL, VIX9D, VIX3M, butterfly (Amberdata článek přesměrovaný). Doplnit.

---

## N. Icebergy a spoofing podle studií (ne podle prodejců)
- [E] Zotikov & Antonov 2019 (CME ES, 1 týden MBO dat): nativní icebergy jsou 0,06 % příkazů, ale ~4 % objemu.
  Syntetické (od softwaru) 3–14 % objemu, **víc než polovina se zruší** dřív, než se dobere.
  Odhad zbývající velikosti: přesnost ~53 %, autoři to sami nazývají „slušné“. Spolehlivě poznat jde jen s MBO daty (ID příkazu).
- [E] Frey & Sandas (Xetra, DAX 2004): icebergy ~16 % provedených akcií. Detekce trefí 6–9 % případů, plané poplachy ~1 %.
  Dopad na cenu roste s velikostí, ale je to spíš **nabídka likvidity, ne informovaný obchodník**. Pohyb 0,5–1,5 bp.
- [E] Fabre & Challet 2025 (krypto L3 data): 31 % velkých příkazů by mohlo trh „spoofnout“. Hlavně záleží na **vzdálenosti od nejlepší ceny**.
- **Co z toho plyne pro Bookmap/ATAS:** iceberg indikátor jen říká „je tu skrytá velikost“. Kolik zbývá a kam to půjde, neříká.
  Absorpci žádná studie nedefinuje ani netestuje. Na BTC (víc burz, bez MBO) je detekce ještě slabší.

---

## O. DVOL a Hyperliquid (nové zdroje dat zdarma)
- **DVOL [E, Deribit 2021]:** 30denní implikovaná volatilita BTC z opcí, vzorec jako VIX (variance swap), počítá se každou sekundu,
  vyhlazená (IQM 120 bodů + EMA). **Převod na očekávaný denní pohyb: DVOL / √365 ≈ DVOL / 19,1.**
  DVOL 60 ≈ 3,1 % za den (1σ), DVOL 90 ≈ 4,7 %. Použití: velikost stopu a cíle podle režimu, ne podle pocitu.
- **Hyperliquid [E, Bitquery docs]:** zdarma veřejný stream obchodů **i s adresami peněženek obou stran** a L2 kniha.
  Historie fillů zdarma jako surové soubory v S3 (platí se jen přenos, ODHAD malé částky, nutné ověřit před stažením).
  Celotržní data o příkazech (zadání, zrušení) jsou placená (Bitquery). Jediná burza, kde jde sledovat konkrétní velryby.

---

## P. Data pro S&P 500 a Nasdaq za 0 Kč
- **GEX pro SPX/QQQ zdarma [E]:** ruční stažení zpožděných kotací z Cboe (skript jensolson/SPX-Gamma-Exposure),
  nebo bezplatné API se zpožděním 15–30 min (HermesGEX: SPX/SPY/QQQ, 30 min; FlowMonkey: SPY/QQQ/IWM, 15 min).
  FlashAlpha sám přiznává: „žádná free nabídka nedává živý celý řetězec SPX“. Podmínky Cboe ke stahování ověřit.
- **Order flow ES/NQ [E, Databento]:** nový účet dostane **kredit 125 USD** (platí 6 měsíců). CME data od 2010,
  obchody i se stranou agresora, MBO (celá kniha) od 2017. ES obchody ~2 GB/měsíc ≈ 1–4 USD/měsíc dat,
  MBO ~50 GB/měsíc ≈ 25–100 USD/měsíc (ODHAD z NexusFi, ne ceník). Kreditem by se pokryla
  **historie obchodů ES/NQ na roky zpět bez placení**. Živá data stojí měsíční plán + poplatek CME.
  → Než cokoli registrujeme, potřebuji souhlas Duye (je to účet u třetí strany, i když zdarma).

---

## Q. OFI na ES a makro zprávy (Takahashi, arXiv 2508.06788)
- [E] ES 2008–2013, 1 490 dní, data CME po sekundách, OFI podle Cont 2014. Vliv toku na cenu je významný na horizontu
  1 s a **šok skoro celý odezní do sekundy**. Potvrzuje, co víme z BTC: OFI je nástroj na provedení příkazu, ne na směr na minuty.
- [E] Den má tvar U (nejvíc aktivity na otevření a zavření). Posledních 5 min: víc hloubky, menší spread.
- [E] Kolem makro zpráv v 9:00 CT (10:00 ET): těsně před zprávou lidé stahují příkazy, dopad toku na cenu roste,
  volatilita 9:00–9:05 výrazně vyšší. Prakticky: kolem zpráv menší pozice nebo limitní příkazy. Čteno asi 60 %, R² nenalezeno.

---

## R. BTC a akcie: má BTC trader sledovat ES/NQ?
- [E] Chicago Fed WP 2026-16 (BTC 2013–3/2026, 30min výnosy v hodinách USA): beta BTC k akciím se zlomila kolem 2020.
  Po 2020 beta k NASDAQu 0,43, k Dow 1,32. Po očištění o Dow už Nasdaq nic nevysvětluje (BTC jde se širokým trhem).
- [E] Bitwise (2020–11/2026): ve dnech, kdy se QQQ hne < 1 % (58 % dní), jde BTC stejným směrem jen v 54 %.
  90denní korelace nikdy nebyla „vysoká“. Při velkých pohybech NDX (≥ 5 %) šel BTC vždy stejně (jen 3 případy).
- [E/C] Wintermute (11/2025): **nesymetrie**, když akcie padají, BTC padá víc, když rostou, BTC skoro nereaguje.
- **Pro práci s nástroji:** ES/NQ (a jejich gamma režim) sledovat hlavně ve dnech **výprodeje akcií** a velkých pohybů.
  V klidné dny je BTC od akcií skoro nezávislý. Vliv otevření USA a gammy NQ na BTC nikdo netestoval → otevřená otázka.

---

## S. VIX1D a seance pro profil na BTC
- [E, Cboe] VIX1D = očekávaná volatilita S&P 500 **na dnešní den** z SPX opcí 0DTE a 1DTE, jen v RTH, anualizovaná.
  Den před CPI/FOMC vzrostl v průměru o 61,4 % (VIX jen 1,9 %). Při SVB (backtest) 15,3 → 40,2.
- [C] Očekávaný denní pohyb ≈ VIX1D / √252 (VIX 16 ≈ ±1 % za den, toto pravidlo Cboe uvádí pro VIX). Jen pro ES. Pro NQ je VXN.
- **Seance pro volume profile na BTC [E, skript TradingView, newyorský čas]:** Asie 18:00–03:00, Londýn 03:00–09:30,
  New York 09:30–16:00 ET. V UTC v zimě: Asie 23–08, Londýn 08–14:30, NY 14:30–21:00. Každá seance má vlastní POC, VA 70 %, VWAP.
  Pozor: mezera 16–18 ET, a profil z barů ne z ticků (výsledek závisí na timeframe).

---

## T. Jak si delta, CVD a footprint na BTC spočítáme sami (Binance, zdarma)
- [E] Binance aggTrades: pole `m` = „byl kupec maker?“. **m = true → agresor byl prodávající**, false → kupující.
  Futures API vrací jen posledních 48 h, historie je v archivu data.binance.vision (denní/měsíční soubory).
  Spot časy od 2025 v mikrosekundách, futures v ms. Futures aggTrades nezahrnují ADL a pojistný fond.
- **Recept:** buy_vol/sell_vol podle `m` → delta za bar = buy − sell → CVD = kumulativní součet.
  Footprint: koš = floor(cena / velikost koše) × velikost koše, součet buy/sell za (bar, koš), imbalance diagonálou (sekce A2).
- Tím si postavíme vlastní footprint a CVD bez placeného softwaru (Bookmap/ATAS nepotřebujeme pro výzkum).

---

## U. Bloky opcí na BTC (option flow „velkých hráčů“)
- [E] Paradigm 2023 (>100 000 vlastních blokových obchodů): kopírovat bloky do expirace ≈ nula. Jen bloky >100 BTC
  a call spready vypadaly lépe, malé vzorky, bez testu významnosti. Kopírování obchodů s volatilitou nevydělalo.
- [C] Deribit Option Flows (Tony Stewart): popisují struktury (put spready, call overwriting, risk reversaly)
  a sami přiznávají: „zda jde o sázku, nebo zajištění, je nejasné“. Jediné číslo: skew 15Δ 1M ~20 % ve prospěch putů (11/2025).
- [C] Falsifylab: 5 „signálů“ z bloků bez jakéhokoli testu, slibuje 200 % ročně → nedůvěryhodné.
- **Jak číst bloky:** jako kontext, spolu se skew, IV vs. realizovanou volatilitou a změnou OI. Sám blok směr neřekne.

---

## V. Hloubka knihy BTC (DOM) podle burz
- [E, Kaiko přes CryptoSlate, 2025–4/2026] 1% hloubka BTC: Binance ~30 mil. USD, Coinbase 16–20 mil., Bybit/OKX/Gemini 10–15 mil.
- [E, Kaiko 2023] Binance měl 30,7 % světové hloubky, ale 64,3 % objemu. Top 8 burz = 92 % hloubky.
- [C] Víkend a noc = tenčí kniha, 1. 2. 2026 (sobota) pád pod 78k a likvidace ~2,2 mld USD.
  Rozdíl cen mezi Binance a Bybit při výprodeji 10/2025 až 643 USD po minuty.
- **Prakticky:** DOM jedné burzy ukazuje jen část trhu. Pro BTC sledovat Binance (perp + spot) a Coinbase (US tok).
  Článek o „toxických hodinách“ nešel otevřít.

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/Bitcoin|Bitcoin]] · [[Mapa/Pojmy/Order flow|Order flow]] · [[Mapa/Pojmy/Gamma a dealeři|Gamma a dealeři]]
- **Zmiňuje:** [[knihovna/karticky/v3U-market-profile-likvidita|Vlna 3 – U: Market profile a likvidita (praxe)]] · [[knihovna/karticky/v3T-gex-praxe|Vlna 3 – T: GEX v praxi (white papery, testy, kritika)]]
- **Zmiňuje ji:** [[docs/prop-firmy-platformy|Prop firmy × platformy × naše nástroje (16. 12. 2026)]] · [[knihovna/v6-kombinace|Kombinace nástrojů: katalog a plán testu (16. 12. 2026)]]
<!-- /souvisi -->
