---
kapitola: 08
tema: Fragmentace trhu, latence a HFT závody (latency arbitrage, model BCS, frequent batch auctions)
cyklus: 2
datum: 2026-12-17
overeno: cyklus 4 (2026-12-17)
navazuje_na: 01 anatomie LOB (priorita cena-čas, hodnota fronty), 07 (priorita fronty, adverse selection)
---

# 08 Fragmentace trhu, latence a HFT závody

> **Metodická poznámka o čtení (důležité).** Zdroje jsem četl přes nástroj WebFetch, který vrací *shrnutí* stránky
> malým modelem, nikoli doslovný text, a každý PDF zkracuje na prvních ~100 000 znaků. Rovnice BCS níže jsem proto
> neviděl jako doslovný sazbový text; jsou **rekonstruované ze shrnutí a ověřené vlastním odvozením** (sekce 2.3).
> Čísla z empirických studií jsou převzata z těchto shrnutí a u klíčových jsem je porovnal mezi dvěma verzemi/stránkami
> téhož článku. Co jsem nečetl, je označeno. Neověřené věci jsou **[Z PAMĚTI – ověřit]**.
>
> **Ověření cyklus 4.** Cyklus 4 (2026-12-17): síťová politika relace povolila jen arXiv; originály (NBER, UMD, FCA, CFTC, davidhbailey.com, Duke, Berkeley, gwern, UCLA, Stanford, UBC) vrátily HTTP 403 / nelze přeložit, WebFetch také. Žádný z originálů tedy nebyl doslovně přečten. Provedeno jen: (a) vlastní odvození rovnic BCS (algebra, sekce 2.3), (b) křížové kontroly vnitřní konzistence čísel (viz Nesrovnalosti č. 7). Čísla z empirických studií (BCS, Aquilina a kol., Menkveld, Baron a kol.) proto zůstávají **NEOVĚŘENÁ proti originálu**, jen konzistentní uvnitř kapitoly.

## 0. Jaký problém řešíme
Na trhu s kontinuální aukcí (FIFO, kap. 01) se informace o témže aktivu objevuje na více místech (jiná burza, derivát,
index vs. ETF) s **rozdílem v čase** v řádu mikro- až milisekund. Kdo je rychlejší, může:
1. vzít zastaralou kotaci (stale quote) dříve, než ji tvůrce trhu stihne zrušit (**sniping**),
2. nebo využít přechodnou cenovou nekonzistenci mezi dvěma instrumenty (**mechanický arbitráž**).

Otázky kapitoly:
1. Je rychlost jen přesouvání zisku, nebo ji platí investoři (přes spread)? Jak velká je daň?
2. Proč se závod o rychlost nezastaví (vězňovo dilema)?
3. Jak velké jsou závody v reálných datech (délka, podíl objemu, koncentrace vítězů)?
4. Co to říká o profesionálním tvůrci trhu (P&L rozklad) a o fragmentaci?
5. Jaký je tržně-designový lék (frequent batch auctions) a co z toho plyne pro malého účastníka?

---

## 1. Mechanický arbitráž ES–SPY (Budish, Cramton, Shim 2015, sekce 4–5)
**Problém:** je „efektivní trh“ efektivní i na milisekundové škále? Dva téměř dokonalé substituty (futures E-mini S&P 500, ES,
a ETF SPY) by měly mít stejně se pohybující ceny.

**Co studie ukazuje (čteno ze shrnutí, ES–SPY, data 2005–2011):**
- Korelace výnosů ES a SPY na krátkých intervalech (medián, 2011, bez posunu o rychlost světla): **1 ms ≈ 0,0073;
  10 ms ≈ 0,0923; 100 ms ≈ 0,4622**; na minutových intervalech se blíží 1. Korelace tedy „rozpadá“ pod ~100 ms.
- Medián délky arbitrážní příležitosti klesl z **97 ms (2005) na 7 ms (2011)**.
- Medián zisku na příležitost zůstal přibližně **0,08 indexového bodu na jednotku** (tj. nezmizel, jen se zrychlil závod).
- Průměr **~891 příležitostí denně** (Tab. 3); odhad celku **~312 tis. USD/den ≈ 75 mil. USD/rok** [cyklus 4: poměr 75 mil./312 tis. = 240 dnů, tedy ne 252; originál nedostupný, nevím, zda rozdíl je zaokrouhlení nebo počet obchodních dnů]; autoři to označují
  za podhodnocení (jen ES–SPY).
- Interpretace: arbitráž nebyla odstraněna konkurencí, jen se **zkrátila a zůstala stejně velká** → renta se rozděluje
  mezi závodníky v rychlosti, ne ve výši zisku (základ modelu v sekci 2).

**Omezení:** jediný pár, jen 2005–2011; zisk na příležitost je hrubý (bez nákladů na infrastrukturu).

---

## 2. Model BCS: sniping vs. poskytování likvidity (Budish, Cramton, Shim 2015, sekce 6)

### 2.1 Předpoklady a proměnné
(Notace v pracovní verzi NBER-konference: $\lambda_{fund}$, $\lambda_{jump}$, $F_{jump}$, $c_{speed}$; v jiné verzi PDF
$\lambda_{invest}$, $\lambda_{public}$ ap. – viz Nesrovnalosti. Používám $\lambda_{inv}$, $\lambda_{jump}$.)

- Cenný papír $x$ se obchoduje na kontinuální LOB; jeho fundamentální hodnota je **dokonale korelovaná** s veřejným
  signálem $y$ (např. cena ES).
- $y$ je **složený Poissonův proces**: skoky přicházejí s intenzitou $\lambda_{jump}$, velikost skoku má symetrické,
  diskrétní rozdělení s nulovou střední hodnotou; $J$ = absolutní velikost skoku.
- **Investoři** přicházejí s intenzitou $\lambda_{inv}$, potřebují koupit nebo prodat 1 jednotku (50/50), používají jen
  tržní příkazy, obchodují okamžitě (spread je stacionární, nemají důvod čekat).
- **Tvůrci trhu:** $N$ rovnovážných hráčů, volný vstup (nulový očekávaný zisk). Rychlost: za cenu $c_{speed}$ za jednotku času
  zpoždění $\delta_{fast}=0$ místo $\delta_{slow}=\delta$. Remízy se rozhodují náhodně.
- V rovnováze: **jeden poskytovatel likvidity (LP)** kotuje $y_0 \pm s/2$ a po každém skoku kotace obnoví; **$N-1$ snajprů**
  se snaží zasáhnout zastaralou kotaci, když skok překročí $s/2$. Každý sniper vyhraje s pravděpodobností $1/N$ (LP je
  v závodu také, proto prohraje s pravděpodobností $(N-1)/N$).
- Žádné skladové náklady, žádná informační asymetrie, žádné náklady hledání: spread je kladný **jen kvůli sniping riziku**
  (Proposition 2 podle shrnutí; důvod: obchodní stroj zpracovává příkazy po jednom, takže LP může být sniping při rušení).

### 2.2 Rovnice (rekonstrukce z textu; číslování podle verzí se liší)
Označme zisk snipera z jednoho skoku, který překročí polovinu spreadu:
$$ L(s) \;=\; \lambda_{jump}\,\Pr\!\left(J>\tfrac{s}{2}\right)\,E\!\left[J-\tfrac{s}{2}\,\middle|\,J>\tfrac{s}{2}\right] $$
(očekávaná „kořist“ ze zastaralé kotace za jednotku času).

**Podmínka nulového zisku LP** (v NBER-conf verzi eq. 6.1, v UMD verzi eq. 5):
$$ \lambda_{inv}\,\frac{s}{2} \;-\; L(s)\,\frac{N-1}{N} \;=\; c_{speed} $$
**Podmínka nulového zisku snipera** (eq. 6.2 resp. 6) – očekávaný zisk jednoho snipera je $L/N$:
$$ \frac{L(s)}{N} \;=\; c_{speed} $$
(Obě podmínky jsou **podmínka rovnováhy sniping vs. poskytování likvidity**: obě role musí vydělat právě náklady na rychlost.)

### 2.3 Odvození klíčových výsledků (moje odvození z rovnic 6.1–6.2, ověřuje shrnutí)
[OVĚŘENO cyklus 4: vlastní algebraické odvození, ne zdroj. Součet LP + (N−1)·sniper dává $\lambda_{inv}s/2=Nc_{speed}$, rozdíl LP − sniper dává $\lambda_{inv}s/2=L(s)$; $L(s)=\lambda_{jump}E[(J-s/2)^+]$ je klesající v $s$, levá strana roste, tedy jediné řešení. Rovnice 6.1–6.2 samotné (tvar podmínek nulového zisku) jsou rekonstrukce z výtahu; originální text nebyl čten.]
1. **Součet:** (LP) + $(N-1)\times$(sniper) dává
$$ \lambda_{inv}\,\frac{s}{2} \;=\; N\,c_{speed}. $$
   (Eq. 6.3 / 7.) Celé spreadové příjmy LP z investorů se utratí za rychlost: náklady na rychlost = výnos ze spreadu.
2. **Rozdíl:** z (LP) − (sniper): $\lambda_{inv}\,s/2 - L = 0$, tj.
$$ \boxed{\;\lambda_{inv}\,\frac{s}{2} \;=\; \lambda_{jump}\Pr\!\left(J>\tfrac{s}{2}\right)E\!\left[J-\tfrac{s}{2}\,\middle|\,J>\tfrac{s}{2}\right]\;} $$
   (eq. 6.4 / 3). **Spread nezávisí na $c_{speed}$ ani na $\delta$** (shrnutí: sekce 6.3.3).
3. **Jednoznačnost:** pravá strana $L(s)$ je klesající v $s$ (menší pravděpodobnost i menší průměrný přesah), levá roste
   lineárně z 0 → právě jedno řešení $s^*$; pak $N^*=\lambda_{inv}s^*/(2c_{speed})$ (Proposition 1: $N$ a $s$ jedinečné,
   přiřazení rolí ne).
4. **Komparativní statika** (Proposition 3 podle shrnutí): spread klesá s poptávkou investorů $\lambda_{inv}$, roste s frekvencí
   skoků $\lambda_{jump}$, roste s rozptylem rozdělení $J$.
5. **Vězňovo dilema** (Prop. 4): rychlost je soukromě výnosná, ale společensky plýtvavá; $N^*$ roste, když klesá $c_{speed}$,
   spread se nemění → technologický pokrok rychlost nezlevní investorům nic.
6. **Moje poznámka (odvozeno, ne z textu):** na jednotku objemu investorů je „daň z latence“ v modelu rovna přesně
   $s/2$ (celá polovina spreadu), protože $L = \lambda_{inv}s/2$. V datech je to jen ~17 % efektivního spreadu (sekce 3) →
   model přeceňuje podíl sniping složky, protože ignoruje adverse selection, skladové náklady a poplatky.
7. Další výsledky podle shrnutí (Prop. 5–6, sekce 6.4): trh je efektivní v čase, ale ne v objemu (část obchodů proběhne
   za zastaralou cenu); odvozeny míry rušení příkazů; kniha je „zbytečně tenká“, protože náklad poskytování likvidity roste
   lineárně s velikostí, přínos méně než lineárně. (Podrobnosti čteny jen ve shrnutí.)

### 2.4 Frequent batch auctions (FBA, sekce 7; čteno jen VII.A a začátek VII.B)
- **Definice:** den rozdělen na intervaly délky $\Delta>0$ (v pracovní verzi UMD; v jiné verzi $\tau$). Příkazy lze kdykoli
  zadat/změnit/zrušit; na konci intervalu se spočte agregovaná nabídka/poptávka a všechno se vypořádá **jednotnou cenou**
  (uniform-price double auction). Při pouze vertikálním průsečíku je cena střed intervalu. Remízy: časová priorita napříč
  dávkami, pro-rata uvnitř dávky. Tržní příkaz = limitní na max. povolené ceně. Informace se zveřejní až po aukci.
- **Priorita je cena, pak diskrétní čas** → výhoda rychlosti $\delta=\ell_{slow}-\ell_{fast}$ má smysl jen v části $\delta/\Delta$ času.
  Příklad autorů: dávka 100 ms, náskok 100 µs → relevance 1000× nižší.
- Snipování: v dávce mají všechny příkazy ze stejného intervalu stejnou časovou prioritu → závod o „prvního“ mizí; LP
  může kotaci aktualizovat v tomtéž intervalu (formální důkaz Prop. 7+ jsem **nečetl**).
- Autoři **necharakterizují optimální $\Delta$** (poznámka pod čarou 6); optimální tick v FBA domněle ≥ jemný jako v kontinuálním.
- **Omezení:** latence na „dávkovém“ trhu se přesouvá do soutěže o cenu (ne o čas); nezkoumáno je chování při vysoké
  volatilitě a mezi trhy (arbitráž přes více burz by vyžadovala sladění časových dávek) – viz Otevřené otázky.

---

## 3. Měření závodů v reálných datech (Aquilina, Budish, O'Neill 2022; FCA Occasional Paper 50)
**Problém:** BCS je teorie. Kolik závodů a jak velké jsou v reálných burzovních datech, když (na rozdíl od
dat z knihy) vidíme i **neúspěšné** zprávy (zpožděné zrušení, IOC bez plnění)?

**Data:** zprávy burzy LSE, FTSE 350, **43 obchodních dnů** (17. 8.–16. 10. 2015; 7. 9. vypuštěno), ~15 000 dvojic symbol-den,
~2,2 mld zpráv, časová přesnost 100 ns.

**Definice závodu:** (1) ≥ 2 různé UserID na stejném instrumentu, straně a cenové hladině; (2) ≥ 1 agresor (a ≥ 1 rušitel,
nebo ≥ 2 agresoři bez rušitelů); (3) ≥ 1 úspěch a ≥ 1 selhání; (4) „současnost“ = informační horizont (latence matching enginu
+ 29 µs minimální reakce) **s horním limitem 500 µs**; citlivost: fixní okno 50 µs až 3 ms.

**Čísla (FTSE 100, není-li uvedeno jinak):**
| Veličina | Hodnota |
|---|---|
| Závodů na symbol a den | FTSE 100: průměr 537 (zhruba 1/min); FTSE 250: 70; všechny symboly ≈ 71 000/den |
| Délka závodu | průměr **79 µs** (od 1. úspěchu po 1. selhání), medián 46 µs, modus 5–10 µs, 90. percentil ≈ 200 µs |
| Podíl objemu v závodech | ≈ **22 %** (hodnotově vážený objem FTSE 100), ≈ 21 % obchodů; FTSE 250 ≈ 17 %; nejinkluzivnější okno (3 ms) ≈ 44 % |
| Zisk na závod | v průměru ~ půl ticku ≈ **2 GBP**; 90. percentil ~3 ticky ≈ 7 GBP |
| Koncentrace | top 3 firmy vyhrají ~54–55 % závodů a prohrají ~66 %; top 6 vyhrají 82 %, prohrají 87 % |
| **Daň z latenčního arbitrážování** | **0,42 bp celkového objemu** (0,53 bp neobchodovaného v závodech), hodnotově vážený FTSE 350 (přesně 0,419 / 0,534); průměr FTSE 100 po symbolech 0,492 / 0,675 bp |
| Efektivní spread | průměr (hodnotově vážený) „těsně přes 3 bp“ |
| Podíl na price impactu / spreadu | ≈ 31 % price impactu, ≈ 33 % efektivního spreadu |
| Snížení nákladu likvidity při odstranění | ≈ **17 %** (poměr dani z ne-závodního objemu k efektivnímu spreadu: $0{,}53/3{,}1$) |
| Roční objem zisku | UK akcie ≈ **60 mil. GBP/rok**; globální akcie **≈ 5 mld. USD/rok** (citlivost 2,3–8,4 mld. USD pro okna 50 µs–3 ms; pro rok 2020 bodově 7 mld., rozsah 3,1–11,4) |
| Zprávy v závodě | průměr 3,46 zpráv v okně 500 µs (3,07 „take“, 0,40 zrušení) |
| Náhodné závody | očekáváno ~3,6/den při 500 µs vs. pozorováno 537 → ne náhoda |

**Ověření „0,5 bp“ a „5 mld.“:** abstrakt NBER w29011 říká „about 0.5 basis points“ a „about $5 billion“; přesné
body jsou 0,42 resp. 0,49 bp (podle váhy) a 5 mld. USD s intervalem 2,3–8,4. Čísla „0,5“ a „5“ jsou tedy **zaokrouhlení**.

**Metodika globálního odhadu:** regrese denního zisku ze závodů na denním objemu (R² ≈ 0,81) a volatilitě, aplikovaná mimo
vzorek; **přesnou bázi objemu a trhy jsem nečetl** (sekce 6 a limity 6.3 nebyly v čtené části). Pozor: výsledky platí
jen pro **akcie**, jeden trh (LSE), 43 dnů v 2015.

**Rozdělení vs. BCS:** v modelu BCS je dani rovna celému $s/2$; v datech jen ~17 % spreadu (viz 2.3/6).

---

## 4. Tvůrce trhu v praxi: Menkveld 2013 (Chi-X, P&L rozklad)
Čteno: celý text ve shrnutí (SSRN verze únor 2012), časopisecká verze ověřena jen přes abstrakt VU Amsterdam.
- **Data:** holandské indexové akcie na Chi-X a Euronextu, kotace 1. 1. 2007–17. 6. 2008; analýza HFT = 200 dnů od 4. 9. 2007;
  kontrola: belgické akcie (Chi-X vstoupil až 28. 4. 2008). HFT neidentifikován jménem (pár broker-ID spárovaný podle chování).
- **Fakta:** nový trh vzlétl, přišel velký HFT a **spread klesl o ~50 %**; HFT se účastnil 14,4 % obchodů (8,1 % na Euronextu,
  64,4 % na Chi-X), asi **80 %** obchodů pasivně (tabulka: 78,1 % / 78,0 %); průměrná latence (cancel-resubmit proxy)
  1,67 ms; ~1 397 obchodů na akcii a den; 69,8 % dní končí flat.
- **P&L na obchod:** hrubý zisk 0,88 €; čistý spread +1,55 €, pozice −0,68 €. Poplatky jsou zásadní (rebate na Chi-X, poplatek na Euronextu).
- **Sharpe:** hrubý roční **9,35**, autor ho označuje za horní mez; clearingové domy nelze netovat → marže ~100× vyšší.
- **Cenové chování:** mid se tlačí dolů, když je HFT long (a naopak); změny pozice HFT jsou negativně korelovány s trvalými
  cenovými změnami → známka adverse selection.
- **Fragmentace:** HFT umožňuje „upstairs linking“ mezi trhy; studie **nezkoumá arbitráž přímo** a vztah „HFT způsobil
  fragmentaci“ není prokázán (jen časová shoda).
- **Omezení:** jediný HFT, jedna země, vlastní kotace nepozorovány (jen obchody), Chi-X neoznačuje proprietary obchody, fixní náklady vynechány.

---

## 5. Zisk a rychlost napříč HFT firmami: Baron, Brogaard, Hagströmer, Kirilenko 2019 (JFQA 54(3): 993–1024)
Čteno: pracovní verze CFTC (duben 2014; autoři Baron, Brogaard, Kirilenko – bez Hagströmera), cca 100 000 znaků ze 109 000; Tabulky 7–11 viděny jen v textových odkazech.
- **Data:** transakční data CFTC s identifikátory obchodníků, E-mini S&P 500, **srpen 2010–srpen 2012**, jen regulérní hodiny, bez expiračních měsíců.
- **Klasifikace HFT:** měsíčně medián denního objemu > 5 000 kontraktů, inventář na konci dne < 5 %, intradenní < 10 %,
  aktivní ≥ 10 dnů/měsíc → 85 firem: 18 agresivních (agresivita > 60 %), 39 smíšených, 28 pasivních (< 20 %).
- **Výsledky:** medián Sharpe **4,30** (10. perc. −0,18; 90. perc. 12,68); medián čtyřfaktorového alfa 22,02 %;
  střední roční výnosy: agresivní 122,10 %, smíšení 32,29 %, pasivní 25,69 %; zisk na kontrakt: top decil 2,01 USD vs. medián 0,46 USD.
- **Koncentrace:** příjmy „soustředěny u malého počtu firem“; Herfindahl zisku agresivních 0,362 (2010), pasivních 0,287 → 0,545 (2. pol. 2012).
- **Rychlost:** koeficienty relativní rychlosti −6,72 (agresivní), −4,44 (smíšení), −2,62 (pasivní) (Tab. 11, interpretace
  znaménka z textu neověřena); rychlost nejrychlejšího decilu rostla.
- **Náklad pro ne-HFT:** ≈ 1,10 USD na kontrakt ≈ 0,22 bp. Agresivní HFT vydělávají ~45 % zisku od jiných HFT (zero-sum uvnitř skupiny).
- **Vstup:** noví agresivní účastníci v 1. měsíci ztrácejí (−0,749 % denně vs. konstanta 0,665 %), ~1,86 % vyšší denní pravděpodobnost odchodu.
- **Omezení (autoři):** zisky hrubé (bez nákladů na systémy, lidi, risk); výnosy na plné notionální hodnotě → dolní mez;
  spektrální analýza jen 1 měsíc; jen E-mini.

---

## 6. O'Hara 2015 „High frequency market microstructure“ (JFE 116(2): 257–270)
**Čteno jen abstrakt** (plný text je uzavřený: UTS repozitář „Closed Access“). Abstrakt: popisuje nové vysokofrekvenční
prostředí, vliv HFT na strategie obchodníků a trhy, mezery ve výzkumu mikrostruktury a navrhuje výzkumnou agendu.
Žádné číslo ani rovnice z tohoto článku se zde neuvádějí. Doplnit v dalším cyklu přes autorskou stránku/jiný repozitář.

---

## 7. Latence a fragmentace na krypto burzách (jen slabý zdroj)
Nenašel jsem recenzovanou volně dostupnou studii latence/fragmentace na krypto burzách s přesností na mikro-
sekundy. Použitelné je jen:
- **Schei (2019), magisterská práce CBS, nerecenzováno** (čteno ~100 000 znaků, výsledkové sekce o tom, kdo vede, neviděny):
  7 burz (Binance, Bitfinex, Kraken, Bitstamp, Coinbase, Poloniex, Hitbtc), rok 2018; cross-korelace Hayashi–Yoshida ukazuje
  asymetrii s předstihem **až 15 s**; směrová přesnost předpovědi mid-quote opožděné burzy „až 70 %“; zisková arbitráž jen
  při nejnižších poplatcích a exekuci na midu; rozdíly cen mezi velkými burzami 0,1–0,2 %. Autor vysvětluje limity arbitráže
  hlavně likviditou, poplatky, slippage. **Spolehlivost nízká** (jedna práce, 2018, údaje o objemu některých burz sporné).
- Kandidát nečtený: Makarov & Schoar, „Trading and arbitrage in cryptocurrency markets“ (JFE 2020) a arXiv 1812.00595 „Building Trust Takes Time“ (jen v seznamu výsledků vyhledávání, **nečteno**).

---

## Nesrovnalosti a chyby ve zdrojích
1. **Číslování a notace BCS se liší** mezi verzemi: NBER-conference verze má eq. (6.1)–(6.4) a symboly $\lambda_{fund}, c_{speed}$;
   UMD verze eq. (3), (5)–(7) a $\lambda_{invest}$, interval FBA $\Delta$ (jinde $\tau$). Významově shodné; nelze citovat čísla rovnic bez určení verze.
2. **Aquilina et al.:** top-3 podíl vítězů 55 % (shrnutí 1) vs. 54 % (shrnutí 2); daň 0,42 vs. 0,49 bp podle váhy (hodnotově vážený FTSE 350 vs. průměr FTSE 100 po symbolech) – ne chyba, ale „0,5 bp“ je zaokrouhlení různých měr.
3. **Menkveld:** abstrakt „80 %“ pasivních obchodů vs. tabulka a závěr ~78 % (78,1 % / 78,0 %).
4. **Baron et al.:** časopisecká verze JFQA 2019 má čtyři autory, pracovní verze CFTC (2014) tři; čísla se mohou lišit (čtena jen pracovní verze).
5. **Model vs. data (ne chyba):** v BCS je daň z latence rovna $s/2$ na jednotku objemu investorů; empiricky ~17 % efektivního spreadu.
7. **Kontroly vnitřní konzistence (cyklus 4, vlastní aritmetika):** 0,419/0,534 = 0,785, tedy závodní podíl objemu 21,5 % ≈ uváděných 22 % ✔; 0,53/3,1 = 17,1 % ✔; Menkveld: čistý spread 1,55 − pozice 0,68 = 0,87 ≈ hrubý zisk 0,88 € ✔; Baron: 18 + 39 + 28 = 85 firem ✔; FBA: 100 ms / 100 µs = 1000× ✔; BCS: 97 ms → 7 ms je pokles ~14×. Vše shodné, ale nejde o ověření proti originálu.
6. **Rozsah odhadu 5 mld. USD:** bodový odhad v abstraktu vs. interval 2,3–8,4 mld. a 7 mld. pro rok 2020; „≈ 5 mld.“ je tedy řádový údaj, ne přesné číslo.

## Syntéza
1. Sniping/latency arbitrage je **strukturální důsledek FIFO + kontinuálního času**, ne chyba jednotlivých firem: v BCS vzniká i bez asymetrické informace jen z rozdílu rychlosti.
2. Rovnováha: $\lambda_{inv}s/2=L(s)$; spread nezávisí na ceně rychlosti → **zrychlení technologie nezlevní likviditu**, pouze zvýší počet závodníků $N$ (vězňovo dilema).
3. Empiricky (LSE 2015): závody trvají desítky µs, ~1/5 objemu, daň ≈ 0,4–0,5 bp, ≈ 17 % efektivního spreadu; zisky koncentrovány u pár firem (top 6 = 82 % výher).
4. Rychlost a zisk spolu souvisí a zisk je koncentrovaný i v E-mini futures (Baron a kol.: 90. perc. Sharpe 12,7 vs. medián 4,3).
5. Profesionální tvůrce trhu vydělává spread, na pozici ztrácí (Menkveld: +1,55 € vs. −0,68 € na obchod); vstup HFT koreloval s poklesem spreadu o ~50 % → HFT může být přínosem i při existenci latenční renty (obojí současně).
6. FBA lék: snižuje relevanci náskoku z 1 na $\delta/\Delta$; optimální $\Delta$ není vyřešeno; jak funguje napříč více burzami, nevíme.
7. Evidence pro krypto je velmi slabá (jedna magisterská práce 2018); nelze přenášet čísla z LSE/E-mini na BTC/ETH perp.
8. Odhad globální renty (≈ 5 mld. USD) závisí na extrapolaci z 43 dnů a jedné burzy.

## Implikace pro náš projekt (jen poznámka, nic netestováno)
- Denní horizont a ~1e-6 denního objemu: latenční závody nás **nemohou** zasáhnout přímou soutěží; relevantní je jen
  **nepřímý náklad**: část spreadu a price impactu (LSE ~31–33 % je z závodů) je v ceně každého obchodu.
- Daň 0,4–0,5 bp je na akciích; u krypto perp bude jiná (jiná struktura poplatků a maker/taker). **ODHAD:** vůči poplatkům
  v řádu bp a slippage v řádu bp je latenční složka pro náš horizont zanedbatelná, ale to není změřeno.
- Fragmentace krypto burz a lead-lag (až 15 s v jediné práci, 2018) naznačuje, že cena na naší burze může zaostávat za
  vedoucí burzou; pro denní data nerelevantní, pro exekuční slippage možná.

## Prostudované zdroje
| Zdroj | URL | Hloubka čtení |
|---|---|---|
| Budish, Cramton, Shim (2015), QJE 130(4):1547–1621; NBER WP 21959 | https://conference.nber.org/conf_papers/f69665.pdf ; https://econ.umd.edu/sites/www.econ.umd.edu/files/pubs/budish-cramton-shim-hft-frequent-batch-auctions.pdf | sekce 4–6 (ES–SPY, model), VII.A + začátek VII.B; ne celé; přes shrnutí WebFetch, rovnice rekonstruovány a ověřeny odvozením |
| Aquilina, Budish, O'Neill (2022), QJE (ročník/strany **[Z PAMĚTI – ověřit]**; cyklus 4: NEOVĚŘITELNÉ, nber.org a QJE zablokovány); FCA Occasional Paper 50 | https://www.fca.org.uk/publication/occasional-papers/occasional-paper-50.pdf ; NBER w29011 https://www.nber.org/system/files/working_papers/w29011/w29011.pdf | ~100 000 znaků ze 120 000 obou verzí (data, definice, výsledky); sekce 6–7 (extrapolace, limity) nečteny |
| Menkveld (2013), J. Financial Markets 16(4):712–740 (SSRN 1722924) | https://c.mql5.com/forextsd/forum/102/high_frequency_trading_and_the_new-market_makers.pdf (SSRN kopie, neoficiální hostitel); https://research.vu.nl/en/publications/high-frequency-trading-and-the-new-market-makers/ | SSRN verze 2/2012 ze shrnutí (většina textu); časopisecká verze jen abstrakt |
| Baron, Brogaard, Hagströmer, Kirilenko (2019), JFQA 54(3):993–1024 | https://www.cftc.gov/idc/groups/public/@economicanalysis/documents/file/oce_riskandreturn0414.pdf | pracovní verze 2014, ~100 000 z 109 000 znaků, Tab. 7–11 jen ve zmínkách |
| O'Hara (2015), JFE 116(2):257–270 | https://opus.lib.uts.edu.au/handle/10453/121972 (zavřený přístup) | jen abstrakt |
| Budish, Lee, Shim (2022) NBER 25855 (pouze kontext) | https://www.nber.org/system/files/working_papers/w25855/w25855.pdf | jen abstrakt (ověření, že neobsahuje recap BCS) |
| Schei (2019), CBS magisterská práce – krypto lead-lag | https://research-api.cbs.dk/ws/portalfiles/portal/59795067/612646_High_Frequency_Lead_Lag_Relationships_in_The_Bitcoin_Market.pdf | ~100 000 z 121 000 znaků, výsledky o vedoucí burze neviděny; nerecenzováno |

**Hloubka čtení po cyklu 4:** beze změny u všech řádků (výtah WebFetch); pokus o stažení originálů (BCS na NBER a UMD, Aquilina na NBER a FCA, Baron na CFTC, Menkveld na mql5) selhal na síťové politice (HTTP 403). Na arXiv BCS, Aquilina, Menkveld ani Baron nejsou; arXiv:1912.04012 (modelování snipingu) cituje BCS; zda přebírá rovnice 6.1–6.2, jsem nekontroloval.

## Otevřené otázky → další cyklus
1. **Budish, Cramton, Shim 2015, sekce VII.C–F** (důkaz eliminace snipingu v FBA, spread v FBA, volba $\Delta$): doslovné přečtení celé sekce (náš nástroj čtení zkrátil dokument).
2. **Aquilina, Budish, O'Neill 2022, sekce 6–7:** přesná extrapolace 5 mld. USD, bázové objemy, limity.
3. **Makarov & Schoar (2020, JFE) „Trading and arbitrage in cryptocurrency markets“** a **Brauneis, Mestel, Riordan, Theissen (2021) „How to measure the liquidity of cryptocurrency markets?“** – srovnání s krypto fragmentací **[tituly z paměti – ověřit; cyklus 4: neověřeno, hledání mimo arXiv bylo zablokováno]**.
4. **Brogaard, Hendershott, Riordan (2014) „High-frequency trading and price discovery“ (RFS)** a **Wah (2016)** – latence napříč trhy a price discovery (křížové ověření výsledků o koncentraci a rychlosti).
5. **Baron a kol. (JFQA 2019) – časopisecká verze**: ověřit rozdíly proti pracovní verzi (Sharpe, koncentrace).
6. **Budish, Lee, Shim (2022)** – zda burzy FBA zavedou (IEX „speed bump“, Eurex); empirická data o dopadu, studie IEX **[autoři neověřeni]**.

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/Latence|Latence]] · [[Mapa/Pojmy/SP500|SP500]] · [[Mapa/Pojmy/Zprávy a události|Zprávy a události]]
- **Vedlejší kapitoly:** [[knihovna/kvant/07-fronty-priorita|07 Fronty, priorita a stavově závislé modely knihy]] · [[knihovna/kvant/09-statistika-preuceni|09 Statistika backtestů a přeučení]] · [[knihovna/kvant/README|Kvantová znalostní báze („mozek“ – mikrostruktura, HFT,…]]
- **Zmiňuje ji:** [[knihovna/kvant/README|Kvantová znalostní báze („mozek“ – mikrostruktura, HFT,…]]
<!-- /souvisi -->
