# Robot S14f do MT5: návod pro Mac (2. 1. 2027)

Robot `S14f_robot` sám zadává obchody podle S14f, sám spočítá velikost a ke každému obchodu dá stop. Běží v MT5 na tvém počítači. Heslo zadávej jen do MT5, nikdy do chatu.

## Zapnutí (jednou)
1. V MT5 se přihlas ke **zkušebnímu účtu FTMO Free Trial** (100 000 USD) a otevři graf **US100.cash**, nahoře přepni na **M1**.
2. **File → Open Data Folder**, pak složky **MQL5 → Experts**. Zkopíruj do ní soubor `S14f_robot.ex5`.
3. V MT5 vlevo v **Navigatoru** klikni pravým na **Expert Advisors → Refresh** a přetáhni `S14f_robot` na graf.
4. V kartě **Common** povol **Allow Algo Trading**. V kartě **Inputs** napiš do `InpUcet` **číslo svého zkušebního účtu**. Ostatní nech, jak je.
5. Nahoře v liště zapni tlačítko **Algo Trading** (zezelená).
6. V levém horním rohu grafu je „S14f robot“. Když tam vidíš „VYPNUTO“, hned vedle je napsané proč.

Zprávy na mobil se nastaví podle části B v `mt5-signaly-navod.md`. Indikátor `S14f_signaly` už potom nepotřebuješ, zprávy posílá robot.

## Každý všední den
- Mac nech od **15:30 do 22:05** zapnutý, v nabíječce, s otevřeným víkem a vypnutým uspáním. MT5 musí běžet.
- **15:55** přijde „S14f běží, data v pořádku“. Když nepřijde, robot neběží.
- Robota měj jen na jednom grafu a jen na jednom počítači.

## Co robot hlídá (Duyova pravidla „Střed“)
| Situace | Co udělá |
|---|---|
| každý obchod | stop je na serveru FTMO hned se vstupem, platí i při vypnutém Macu |
| den −1,5 % | zavře a do zítřka neobchoduje |
| týden −4 % | zavře a čeká do pondělí |
| účet −6 % od startu | pauza. Po společném rozboru se zvýší `InpPauza` |
| −10 % od startu nebo −15 % od vrcholu | konec strategie |
| zavřeš obchod ručně | ten den už nic neotevře |
| signál přišel před víc než 5 minutami | nevstoupí, čeká na další |
| 21:58 | zavře všechno |

**Okamžité vypnutí:** tlačítko **Algo Trading** v liště. Otevřený obchod pak zavři ručně.

Když chceš začít znovu na novém účtu, změň jen `InpUcet`. Robot si pro každý účet pamatuje start zvlášť.

## Pozor
- **Robot nemusí zavřít, když Mac spí.** Stop na serveru zůstane, ale zavření ve 21:58 proběhne až po probuzení.
- FTMO vede i placenou challenge jako demo účet. Chrání tě jen číslo účtu v `InpUcet`, proto tam číslo placeného účtu nepiš, dokud se nerozhodneš.
- Agenti a robot na jednom účtu: jen pro srovnání na zkušebním účtu. V agentech `"vedle_robota": true`, v robotovi `InpVelikost` **0.4282**, tedy každý půlku. Bez toho agenti uvidí cizí obchod a nic neotevřou.
- Skončení po 250 dnech v mínusu robot sám nehlídá, to se vyhodnotí v deníku.

## Pro techniky
- `S14f_robot.mq5` skládá `mt5/vyrob_robota.py` z indikátoru (stejné signály) a `mt5/robot_cast.mqh`. Testy: `mt5/test/run.sh`.
- Přeloženo v pravém MetaEditoru 2. 1. 2027: robot i indikátor 0 errors, 0 warnings.
- Test se zjednodušeným makléřem: 1 921 dnů 2019–11/2026, 1 620 obchodů, nejhorší den −1,50 %, korelace denních výsledků s backtestem 0,98. Poruchy na 258 dnech (restart, odmítnuté příkazy, mobil, cizí a ostrý účet, spánek Macu, ruční zavření, málo marže, limity účtu): 0 chyb.
- Neověřeno: živý server FTMO, skutečný skluz, doručení na mobil. Dny Fedu jsou jen pro 2027, pro 2028 doplnit.

<!-- souvisi -->
---
## Souvisí
- **Patří k:** [[Mapa/Strategie/S14f|S14f]] · [[docs/mt5-signaly-navod|Signály S14f na mobil: návod pro Mac (21. 12. 2026)]] · [[Mapa/Agenti|Agenti]]
<!-- /souvisi -->
