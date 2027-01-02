# S50: akciový model z více slabých signálů (plán před výpočtem, 23. 12. 2026)

**Zadání (Duy 3:19):** zkusit, jak by to vypadalo na akciích, a najít prop firmy, kde jdou akcie obchodovat levně.
**Vzor:** Blitz, Hanauer, Honarvar, Huisman, van Vliet 2023, „Beyond Fama-French: Alpha from Short-Term Signals“ ([FAJ 79/4](https://econpapers.repec.org/RePEc:taf:ufajxx:v:79:y:2023:i:4:p:96-117)): jednotlivé krátké signály náklady nepřežijí, jejich součet s pravidlem „nakup nejlepších 10 %, drž, dokud neklesnou pod polovinu“ ano. Přečten jen souhrn od Robeco a Alpha Architect, ne celá studie.

## Zdroj peněz
- **Obrat po pohybu a odměna za likviditu:** druhá strana je fond, který musí rychle koupit nebo prodat a platí za to. Přestat nemůže, dokud má vklady a výběry (nucený účastník).
- **Hybnost a reakce na zprávy:** druhá strana reaguje na informace pomalu (chyba lidí). Počítat se slábnutím po zveřejnění (McLean a Pontiff 2016: −58 %).
- **Příliš skákavé akcie:** lidé je přeplácejí jako los (Bali, Cakici, Whitelaw 2011). Chyba lidí a zákaz páky u fondů.

## Data
Minutové ceny všech US akcií včetně zaniklých (Hugging Face mito0o852/OHLCV-1m, licence neuvedena, jen výzkum), převod `scripts/data_akcie_denni.py`. Splity se očistí podle skoku ceny, dividendy chybí. Fondy (ETF) ven podle seznamu Nasdaq Trader.
**Výběr jen na 2005–2018. Roky 2019–3/2026 se neotevřou, dokud není zamčená předregistrace.**

## Pravidla (pevná, bez ladění čísel)
- Nabídka akcií: každých 5 obchodních dnů 500 akcií s nejvyšším mediánem denního obratu za 60 dní, cena nad 5 USD, aspoň 252 dní historie.
- Signál z cen do zavření dne t, obchod až za cenu v 10:00 dalšího dne.
- Každý signál se převede na pořadí 0–1, součet je prostý průměr. Žádné váhy se neučí.
- Koupit nejlepších 10 %, prodat nakrátko nejhorších 10 %, pozice končí, až akcie projde středem pořadí. Uvnitř strany stejné váhy, strany stejně velké, zbylá beta zajištěná přes SPY (beta z 252 dní).
- Účet na 10 % roční volatility podle posledních 60 dní, hrubá expozice nejvýš 4násobek (jen pro srovnání tvaru; prop firmy zvlášť).

| Signál | Směr | Zdroj |
|---|---|---|
| a obrat: 21denní výnos proti svému sektorovému ETF | nízký = koupit | Blitz a kol. 2013, 2023 |
| b hybnost sektoru: 21denní výnos sektorového ETF | vysoký = koupit | Moskowitz, Grinblatt 1999 |
| c skákavost: největší denní výnos za 21 dní | nízký = koupit | Bali a kol. 2011 |
| d sezonnost: průměr stejného 21denního okna v minulých letech (až 5) | vysoký = koupit | Heston, Sadka 2008 |
| e hybnost 12–1 měsíc | vysoký = koupit | Jegadeesh, Titman 1993 |
| f reakce na zprávu: výnos proti trhu v den největšího relativního objemu za 63 dní | vysoký = koupit | Chan, Jegadeesh, Lakonishok 1996 (náhrada za data výsledků) |

Sektor akcie = sektorové ETF (XLK, XLF, XLE, XLV, XLI, XLY, XLP, XLU, XLB) s nejvyšší korelací za 252 dní.

**Varianty (3 + 6 jednotlivých signálů pro rozbor, do N +9):** V1 = a+b+c+d (jako studie), V2 = všech šest, V3 = c+e+f (pomalé, málo obchodů).

## Náklady (ODHAD, zpřísněný)
Základ 5 bp na stranu (velké akcie: půl spreadu 1–2 bp, komise pod 1 bp, zbytek skluz) + půjčení akcií 0,5 % ročně. Kontrola 2× náklady.

## Kritéria výběru na 2005–2018
Čistý Sharpe ≥ 0,7; obě poloviny (2005–2011, 2012–2018) kladné; kladný i při 2× nákladech; korelace s S14f pod 0,3. Nejlepší splňující varianta jde do zamčeného testu 2019–3/2026.
**Když nesplní žádná, končíme a roky 2019+ zůstanou zavřené.** Předpověď (ODHAD): V1 a V2 hrubě 0,5–1,0, čistě kolem 0,3–0,6.

## Výsledek S50 na 2005–2018 (23. 12., 4:05): neprošlo
| Varianta | Hrubě | Čistě | Poloviny | 2× náklady | Korelace s S14f |
|---|---|---|---|---|---|
| V1 (jako studie) | 0,57 | 0,29 | 0,17 / 0,42 | 0,02 | 0,04 |
| V2 (všech šest) | 0,65 | 0,44 | 0,40 / 0,47 | 0,22 | 0,04 |
| V3 (pomalé) | 0,67 | **0,53** | 0,31 / 0,74 | 0,39 | 0,05 |

Jednotlivě čistě: a −0,38, b −0,08, c 0,28, d −0,09, e 0,41, f −0,22. Laťka byla 0,7. Domněnka „víc slabých signálů na stovkách akcií stačí“ se na velkých likvidních akciích nepotvrdila: signály z ceny jsou samy skoro nulové.
Roky 2019+ zůstávají u S50 zavřené.

## Dodatek 1 (před výpočtem): obchody jen uvnitř dne, rodina G
Duy 3:41: přes noc jen tam, kde je to levné, jinak uvnitř dne. Vše bez stopu a za ceny v pevných časech, aby výsledek nestál na dokonalém plnění (na tom padla rodina F v S33).
Nabídka: 1 000 akcií s nejvyšším mediánem obratu za 60 dní, cena nad 5 USD. Výstup vždy na zavření, nic přes noc. Trh zajištěn stejně velkou opačnou pozicí v SPY.
- **G1** zpráva pokračuje: 20 akcií s nejvyšším relativním objemem prvních 30 minut (proti průměru 14 dní), směr podle pohybu otevření→10:00, vstup 10:00.
- **G2** totéž, ale jen když se směrem souhlasí i noční mezera.
- **G3** totéž co G1 od 9:35 podle prvních 5 minut (studie Zarattini, Barbon, Aziz 2024 bez stopu).
- **G4** pohyb bez objemu se vrací: 20 největších pohybů otevření→10:00 (v násobcích vol) s relativním objemem pod 1, proti směru.
- **G5** vytrvalost denní složky (Lou, Polk, Skouras 2019): koupit 10 % s nejvyšším výnosem 10:00→zavření za posledních 21 dní, prodat 10 % s nejnižším, z 500 největších, každý den 10:00→zavření.
- **G6** = G5 na 60 dnech.

Náklad 3 bp na stranu (velké akcie v 10:00, ODHAD). **Laťka:** čistý Sharpe ≥ 1,0 na 2005–2018, obě poloviny kladné, hrubý zisk ≥ 4 bp na stranu, korelace s S14f pod 0,3. Do N +6.

### Výsledek rodiny G na 2005–2018: laťku nesplnilo nic
| | Hrubě | Čistě (3 bp) | Poloviny čistě | Hrubý zisk na stranu (od 2012) |
|---|---|---|---|---|
| G1 zpráva pokračuje | 1,21 | −0,15 | 0,31 / −0,84 | 2,8 bp (1,6) |
| G2 + mezera souhlasí | 1,43 | −0,07 | 0,55 / −0,88 | 3,0 bp (1,6) |
| G3 od 9:35 | 0,27 | 0,21 | 0,30 / −0,04 | nespolehlivé, vadné ceny (3,0) |
| **G4 pohyb bez objemu se vrací** | **2,40** | 0,55 | 0,81 / 0,21 | **4,2 bp (3,6)** |
| G5, G6 vytrvalost denní složky | — | −0,7 od 2012 | | od 2012 −2,2 bp |

G4 je skutečný efekt (odměna za poskytnutí likvidity), ale skoro stejně velký jako náklady. Známý je i ze studie Brogaard, Han, Kim ([SSRN 4731947](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4731947)).

## Dodatek 2 (před výpočtem): rodina H, dá se G4 dostat tam, kde jsou nízké náklady?
Stejné pravidlo, pohyb se ale měří očištěný o trh (beta z 60 dní) a obchoduje se levnější nabídka. Denní výnosy akcie nad ±50 % uvnitř dne se vynechají (vadné ceny).
- **H1** 200 nejlikvidnějších akcií, 10 pozic; **H2** 60 nejlikvidnějších, 6 pozic (velikost nabídky FTMO); **H3** 1 000 akcií, 20 pozic, očištěno o trh.
- **H4** = H3, výstup už ve 12:00; **H5** = H3 a jen pohyby nad 2násobek běžné denní volatility.
Náklady: H1, H2 2 bp na stranu, ostatní 3 bp (ODHAD). Laťka stejná. Do N +5.

### Výsledek rodiny H na 2005–2018: neprošlo nic
H1 čistě −0,29 (hrubě 1,8 bp na stranu), H2 −0,69 (1,0 bp), H3 0,19 (hrubý Sharpe 2,62, ale jen 3,4 bp na stranu, od 2012 2,8 bp), H4 −1,11, H5 −0,11. Čím levnější akcie, tím menší efekt. Zisk patří tomu, kdo spread vydělává, ne tomu, kdo ho platí.

**Průzkum fór a replikací (23. 12.):** nikde ověřený živý výsledek. ORB na „stocks in play“ (publikovaný Sharpe 2,81): nezávislá replikace s komisí 1,86, se skutečným spreadem −0,20 % na obchod, ztráta každý rok (Elangovan 2026, [abstrakt](https://globalresearchspace.com/space?star=W7253164523)). QQQ ORB: skluz 2 centy srazí Sharpe 1,06 → 0,23 ([replikace](https://github.com/giovannibrusco/zarattini-2023-orb-qqq)). Návrat 30minutových pohybů S&P 500: 4,4 bp hrubě proti 15 bp nákladů ([rozbor](https://financepapermill.substack.com/p/the-162-intraday-reversal-paper-44)). „2,11 Sharpe mean reversion“ z Redditu na QuantConnect nikdo nezopakoval; stejný typ pravidla jsme měli v SV1 a neprošel. Reddit z cloudu nejde číst.

## Dodatek 3 (před výpočtem): rodina I, akcie jako informace, obchoduje se levný index
Index je na FTMO nejlevnější (US100 0,3 bp na stranu). Zkouška, jestli stovky akcií řeknou o zbytku dne víc než cena indexu sama. Šíře trhu B = podíl rostoucích minus klesajících mezi 500 nejlikvidnějšími (proti včerejšímu zavření).
Kdo platí: velké fondy, které příkaz v celém koši rozkládají do dne (nucený tok, trvá hodiny). Pozice drží jen do zavření.
- **I1** 10:00→zavření, pozice = B vydělené svou směrodatnou odchylkou za 250 dní, nejvýš ±2.
- **I2** totéž v 15:30→zavření.
- **I3** rozchod: B minus pohyb indexu (obojí normované), 10:00→zavření.
- **I4** směr indexu od 12:00, jen když |B| patří do horní třetiny za 250 dní.
Vyhodnocení na SPY i QQQ, náklad 0,5 bp na stranu. **Laťka:** průměr SPY a QQQ čistě ≥ 0,7, obě poloviny kladné, a se S14f zvedne společný Sharpe aspoň o 0,1. Do N +4.

### Výsledek rodiny I na 2005–2018: první slibná stopa
| | SPY čistě | QQQ čistě | Průměr | Poloviny | Korelace s S14f | S14f → spolu |
|---|---|---|---|---|---|---|
| I1 šíře 10:00→zavření | 0,86 | 0,60 | 0,75 | 1,01 / 0,48 | 0,37 | 1,16 → 1,17 |
| I2 šíře 15:30→zavření | 1,25 | 0,63 | 0,96 | 1,28 / 0,68 | 0,28 | 1,16 → 1,20 |
| I3 rozchod | −0,72 | −0,82 | −0,87 | −1,19 / −0,57 | −0,11 | horší |
| I4 trend od 12:00 jen při silné šíři | 1,23 | 0,78 | **1,03** | 1,38 / 0,69 | 0,39 | 1,16 → 1,23 |

I1, I2 a I4 splnily první dvě podmínky (Sharpe a poloviny), třetí ne (společný účet má přidat aspoň 0,1, přidal nejvýš 0,07). Žádná sama nepostupuje.

## Dodatek 4 (před výpočtem): rodina J, spojení tří šířkových signálů
Tři signály jdou stejným směrem z různých hodin dne, takže se jejich chyby můžou průměrovat. Prostý průměr, žádné ladění vah.
- **J1** = průměr I1, I2, I4 na SPY a QQQ. **J2** = totéž na SPY, QQQ, DIA (levné indexy FTMO: US500, US100, US30).
- Společný účet se S14f při stejném riziku obou (50:50), a kontrolně 2:1.
Laťka: čistě ≥ 1,0; poloviny kladné; 2× náklady ≥ 0,7; společný Sharpe 50:50 aspoň o 0,1 nad S14f ve stejných dnech. Do N +2. Když projde, zamkne se test na 2019–3/2026.

### Výsledek rodiny J na 2005–2018: dobrá sama, ale skoro nic nepřidá
J1 čistě **1,13** (hrubě 1,48; poloviny 1,50 / 0,77; 2× náklady 0,77), J2 1,11. Korelace s S14f 0,42. Ve společných dnech od 12/2010: S14f 1,16, J1 0,86, 50:50 1,20, 2:1 1,23. Přínos 0,04–0,07, laťka byla 0,1. **Nepostupuje, data 2019+ se neotvírají.**
I nejlepší možné váhy dají při těchto číslech jen 1,23: oba modely vydělávají ve stejných, silných dnech.

## Dodatek 5 (před výpočtem): rodina K, klidné dny podle šíře trhu
Zrcadlo I4: když se index pohnul, ale akcie nejdou společně (|B| v dolní třetině za 250 dní), nestojí za pohybem velký tok a měl by se vrátit. Platí ten, kdo v tenkém trhu spěchal. To by vydělávalo právě v klidných dnech, kdy S14f ztrácí.
- **K1** proti směru indexu od 12:00 do zavření při |B| v dolní třetině; **K2** totéž od 10:00. SPY a QQQ, náklad 0,5 bp na stranu.
Laťka: čistě ≥ 0,5; poloviny kladné; společný účet se S14f 50:50 nebo 2:1 aspoň +0,1. Do N +2. Další varianty šíře trhu už nezkoušet.

### Výsledek rodiny K na 2005–2018: neprošlo
K1 čistě 0,25 (poloviny 0,24 / 0,26), korelace s S14f −0,09, S14f + polovina K1 1,16 → 1,28. Tvar doplňku je správný, samotná výhoda ale příliš slabá (laťka 0,5) a při 2× nákladech mizí (0,03). K2 0,05.

Nákupy manažerů ze SEC (Form 4) nešly stáhnout: SEC cloudu vrací 403 a chce kontaktní e-mail, ten bez Duye neposíláme.

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/S50|S50]]
- **Témata:** [[Mapa/Pojmy/Náklady a skluz|Náklady a skluz]] · [[Mapa/Pojmy/SP500|SP500]] · [[Mapa/Pojmy/Korelace|Korelace]]
- **Zmiňuje ji:** [[docs/strategie-j1-prereg|J1 „šíře trhu“: předregistrace jednoho testu na 2019–3/2026 (23.…]] · [[docs/test-s50|S50: nový model na akciích (23. 12. 2026)]]
<!-- /souvisi -->
