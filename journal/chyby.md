# Deník chyb

Každá chyba: datum, co se stalo, proč, co jsme změnili, jak jsme to ověřili.

## 17. 12. 2026: Čísla od jiné AI bez zdroje (registr N2)
- **Co:** Gemini uvedl, že Claude Haiku potřebuje „minimálně 200–500 ms“ na první slovo.
- **Proč chyba:** měření ukazují cca 0,7–1,0 s (Artificial Analysis, 17. 12. 2026). Číslo bez zdroje a bez data.
- **Co měníme:** čísla od jiných AI bereme stejně jako TikTok: známka C/D, dokud nemáme originál.
- **Ověření:** `knihovna/neoverene/REGISTR.md`, N2.
## 18. 12. 2026 – S12: MAE z nesourodých cen
- Co: v prvním běhu S12 se denní propad (MAE) počítal z upravených high/low a neupravené close → falešně obří propady, FTMO MC 0 % i pro nulovou výhodu.
- Proč: S9 data mají o/h/l/c zpětně upravené a c_raw surové; smíchal jsem je.
- Změna: MAE z upravené close (`c`), ceny pro náklady z `c_raw`. Zjištěno kontrolou „nulová výhoda musí mít nenulovou šanci“. Kritéria ani parametry se neměnily.

## 19. 12. 2026 – S13 v2
- Co: v1 počítala náklad jako pevných 1,6 bp; 1 tick ES byl v letech 2010–16 (cena 1100–2200) 1,1–2,3 bp na stranu. Proč: náklad v bp ze současné ceny.
  Změna: v2 počítá náklad max(podlaha, body/cena). Průměr 2,6 bp/den místo 1,6 bp.
- Co: výběrové období 2010–16 dalo hrubý Sharpe 0,93, mimo něj 0,36. Lekce: silný IS u dávno zveřejněného efektu nic neslibuje; brána K0 nestačí.
## 20. 12. 2026 – S14 (noise-area momentum NQ): kritérium FTMO špatně nastavené velikostí
- Co: v předregistraci jsem pro FTMO zvolil cíl 0,5 % denní vol; kvůli neaktivním dnům a stropu páky vyšlo jen 0,23 % denně (~4 %/rok),
  takže 6měsíční challenge nemohla projít ani se silnou výhodou (0 % vs 0 %).
- Proč: velikost se nezkontrolovala proti cíli 10 % + 6 % před zamčením.
- Změna: v předregistraci vždy spočítat, jakou roční vol/výnos velikost dá, a ověřit, že cíl challenge je v okně dosažitelný.

## 20. 12. 2026 – Instagram @danielbuilds.ai: „10 of 11 profitable years“ u všech 4 strategií
- Co tvrdili: 4 strategie (IBS, TT, zlato, USD/JPY), každá 10 z 11 let ziskových, „real costs“.
- Co vyšlo u nás: IBS a TT na NQ věrohodné (hlavně beta / malý výnos), zlato PF 1,00 a USD/JPY 1,08 (4/10 a 6/10 let).
- Poučení: stejné „10 z 11“ u všech strategií = známka výběru nejlepších výsledků. Ověřit vždy na vlastních datech s předregistrací.
## 2026-12-18 – S10 (ORB + gap z videa QuantPad)
- Co: veřejný nález „velký gap zvyšuje úspěšnost ORB“ se na NQ zopakoval statisticky (p 0,00004), ale po nákladech ztrátový a v OOS filtr nepřidal nic (permutace p 0,53).
- Proč: video počítalo bez nákladů; statistická významnost ≠ obchodovatelná výhoda (stejné jako OFI, Cont 2011).
- Změna: u každého nápadu z videa nejdřív spočítat hrubé R vs. náklady v R, teprve pak testovat filtry.

## 2026-12-18 – S11 (momentum poslední půlhodiny, Baltussen 2021)
- Co: recenzovaný efekt (NQ t 7,97 ve studii) je na NQ 2010–2025 hrubě 0,4 bp/obchod (IS) a −0,1 bp po 6/2020; náklad 0,5–2 bp.
- Proč: studie bez nákladů, koš trhů a delší historie; efekt po zveřejnění zmizel. Bez stopu by jeden obchod vzal až 6,8 % účtu.
- Změna: u intradenních nápadů nejdřív spočítat hrubý bp/obchod na našich datech (5 s skript) a porovnat s náklady; teprve pak soud a plný test.

## 20. 12. 2026 – Video ER + logistická regrese
- Co: zdroj ukazuje „OOS“ zlepšení Sharpe 0,87 → 1,24 na 384 seancích, ale za celé období jen +0,01. Lekce: hodnotit vždy celé období a SE Sharpe (~0,8 na 1,5 roku); krátké OOS je šum.
- Zdroj bez kódu, dat, nákladů a popisu strategie → nelze ověřit; jeho OOS 2025–26 se kryje s naším holdoutem.
## 2026-12-20 – fixní náklad v ticích zkresluje levnější období (S14b, ES)
- **Co:** ES IS 2010–18 vyšlo po nákladech Sharpe −1,10, i když hrubě +0,81.
- **Proč:** 1,5 ticku na stranu je při ceně ES 1 100–2 000 až 6,8 bp na obchod; skutečný spread ES je ~1 tick (ODHAD, neověřeno).
- **Co změníme:** další předregistrace určí náklady podle ověřeného spreadu/komise v bp. Verdikt S14b se nemění (IS nerozhoduje).
- **Také:** permutace po obchodech míchá korelované trhy; příště permutovat po dnech (audit: verdikt stejný).

## 21. 12. 2026 – S14c varianta A: normalizace expozice před pákou
- **Co:** předregistrace (po soudu) normalizovala násobky velikosti na průměr 1,0 **před** pákou min(4, 2 %/σ). Velké pohyby přicházejí ve dnech
  s vysokou volatilitou, kdy je páka nízká, takže efektivní expozice na IS vyšla 0,93 a kritérium „0,95–1,05“ neprošlo.
- **Proč:** nepromyšlená interakce dvou pravidel velikosti (násobek × volatilitní páka).
- **Co měníme:** u každé změny velikosti normalizovat na **efektivní** expozici (po páce) a ověřit to na IS před zamčením.
## 21. 12. 2026 – S14: vstup pod vlastním VWAP stopem a zbytečný znovuvstup
- **Co:** kód otevíral long nad UB i když byla cena pod VWAP (= pod stopem) a v jedné kontrole uměl pozici zavřít a hned znovu otevřít (2× náklady). Prereg přitom říkala „nový vstup v dalším rozhodnutí“.
- **Proč:** stop a vstup byly napsané jako dvě oddělené podmínky, ne jako jedna cílová pozice; pravidla jsme psali bez PDF studie.
- **Co měníme:** pravidla vstupu/výstupu psát jako cílovou pozici; před testem vždy porovnat kód s primárním textem (PDF), ne se sekundárními zdroji.


## 21. 12. 2026 – S18 (přelom měsíce) navržen, i když už byl zamítnutý
- **Co:** připravil jsem předregistraci S18 (přelom měsíce long US500), ale stejný efekt už rychlá kontrola 18. 12. na NQ zamítla
  (`docs/rychle-kontroly-nq.md`: žádná výhoda nad drift). Odhalil to žalobce v soudu před testem.
- **Proč:** nečetl jsem nejdřív `docs/` a tabulku výsledků v MOZEK.md (pravidlo CLAUDE.md „nejdřív docs/“), hledal jsem rovnou studie.
- **Co jsme změnili:** S18 stažen před testem, N beze změny. Před každým novým kandidátem projít MOZEK §5.2 a `grep` v docs/ na stejný efekt.

## 21. 12. 2026 – simulace challenge v testu holdoutu měla cíl fáze 2 +5 % místo +6 %
Co: `scripts/test_s14f_holdout.py` použil starý cíl 5 %. Proč: opsáno ze staré verze pravidel. Dopad: žádný (cesta fázi 1 nedokončila).
Změna: opraveno na 6 % (FTMO 2-Step Swing od 17. 12. 2026, `docs/ftmo-pravidla-2step-swing.md`).

## 21. 12. 2026 – S26 načetl holdout NQ kvůli importu
Co: `scripts/test_s26.py` importoval `ftmo_soulad_s14f`, který nastavuje `S.OOS_END = 2026-11-30`, takže se načetla data až do 11/2026.
Proč: sdílený modul mění globální proměnnou jiného modulu při importu. Dopad: žádný na verdikt. Holdout byl už spotřebovaný (S14f)
a kritéria se filtrují podle data. Změna: test nastavuje `S.OOS_END` po importech. U nových testů kontrolovat poslední datum v datech.

## 22. 12. 2026 – Paper: malé pozice v režimu challenge a nízké náklady
- Co: stín „režim challenge“ běžel s denní vol 0,88 % místo plánovaných 1,25 %; náklad 0,375 bodu místo ~0,975.
- Proč: plán (simulace) strop 4× po násobení neměl, paper ano; náklad se po změření spreadu neaktualizoval.
- Změna: velikost i náklad jsou v `paper/konfigurace.json`, počítá je `scripts/paper_ocekavani.py`.
- Ověření: `tests/test_papir.py`, nezávislý přepis dá stejné obchody i výsledek.

## 22. 12. 2026 – S28: zdroj dat tvrdil špatné časové pásmo
Co: HistData píše „EST bez letního času“, ale letní čas přepíná (do 2018 podle USA, od 2019 podle Evropy). První běh měl v létě okna o hodinu vedle.
Proč: věřil jsem popisu zdroje a časy jsem před zamčením neověřil proti nezávislým datům. Dopad: verdikt stejný (0/8), ale OOS se spustil třikrát.
Změna: u každého nového zdroje nejdřív korelace hodinových výnosů s nezávislým trhem po týdnech s posunem −1/0/+1 h, teprve potom návrh a zámek.

## 22. 12. 2026 – Hrubá čísla vydávaná za výsledek (rešerše roku 2026)
Co: v souhrnu studií stálo pro S14f 5/2024–8/2025 Sharpe 1,53 a 9/2025–8/2026 0,33. Byla to čísla před náklady; s náklady FTMO je to 1,28 a 0,15.
Proč: číslo se převzalo z výpočtu agenta bez poznámky o nákladech. Změna: u každého Sharpe v dokumentu musí být, s jakým nákladem je počítaný.

## 22. 12. 2026 – HistData podvrhla jiný index
Co: soubor GRXEUR (DAX) obsahuje 15. 6. 2020–3. 12. 2023 Euro Stoxx 50. Proč: zdroj zdarma bez kontroly. Dopad: žádný, zachyceno před testem.
Změna: `scripts/data_indexy_cisti.py` porovnává každý den s oficiálním zavřením z Yahoo a cizí dny vyřadí.

## 22. 12. 2026 – S29 spadl na zápisu do strážce, nepřesné tvrzení o strážci
Co: první spuštění S29 skončilo chybou dřív, než vypsalo výsledek (jiné jméno testu v `otevri` a v `zapis`). Opraveno, spuštěno znovu, pravidla beze změny.
A Duyovi jsme řekli, že podobné slabé pokusy laťku nepozorovaně snižují. V našem kódu to neplatilo; skutečné díry byly nezapočtené varianty z návrhu, nezapočtená opakování a chybějící zámek proti poklesu.
Změna: před zámkem spustit kód nanečisto na umělých datech až po zápis; tvrzení o vlastním kódu nejdřív ověřit v kódu.

## 22. 12. 2026 – S30: porovnání jen na dnech, kde má DAX data
Co: kritéria S30 srovnávala modely jen mimo díru DAX. Zrovna v díře se S14f dařilo (Sharpe 1,58), takže srovnání S30 lichotilo. S doplněnou dírou je S30 horší v 6 z 6 srovnání.
Proč: díru jsme brali jako problém DAX, ne jako výběr dnů pro celé portfolio. Našel to nezávislý audit před zprávou Duyovi.
Změna: když jedné noze chybí data, zamknout i srovnání s doplněnou dírou a ukázat výsledek základního modelu v chybějících dnech. Audit druhým agentem patří do každého testu portfolia.
Drobnost: zprávy CPI a NFP blokovat podle času New Yorku, ne pevně 14:30 Berlína (opraveno v paperu).

## 22. 12. 2026 – Díra v DAX odhadnutá ze sousedních trhů
Co: chybějící roky DAX jsme odhadli z Francie, Británie a Euro Stoxx a vyvodili, že S30 je horší než S14f. Skutečná data DAX (FXOpen) daly v těch letech Sharpe 0,38, sousedé byli záporní. S30 a S14f vycházejí nastejno.
Proč: hledání dat skončilo u prvního zdroje; sousední trh není náhrada za strategii na konkrétním trhu, i když se indexy hýbou spolu.
Změna: než se díra odhaduje, projít aspoň Hugging Face, brokery a oficiální archivy burz. Odhad ze sousedů uvádět jen jako rozsah, ne jako závěr.

## 22. 12. 2026 – KR1 krypto: placebo mířilo mimo povolené mince
Co: placebo u nákupu po likvidacích posouvalo obchody i do měsíců, kdy mince v top 10 nebyla. Část obchodů zmizela (medián 160 z 234) a p vyšlo 0,144 místo 0,0001.
Proč: kód jsem spustil rovnou na OOS, nanečisto na vývojových datech jsem zkusil jen strategii, ne placebo.
Změna: celý testovací skript včetně placeba spustit nejdřív na IS a vypsat, kolik obchodů placebo opravdu má. Oprava je zapsaná v docs/test-kr1.md.

## 22. 12. 2026 – Dnešní top 10 kryptoměn zkresluje minulost
Co: první pohled na trend byl na dnešních deseti mincích, Sharpe 1,43. Na mincích, které byly v top 10 tehdy, jen 0,64.
Proč: dnešní desítka jsou vítězové, propadlé mince (LUNA, EOS) v ní chybí.
Změna: `krypto_vesmir.py` skládá desítku podle tehdejšího obratu, jiný výběr se nepoužívá.

## 22. 12. 2026 – Futures náklady podle velkého kontraktu
Co: Duyovi jsem napsal, že futures firmy zvednou Sharpe S14f z 1,23 na 1,35 (0,375 bodu/stranu). To platí pro velký kontrakt NQ, na účet prop firmy se ale vejdou jen mikro kontrakty s poplatkem 0,25–0,305 bodu/stranu; celkem asi 0,8 bodu a zisk jen +0,03.
Proč: náklad se vzal z modelu a neověřilo se, jak velký kontrakt se na účet vejde. Druhá chyba: simulace dala FTMO 2-Step pravidlo nejlepšího dne, které tam není (šance o 3 body níž), našlo to porovnání se starším výpočtem.
Změna: náklady počítat od velikosti účtu a počtu kontraktů; každou novou simulaci srovnat s už ověřenou na stejném případu.

## 22. 12. 2026 – Obrat akcií po noci: denní data ukázala zisk, který neexistuje
Co: na denních datech Yahoo měl obrat nočního pohybu 41 akcií čistý Sharpe 1,64. Na minutových datech od 2012 nejvýš 0,04.
Proč: signál (noční pohyb do otevření) i nákup používaly stejnou otevírací cenu z aukce. Kdo ji zná, už za ni nakoupit nemůže. Část „zisku“ je jen rozptyl té ceny.
Změna: strategii se signálem z otevření testovat jen na minutových datech, signál z ceny před otevřením, nákup nejdřív o minutu později.

## 22. 12. 2026 – Náklad ropy dosazený až po výsledku
Co: ropa neprošla se zamčeným odhadem 3 bp, pak jsem ji přepočítal na 1,3 centu na barel a Duyovi na checklistu napsal, že splnila všechny podmínky. Jistota u WTI ale chyběla (t 1,8 místo 2,5). Opraveno do pár minut.
Proč: skutečný spread jsem začal hledat až po výpočtu. Veřejná stránka FTMO ho přitom ukazuje živě.
Změna: před každou rodinou nejdřív změřit spread (`scripts/ftmo_spready_zapis.js`), teprve potom zamykat náklad.

## 22. 12. 2026 – Neúplná data počasí nafoukla výsledek
Co: vývoj S40 ukazoval Sharpe až 1,5 (t 3,3). Chybělo 500 z 3 508 běhů předpovědi, vždy středa, a chybějící změna se počítala jako nula. Po doplnění 0,76 celý rok a nejvýš 0,97 v zimě.
Proč: archiv NOAA ukládá středeční běhy (delší, 11 členů) do složky Days:10-35, ostatní do Days:10-16. Skript hledal jen druhou a chybu nehlásil.
Změna: `scripts/s40_data.py` u neúplného běhu spadne, místo aby pokračoval. Test před během kontroluje otisky dat a díry. Když výsledek vypadá moc dobře, nejdřív spočítat chybějící řádky podle dne v týdnu.

## 22. 12. 2026 – Paper započítal přechod mezi kontrakty jako pohyb trhu
Co: Yahoo přepnulo NQ=F na březnový kontrakt v pondělí 14. 12. v 17:30 pražského času uprostřed seance a cena skočila o 1,03 %. Pojistka hlídala až skok nad 3 % a jen přes noc, takže nic nezachytila.
Skok zúžil pásmo šumu a paper 16. 12. zapsal nákup se ztrátou 45 bp, který by na správných datech nevznikl. Potvrzuje to i samotný index ^NDX. Pásmo by bylo zkreslené asi do 6. 1.
Proč: backtest běží na očištěných datech, paper na surových, a nikdo to neporovnal.
Změna: `s14_papir.py` přechod najde podle prémie futures nad indexem (103 bp proti nejvýš 19 bp v běžné minutě) a starší ceny přepočte. Hlídá to test. Den 16. 12. v deníku přepočítat po sloučení.

## 23. 12. 2026: stop v simulaci přidával výhodu zadarmo (S50)
- **Co:** simulace šance do půl roku ukázala 50 % na jeden pokus i pro strategii bez výhody (teoretický strop je 31 %).
- **Proč:** denní stop −2 % se počítal z výsledku na konci dne, takže odřízl ztráty, ale nechal dny, které by stop zavřel a pak se vrátily.
- **Změna:** stop se spouští podle skutečného nejhoršího bodu dne. Každou simulaci nejdřív pustit se Sharpe 0.

## 23. 12. 2026: srovnání s jednodušším pravidlem přišlo pozdě (J1)
- **Co:** Duyovi jsem J1 popsal jako „informaci ze stovek akcií“. Až při kontrole před zámkem vyšlo, že samotný pohyb indexu dává na 2005–2018 stejný výsledek.
- **Proč:** ve vývoji chybělo srovnání s nejjednodušší verzí bez nového zdroje dat.
- **Změna:** každý nový zdroj dat se už ve vývoji porovná se stejným pravidlem bez něj. Když nepřidá, neposílá se na zamčené roky.

## 23. 12. 2026: „žádný ztrátový rok“ není důkaz (N20, cizí chyba)
Co: autor ukazuje 7 strategií se všemi roky 2020–2026 v zisku.
Proč je to málo: tabulka začíná v roce 2020, kdy na Nasdaqu začalo fungovat skoro každé pravidlo „jdi s ranním pohybem“, a vybírá 7 z 22.
Jak to poznat příště: chtít roky před 2020, počet zkoušených variant a výsledek po zmrazení pravidel. U jeho největší strategie klesl o ~70 %.

## 23. 12. 2026: otisk sedí, zisk ne (N20, cizí čísla)
- **Co:** u Legionu, Sovereignu a Reaperu trefíme počet obchodů i úspěšnost autora, ale profit faktor vyjde 0,94–1,06 místo 1,52–1,63.
- **Proč:** nevíme. Průlomy jsou velmi citlivé na vstupní cenu: vstup na hraně místo na další otevření zvedne Legion z 0,94 na 2,26.
- **Změna:** u cizí strategie vždy zkusit i strop mřížky (nejlepší možné nastavení). Když ani ten na slíbené číslo nedosáhne, popsaná pravidla ho nevysvětlují. Vlastní průlomy účtovat jen na otevření další minuty.

## 23. 12. 2026: návrh rizika bez porovnání s pravidla.yaml (risk plán)
- **Co:** první návrh velikosti riskoval 2 % na obchod, Duyovo pravidlo je 1 %. Našel to až risk manažer.
- **Proč:** studie i plán S30 vycházely jen z limitů FTMO, tvrdá pravidla v druhém repu nikdo nečetl.
- **Změna:** každý návrh velikosti nejdřív projít řádek po řádku proti `ai-obchodni-tym/config/pravidla.yaml`.

## 23. 12. 2026: měřítko „do 24 měsíců“ trestá malou sázku (risk plán)
- **Co:** předem zapsané pravidlo vybíralo šanci do 24 měsíců se 2 pokusy, i když FTMO časový limit nemá. Vyšla větší sázka, než je pro šanci nejlepší.
- **Změna:** u velikosti vždy ukázat i první pokus do 3 let a bez limitu, a stop vázat na velikost (2×).

## 23. 12. 2026: S14f jako srovnání se špatným nákladem (S51)
- **Co:** srovnávací řada S14f před rokem 2020 byla ze sloupce s nákladem v pevných bodech, vyšla −0,25 místo 1,07.
- **Proč:** v `vysledky/s43_dny.csv` je `a` = pevné body a `abp` = bp z ceny; název to neříká.
- **Změna:** pro roky před 2020 používat `abp`. Známé číslo S14f vždy zkontrolovat dřív, než se s ním něco srovná.

## 23. 12. 2026: S14f bez vlastní velikosti v testu s botem (VD2)
- **Co:** skript bral sloupec `ciste` z `beh()`, který je bez páky. Skutečná S14f je `ciste * lev`. Test tak měřil jinou strategii než paper.
- **Proč:** kontroloval jsem jen Sharpe (1,14 vypadal věrohodně), ne shodu po dnech.
- **Změna:** každou řadu S14f před testem porovnat po dnech s `test_tym.s14f` (korelace 1,00), teprve pak spustit.

## 23. 12. 2026: indikátor po denním stopu posílal další obchody
- **Co:** `mt5/S14f_signaly.mq5` nevěděl, že cena zasáhla stop, a ten den mohl poslat nový obchod.
- **Proč:** test porovnával signály se strategií bez stopu, takže se shodl na stejné chybě.
- **Změna:** stop se hlídá na minutových svíčkách, po zásahu přijde „DENNÍ STOP“. Nezávislý test počítá stop také.

## 23. 12. 2026: v deníku paperu chyběl řádek 23. 12.
- **Co:** `zapis_md` hledal datum kdekoli v souboru a našel ho v poznámce o záloze. CSV i report byly v pořádku.
- **Změna:** hledá se jen začátek řádku tabulky, přidán test.

## 24. 12. 2026: indikátor po zmeškané kontrole posílal druhý stejný obchod
- **Co:** změnu pozice počítal proti předchozí kontrole, i když ta vypadla a nic neposlala. Po probuzení Macu navíc zahodil i „ZAVŘI vše“.
- **Proč:** test přehrával jen dny bez výpadku.
- **Změna:** pamatuje si poslední oznámenou pozici. Test `mt5/test/vypadek.cpp` vynechává kontroly, uspává Mac a mění velikost.

## 25. 12. 2026: oprava indikátoru z 24. 12. přidala novou chybu
- **Co:** neposlané zprávy čekaly ve frontě v paměti, ale pozice se uložila jako oznámená. Po restartu nebo při dlouhém výpadku se „ZAVŘI“ ztratilo.
- **Proč:** test jsem psal k vlastní opravě a restart v něm chyběl.
- **Změna:** stav se ukládá až po odeslání, fronta zrušena. Opravu indikátoru vždy zkouší rozbít ještě někdo jiný než autor.

- 30. 12. 2026 – archiv paperu se ptal Yahoo jen od poslední uložené minuty, takže den doplněný se zpožděním by zůstal pryč. Nyní hledá 7 dní zpět.

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/Stop-loss|Stop-loss]] · [[Mapa/Pojmy/Paper trading|Paper trading]] · [[Mapa/Pojmy/Holdout|Holdout]]
- **Zmiňuje:** [[knihovna/neoverene/REGISTR|Registr neověřených zdrojů]] · [[docs/rychle-kontroly-nq|4 hrubé kontroly na NQ (18. 12. 2026)]] · [[MOZEK|MOZEK]] · [[docs/ftmo-pravidla-2step-swing|FTMO 2-Step Swing: oficiální pravidla (ověřeno 18. 12. 2026, 22:55…]] · [[docs/test-kr1|KR1: krypto, top 10 mincí (22. 12. 2026)]]
- **Zmiňuje ji:** [[docs/jak-backtest-lze|Jak backtest lže: kontrolní seznam před každým testem]] · [[docs/pravidla-rizika-s30|Pravidla rizika pro FTMO 2-Step Swing 100k (návrh, 22. 12. 2026)]] · [[docs/strategie-s14c-prereg|S14c předregistrace: S14 + velikost podle síly dne, dny zpráv,…]] · [[docs/strategie-s14d-prereg|S14d předregistrace: D = S14 bez posuvného stopu, A2 = varianta A s…]] · [[docs/strategie-s7-prereg|S7 předregistrace: trend + carry s cílovou volatilitou, robustní…]]
<!-- /souvisi -->
