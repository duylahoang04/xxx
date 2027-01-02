# Slovník nástrojů order flow a option flow (jednoduše)

## 0. Základ: jak vzniká cena
- **Limitní příkaz:** „koupím za 100, až někdo prodá“. Čeká v knize. Kdo ho zadá, je **maker** (dělá trh).
- **Market příkaz:** „kupuji hned za kolik je“. Bere limitní příkazy z knihy. Kdo ho zadá, je **taker / agresor**.
- **Bid / Ask:** nejvyšší nabídka ke koupi / nejnižší nabídka k prodeji. Rozdíl = **spread**.
- **Kniha příkazů (order book):** seznam všech čekajících limitů nad a pod cenou.
- Cena se pohne, jen když agresoři „sežerou“ všechny limity na jedné ceně. Order flow sleduje právě tenhle souboj.

## 1. Order flow (co dělají kupci a prodejci teď)
- **DOM (Depth of Market):** kniha jako tabulka, kolik kusů čeká na každé ceně teď.
- **Heatmapa (Bookmap):** DOM v čase jako barevný obrázek. Je vidět, kde velké limity stály a kdy zmizely.
- **Footprint (cluster):** svíčka rozložená na ceny, u každé ceny je vidět, kolik se nakoupilo a prodalo market příkazy.
- **Delta:** market nákupy − market prodeje (ve svíčce). Kladná = agresivnější kupci.
- **CVD (kumulativní delta):** delta sčítaná v čase. Roste-li cena i CVD = pohyb tlačí kupci. Cena roste a CVD ne = slabost (divergence).
- **Imbalance:** na jedné ceně je kupců mnohem víc než prodejců (např. 3×). Porovnává se diagonálně (bid na ceně vs. ask o tick výš).
- **Stacked imbalance:** 3 a víc imbalance nad sebou = silný jednostranný tlak.
- **Absorpce:** agresoři bombardují cenu, ale ta se nehne, protože je někdo velký potichu „pohlcuje“ limity.
- **Iceberg:** velký limitní příkaz, který ukazuje jen malou část. Po vybrání se znovu doplní na stejné ceně.
- **Spoofing:** falešný velký limit, který má vystrašit trh a pak zmizí. Je to nelegální.
- **OFI (order flow imbalance):** vědecká míra tlaku v knize (Cont 2014). Předpovídá cenu jen na sekundy.

## 2. Úrovně (kde má smysl něco dělat)
- **VWAP:** průměrná cena dne vážená objemem = „férová cena dne“. Nad ním mají navrch kupci.
- **VWAP pásma (±1, ±2 SD):** jak daleko je cena od férové ceny. Při klidu se vrací k VWAP, v trendu jede po pásmu.
- **Anchored VWAP:** VWAP počítaný od zvolené události (dno, zpráva, začátek roku).
- **Volume profile:** kolik se zobchodovalo na každé ceně (sloupce z boku grafu).
  - **POC:** cena s největším objemem = magnet.
  - **Value area (VAH/VAL):** pásmo, kde proběhlo 70 % objemu.
  - **HVN / LVN:** místa s vysokým / nízkým objemem. Na LVN cena rychle projíždí.
  - **Naked POC:** POC z minulých dní, na který se cena ještě nevrátila.
- **Market profile (TPO):** podobné, ale počítá čas, ne objem.
- **Initial balance (IB):** rozpětí první hodiny obchodování. Průraz a rozšíření (>2× IB) = trendový den.

## 3. Option flow (co dělají opce a dealeři)
- **Opce:** call = právo koupit, put = právo prodat za danou cenu (strike) do expirace.
- **Dealer / market maker:** banka nebo firma, která opce prodává a nakupuje a riziko zajišťuje obchodem s podkladem (futures, BTC).
- **Delta:** o kolik se změní cena opce, když se pohne podklad o 1.
- **Gamma:** jak rychle se mění delta. Vysoká gamma = dealer musí hodně přizajišťovat.
- **GEX (gamma exposure):** odhad, kolik musí dealeři nakoupit/prodat, když se cena pohne o 1 %.
  - **Kladná gamma:** dealeři prodávají růst a kupují pokles → trh se uklidňuje, cena se „lepí“.
  - **Záporná gamma:** dealeři kupují růst a prodávají pokles → pohyby se zesilují.
- **Zero gamma / flip:** cena, kde se GEX mění z kladné na zápornou. Hranice klid/chaos.
- **Call wall / Put wall:** strike s největší gammou callů / putů = strop / podlaha.
- **Vanna:** jak se mění delta při změně volatility. **Charm:** jak se mění delta s plynutím času (hlavně ke konci dne).
- **0DTE:** opce, které expirují ten den. Dnes velká část obchodů na S&P 500.
- **HIRO / TRACE (SpotGamma):** placené nástroje, které odhadují, kolik musí dealeři zajišťovat, v reálném čase.
- **Max pain:** cena, kde by kupci opcí ztratili nejvíc. Úspěšnost nikdo nedoložil.
- **Put/Call ratio:** poměr objemu putů a callů = nálada.
- **Open interest (OI) opcí:** kolik opcí je otevřených na každém striku.
- **Blokový obchod:** velký opční obchod mimo knihu (fondy). Sám neřekne, jestli jde o sázku, nebo zajištění.
- **OPEX:** měsíční expirace (3. pátek). BTC na Deribitu expiruje v 8:00 UTC.

## 4. Volatilita (jak divoký bude den)
- **Implikovaná volatilita (IV):** jakou volatilitu čeká trh podle ceny opcí.
- **VIX:** očekávaná volatilita S&P 500 na 30 dní. **VIX1D:** na dnešní den. **VXN:** pro Nasdaq.
- **DVOL:** „VIX pro bitcoin“ z Deribitu. Denní pohyb ≈ DVOL / 19 (DVOL 60 ≈ 3 % za den).
- **Skew / 25Δ risk reversal:** o kolik jsou dražší puty než cally. Drahé puty = strach.
- **Term structure:** srovnání volatility krátkých a dlouhých opcí. Krátké dražší (backwardation) = panika teď.

## 5. BTC deriváty
- **Perpetual (perp):** futures bez expirace, hlavní nástroj na Binance/Bybit.
- **Funding:** poplatek každých 8 h mezi longy a shorty. Kladný = longy platí, trh je přepákovaný na růst.
- **Open interest (OI):** kolik pozic je otevřeno. Roste = do trhu jde nová páka (směr neznámý).
- **Likvidace:** burza násilně zavře pozici s pákou. Kaskáda likvidací = prudký pohyb.
- **Likvidační heatmapa:** model, kde by mohly být likvidace. Je to odhad, ne fakt.
- **Basis:** rozdíl ceny futures a spotu.

## 6. Burzy a trhy
- **ES / MES:** futures na S&P 500 (mikro = 1/10). **NQ / MNQ:** futures na Nasdaq 100.
- **SPX / SPY:** index S&P 500 / ETF na něj. **NDX / QQQ:** to samé pro Nasdaq.
- **RTH:** běžné obchodní hodiny USA 9:30–16:00 New York (15:30–22:00 u nás).
- **Tick:** nejmenší krok ceny (ES 0,25 bodu = 12,50 USD).

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/Opce|Opce]] · [[Mapa/Pojmy/Order flow|Order flow]] · [[Mapa/Pojmy/Gamma a dealeři|Gamma a dealeři]]
<!-- /souvisi -->
