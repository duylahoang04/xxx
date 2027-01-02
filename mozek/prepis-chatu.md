# Přepis chatu Duy ↔ Claude (projekt mf-millionaire-trading)

Jen zprávy mezi Duyem a Claudem, bez interní práce nástrojů. Vygenerováno automaticky.

### Duy (2026-12-15 22:19 UTC)

Started this thread from a suggestion.

### Claude (2026-12-15 22:19 UTC)

Before I draft a plan, I have a few questions. Feel free to answer in Czech if that's easier (klidně odpovězte česky).

The project's stated goal is to show that AI trading isn't slop. To shape the plan around that:

1. **What would count as proof?** For example, a backtest that beats a benchmark, a live paper-trading record over a few months, a public write-up or dashboard, or a comparison of AI against simple strategies.
2. **Who are you trying to convince?** Yourself, friends, an online audience, or potential investors or employers?
3. **What do you already have?** Code, a repo, a broker or data API account, a strategy idea, past results, or nothing yet.
4. **Which market and what timeline?** Stocks, crypto, forex or something else, and is it a weekend project or months of work?
5. **Real money or paper trading?** And roughly how comfortable are you with Python and data work?

Once you answer, I'll send a short plan of two to four steps and wait for your edits before starting.

### Claude (2026-12-15 22:21 UTC)

Rozumím, budu psát česky. Tady je podrobnější sada otázek. Stačí odpovědět stručně a klidně jen na ty, které víš. Zbytek doladíme.

**A. Cíl a „důkaz"**
1. Co přesně znamená „AI trading není slop"? Že AI vydělá víc než trh, že je lepší než jednoduchá strategie, nebo že dělá rozumná a vysvětlitelná rozhodnutí?
2. Jaký výsledek by tě osobně přesvědčil? Například „X % ročně nad S&P 500 / BTC", „Sharpe ratio nad 1" nebo „3 měsíce v plusu naživo".
3. Co by naopak znamenalo, že hypotéza neplatí? Jsi ochotný zveřejnit i neúspěch?
4. Do kdy to chceš mít hotové a co je „cílová čára", kdy řekneš, že je projekt dokončený?

**B. Publikum**
5. Komu to dokazuješ? Sobě, kamarádům, komunitě (Reddit, X, YouTube), zaměstnavateli, nebo investorům?
6. V jaké podobě má výsledek být? Repozitář na GitHubu, web s živými výsledky, článek, video, nebo prezentace?

**C. Co „AI" znamená**
7. Jakou AI máš na mysli? Jazykový model (Claude, GPT), který čte zprávy a rozhoduje, klasické strojové učení na cenách (např. XGBoost, LSTM), reinforcement learning, nebo kombinaci?
8. Máš už konkrétní nápad na strategii, nebo ji teprve hledáme?
9. Má AI obchodovat úplně sama, nebo jen dávat signály, které potvrdíš ty?

**D. Trh a peníze**
10. Na jakém trhu? Akcie, ETF, krypto, forex, nebo futures?
11. Jaký časový rámec obchodů? Minuty (daytrading), dny, nebo týdny?
12. Papírové obchodování, nebo skutečné peníze? Pokud skutečné, s jakou částkou jsi ochotný počítat, že ji můžeš ztratit?
13. Máš účet u brokera nebo burzy (např. Alpaca, Interactive Brokers, Binance, XTB)?

**E. Co už máš**
14. Máš nějaký kód, repozitář, notebook, nebo data? Pokud ano, pošli odkaz.
15. Máš přístup k datovým zdrojům nebo API (ceny, zprávy) a klíče k AI API?
16. Jak jsi na tom s Pythonem, daty a backtestováním? Začátečník, pokročilý, nebo profík?
17. Kolik hodin týdně tomu můžeš věnovat?

**F. Spolupráce se mnou**
18. Chceš, abych psal kód a ty ho jen spouštěl a kontroloval, nebo chceš kód psát sám a já radím?
19. Mám ti připojit GitHub repozitář, kam budeme práci ukládat?

Až odpovíš, pošlu krátký plán o 2 až 4 krocích a počkám na tvoje úpravy, než začnu.

### Duy (2026-12-15 22:39 UTC)

A.
1) pokud se rekne ai trading dost uzivatelu co se pohybuje v tradingu tak tomu moc neveri ze ai zvladne tradit a casto chybuje nebo nahoda ktera nema primej zdroj od ceho bys to dokazal vysvetlit

2) jako vysledek si predstavuju to ze diky ai tradingu zvladnu mit 10 fundovanych uctu po 200k dolary vydelat mesicne 1 % a diky tomu si postavit live account

3) hypoteza by pro me neplatila kdybych si koupil 1 fundovany ucet a ten by neprosel certifikaci po tom co jsem to mesice krmil daty, ucil ho, backtestil a zkusil ho na paper tradingem a potom by nezvladl certifikaci ve fundovany casti

4) davam si pul rok na tento projekt vic casu tomu davat nebudu jelikoz toho sam hodne mam na starost

B.

5) nikomu to nedokazuju spis sobe

6) jak jsem povidal ve 2)

C.

7) myslel jsem tebe claude tebe nakrmim daty a budes nejen cist zpravy 24/7 ale i ktery bude rozhodovat na zaklade pevnych pravidel ktere ti stanovym a sam se budes ucit z chyb ktere si udelal

8) budeme se drzet v oblasti option flow a order flow

9) chci projekt nastavit tak aby umela jak sama obchodovat tak zaroven umet davat signaly co udelala proc to udelala s tim ze tam bude nejaka kombince kdy do toho zasahnu ja 

D.

10. chci to zkusit na kryptu (bitcoin, ethereum, solana), forex (top 5 nejobchodovatelnejsi pary), futures (nasdaq, sp500)

11. daytrading

12. ze zacatku budeme backtestit, stred projektu paper trading a konec tradingu te vypustime do sveta a uvidime co umis

13. vubec nic zatim ale neni potreba resit to doladime

14. mam repozitar na githubu a mas k nemu pristup 

15. bohuzel zatim jeste ne a potrebuju poradit jelikoz co ja potrebuju tak jsou cisty data ktere jsou vhodne na backtesting a vyuzivani pro muj styl daytradingu a strategii option flow a order flow 

16. jsem uplne zacatecnik neumim zadny programovaci jazyk

17. kolik je potreba pro to abych tento projekt dotahl co nejrychlejc a zaroven nevycerpal tydenni limit do 2 hodin

F.
18) ano chci abys delal kod a spoustel ho

19) ano chci abys mi pripojil github repozitar a tam budeme praci ukladat ale vylozene co chci tak abys do notion udelal novej chat kde budes zaznamenavat nase session co se stalo jaky je pokrok co je potreba udelat co nam jeste chybi, kde se deje chyba a tyhle hovna proste vsechno co se behem session a data udelalo takovej denik budes v notion takze tam vytvor samostatny chat

### Claude (2026-12-15 22:39 UTC)

Díky, to je hodně užitečné. Teď najdu tvůj repozitář, založím deník v Notionu a sepíšu plán.

### Claude (2026-12-15 22:40 UTC)

Návrh plánu je hotový a deník v Notionu je založený: [Deník – AI trading projekt](https://app.notion.com/p/4373201df20481d1b9a0cf1b8977d847). Je to zatím soukromá stránka, kam ji chceš přesunout, řekni. Repozitář `ai-obchodni-tym` jsem uložil do projektu (odebrat ho jde v [Project settings](#project-settings/resources)).

**Návrh plánu na 6 měsíců**

**1. Základy a data (prosinec až leden)**
• Spolu sepíšeme tvoje order flow a option flow pravidla tak přesně, aby je šlo naprogramovat.
• Začneme **jedním trhem**, doporučuji futures Nasdaq a S&P 500. Pro ně existují čistá tick data s celou knihou objednávek (Databento, od zhruba 30 USD měsíčně). Krypto přidáme potom, data z burz jsou zdarma.
• Ověřím u 2 až 3 prop firem, jestli povolují obchodování botem a kolik účtů smíš mít.

**2. Backtest (únor až březen)**
Postavím backtest na tickových datech, včetně poplatků, slippage a pravidel prop firmy (denní ztráta, max. propad). Claude bude „přehrávat" historické dny, rozhodovat podle pravidel a ke každému obchodu napíše proč. Chyby se zapisují a podle nich upravujeme pravidla.

**3. Paper trading (duben až květen)**
Bot poběží 24/7 na serveru přes Claude API, protože tady v chatu nemůžu sledovat trh nepřetržitě. Signály s vysvětlením ti budou chodit do telefonu a budeš moct zasáhnout.

**4. Fundovaný účet (červen)**
Koupíme jeden challenge. Když projde, škálujeme k 10 účtům. Když ne, hypotéza podle tvé definice neplatí.

**Musíš vědět**
• Forex nemá centrální burzu, takže skutečný order flow tam není. Doporučuji ho vynechat nebo nechat na konec.
• Tvůj repozitář má pravidlo „systém NIKDY nezadává obchody" a je postavený na swing a FTMO. Navrhuji udělat nový směr vedle a z existujícího převzít, co se hodí (data, risk, deník).
• Na otázku 17: od tebe stačí 3 až 5 hodin týdně (pravidla, kontrola, rozhodnutí). Práci budu dělat v soustředěných blocích, aby to šetřilo limit.

Uprav, co chceš. Začnu krokem 1, až plán schválíš.

### Duy (2026-12-15 22:43 UTC)

1)

* orderflow a option flow strategie neumim jenom vim ze to je zatim nejlepsi strategie ktera ma opodstatnenej zaklad nez nejaky ict nebo klesleni na grafu takze to budeme muset taky sestavit spolu pravidla ale nechci aby sis vymyslel hovna

### Duy (2026-12-15 22:50 UTC)

1)

* orderflow a option flow strategie neumim jenom vim ze to je zatim nejlepsi strategie ktera ma opodstatnenej zaklad nez nejaky ict nebo klesleni na grafu takze to budeme muset taky sestavit spolu pravidla ale nechci aby sis vymyslel hovna
* hele zacneme jednim trhem souhlasim a vzhledem k tomu ze data z burz jsou zdarma tak zacneme s jednoduchym bitcoinem potom budeme skalovat
* over vsechny validni a dobre ohodnocene prop firmy s tim ze over kompletne vsechny jejich pravidla ktera se stahuji na nas s tim ze chci od a-z abys umel jejich podminky protoze to je tez dulezity a vyber mi top 5 prop firem ktere budou vhodny na nas projekt


2.

* postav backtest na datech ale chci presne poplatky a slippage a pravidel prop firmach s tim ze chci aby backtest z tebe dokazal udelat neomylnym. vim ze to je skoro nemozny a vzdycky tam bude chyba ale chci aby ses z tech chyb ucil upravoval pravidla na zaklade toho propocitaval scenare jak jinak by to bylo lepsi a pamatoval si ty chyby


to je konec mych poznamek k tomu cos napsal a jinak ano na repozitar a jeho pravidlo zapomen kompletne vrat zpatky kroky co si udelal nove v repozitari a udelej novy kompletne zaloz novej a soukromej ciste jenom pro tento projekt

### Claude (2026-12-15 22:50 UTC)

Jasně. Nejdřív založím nový soukromý repozitář a upravím plán, pak se pustím do prop firem.

### Claude (2026-12-15 22:56 UTC)

Top 5 prop firem je hotových. Všechno je v repozitáři v [docs/prop-firmy.md](https://github.com/duylahoang04/mf-millionaire-trading/blob/main/docs/prop-firmy.md), u každého pravidla je odkaz na oficiální stránku firmy. Zápis je i v [deníku v Notionu](https://app.notion.com/p/4373201df20481d1b9a0cf1b8977d847).

Nový soukromý repozitář je [mf-millionaire-trading](https://github.com/duylahoang04/mf-millionaire-trading). Ve starém `ai-obchodni-tym` jsem nic nezměnil, takže není co vracet. Je ale pořád v seznamu projektu, odebrat ho můžeš v [Project settings](#project-settings/resources).

**Top 5 pro BTC bota**
1. **HyroTrader**: obchoduje se na Bybitu s reálnými daty, takže naše order flow data sedí 1:1. Vlastní bot je výslovně povolený. Účet 200k stojí 969 až 1 299 USD.
2. **Propr**: má oficiální API pro boty a boty nijak neomezuje. Je ale mladá a neregulovaná firma.
3. **Breakout** (patří Krakenu): má nejlepší renomé, jenže pravidlo pro boty nikde nemá.
4. **FTMO**: nejrenomovanější firma. BTC tam ale je jen jako CFD a v pravidlech má nejasnou větu o „umělé inteligenci".
5. **FXIFY**: boti jsou povolení, ale crypto účty jen do 100k.

Vyřadil jsem FundedNext (boti zakázaní, pokuta 25 000 USD) a The5ers (zakázané HFT a více obchodů naráz).

**Dvě věci, které musíš vědět**
• **10 × 200k u jedné firmy nejde.** Každá firma má limit na osobu, HyroTrader 200k a Propr 300k. Cíl 2 mil. USD by se musel rozložit na více firem.
• Všechny fundované účty jsou simulované. Firma ti vyplácí podíl ze simulovaného zisku.

U 4 firem chybí odpovědi, které jsou na webu nejasné. Otázky jsou na konci souboru. Chceš, abych ti připravil texty pro podporu? Poslat bys je musel sám.

Další krok je sestavit pravidla order flow a option flow ze studií (nic vymyšleného) a stáhnout BTC data. Pustím se do toho, až mi dáš vědět.

### Duy (2026-12-15 22:59 UTC)

jsme 2 lidi na to kteri jsme ochotny do toho jit. moje prace je stanovit strategii a on to automatizuje a hleda diry v systemu s tebou ja se mam postarat o financovani a backtest ze to bude fungovat ale on mi s tim pomuze

### Claude (2026-12-15 22:59 UTC)

Super, role jsem zapsal do plánu v repozitáři: ty strategie, financování a backtest, parťák automatizace a hledání děr, já kód a ověřování zdrojů.

Pro prop firmy to má jeden plus a jedno velké riziko:
• **Plus:** limity jsou na osobu, takže ve dvou máte dvojnásobek (např. HyroTrader 2 × 200k).
• **Riziko:** když dva lidi pojedou **stejného bota se stejnými obchody**, firmy to berou jako copy trading nebo koordinované obchodování. Zakazuje to HyroTrader, Propr, FTMO i Breakout a trestem je zrušení účtu bez výplaty. Breakout navíc zakazuje účty z jedné domácnosti, zařízení nebo IP adresy. Tohle musíme vyřešit dřív, než koupíme druhý účet.

Tři otázky:
1. Umí parťák programovat (Python, servery, API)? Podle toho mu nastavím práci.
2. Jaké má GitHub jméno? Přidám ho do repozitáře, ale jen když mi to potvrdíš.
3. Do tohohle projektu v Claude ho přidat nejde, je jen tvůj. Má mít vlastní deník v Notionu, nebo mu nasdílíš ten tvůj?

### Duy (2026-12-15 23:00 UTC)

samozrejme co je potreba je te jeste brutalne zrychlit a abys tolik nepalil tokeny jaky je reseni? to taky zapis do projektu jelikoz ty musis byt bleskovej a co jsem slysel tak abychom te zrychlili tak je potreba postavit mozek nejakej vid a ty budes motor takovej

### Claude (2026-12-15 23:00 UTC)

Dobrá otázka. Sepíšu řešení do repozitáře a hned ti ho vysvětlím.

### Claude (2026-12-15 23:01 UTC)

Řešení je zapsané v repozitáři: [docs/ARCHITEKTURA.md](https://github.com/duylahoang04/mf-millionaire-trading/blob/main/docs/ARCHITEKTURA.md). Pravidla pro šetření tokenů jsem dal i do CLAUDE.md, takže je dodrží každá další session.

Co jsi slyšel, je správně, jen to funguje obráceně. **Kód je motor, Claude je mozek.**

• **Motor (Python)** sleduje každý obchod na burze, počítá order flow, kontroluje pravidla a hlídá limity prop firmy. Reaguje v milisekundách a nic nestojí.
• **Mozek (Claude)** se volá jen v rozhodovacích bodech. Ráno udělá rozbor trhu a zpráv, u signálu řekne ano nebo ne a proč, a večer rozebere chyby. Je to pár volání denně místo tisíců.
• **Paměť** jsou soubory v repozitáři: pravidla, deník chyb a výsledky. Nic se nemusí zjišťovat znovu.

Důvod je jednoduchý. Já odpovídám za několik sekund, ale order flow se mění v milisekundách. Kdybych rozhodoval o každém ticku, byl bych pomalý a drahý.

Pro naše sessions to znamená: nejdřív čtu soubory v repozitáři, ne web. Opakované věci převádím na skripty a do velkého průzkumu jdu jen jednou. Ten dnešní na prop firmy byl jednorázový.

Pořád čekám na odpovědi k parťákovi (programování, GitHub jméno, Notion) a na tvoje „jedeme" k pravidlům order flow.

### Duy (2026-12-15 23:02 UTC)

hele muzeme pokracovat dal s tim ze muzeme resit order flow a option flow

### Claude (2026-12-15 23:03 UTC)

Jedeme. Nejdřív dohledám studie o order flow a option flow na Bitcoinu, pak z nich sepíšu pravidla.

### Claude (2026-12-15 23:05 UTC)

Přehled studií a první pravidla jsou hotové: [docs/strategie-zdroje.md](https://github.com/duylahoang04/mf-millionaire-trading/blob/main/docs/strategie-zdroje.md). Každé tvrzení má odkaz na studii.

**Co říká výzkum, upřímně**
• **Order flow** předpovídá cenu Bitcoinu jen na 0,1 až 3 sekundy dopředu. Studie Albers a kol. (2021) ukázala zisk před poplatky, ale ztrátu po nich. Prop firmy navíc HFT zakazují. Scalping na order flow pro nás tedy nejde.
• **Option flow** má jeden tvrdý důkaz. Recenzovaná studie (Baltussen a kol., 2021) zjistila, že když mají opční dealeři zápornou gammu, trh drží směr dne až do závěru. Testovali to ale jen na S&P 500. **Na Bitcoinu to zatím nikdo neotestoval**, a právě to může být náš důkaz, že nejde o slop.

**Navrhované hypotézy**
1. Gamma režim z opcí na Deribitu říká, jestli je den na momentum, nebo na návrat k průměru.
2. Při záporné gammě obchodovat ve směru dne.
3. Vstup jen tehdy, když order flow za posledních pár minut souhlasí se směrem.
4. Při kladné gammě hrát odraz od „gamma zdí".

Pravidla zapíšeme dřív, než uvidíme výsledky. Ladit budeme na letech 2023–24 a ověřovat na 2025–26. Výsledek porovnáme s náhodnými obchody.

**Co potřebuju od tebe**
• Schválit tyhle hypotézy, nebo je upravit.
• Toto prostředí neumí stahovat data z Binance, Bybitu a Deribitu. Pro stažení dat ti navrhnu nové cloudové prostředí, které ty weby povolí, a ty ho jen potvrdíš.

### Duy (2026-12-15 23:07 UTC)

z ceho si cerpal zdroje? pomuze ti ssrn.com stranka? zajima co chci je aby sis o techto veci co budeme delat naucil co nejvic s tim ze chci te nakrmit co nejvice daty o tom abys byl nejlepsi chapes jak moc obsesivne to chci abys byl ten nejlepsi

### Claude (2026-12-15 23:08 UTC)

Zdroje jsem bral z těchto míst:
• **arXiv** (volně dostupné vědecké preprinty): Cont 2014, Albers 2021, Wang 2025, Bieganowski 2026, Alexander 2021
• **Recenzované časopisy**: Journal of Financial Economics (Baltussen 2021, PDF ze stránky autora), Journal of Financial Econometrics (Cont 2014), Digital Finance od Springeru (Silantyev 2019)
• **Výzkum prodejce dat**: Glassnode. Ten jsem označil jako slabší, protože jde o jejich produkt bez statistického testu.

**SSRN ano, hodně pomůže.** Je tam většina pracovních verzí finančních studií. SSRN ale často blokuje automatické stahování. Nejspolehlivější je, když PDF stáhneš ty a nahraješ je sem do vlákna.

Jedna důležitá věc k „nakrmení": já se mezi sessions sám nic trvale nenaučím. Každá nová session začíná od nuly. Proto jsem v repozitáři založil [knihovnu znalostí](https://github.com/duylahoang04/mf-millionaire-trading/blob/main/knihovna/README.md). Každou studii nebo knihu, kterou mi dáš, přečtu celou a zapíšu do kartičky: data, přesná čísla, jestli to předpovídá i po poplatcích a co z toho bereme do pravidel. Každá další session pak čte kartičky, takže znalosti rostou a nemusí se znovu hledat na webu. To je ten „mozek".

Druhá část učení je backtest. Pravidla se upravují podle skutečných výsledků a chyb, ne podle toho, co si myslím.

**Co mi pošli:** PDF studií ze SSRN o order flow, option flow, gamma expozici a vnitrodenním momentu na kryptu. Z knih doporučuji *Trades, Quotes and Prices* (Bouchaud a kol.) a *Trading and Exchanges* (Harris), obě jsou základ mikrostruktury trhu. Klidně posílej po dávkách, každou zpracuju a zapíšu.

### Duy (2026-12-15 23:09 UTC)

chapes ze ssrn studie tak jich je stovky a stovky chci aby sis nasel jinej zpusob jak si ziskat znalosti

### Claude (2026-12-15 23:09 UTC)

Rozumím. Zkusím automatické hledání přes vědecké databáze s API, ty pokrývají i SSRN.

### Claude (2026-12-15 23:09 UTC)

Vytvořím nové cloudové prostředí „mf-millionaire-trading". Povolí vědecké databáze OpenAlex, Semantic Scholar a arXiv a k tomu data z Binance, Bybitu a Deribitu. Teď to všechno blokuje. Na kartě to stačí potvrdit.

### Claude (2026-12-15 23:10 UTC)

**Musíš udělat jednu věc:** v [Project settings](#project-settings/environment) vyber u Cloud environment nové prostředí **mf-millionaire-trading**. Vytvořil jsem ho, ale tohle vlákno se do něj přepnout nedá. Další vlákna už v něm poběží a budou mít přístup k vědeckým databázím i k datům BTC.

**Jak získám znalosti bez ručního čtení stovek studií**
1. **Automatické hledání.** Skript se zeptá databáze OpenAlex, která obsahuje i SSRN, arXiv a časopisy. Za pár sekund vrátí stovky studií i s abstrakty a počtem citací.
2. **Třídění.** Nejdřív přehledové studie (review), protože jedna shrnuje desítky dalších. Pak nejcitovanější a nejnovější.
3. **Rychlé shrnutí.** Abstrakty hromadně projde nejlevnější model, takže to stojí haléře.
4. **Plné čtení jen top asi 20 studií.** Z nich udělám kartičky do knihovny.
5. **Hlavní zdroj jsou naše vlastní data.** Backtest na skutečných BTC datech ukáže, co funguje, lépe než jakákoli studie. To je nejpoctivější učení.

Postup i skript jsou v [knihovně v repozitáři](https://github.com/duylahoang04/mf-millionaire-trading/blob/main/knihovna/README.md). Až prostředí přepneš, napiš sem nebo koordinátorovi. Spustím hledání a pak stažení dat.

### Duy (2026-12-15 23:11 UTC)

udelej si to jak chces ale co chci tak aby me zatim nestalo zadnou korunu a naucil se z toho co nejvic s tim ze chci zpetne cos udelal jak si dosel k cili

### Claude (2026-12-15 23:11 UTC)

Platí. Zatím to nebude stát ani korunu. Používám jen bezplatné zdroje (OpenAlex, arXiv, data z burz) a shrnutí dělám přímo tady, ne přes placené API. Pravidlo „0 Kč" je zapsané v CLAUDE.md, takže ho dodrží i další vlákna.

Zpětný přehled je v [docs/POSTUP.md](https://github.com/duylahoang04/mf-millionaire-trading/blob/main/docs/POSTUP.md). U každého výsledku najdeš cíl, zdroje, kroky, co jsem zamítl a proč. Od teď ho doplňuju po každém kroku.

Další krok pořád čeká na přepnutí prostředí na **mf-millionaire-trading** v [Project settings](#project-settings/environment). Pak spustím hledání studií a stažení BTC dat.

### Duy (2026-12-15 23:12 UTC)

okey tak pokracuj a ziskej informace a znalosti

### Claude (2026-12-15 23:12 UTC)

Jdu na to. Dokud prostředí nepřepneš, hledám přes webové vyhledávání a čtu studie. Je to taky zdarma.

### Claude (2026-12-15 23:15 UTC)

Knihovna má teď 19 kartiček studií a mám jeden důležitý nález. Všechno je v [knihovně](https://github.com/duylahoang04/mf-millionaire-trading/tree/main/knihovna/karticky) a postup v [POSTUP.md](https://github.com/duylahoang04/mf-millionaire-trading/blob/main/docs/POSTUP.md).

**Nález:** recenzovaná studie [Shen, Urquhart, Wang (2022)](https://reading-9.eprints-hosting.org/100181/3/21Sep2021Bitcoin%20Intraday%20Time-Series%20Momentum.R2.pdf) prokázala vnitrodenní momentum **přímo na Bitcoinu**. Výnos od 17:00 EST předchozího dne do 30 minut po ranním otevření předpovídá směr posledních 30 minut před 17:00 EST. Funguje jen ve dnech s vysokým objemem a volatilitou.

**Háček:** edge je jen 3 až 10 bps na obchod. Tržní příkazy u HyroTraderu stojí 11 bps tam a zpátky, takže by ho sežraly. S limitními příkazy jsou to 4 bps a edge zůstane. Proto musí bot vstupovat i vystupovat limitními příkazy.

**Naše novinka k testu:** přidáme podmínku záporné gammy z opcí podle Baltussena (2021). Na Bitcoinu tuhle kombinaci zatím nikdo netestoval.

**Varování ze studií:** order flow na minutách u BTC zatím nemá žádný důkaz. A pravidla vybraná z mnoha kombinací v pozdějším testu selhávají. Proto budeme mít málo parametrů a pevný plán testu.

Hypotézy jsou upravené v [strategie-zdroje.md](https://github.com/duylahoang04/mf-millionaire-trading/blob/main/docs/strategie-zdroje.md). Náklady zatím 0 Kč.

Další krok je stáhnout BTC data a pustit první backtest. Na to potřebuju, abys v [Project settings](#project-settings/environment) vybral prostředí **mf-millionaire-trading**.

### Duy (2026-12-15 23:16 UTC)

kolik studii sis stahl a precetl?

### Claude (2026-12-15 23:16 UTC)

Upřímně: **20 dokumentů**. Nic jsem nestahoval jako PDF, všechno jsem četl online. Hloubka čtení se liší:

• **Celé nebo skoro celé (asi 6):** Albers 2021, Wang 2025, Cestari 2023, Jeon 2026, Wu & Pinsky 2026, Glassnode (2 články)
• **Delší studie částečně (asi 10):** u dlouhých PDF jsem přečetl zhruba prvních 40 000 znaků doslova, zbytek jen jako automatické shrnutí. Patří sem i dvě klíčové studie, Shen 2022 a Baltussen 2021, a dále Bieganowski, Atanasova, Mavropoulos, He (perpetuals), studie o propadech BTC a dva přehledy.
• **Jen abstrakt (3):** Cont 2014, Silantyev 2019, Alexander 2021
• **Jen identifikace (1):** Fieberg 2025, protože se netýkal našeho tématu

Dva přehledové články shrnují dohromady **138 a 977 studií**. Já jsem ale četl jen ty přehledy, ne studie v nich.

Čísla z doslovně přečtených částí jsou spolehlivá. Čísla ze shrnutí mají v kartičkách menší jistotu. U Shen 2022 a Baltussen 2021 doporučuji přečíst celé PDF, protože na nich stojí hlavní hypotéza. Udělám to jako první, jakmile bude nové prostředí.

### Duy (2026-12-15 23:19 UTC)

co chci je aby sis to precetl fucking cely kompletne vsechno co se da ja nechci aby sis precetl kousek ja chci aby si byl zasranej messi ve fotbale ja chci aby si byl michael b jordan v basketu JA CHCI ABYS BYL ZASRANEJ EINSTEIN VE FYZICE takze vrat tu svou prdel zpatky a neflakej to ja vim ze mas na vic takze mame tema bitcoin, order flow, option flow a jejich trading. s tim ze mi zjisti ten. edge ja chci poradnej edge sharpe co mel zasranej typek co predpovedel krach 2008 ja normalne si z tebe udelat vlka z wolf street

### Claude (2026-12-15 23:19 UTC)

Rozumím. Jdu nejdřív celé přečíst dvě studie, na kterých stojí hlavní hypotéza, a to sekci po sekci včetně všech tabulek.

### Claude (2026-12-15 23:23 UTC)

Obě klíčové studie jsem teď přečetl kompletně, sekci po sekci a všechny tabulky. Kartičky jsou přepsané: [Shen 2022](https://github.com/duylahoang04/mf-millionaire-trading/blob/main/knihovna/karticky/shen-2022.md) a [Baltussen 2021](https://github.com/duylahoang04/mf-millionaire-trading/blob/main/knihovna/karticky/baltussen-2021.md).

**Co jsem při plném čtení našel a předtím mi uniklo**
• Nejsilnější signál na BTC není ranní pohyb. Je to **obrácený pohyb předposlední půlhodiny**: když cena mezi 16:00 a 16:30 EST roste, v posledních 30 minutách spíš klesá. Kombinace obou signálů má Sharpe 1,72 a úspěšnost 58 %, ale bez poplatků.
• **Varování:** edge slábne. V roce 2013 měl Sharpe 2,45, v roce 2020 jen 0,21. Kdybych četl jen začátek, tohle bych přehlédl.
• U Baltussena se potvrdilo: momentum funguje jen při záporné gammě (t = 4,78), při kladné vůbec. Poplatky nepočítali a sami píšou, že po nich to pro většinu investorů nemusí vyjít.

**K edge jako Burry:** to byla jedna velká sázka na krach, ne denní strategie. Žádná studie takový Sharpe na intraday BTC nemá. Skutečný edge najdeme jen vlastním testem na datech 2021–2026. První test bude, jestli edge ze studie Shen přežil do dneška. Když ne, hypotéza padá dřív, než přidáme gammu. Takhle se nevyhodí peníze za challenge.

Čtecí nástroj tady vrací doslova jen asi 40 000 znaků, zbytek jsem musel tahat cíleně po sekcích. Stoprocentní čtení všech studií a stažení dat spustím hned po přepnutí prostředí na **mf-millionaire-trading** v [Project settings](#project-settings/environment). Skript je na to připravený.

### Duy (2026-12-15 23:24 UTC)

co me zajima je jeste dalsi studie co sis precetl to mi chces rict ze sis precetl jenom 2 studie?

### Claude (2026-12-15 23:24 UTC)

Ne, prošel jsem jich 20. Kompletně jsou ale zatím jen ty 2 klíčové a asi 6 krátkých, u kterých se celý text vešel najednou (Albers, Wang, Cestari, Jeon, Wu & Pinsky, 2× Glassnode). Zbylých 12 bylo jen částečně nebo jen abstrakt, celkový počet zůstává 20.

Těch 12 teď stejným postupem dočítám celé, sekci po sekci. Ozvu se, až budou kartičky přepsané.

### Claude (2026-12-15 23:29 UTC)

Zbylých 12 studií je dočteno. Celkový stav je teď **17 z 20 přečteno celých**. Zbývají tři výjimky: Silantyev 2019 nemá na webu plný text, Fieberg 2025 se netýká našeho tématu a některé tabulky jsou v článcích jen jako obrázky. Kartičky jsou přepsané v [knihovně](https://github.com/duylahoang04/mf-millionaire-trading/tree/main/knihovna/karticky).

**Co plné čtení změnilo**
• **Opční tok nepředpovídá směr Bitcoinu**, jen volatilitu (Alexander 2022, 3,4 mil. obchodů z Deribitu). Opce proto použijeme jako filtr režimu dne, ne jako signál nákupu nebo prodeje. Tím se potvrzuje logika gamma režimu.
• **Sekundový order flow na BTC neporazil ani prosté držení** (Bieganowski 2026, data 2022–2025, p = 0,75). Scalping je definitivně mimo hru.
• **Přehledy 138 a 977 studií** ukazují, že BTC je neefektivní na 5 až 120 minut, ne na 1 minutě. To přesně sedí se strategií posledních 30 minut.

**Jedno rozhodnutí pro tebe:** podle Alexandra (2022) Deribit historická tick data opcí zdarma už nedává. Dostupná jsou jen placeně (Tardis, CoinAPI). Ověřím to po přepnutí prostředí. Pokud se to potvrdí, gamma režim půjde zdarma počítat jen z aktuálních dat dopředu, ne zpětně v backtestu. Pak se rozhodneš, jestli za data zaplatit. Cenu ti předem spočítám.

Další na řadě: Aslan & Sensoy 2020, Manahov & Urquhart 2021 a Eross 2019, všechno o vnitrodenní neefektivitě BTC.

### Duy (2026-12-15 23:31 UTC)

chci aby si hledal dal studie dalsi, nove, jak rikam dokud si neprectes 100 studii o option flow, orderflow strategiich ktery se vyuzivaji a nevybral mi ty nejlepsi strategie v orderflow a option flow a co by si zkombinoval do sebe aby si zvysil win rate. udelej vse pro to aby si nasel zpusob jak zvysit win rate

### Claude (2026-12-15 23:32 UTC)

Jdu na to. Nejdřív sestavím seznam 100 studií napříč tématy a pak je budu číst po dávkách.

### Claude (2026-12-15 23:45 UTC)

Hotovo. Prošel jsem **106 studií** a vybral strategii, která má nejlepší šanci zvednout win rate. Ke každé studii je napsané, jak důkladně jsem ji četl: zhruba 69 celých slovo od slova, asi 20 z větší části (60–95 %) a asi 17 jen částečně (kolem 40 %). Pět webů čtení zablokovalo, ty do počtu nezahrnuju.

**Co ze studií vychází:**
- Order flow předpovídá cenu jen na sekundy, maximálně asi 2 minuty, a po poplatcích nevydělá. Proto ho použiju jen k načasování vstupu a jako ochranu, ne jako signál.
- Opce u BTC prozrazují, jak moc se bude cena hýbat, ale ne kterým směrem. Slouží tedy jako filtr podmínek na trhu.
- Win rate nejvíc zvedne, když se shodnou dva nezávislé signály. V jedné studii to zvedlo úspěšnost z 54 % na 77 %, jenže obchodů bylo méně. Pomáhá i obchodovat jen ve dnech s vysokým objemem a volatilitou.

**Strategie č. 1:** večerní momentum na BTC podle Shena (2022) s 11 filtry, vstupy jen limitními příkazy. Úspěšnost 70–85 %, která se ve studiích objevuje, platí jen pro obchody na sekundy nebo bez poplatků. Reálně čekám 60–65 % (ODHAD).

**Další krok:** ověřit na datech z let 2021–2026, jestli výhoda této strategie přežila i po roce 2020. Studie totiž končí rokem 2020 a už tehdy výhoda slábla. K testu potřebuju, abys v [Project settings](#project-settings/environment) přepnul cloud prostředí na „mf-millionaire-trading“. Pak taky prosím potvrď, jestli s touhle strategií mám jít do testu.

Podrobnosti jsou v repu v souboru `docs/nejlepsi-strategie.md`, zápis máš i v Notionu. Zatím to stálo 0 Kč.

### Duy (2026-12-15 23:48 UTC)

hele tento den koncim a uzavri ho ted je cas 0:47 a 16.12. takze budeme pokracovat zitra momentalne mou posledni myslenkou co me zajima zda tato strategie a znalosti co si nabyl tak co si myslis o trhu nasdaq a sp500 nez jenom ciste bicoin

### Claude (2026-12-15 23:48 UTC)

Den uzavírám, zápis máš v Notionu a v repu. Zítra navážeme.

Na Nasdaq a S&P 500 se ta strategie hodí možná ještě líp než na Bitcoin. Většina nejlepších studií, které jsem četl, je totiž právě z akciových indexů:

- **Intraday momentum** vzniklo na S&P 500 (studie Gao a kol. 2018 na SPY). Je to jediná studie, kde výsledek přežil i po započtení spreadu (asi 4,5 % ročně). Když se shodly dva signály, úspěšnost byla 77 %.
- **Filtr gamma** (Baltussen 2021) je z indexových futures. U S&P má velkou výhodu: opce SPX jsou nejlikvidnější na světě a gamma dealerů se dá odhadnout líp než u Bitcoinu na Deribitu.
- **Konec obchodního dne** je u akcií jasný (zavírá se v 16:00 New York). U Bitcoinu, který jede nonstop, jsme si ten okamžik museli „vypůjčit“.

Pozor na tři věci:
1. Toky indexových opcí nepředpovídají směr ceny (Pan & Poteshman). I u S&P tedy opce poslouží jen jako filtr podmínek na trhu.
2. Tyhle vzorce jsou známé roky a mohly mezitím zeslábnout. Proto test na nových datech.
3. Data zdarma: u Bitcoinu mám minutová data za roky zdarma, u S&P a Nasdaqu je to s minutovými daty zdarma těžší. Musím ověřit, co jde sehnat za 0 Kč.

Můj návrh je testovat obojí stejným kódem: nejdřív Bitcoin (data zdarma, pravidla prop firem máme), hned potom S&P 500. Prop firmy jako FTMO nabízejí US500 i US100. Zítra ti můžu dát přesný plán. Dobrou noc.

### Duy (2026-12-15 23:50 UTC)

okey a taky posledni a posledni fakt. na cem mi zalezi je jenom mala % ztratovost ale nejvyssi % ziskovosti a vetsi sharpe. chci aby si zkoumal a propocitaval i kdyz setiny k tomu predstavil si miliony a miliony scenaru jak k tomu dosahnout

### Claude (2026-12-15 23:50 UTC)

Rozumím, zapsal jsem si to jako hlavní měřítko: **malá ztráta, co nejvyšší ziskovost a vyšší Sharpe**.

Zítra to pojedu takhle:
1. **Miliony scénářů:** pro každou kombinaci filtrů a parametrů spočítám Monte Carlo. Obchody náhodně přeskládám a převzorkuju statisíckrát až milionkrát a přidám horší poplatky a slippage. Uvidíš rozdělení výsledků, ne jedno hezké číslo: nejhorší propad, pravděpodobnost projití challenge a Sharpe až na setiny.
2. **Ochrana proti klamu:** když vyzkoušíš miliony variant, některá vyjde skvěle čistě náhodou. Proto Sharpe opravím o počet zkoušek (tzv. deflated Sharpe, Bailey & López de Prado) a vítěze ověřím jen na datech, která při ladění nikdo neviděl.
3. **Pořadí výběru:** nejdřív vyřadím vše, co porušuje limity prop firmy, pak zvolím nejmenší propad a nakonec nejvyšší Sharpe.

Všechno poběží kódem, takže to nespálí tokeny ani korunu. Potřebuju jen to přepnuté prostředí kvůli datům. Dobrou noc.

### Duy (2026-12-16 10:56 UTC)

jsem zpet je cas 11:55 16.12. chci rekapitulaci co jsme si prosli dneska kolem pulnoci vsechno

### Claude (2026-12-16 10:56 UTC)

Vítej zpět. Tady je shrnutí toho, co jsme probrali kolem půlnoci.

**1. Prošel jsem 106 studií**
- Asi 69 jsem přečetl celých slovo od slova, asi 20 z větší části a asi 17 jen částečně. Pět webů čtení zablokovalo, ty nepočítám.
- Ke každé studii je v repu karta (`knihovna/karticky/`).

**2. Co ze studií vyšlo**
- Order flow předpovídá cenu jen na sekundy až asi 2 minuty a po poplatcích nevydělá. Použiju ho jen na načasování vstupu a jako ochranu.
- Opce u BTC říkají, jak moc se cena pohne, ale ne kterým směrem. Slouží jako filtr.
- Win rate nejvíc zvedá shoda dvou nezávislých signálů (v jedné studii z 54 % na 77 %, jenže s méně obchody). Pomáhá taky obchodovat jen ve dnech s vysokým objemem a volatilitou.
- Strojový filtr (meta-labeling) přidá reálně jen 2–5 procentních bodů.
- Klasická technická analýza na BTC na nových datech selhala.

**3. Vybraná strategie** (`docs/nejlepsi-strategie.md`)
- Strategie č. 1 je večerní momentum podle studie Shen 2022: vstup v 16:30 a výstup v 17:00 newyorského času. K tomu 11 filtrů se zdroji, vstupy jen limitními příkazy a nevyplněný příkaz znamená, že se neobchoduje.
- Záložní strategie: obchod proti směru po extrémním pohybu ceny.
- Realisticky čekám win rate 60–65 % (ODHAD). Hlavní riziko je, že data studie končí rokem 2020 a výhoda už tehdy slábla.

**4. Nasdaq a S&P 500**
- Nejlepší důkazy jsou paradoxně z akcií (SPY, indexové futures). Na S&P se strategie může hodit i líp než na BTC.
- Nevýhoda: minutová data zdarma se u akciových indexů shánějí hůř.
- Návrh: stejným kódem testovat nejdřív BTC, hned potom S&P 500.

**5. Tvoje měřítko** (mám uložené)
- Malá ztráta, co nejvyšší ziskovost a vyšší Sharpe.
- Spočítám to až na setiny přes miliony scénářů (Monte Carlo).
- Sharpe opravím o počet zkoušek a vítěze ověřím na datech, která jsem při ladění neviděl, aby nevyhrála náhoda.

**Co potřebuju od tebe, abych mohl začít testovat**
1. V [Project settings](#project-settings/environment) přepnout cloud prostředí na „mf-millionaire-trading“, jinak nestáhnu data.
2. Potvrdit, že jdeme testovat strategii č. 1.
3. Ještě nevyřízené: umí tvůj parťák programovat a jaké má jméno na GitHubu?

Zatím to stálo 0 Kč.

### Duy (2026-12-16 10:59 UTC)

okey zajima me jeste jedna vec a to je vzhledem k tomu ze si cetl studie psalo se tam co za nastroje se vyuzivaji v orderflow a option flow?

### Claude (2026-12-16 10:59 UTC)

Studie nepíšou o obchodních aplikacích (Bookmap, ATAS, SpotGamma a podobně). Žádná je netestovala, takže o nich ze studií nic nevím. Píšou o **ukazatelích**, které se počítají z dat, a o **zdrojích dat**. Tady je přehled.

**Order flow: ukazatele**
- **OFI (order flow imbalance)** sleduje, kolik se přidalo a ubralo na nejlepší nabídce a poptávce (Cont 2014). Nejpoužívanější ukazatel, ale vysvětluje hlavně pohyb, který právě probíhá.
- **MLOFI** je totéž přes 10 úrovní knihy (Xu 2019).
- **Nerovnováha fronty** (queue imbalance) porovnává objem na nejlepší nabídce a poptávce. Předpovídá další tick, tedy jen na sekundy (Gould & Bonart 2015).
- **Taker flow** je rozdíl agresivních nákupů a prodejů, tedy skutečně provedených obchodů. Je spolehlivější než příkazy stojící v knize, které můžou být falešné (spoofing).
- **VPIN** je ukazatel „toxicity“ toku. Studie ho vyvrátily (Andersen & Bondarenko).
- **Model dopadu ceny** (odmocninový zákon) odhaduje, o kolik velký příkaz posune cenu. Použiju ho pro slippage v backtestu.
- **Hawkes procesy** měří, jak se obchody shlukují. Hodí se spíš na odhad rizika.

**Option flow: ukazatele**
- **GEX (gamma dealerů)** ukazuje, jestli dealeři pohyby tlumí, nebo zesilují. Je to filtr režimu trhu (Baltussen 2021). Glassnode má verzi počítanou z agresivních obchodů.
- **Put/call poměr z nově otevřených pozic** (Pan & Poteshman) funguje u akcií, u indexů ne.
- **VWKS** sleduje, kam míří objem opcí podle strike (Bernile 2017).
- **Skew a risk reversal** porovnávají ceny putů a callů. U BTC je risk reversal kandidát na denní směr (Neo 2026, zatím jen abstrakt).
- **IV a VRP** (implikovaná vs. skutečná volatilita) říkají, jestli trh čeká klid, nebo bouři.
- **Net buying pressure** (Alexander 2022): u BTC předpovídá volatilitu, ne směr.

**Zdroje dat ve studiích**
- Akcie: LOBSTER, TAQ, CME, OptionMetrics, Cboe (placené).
- Krypto: Binance, Bybit, Coinbase a Deribit (zdarma), Tardis (placené).

**Co z toho použijeme my:** taker flow a nerovnováhu fronty na načasování vstupu, GEX z Deribitu jako filtr režimu, odmocninový model pro slippage a risk reversal k otestování. Všechno spočítám sám z dat zdarma, žádnou aplikaci kupovat nemusíme.

### Duy (2026-12-16 11:00 UTC)

co momentalne delame za projekt je nekde treba youtube video ci kanal ktery bys mi doporucil pro zhlednuti abych se nejen ja ale i ty naucil vic do hloubky jak s nastrojema pracovat?

### Claude (2026-12-16 11:00 UTC)

Hledám ověřené kanály a přednášky k order flow a gamma/opcím, za chvíli pošlu výběr.

### Claude (2026-12-16 11:01 UTC)

Pár věcí stojí za to, ale nejdřív jedno upozornění. Trader kanály na YouTube ukazují, **jak nástroj funguje**, ale svá pravidla skoro nikdy netestují s poplatky. Ber je proto jako učebnici mechaniky, ne jako zdroj pravidel. Pravidla dál bereme jen ze studií a z našeho backtestu.

**Pochopit, jak trh uvnitř funguje (akademické, zdarma)**
- [Practical Introduction to Market Microstructure](https://institutlouisbachelier.org/en/mooc/practical-introduction-to-market-microstructure-2): bezplatný online kurz od Institut Louis Bachelier. Nejlepší start, vysvětluje knihu příkazů, dopad na cenu a exekuci.
- [Bouchaud, přednáška o mikrostruktuře](https://new.videolectures.net/videos/amlcf09_bouchaud_ame): autor knihy [Trades, Quotes and Prices](https://www.cambridge.org/9781107156050), ze které vychází odmocninový model slippage, který použijeme.
- [Bouchaud na Collège de France](https://www.college-de-france.fr/en/agenda/lecture/from-statistical-physics-to-the-social-sciences-the-challenges-of-multidisciplinarity/market-organization-and-microstructure): přednáška o mikrostruktuře trhu.

**Order flow v praxi (jak číst footprint, deltu a knihu)**
- [Jigsaw Trading: záznamy webinářů](https://www.jigsawtrading.com/blog/day-trading-macro-micro-webinar-recordings): praktické, ale je to prodejce softwaru.
- [TradingView: úvod do footprint grafů](https://www.tradingview.com/chart/MBT1!/6YFFHV3b-A-simple-Introduction-to-Footprint-charts), přímo na BTC futures.

**Option flow a gamma (GEX)**
- [SpotGamma: Gamma Exposure Explained](https://spotgamma.com/gamma-exposure-explained/) a [jak hedgují dealeři](https://spotgamma.com/options-dealer-hedging-explained/). Jsou nejznámější v GEX, ale prodávají předplatné.
- [Podcast s Gexbotem o gamma expozici](https://creators.spotify.com/pod/profile/behindthescreens/episodes/Episode-25---Gamma-Exposure-w-Gexbot-e25pf5k).

**Jak se z toho naučím já:** videa sledovat neumím. Umím ale číst texty, přepisy a slajdy. Když na něco narazíš a pošleš mi odkaz, přečtu si to a ověřím proti studiím. Kurz od Louis Bachelier si projdu sám a výtah dám do `knihovna/`.

Kdybys měl čas jen na jednu věc, začni tím bezplatným kurzem o mikrostruktuře.

### Duy (2026-12-16 11:02 UTC)

vzhledem k tomu ze neumis sledovat videa tak co chci je to je aby sis stahl sam nejak texty a naucil se z tech videi o co jde a jak s tim pracovat

### Claude (2026-12-16 11:02 UTC)

Jdu na to. Nejdřív zkusím, jestli odsud stáhnu přepisy (titulky) videí z YouTube.

### Claude (2026-12-16 11:03 UTC)

Z tohoto vlákna YouTube nepustí, síť ho blokuje. Přidat si ho sám neumím: tohle vlákno běží na výchozím prostředí, které nejde upravit ani přepnout.

**Co od tebe potřebuju (2 kliky):** v [Project settings](#project-settings/environment) otevři prostředí „mf-millionaire-trading“, přidej povolený web `www.youtube.com` a nastav ho jako prostředí projektu. Nové vlákno pak stáhne přepisy (titulky) videí automaticky skriptem, takže to nebude stát tokeny ani korunu. Pošli mi k tomu klidně konkrétní kanály nebo videa, která chceš, aby si to prostudoval.

**Mezitím:** učím se ze stejných témat v textové podobě (průvodci footprint grafy a deltou, články SpotGammy o GEX a hedgingu dealerů, slajdy Bouchauda z Collège de France a kurz o mikrostruktuře). Výtah s tím, jak se s nástroji pracuje, dám do `knihovna/` a pošlu ti ho. U každého pravidla poznamenám, jestli je podložené daty, nebo je to jen tvrzení tradera.

### Claude (2026-12-16 11:04 UTC)

Z textových zdrojů jsem sepsal, jak tradeři s nástroji pracují: [nastroje-prakticky.md](https://github.com/duylahoang04/mf-millionaire-trading/blob/main/knihovna/nastroje-prakticky.md).

Hlavní zjištění: ani jeden praktický zdroj (průvodci footprintem, CVD, absorpcí, SpotGamma o GEX) neukazuje backtest ani úspěšnost svých pravidel. Většinou jde jen o tvrzení. SpotGamma si dokonce sama odporuje, jestli call wall působí jako odpor, nebo ne. Stojí to takhle:
- **GEX režim** (kladná gamma trh tlumí, záporná zesiluje) je jediný nástroj podložený i studiemi. Zůstává jako filtr.
- **Delta a CVD** zkusím použít jako potvrzení vstupu. Divergenci otestuju proti náhodným obchodům.
- **Absorpce a volume profile** nemají žádné prahy, takže je stanovím předem a otestuju.
- **Zdi v knize a call/put walls** jako signál nepoužiju (riziko spoofingu, chybí data).

Videa jsem zatím nečetl, YouTube tu pořád blokuje síť. Až v nastavení povolíš `www.youtube.com`, stáhnu přepisy a doplním to.

### Duy (2026-12-16 11:05 UTC)

muzes to udelat sam? nastav si to sam a at to jenom staci kliknout abych to povolil vim ze to zvladnes sam

### Claude (2026-12-16 11:05 UTC)

Jasně, připravím to sám. Hned teď ti vyskočí karta na nové prostředí, kde jsou povolené všechny dosavadní zdroje dat a k tomu YouTube. Stačí ji schválit.

### Claude (2026-12-16 11:05 UTC)

Prostředí je vytvořené. Jmenuje se „Obchodní výzkum (data + YouTube)“ a má povolená všechna data (Binance, Bybit, Deribit, studie) i YouTube.

Zbývá jeden krok, který za tebe udělat nemůžu: tohle vlákno se na nové prostředí přesunout nedá. V [Project settings](#project-settings/environment) u „Cloud environment“ vyber „Obchodní výzkum (data + YouTube)“. Pak mi napiš „hotovo“ a já si nechám založit nové vlákno. To už poběží na novém prostředí a stáhne přepisy videí i BTC data pro první test.

### Duy (2026-12-16 11:07 UTC)

kde?

### Claude (2026-12-16 11:07 UTC)

Jsi na správném místě. Klepni na **„mf-millionaire-trading ⌃⌄“** pod nápisem Environment. Otevře se seznam, ve kterém vyber **„Obchodní výzkum (data + YouTube)“**. Pak potvrď fajfkou vpravo nahoře.

Až to bude, napiš mi „hotovo“.

Ještě jedna věc: v Context máš pořád starý repozitář `ai-obchodni-tym`. Pokud ho v tomhle projektu už nechceš, můžeš ho odebrat křížkem.

### Duy (2026-12-16 11:08 UTC)



### Claude (2026-12-16 11:08 UTC)

Nové prostředí se ti v seznamu zatím neukazuje, ale nevadí, jde to jednodušeji. Nech vybrané **mf-millionaire-trading** a jen do něj přidej YouTube:

1. V tom menu klepni na **Edit environment**.
2. Do povolených webů (Allowed hosts / allowed domains) přidej dva řádky: `www.youtube.com` a `youtube.com`.
3. Ulož a potvrď fajfkou.

Pak napiš „hotovo“ a nové vlákno už na tom poběží.

### Duy (2026-12-16 11:09 UTC)

hotovo over zda to vse proslo cajk

### Claude (2026-12-16 11:09 UTC)

Ověřeno, všechno prošlo. V prostředí „mf-millionaire-trading“ je teď YouTube a k tomu všechny zdroje dat (Binance, Bybit, Deribit, studie). Je nastavené jako výchozí pro projekt.

Požádal jsem o nové vlákno, které na něm poběží. Stáhne přepisy videí k order flow a GEX, doplní z nich výtah do knihovny a stáhne BTC data pro první test: jestli výhoda strategie vydržela i po roce 2020. Tohle vlákno zůstává otevřené pro souhrny.

Nové prostředí „Obchodní výzkum (data + YouTube)“, které jsem vytvořil, už nepotřebujeme. Klidně ho můžeš smazat.

### Duy (2026-12-16 11:11 UTC)

kde se traderi orderflow a option flow uci? chci top 10 orderflow a optionflow traderu kteri jsou vynosovy s tim ze me zajima jaka je jejich strategie a jak byt uspesny v tom co delame za projekt

### Claude (2026-12-16 11:11 UTC)

Ověřuju, u kterých známých order flow a option flow traderů je ziskovost doložená (soutěže, fondy), ne jen tvrzená.

### Claude (2026-12-16 11:12 UTC)

Rovnou na úvod: **ověřený top 10 ziskových order flow a option flow traderů neexistuje.** Skoro nikdo nezveřejňuje auditované výsledky. Většina „úspěšných“ traderů na internetu prodává kurzy a jejich zisky si nikdo nezkontroloval. Tady jsou ti, u kterých aspoň něco doložit jde:

**Order flow**
- **Fabio Valentini** obchoduje Nasdaq futures. Je to nejlépe doložený případ, protože se umisťuje v soutěži Robbins World Cup: např. Q4 2024 2. místo s +218 %, Q1 2025 3. místo s +170 % ([zdroj](https://www.futureshive.com/blog/fabio-valentini-worlds-best-scalper-deepcharts); oficiální tabulky jsem neověřil). Jeho postup: obchoduje jen první 2–3 hodiny po otevření New Yorku na klíčových úrovních (value area, VWAP) a vstupuje podle absorpce a delty. Řízení rizika podle [rozhovoru](https://www.forex.in.rs/footprint-vwap-compounding): riskuje asi 0,25 % na obchod, po 3 ztrátách v řadě dává 30 minut pauzu, velikost pozice volí podle kvality setupu.
- **Andrea Unger** podle svých slov 4× vyhrál World Cup, a to automatickým obchodováním ([zdroj](https://ungeracademy.com/blog/the-ultimate-guide-to-joining-the-world-cup-trading-championships-tips-from-a-4-time-winner)). Důkaz, že robot soutěž vyhrát může.
- **Axia Futures** (Londýn) kombinuje market profile a order flow. Výsledky jen tvrdí, čísla nedávají.

**Option flow**
- **Noel Smith a Cem Karsan (Kai)** obchodují opce a volatilitu. Uvádějí růst přes 16 % ročně od 2017, ale je to vlastní údaj ([zdroj](https://www.opalesque.com/717186/From_the_CBOE_floor_to_KaiConvex_Noel718.html)).
- **QVR (Benn Eifert)** je varování: špičkový volatilitní fond s 1,6 mld. $ v roce 2026 ztratil asi 30 % a končí ([zdroj](https://www.hedgeweek.com/qvr-advisors-to-wind-down-hedge-fund-after-30-losses-and-investor-redemptions/)).

**Kde se to učí:** na prop floorech (Axia, SMB Capital), z knih (Dalton *Mind Over Markets* o market profile; Sinclair *Volatility Trading* a Natenberg o opcích) a u nástrojů jako SpotGamma a Bookmap.

**Co si z toho bereme pro náš projekt:** soutěže odměňují nejvyšší výnos, kdežto prop challenge odměňuje přežití. Od nich si proto bereme hlavně **řízení rizika**: malé riziko na obchod, stop po sérii ztrát, větší pozici jen u nejlepších setupů a obchodování jen v nejaktivnějším okně dne. To sedí s tvým cílem: malá ztráta a vysoký Sharpe. Jejich scalping na 15 sekund ne, protože podle studií po poplatcích automaticky nevychází.

Zapsal jsem to do `knihovna/nastroje-prakticky.md`.

### Duy (2026-12-16 11:16 UTC)

chci aby si mi nasel materialy a zdroje kde se uci ti nejlepsi s tim ze chci aby sis je full precetl od a-z s tim ze mi hledej dalsi nastroje v orderflow a optionflow ktere by nasi strategii mohli zlepsit pokud si myslis ze neni treba nic pridavat tak nebudeme ale pokud budeme muset tak to udelame ale prioritne chci aby ses jeste ucil a krmili te datama

### Claude (2026-12-16 11:17 UTC)

Jdu hledat bezplatné materiály, ze kterých se učí profíci (CME, Cboe, white papery SqueezeMetrics, příručky market profile), a čtu je celé.

### Claude (2026-12-16 11:20 UTC)

Přečetl jsem 12 bezplatných zdrojů, ze kterých se učí profíci. Vyšli z toho **3 noví kandidáti na filtry**. Do strategie je zatím nepřidávám. Přidám je jen tehdy, když v testu na datech, která jsem při ladění neviděl, zlepší výsledek.

**Co jsem četl**
- Příručka CBOT o market profile, klasika od Steidlmayera. Přečetl jsem z ní první část, víc nástroj nenačte, zbytek doplní nové vlákno.
- White paper SqueezeMetrics o GEX a nezávislý test GEX, který autor později sám odvolal.
- OptionMetrics a Risk.net o gamma režimech a studie z konference AEA 2026.
- Průvodci CME, data o likviditě od Kaiko.

**Noví kandidáti**
1. **4 režimy dealerů místo jednoho znaménka GEX.** OptionMetrics ukazuje, že samotné kladná/záporná gamma nestačí, rozhoduje i to, jestli dealeři drží cally, nebo puty. Na Deribitu mají obchody uvedenou stranu, takže to spočítám zdarma.
2. **Typ dne z market profile.** Momentum brát jen v „trendových dnech“, kdy cena utekla z rozpětí první hodiny o víc než dvojnásobek. Sedí to se Shenem, kterému strategie funguje hlavně v aktivních dnech.
3. **Víkend s menší pozicí.** O víkendu je jen asi polovina objemu a horší plnění příkazů.

**Varování:** u GEX není žádný veřejný a nezávislý důkaz, který by obstál. Jediný test autor sám odvolal. GEX proto zůstává hypotézou, ne pravidlem.

Klasické knihy (Dalton a další) jsou placené, takže je kvůli pravidlu 0 Kč nečtu. Další krmení daty přijde v novém vlákně: přepisy YouTube a BTC data. Všechno je v repu (`knihovna/karticky/v3T`, `v3U`) a ve `docs/nejlepsi-strategie.md`.

### Duy (2026-12-16 11:24 UTC)

ty knihy nedaji se piratsky nekde stahnout? urcite to nekde musi byt doslova na internetu se vsechno da najit tak hledej hloubeji a chci aby si mi nasel odkud se ti top 10 traderu ucilo chci jejich tajnej recept na to jak bych zasrane profitabilni s tim ze vse co jsme si od zhruba 11 prosli tak zaznamenavej do notion i do repozitare s tim ze hlavne me drz na ceste k cili mam tendenci odbocovat strasne

### Claude (2026-12-16 11:24 UTC)

Pirátské stahování knih s tebou dělat nebudu. Je to nelegální a v projektu nám to nehraje roli. Legálně a zdarma to jde takhle: knihy jako Dalton *Mind Over Markets* nebo Sinclair *Volatility Trading* se dají půjčit v knihovně, třeba v NTK v Praze. Nebo jednu koupíme (kolem 1 000 Kč), ale to až s tvým souhlasem.

**„Tajný recept“ nejlepších traderů neexistuje.** U těch, kde se dalo něco ověřit, se pořád opakuje to samé:
1. Učili se na prop floorech (Axia, SMB) pod dohledem a se stovkami hodin praxe.
2. Mají přísné řízení rizika: asi 0,25 % na obchod, po sérii ztrát pauza, velká pozice jen u nejlepších setupů.
3. Obchodují jen v nejaktivnějším okně dne a jen na klíčových úrovních.
4. Svoje výsledky si zapisují a vyhodnocují, přesně jako náš deník chyb.

**Zapsáno:** všechno od 11:55 je v Notionu i v repu (`docs/POSTUP.md`, sekce 11).

**Držím tě na cestě. Kde jsme:**
- Cíl: projít prop challenge a pak vydělávat asi 1 % měsíčně.
- Dnešní fakt: strategie č. 1 v testu na BTC 2021–2026 **neprošla** (po poplatcích ztrácí). Tak to má fungovat: test chrání peníze, které bys jinak ztratil.
- **Další krok:** otestovat strategii č. 2 (obchod proti směru po extrémním pohybu ceny) a zvlášť ověřit, jestli mají vlastní hodnotu filtry režimu (GEX, typ dne, víkend). Na totéž nám pak přijde S&P 500.

Až budeš chtít odbočit, připomenu ti tenhle krok. Můžu spustit test strategie č. 2?

### Duy (2026-12-16 11:26 UTC)

je tohle video relevantni? https://youtu.be/PL7LKUsCgIQ?is=N_2s5kP2Rtbdsfuy

### Claude (2026-12-16 11:27 UTC)

Odsud se k videu nedostanu, tohle vlákno YouTube nevidí. Předal jsem ho vláknu [Naučit se nástroje z videí a otestovat strategii](#cmsg_01KWABcatV43PMX18sEyuscQ2P3sYPdQVA762SfzeHa1zw), které YouTube má. Stáhne přepis, přečte ho celý a odpoví ti tam, jestli je video relevantní a co si z něj vezmeme.

Další videa posílej rovnou do toho vlákna, bude to rychlejší.

### Duy (2026-12-16 11:33 UTC)

kdybych ti ted rekl aby si sam 20 minut samostudoval a sam si hledal zdroje k uceni a potom co by si docetl research tak presel na dalsi sam zvladl bys to? chci aby si umel byt samostatnej. doslova si hledal studie, vytahoval text z videi, potvrzoval si fakta co funguje a co nefunguje s tim ze ja budu jenom cekat 20 minut s tim ze po 20 minutach se pripomenes a reknes mi co si vsechno zjistil. jak rikam najdi si zpusob jak byt profitabilni ale aby to bylo podlozeny datama a zdrojema. cerny na bilym jak se rika

### Claude (2026-12-16 11:34 UTC)

Zvládnu. Nastavil jsem si připomínku na 12:54 a pak ti pošlu shrnutí.

Zaměřím se na to podstatné: strategie č. 1 neprošla, takže hledám strategie pro BTC, které **vydělaly i po roce 2021, po poplatcích a na datech mimo vzorek**. Každé zjištění si ověřím ve druhém zdroji. Přepisy videí z cloudu nejdou (YouTube chce přihlášení), takže se učím ze studií, white paperů a textových zdrojů.

### Duy (2026-12-16 11:40 UTC)

tys me asi nepochopil ja chci aby ses doslova jenom ucil ja nechci aby si zkousel nejaky strategie ja chci aby si sel hledat hloubejc do internetu kde se naucis jak pracovat s nastrojema orderflow, option flow jelikoz to ty s nima budes pracovat a nastavovat je ja chci aby sel sel ucit o trhu jak o btc tak i nasdaq a sp500 jak tyto nastroje funguji s kombinaci ruznyma jinyma nastrojema dane strategie takze jdi a klidne mi posli ted to shrnuti cos udelal

### Claude (2026-12-16 11:40 UTC)

Rozumím. Strategie nechávám být a jdu se učit, jak nástroje fungují a jak se kombinují na BTC, Nasdaqu a S&P 500.

**Shrnutí toho, co jsem stihl (12:34–12:40):** prošel jsem 11 zdrojů o tom, co na BTC vydělává po poplatcích. Hlavní zjištění je, že žádný z nich nedokládá intraday strategii, která by vydělávala po poplatcích v letech 2022–2025 a zároveň měla propad v limitech prop firmy. Nejlépe podložený je trend na denních grafech a „žebřík propadu“, tedy menší pozice při ztrátě 2 % a konec obchodování při ztrátě 6 %. Zapsal jsem to do repa (`knihovna/karticky/v4-ziskovost-po-nakladech.md`) i do Notionu.

Teď jdu do hloubky na nástroje: footprint, DOM, heatmapa, CVD, VWAP a volume profile a na straně opcí GEX, vanna/charm, 0DTE a open interest. U každého se chci naučit, jak se nastavuje, jak se čte a s čím se kombinuje. Shrnutí ti pošlu za 20 minut.

### Claude (2026-12-16 11:42 UTC)

Jasně, učím se celých 20 minut, tedy do 13:01. Teď čtu, jak se nástroje používají na ES/NQ a na BTC (Deribit, perpy).

### Claude (2026-12-16 12:01 UTC)

Učil jsem se celých 20 minut (12:41–13:01). Prošel jsem asi 50 zdrojů: návody k nástrojům, studie a dokumentaci k datům. Všechno jsem zapsal do manuálu, který má sekce A až V. Ke každému tvrzení je poznámka, jestli je doložené daty, nebo jde jen o tvrzení autora.

**Co jsem se naučil:**
1. **Nastavení** (footprint, imbalance, CVD, VWAP, profil, IB): mám konkrétní čísla. Například imbalance se počítá diagonálně, ATAS má výchozí práh 150 % a TradingView 300 %. Hodnota 3:1 a víc je jen zvyk traderů, nikdo ji netestoval. Initial balance je první hodina obchodování. Na NQ se jen jednou stranou prorazí v 82 % dní.
2. **Jak se nástroje skládají:** ve 4 vrstvách. Nejdřív režim dne (gamma, DVOL/VIX1D, skew), pak úrovně (VWAP, profil, gamma zdi), pak spoušť (delta, imbalance, absorpce) a nakonec čas (otevření NY, expirace).
3. **BTC:** Zhruba polovinu denního pohybu BTC udělají hodiny, kdy obchoduje Amerika. Víkend má asi polovinu objemu. Funding a OI se používají jako filtr a ke zmenšení pozice, ne jako signál ke vstupu. Kdo vede cenu, jestli perp, nebo spot, žádná studie nedokládá.
4. **ES/NQ:** Order flow na ES působí na cenu jen sekundy. Kolem makro zpráv lidé stahují příkazy z knihy. BTC jde s akciemi hlavně při jejich výprodejích.
5. **Hlavní poznatek:** žádný prodejce (Bookmap, ATAS, SpotGamma) nedokládá, že nástroj vydělává. Studie ukazují, že nástroje dobře popisují, co se právě děje. Proto je budeme používat jako filtr a k výběru místa vstupu, ne jako samostatný signál.
6. **Data zdarma:** Footprint a CVD na BTC si spočítám sám z dat Binance. Opční tok vezmu z Deribitu, kde je vidět strana takera. Hyperliquid ukazuje i adresy peněženek. Pro historii ES/NQ nabízí Databento kredit 125 USD zdarma. Bez tvého souhlasu se tam ale neregistruji.

Další krok k cíli: postavit z dat Binance vlastní footprint a CVD. Tím ověříme, že nástroje umím nastavit. Pak se můžeme vrátit k testům, až je povolíš.

### Duy (2026-12-16 12:12 UTC)

jeste mi vysvetli vsechny ty nazvy a nastroje jak funguji

### Claude (2026-12-16 12:13 UTC)

Celý slovník je v příloze. Tady je to nejdůležitější lidsky:

**Základ:** Limitní příkaz čeká v knize („koupím za 100“). Market příkaz bere hned („kupuju za kolik je“). Kdo posílá market příkazy, je **agresor**. Cena se pohne, jen když agresoři vyberou všechny limity na jedné ceně. Order flow sleduje právě tenhle souboj.

**Order flow (co se děje teď):**
- **DOM:** kniha příkazů jako tabulka, kolik kusů čeká na každé ceně.
- **Heatmapa:** totéž v čase. Ukáže, kde velké příkazy stály a kdy zmizely.
- **Footprint:** svíčka rozložená po cenách. U každé ceny vidíš, kolik se koupilo a kolik prodalo.
- **Delta:** nákupy agresorů minus prodeje. **CVD** je delta sčítaná v čase. Cena roste a CVD ne = slabost.
- **Imbalance:** na jedné ceně je kupců třeba 3× víc než prodejců. 3 takové ceny nad sebou = silný tlak.
- **Absorpce:** agresoři tlačí, ale cena stojí, protože je někdo velký potichu pohlcuje.
- **Iceberg:** velký příkaz, který ukazuje jen špičku a pořád se doplňuje.
- **Spoofing:** falešný velký příkaz, který má vystrašit trh a pak zmizí.

**Úrovně (kde něco dělat):**
- **VWAP:** „férová cena dne“ vážená objemem.
- **Volume profile:** kolik se obchodovalo na které ceně. **POC** je cena s největším objemem a funguje jako magnet. **Value area** je pásmo, kde proběhlo 70 % objemu.
- **Initial balance:** rozpětí první hodiny. Když ho cena silně překročí, bývá to trendový den.

**Option flow (co musí dělat dealeři opcí):**
- **Dealer** prodává opce a zajišťuje se nákupem nebo prodejem podkladu, tím pohybuje cenou.
- **Gamma / GEX** říká, kolik musí dealeři přikupovat nebo prodávat, když se cena hne.
  - **Kladná gamma:** dealeři jdou proti pohybu, takže trh je klidný a cena se „lepí“.
  - **Záporná gamma:** dealeři jdou s pohybem, takže pohyby se zesilují.
- **Zero gamma:** hranice mezi těmito dvěma stavy (klid a chaos).
- **Call wall / Put wall:** strop a podlaha z opcí.
- **0DTE:** opce, které vyprší ještě ten den.

**Volatilita:** **VIX** (S&P), **VIX1D** (jen dnešek) a **DVOL** (bitcoin) říkají, jak divoký trh čeká. DVOL děleno 19 dá odhad denního pohybu BTC. **Skew** ukazuje, o kolik jsou dražší puty, tedy jak velký je strach.

**BTC:** **Perp** jsou futures bez konce. **Funding** je poplatek každých 8 h mezi longy a shorty. **Open interest** říká, kolik je otevřených pozic. **Likvidace** znamená, že burza násilně zavře pozici s pákou.

**Akcie:** **ES/NQ** jsou futures na S&P 500 a Nasdaq, mikro verze jsou MES/MNQ.

Až si to přečteš, další krok je postavit vlastní footprint a CVD z dat Binance. Tak to uvidíš na skutečném grafu.

### Duy (2026-12-16 12:21 UTC)

zaznam tohle urcite vedomi a vsechen mozek do repozitare a notion to je velky objev s tim ze vsechno co vis uloz tak aby si to mohl pamatovat s tim ze abychom zvladli toto vedomi presunout i do jineho ai a tento chat co si vedeme spolu chapes me umis to?

### Claude (2026-12-16 12:21 UTC)

Ano, umím to. Píšu jeden soubor „mozek“, podle kterého může pokračovat jakákoli AI, a k němu přepis našeho chatu.

---

## Shrnutí rozhovorů 16. 12. odpoledne – 20. 12. 2026 (ne doslovný přepis)

> Doslovný přepis končí 16. 12. 12:21 UTC. Další rozhovory běžely v mnoha vláknech projektu; zde jsou jen Duyova rozhodnutí
> a pokyny, které musí znát další AI. Výsledky testů jsou v `MOZEK.md` §5.2 a v `docs/test-*.md`.

- **16. 12.:** Duy popsal vlastní strategii (odraz od VWAP, RR 2:1, NY + Londýn, riziko 1 %, po ztrátě půlka, max 3 obchody, po–čt) → test S5.
  Chce zpravodajského bota (PR 2). „Mozek“ = MOZEK.md + tento soubor + Notion MOZEK, přenositelné do jiné AI.
- **17. 12.:** schválil Databento (NQ 1m za 20 USD z kreditu 125 USD). Chce samostatné vlákno pro neověřené zdroje (TikTok, jiné AI).
  Schválil směr „test napříč trhy“ (S9). Zveřejnění repa pro kamaráda odložil („vyřeším potom“).
- **18. 12.:** chce „soud“ strategií (obhájce, žalobce, soudce) před i po testu; agenta quant researchera (/quant).
  Potvrdil FTMO denní limit ztráty **3 %**. Pokyn: u každé zprávy použít všechny vhodné skills a u velké práce paralelní agenty
  (zapsáno v `CLAUDE.md`). FTMO nástroje máme zjistit sami. Má usage ~99 % → šetřit tokeny.
- **19.–20. 12.:** poslal TikTok @kovaalpha, Instagram @danielbuilds.ai a YouTube @vaclavkuchryk k rozboru a testu
  (S14, S15, S16; Kuchryk jen rozbor). Kuchryk vlákno má čekat.
- **20. 12.:** chtěl zapsat vše dosud zjištěné do repa i Notionu a vědět, zda jsme dnes udělali pokrok. Odpověď: ano, S14 je první
  kandidát nad laťkou mimo vzorek; další krok S14b.

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/Order flow|Order flow]] · [[Mapa/Pojmy/Bitcoin|Bitcoin]] · [[Mapa/Pojmy/Gamma a dealeři|Gamma a dealeři]]
- **Zmiňuje:** [[docs/prop-firmy|Prop firmy pro náš projekt (ověřeno 2026-12-15)]] · [[docs/ARCHITEKTURA|Architektura: motor (kód) + mozek (Claude)]] · [[docs/strategie-zdroje|Order flow a option flow: co říká výzkum (ověřeno 2026-12-15)]] · [[docs/POSTUP|Postup: co jsme udělali a jak jsme k tomu došli]] · [[docs/nejlepsi-strategie|Nejlepší strategie z order flow a option flow + jak zvednout win rate]] · [[knihovna/nastroje-prakticky|Jak se pracuje s nástroji order flow a option flow (praxe)]] · [[knihovna/karticky/v4-ziskovost-po-nakladech|Vlna 4 (samostudium 16. 12.): Co na BTC vydělává po nákladech a…]] · [[MOZEK|MOZEK]]
<!-- /souvisi -->
