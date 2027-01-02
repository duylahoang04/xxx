---
titul: Slavní risk manažeři – pravidla, důkazy, použití na FTMO
overeno: 2026-12-21
stav: koncept; zdroje z webu (sekundární), primární texty nutno dohledat
oznaceni: "[Z PAMĚTI]" = neověřeno online; "ODHAD" = můj odhad
kontext: FTMO 100k, denní limit 3 % (náš buffer), max ztráta 10 % statická, NQ/ES, systematicky
---
# TOP 5: proč právě tito
Vybráni, protože mají (a) veřejně popsaná pravidla rizika, (b) dlouhý záznam. Pozor: **survivorship bias** – vybíráme vítěze
ex post; tisíce stejně disciplinovaných traderů zmizely a nikdo o nich nepíše. Anekdota ≠ důkaz. Nevybráni: Simons/Renaissance
(žádná veřejná pravidla, jen vágní), Hite/Dennis (turtles – pravidlo 1 % a ATR jsou veřejné, ale jde o druhotné zdroje; dobrý kandidát na další kolo).

## 1. Ed Thorp (Princeton Newport, Kelly)
- Výsledky: Princeton/Newport 1969–1989 cca 15–16 % ročně čistě, směrodatná odchylka ~4 % (sekundární blogy, **zdroje se liší 15,1 vs 15,8 %** – neověřeno primárně). Osobně ~20 %/rok za 28,5 let (Thorp 1998, citováno sekundárně).
- P1 Kelly maximalizuje dlouhodobý růst, ale krátkodobě je velmi rizikové. [MacLean, Thorp, Ziemba: Good and bad properties of the Kelly criterion, 2010/2011, https://www.stat.berkeley.edu/~aldous/157/Papers/Good_Bad_Kelly.pdf – ověřeno přímo]
- P2 Sázet 2× Kelly = růst ≈ nula (+ bezriziková sazba); nad tím záporný. Nikdy nepřestřelit. [tamtéž, s. 3]
- P3 Používat zlomek Kelly (půl) – míň růstu, výrazně míň rizika; ani to ale nezaručí výsledek (příklad: 700 sázek s výhodou, půl-Kelly může skončit na 14,5 % kapitálu). [tamtéž, s. 7]
- P4 Odhad výhody je nejistý → skutečná optimální sázka je menší než vypočtená. [Z PAMĚTI: Thorp 2006, "The Kelly Criterion in Blackjack, Sports Betting and the Stock Market", https://sites.oxy.edu/lengyel/M330/thorp/paper.htm – web vrátil 503, nenačteno]
- P5 Market-neutral / zajištěné pozice (konvertibily vs akcie) – malá volatilita je cíl. [Z PAMĚTI]
- Data vs anekdota: matematika Kelly = **dokázaná věta** (za známých pravděpodobností). Záznam fondu = anekdota (jeden fond, přeživší, vlastní reporting).

## 2. Paul Tudor Jones (Tudor)
- Výsledky: kolem 1987 krachu byl podle Market Wizards (Schwager) flat; číselné výnosy fondu neověřeny [Z PAMĚTI].
- P1 „Defense first“ – hraj obranu, aby ses nezničil. [rozhovor Market Wizards, přes https://25iq.com/2015/07/25/a-dozen-things-ive-learned-from-paul-tudor-jones-about-investing-and-trading – sekundární]
- P2 Cíl poměr zisk:riziko 5:1 → stačí ~20 % výher. [tamtéž; https://www.ebc.com/forex/paul-tudor-jones-s-market-winning-strategy-explained]
- P3 Pod 200denním průměrem jít ven (1987). [Market Wizards, sekundárně]
- P4 „Nikdy nepřikupovat ztrátu“ – **jen parafráze z výčtů, ne ověřený citát**.
- P5 „1 % na obchod“ – **nenalezen primární zdroj** → nepoužívat jako jeho pravidlo.
- Data vs anekdota: 200denní MA/trend jako filtr má akademickou oporu (viz Faber 2007 [Z PAMĚTI]); 5:1 je cíl, ne záruka (reálně 5:1 + 20 % výher je velmi křehké). Zbytek anekdota.

## 3. Ray Dalio (Bridgewater, All Weather)
- Výsledky: Bridgewater největší hedge fond světa; konkrétní čísla All Weather neověřena online [Z PAMĚTI].
- P1 „Holy Grail“: 15–20 dobrých, **nekorelovaných** zdrojů výnosu sníží riziko dramaticky bez snížení očekávaného výnosu. [Principles (Dalio), citováno přes https://macroops.substack.com/p/the-holy-grail-portfolio – sekundární; zdroje uvádějí 10–15 i 15–20]
- P2 Diverzifikace funguje jen u opravdu nekorelovaných zdrojů; Sharpe roste ~√N (2 zdroje ≈ 1,41×) – to je matematika, ne Dalioho tvrzení.
- P3 All Weather / risk parity: vyvažovat podle rizika, ne podle kapitálu (růst × inflace, 4 režimy). [Z PAMĚTI; Bridgewater/Dalio]
- P4 Korelace nejsou stabilní – stoupají v krizích. [sekundární komentáře; potvrzeno v literatuře o korelacích v krizích, Z PAMĚTI]
- Data vs anekdota: √N je dokázané **jen při nulové korelaci**; „80 % redukce rizika“ je neověřené tvrzení z blogů. Pro nás: NQ a ES mají korelaci ~0,9+ [ODHAD] → **to NENÍ 2 zdroje**.

## 4. Stanley Druckenmiller (Duquesne)
- Výsledky: ~30 % ročně, žádný ztrátový rok 1981–2010 (Morgan Stanley Hard Lessons, přes vyhledávání; sekundárně). Lost Tree Club 2015: 1 000 $ → cca 2,6 mil. $ za 30 let před daněmi (https://theideafarm.com/miscellaneous/speech-at-lost-tree-club/ – jen shrnutí, ne přepis).
- P1 „Preservation of capital + home runs“ (převzato od Sorose). [Lost Tree Club 2015, citováno sekundárně]
- P2 Velikost pozice podle přesvědčení – velké sázky jen na nejlepší nápady; diverzifikaci označil za „nejzavádějící koncept“. [tamtéž, sekundárně]
- P3 Rychle řezat ztráty při změně názoru. [Z PAMĚTI]
- P4 Soros zvýšil pozici na libru z 100 % na 200 % expozice, když byl přesvědčen (1992). [theideafarm shrnutí]
- Data vs anekdota: čistě **anekdota** + diskreční makro; velikost podle přesvědčení se u systematiky těžko převádí (a P2 je v konfliktu s Dalio P1 – nejde obojí).

## 5. Mark Spitznagel / Nassim Taleb (Universa)
- Výsledky: Universa uváděla +3 612 % za březen 2020 – **sporné**: Bloomberg (Aaron Brown) „legit, ale s hvězdičkou“ (jen titulek načten, text 403). Kritici: tail hedge bez dokonalého načasování nic neřeší (Ben Meng, CalPERS).
- P1 Malý podíl (≈3,3 %) na tail hedge + zbytek v S&P 500; WSJ: 12,3 %/rok 10 let do 2/2018 (Wikipedia/WSJ, sekundárně: https://www.wikipedia.org/wiki/Universa_Investments).
- P2 Hedge nesmí záviset na načasování („předpokládej nejhorší načasování“, Spitznagel).
- P3 Barbell (většina bezpečně + malá část extrémně rizikově) [Taleb, Antifragile, Z PAMĚTI].
- P4 Neobchodovat tak, aby jediná událost zničila účet.
- Data vs anekdota: výsledky vydává sama firma, bez nezávislého auditu → anekdota; zásada „nepřežít = konec“ je logicky pevná (ruin).

# Tabulka: pravidlo → použití na FTMO → soulad s výzkumem
| Pravidlo | Použití u nás (NQ/ES, FTMO 100k) | Soulad s výzkumem |
|---|---|---|
| Zlomek Kelly (Thorp) | Riziko/obchod max 0,25–0,5 % (ODHAD), nikdy plný Kelly; odhad hrany je nejistý | **Ano** – dokázáno (MacLean–Thorp–Ziemba) |
| Nikdy nad 2× Kelly | Pevný strop rizika/obchod v kódu, ne v hlavě | **Ano** – věta o růstu |
| Defense first (PTJ) | Denní stop 3 % vč. otevřeného rizika → konec dne; max ztráta 10 % = tvrdý stop dříve (např. 6–7 %) | Logika ruin ano; konkrétní čísla = ODHAD |
| 200denní MA filtr | Testovat jako filtr režimu na NQ/ES s OOS a náklady | **Částečně** – literatura pro trend ano, ale po zveřejnění slábne (−58 %, McLean & Pontiff 2016) |
| 5:1 zisk:riziko | Nepoužít jako cíl; počítat reálný profit factor po nákladech | **Ne** – cíl bez výpočtu, křehké |
| Nepřikupovat ztrátu | Zákaz martingale/averagingu v pravidlech systému | **Ano** – averaging zvyšuje riziko ruin (logika; dokázáno u martingale) |
| 15 nekorelovaných zdrojů (Dalio) | Ne NQ+ES (korelace vysoká); max 2–3 skutečně odlišné logiky/časové rámce, ověřit korelace ekvity křivek | **Ano** matematicky (√N), **ne** v praxi: korelace v krizi roste |
| Velikost podle přesvědčení (Druck.) | Ne diskrečně; max škálovat riziko podle volatility (cílení vol.), ne podle „pocitu“ | **Slabě** – bez dat; vol. targeting má oporu |
| Tail hedge (Universa) | Na FTMO ne: opce na indexy stojí náklady, malý účet, drag; hedge = tvrdý stop + nepřenášet přes víkend/zprávy | **Sporné** – zisky nezávisle neověřeny |
| Barbell | Nevhodné: FTMO pokutuje obě křídla (limity ztráty) | **Ne** pro naši situaci |

# Závěr pro Duyho (shrnutí)
1. Nejpevnější a jediné **dokázané**: Kelly/zlomek Kelly a diverzifikace jen přes nekorelované zdroje; zbytek je převážně anekdota přeživších.
2. Pro FTMO platí hlavně: malé fixní riziko na obchod, tvrdý denní/celkový stop v kódu, žádné averagování, žádné 5:1 sny.
3. Nic z toho není signál, jen rámec rizika; jejich výnosy nelze kopírovat, protože neznáme mrtvé fondy.
4. Mezery: Thorp 2006 (503), Dalio Principles, Market Wizards a Lost Tree přepis nebyly načteny z primárního zdroje – nutno doplnit; nic placeného jsem nepoužil.

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/Velikost pozice|Velikost pozice]] · [[Mapa/Pojmy/Korelace|Korelace]] · [[Mapa/Pojmy/SP500|SP500]]
- **Zmiňuje ji:** [[knihovna/risk-management/0-souhrn|Risk management: souhrn a návrh pravidel pro FTMO (21. 12. 2026)]]
<!-- /souvisi -->
