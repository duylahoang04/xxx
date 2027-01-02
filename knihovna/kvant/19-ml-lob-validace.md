---
kapitola: 19
tema: Strojové učení na limitní knize s poctivou validací (univerzálnost příznaků, DeepLOB, slabiny FI-2010, multi-horizon OFI, LOBCAST, přesnost vs. P&L)
cyklus: 4
datum: 2026-12-17
navazuje_na: 09-statistika-preuceni.md (purged CV, embargo, DSR); 01-lob-tvorba-ceny.md; ../karticky/v2B-lob-ml.md (jen nadpisy); ../karticky/cont-2014.md (vzorec OFI)
---

# 19 Strojové učení na limitní knize: co z publikovaných čísel platí

Poznámka k poctivosti: originální PDF z arXiv (1803.06917, 1808.03668, 1705.03233, 2308.01915, 2403.09267) jsem stáhl
a četl doslova přes `pdftotext` (rovnice a tabulky přepsané z textu PDF, číslo rovnice/tabulky uvádím). Kolm–Turiel–Westray
je jen na SSRN a host `papers.ssrn.com` je v této relaci zablokován, takže ho znám jen z bibliografického záznamu
a z krátkého abstraktu ve výsledcích vyhledávání; vše nad to je **[Z PAMĚTI – ověřit]**. Nic jsem netestoval.
Značka ODHAD = můj výpočet nebo úvaha, ne číslo ze zdroje.

## 0. Jaký problém řešíme
Publikace o hlubokém učení na knize objednávek hlásí přesnosti 70–85 %. Chceme vědět, **co ta čísla znamenají**:
1. **Je naučený vztah univerzální a stabilní v čase** (smí se trénovat na všem, nebo jen na čerstvých datech)? (sekce 1)
2. **Dají se výsledky zopakovat** jiným týmem na stejných i na nových datech? (sekce 2, 5)
3. **Měří benchmark to, co si myslíme?** Normalizace, překryv oken, únik dat, nevyváženost tříd, horizont v událostech vs. čase. (sekce 3)
4. **Jaká vstupní reprezentace** (surová kniha vs. tok příkazů OFI) a jaký horizont. (sekce 4)
5. **Jak se přesnost převede na zisk po nákladech**; v čem je klasifikační metrika k ničemu. (sekce 6, 7)

Vztah ke kap. 09: tam jsou nástroje (DSR, PBO, purged CV, embargo). Zde se ukazuje, **kolikrát je literatura o LOB
porušuje**, takže se z ní nedá nic odvodit bez přepočtu. Vztah ke kartičce v2B: DeepLOB a Xu–Gould–Howison tam už jsou
(co model dělá); zde se řeší jen validace a reprodukovatelnost.

---

## 1. Universální a stacionární příznaky (Sirignano & Cont, arXiv 1803.06917, 2018/2019)
**Problém:** je zobrazení „historie knihy a toku příkazů $\to$ příští cenový pohyb“ pro všechny akcie stejné a stejné v čase?

**Data a rozdělení (str. 4, 7, 14–15):** záznam všech příkazů, obchodů a stornování cca 1000 akcií NASDAQ,
1. 1. 2014 až 31. 3. 2017 (rekonstrukce z Level III přes LOBSTER). Akcie rozděleny na dvě skupiny po cca 500; trénink na první.
Trénink univerzálního modelu 1/2014–5/2015, test červen–srpen 2015 (typicky 3měsíční OOS) a leden–březen 2017.

**Model.** Obecná mapa ceny (str. 2):
$$\text{Price}(t+\Delta t)=F\big(\text{Price history}(0..t),\ \text{Order Flow}(0..t),\ \text{Other}\big)=F(X_t,\epsilon_t).$$
Asset-specifické modely mají parametr $\theta_i(t)$ přeodhadovaný v klouzavém okně; hypotéza univerzálnosti a stacionarity
znamená, že $\theta$ nezávisí ani na $i$, ani na $t$. Síť (rov. 2.1, str. 6):
$$(Y_t,h_t)=f(X_t,h_{t-1};\theta).$$
$Y_t$ = předpověď příštího pohybu, $X_t$ = stav knihy, $h_t$ = skrytý stav LSTM (sumarizuje historii), $\theta$ = váhy.
Architektura: 3 vrstvy LSTM + ReLU vrstva, všechny po 50 jednotkách (Obr. 6), softmax výstup; ztráta = regularizovaná záporná
log-věrohodnost; zpětné šíření zkrácené na lag $T$. Index $t$ **není čas, ale číslo cenové změny** (str. 6): $\tau_1,\tau_2,\dots$ jsou okamžiky změny
mid-ceny a cíl je $\mathbb{P}[P_{\tau_{k+1}}-P_{\tau_k}>0\mid X_{\tau_{0:k}}]$ vs. $<0$. Binární úloha (nahoru/dolů), žádná třída „beze změny“.
Lineární srovnávací model (rov. 3.-1, str. 9; číslování tak v PDF):
$$h_t=Ah_{t-1}+BX_t,\qquad Y_t=\mathbb{P}(\Delta P_t>0\mid X_t,h_t)=G(CX_t+Dh_t).$$
Metrika (str. 8): $A_i=\dfrac{\#\text{správně předpovězených směrů pro akcii }i}{\#\text{cenových změn}}\times100\,\%$; náhodný tip = 50 %.

**Zjištění (čísla z textu):**
- Nelinearita: hluboká síť vs. lineární model (VAR + probit): **+5 až 10 procentních bodů** u většiny akcií (str. 10); univerzální síť vs. akciově-specifický lineární model cca **+10 p. b.**
- Univerzálnost: univerzální model trénovaný na 489 akciích převyšuje akciově-specifické; rozdíl roste, čím méně dat má daná akcie (Obr. 7, $N=24{,}1$ mil. vzorků). Autoři: „1 rok sdružených dat ≈ 500 let“ dat jedné akcie.
- Přenos na akcie mimo trénink: Tab. 1, model trénovaný na akciích 1–464 testován na 465–489 (VI–VIII/2015): proti akciově-specifickým lepší u **25/25** akcií (průměr +1,45 p. b.); proti univerzálnímu modelu na všech 489 horší (lepší jen u 4/25, průměr $-0{,}15$ p. b.).
- Stacionarita: přesnost stabilní i 18 měsíců po konci tréninku bez přeladění (Obr. 10). Tab. 2: model trénovaný 19 měsíců proti modelům trénovaným jen 1, 3, 6 měsíců bezprostředně před testem: 19měsíční vítězí u 100 % akcií, o **+7,2 / +3,7 / +1,6 p. b.** Závěr autorů: „použij všechna data, ne okno“.
- Normalizace (str. 12): normalizace objemem, volatilitou nebo spreadem ani dělení na akcie s velkým/malým tickem **nezlepšila** trénink; síť si „najde vlastní normalizaci“.
- Historie: LSTM > dopředná síť jen na aktuálním stavu (Obr. 11); 5 000 kroků historie > 100 kroků (Obr. 12). Krok je v průměru 1,7 s, 5 000 kroků ≈ 2 hodiny.

**Omezení pro nás (z textu a z logiky):**
- **Absolutní přesnost v textu není** (jen grafy a rozdíly), takže „kolik % trefí“ se z čísel v textu nedá citovat.
- Cíl je směr **příští změny mid-ceny**, ne výnos po čase. U velkých ticků je ta změna jednotkový tick a signál je v zásadě „na které straně fronty se dřív vyprázdní hloubka“ (autoři odkazují na frontové modely, str. 11). ODHAD: takový signál se dá zhodnotit jen s pozicí ve frontě a poplatky (kap. 07), které studie neřeší; **nemá žádný P&L ani náklady**.
- Rozdělení na trénink a test je **po akciích** a **po čase**, ale průřezově souběžné: akcie 465–489 měly v tréninku tržní dny, ve kterých se obchodovaly i akcie 1–464 (tržní faktor je společný). Studie to neřeší; „nový titul“ tedy neznamená „nová tržní událost“ (ODHAD, logický závěr, ne tvrzení zdroje).
- Stacionarita se ověřuje na akciích v čase 2015 a 2017, tedy v jednom tržním režimu (nízká volatilita, bez krizí); šok jako 2020 nemá.

---

## 2. DeepLOB a jeho reprodukovatelnost (Zhang, Zohren, Roberts, arXiv 1808.03668, IEEE TSP 2019)
**Problém:** CNN (extrakce prostorových rysů z 10 úrovní) + Inception + LSTM, vstup $X\in\mathbb{R}^{100\times40}$:
$x_t=[p_a^{(i)}(t),v_a^{(i)}(t),p_b^{(i)}(t),v_b^{(i)}(t)]_{i=1}^{10}$, tedy 100 posledních stavů knihy.

**Štítky (sek. III, rov. 1–4):**
$$p_t=\frac{p_a^{(1)}(t)+p_b^{(1)}(t)}{2}\ (1),\quad m_-(t)=\frac1k\sum_{i=0}^{k}p_{t-i},\ \ m_+(t)=\frac1k\sum_{i=1}^{k}p_{t+i}\ (2),$$
$$l_t=\frac{m_+(t)-p_t}{p_t}\ (3,\ \text{FI-2010}),\qquad l_t=\frac{m_+(t)-m_-(t)}{m_-(t)}\ (4,\ \text{LSE}).$$
Třída: $l_t>\alpha$ nahoru, $l_t<-\alpha$ dolů, jinak beze změny; $k$ = horizont v **událostech**. Autoři (správně) upozorňují, že rov. (3) je
„méně konzistentní“, protože vyhlazuje jen budoucí ceny, a pro vlastní data volí (4).

**Data a protokol:**
- FI-2010: Setup 1 = 9 kotvených denních foldů (trénink dny $1..i$, test den $i+1$); Setup 2 = prvních 7 dní trénink, poslední 3 dny test.
- LSE: 5 akcií (LLOY, BARC, TSCO, BT, VOD), 3. 1. 2017 až 24. 12. 2017, 8:30–16:00; **více než 134 mil. vzorků**, v průměru 150 000 událostí na den na akcii, střední interval mezi událostmi 0,192 s; první 6 měsíců trénink, další 3 validace, poslední 3 test. Normalizace z-score **průměrem a směrodatnou odchylkou předchozích 5 dní** pro každý nástroj zvlášť.
- Trénink: Adam, $\epsilon=1$, učící krok 0,01 [jak je v textu; $\epsilon=1$ je neobvyklé], dávka 32, zastavení po 20 epochách bez zlepšení validační přesnosti.

**Výsledky (Tab. I, II, IV):** FI-2010 Setup 2, F1: $k=10$: **83,40**, $k=20$: **72,82**, $k=50$: **80,35** (C(TABL): 77,63 / 66,93 / 78,44). Setup 1: F1 77,66 / 74,96 / 76,58 pro $k=10/50/100$.
LSE, Tab. IV, F1: $k=20$: 70,15, $k=50$: 63,49, $k=100$: 60,65; přenos na 5 jiných akcií (GLEN, HSBC, CNA, BP, ITV): 68,48 / 62,84 / 60,77.

**Obchodní simulace (sek. V-D):** 1 akcie na obchod, vstup v čase $t+5$ „se slippage“, držení do opačného signálu, večer flat; **mid-cena, bez transakčních nákladů** (autoři to výslovně přiznávají a argumentují „mid-mid“ pasivním vstupem a agresivním výstupem).

**Přezkum:**
- Tab. II $k=20$ vykazuje pro DeepLOB nižší F1 (72,82) než pro $k=10$ a $k=50$ (80,35): nemonotónnost je u FI-2010 známá a souvisí s tím, jak je štítek rozložen (sekce 3).
- Tvrzení „mid-mid je ekvivalentní pasivnímu vstupu a agresivnímu výstupu“ platí jen pokud pasivní příkaz dojde plnění **bez selekce**; ale pasivní příkaz se plní častěji, když cena jde proti nám (nepříznivý výběr, kap. 03, 07). To v simulaci není a odhad není možný z textu.
- **Pravopisný/formální nedostatek:** rov. (2) má $m_-$ jako $\frac1k\sum_{i=0}^{k}$, tedy $k+1$ členů dělených $k$; $m_+$ má správně $k$ členů. Zdánlivě drobnost, ale $m_-$ zahrnuje $p_t$ a vychyluje práh.

**Reprodukce jiným týmem:** viz sekce 5 (LOBCAST: F1 nižší o ~7 p. b. na FI-2010 a o ~15–20 p. b. na nových datech).

---

## 3. FI-2010 jako benchmark: co v něm je a co v něm být nemá (Ntakaris a kol., arXiv 1705.03233, J. Forecasting 2018)
**Obsah:** 5 finských akcií NASDAQ Nordic, **10 po sobě jdoucích obchodních dnů** (červen 2010), „cca 4 000 000 událostí“ (Abstract), **394 337 reprezentací** (sek. 3.4); každá reprezentace shrnuje **10 po sobě jdoucích událostí**
(144 rysů podle Kerchevala a Zhanga 2015). Otevřená verze je **normalizovaná**, aby se nedala rekonstruovat původní NASDAQ data (sek. 3.3).
Protokol (sek. 3.4): denní kotvený dopředný CV, 9 foldů, trénink roste o den, test = následující den.
Štítek, rov. (8): $l_i^{(k)}=\dfrac{\frac1k\sum_{j=i+1}^{i+k}m_j-m_i}{m_i}$ pro $k=1,2,3,5,10$ **následujících reprezentací**, práh $0{,}002$ (třída 1 pro $\ge0{,}002$, třída 3 pro $\le-0{,}002$, třída 2 jinak).
Normalizace (rov. 5, 6): z-score $x_i^{(Z)}=\dfrac{x_i-\frac1N\sum_j x_j}{\sqrt{\frac1N\sum_j (x_j-\bar x)^2}}$, min–max $x_i^{(MM)}=\dfrac{x_i-x_{\min}}{x_{\max}-x_{\min}}$ a desetinná přesnost.

**Slabiny (každá s důkazem):**
1. **Velikost a doba.** 10 dní, 5 akcií, jeden měsíc roku 2010. DeepLOB sám píše, že 10 dní nestačí na test robustnosti a hrozí přeučení na backtest (sek. III-B). LOBCAST: FI-2010 má 394 337 událostí, zatímco totéž období v roce 2021 na NASDAQ je zhruba 3× větší (sek. 5).
2. **Horizont v událostech, ale jednotka je blok 10 událostí.** Ntakaris píše „následujících 1, 2, 3, 5, 10 událostí“, ale reprezentace už **je** 10 událostí. Moje zkouška shodou čísel: řádky RR a SLFN v DeepLOB Tab. I pro $k=10,\,50,\,100$ jsou **číslo po čísle** řádky Ntakarisových Tab. 7 (z-score) pro štítky 1, 5, 10 (např. RR: 0,480/0,418/0,435/0,410 = DeepLOB 48,00/41,80/43,50/41,00; SLFN štítek 1: 0,643/0,512/0,366/0,327 = 64,30/51,20/36,60/32,70). Takže **„$k=1$“ ve FI-2010 je 10 surových událostí, „$k=10$“ je 100 událostí**; DeepLOB horizonty $k=10,20,50$ a $100$ jsou ve FI-2010 štítky $1,2,5,10$. LOBCAST pak používá $k\in\{1,2,3,5,10\}$ ve stejné FI-2010 jednotce (sek. 4.1). Čas 10 událostí v ms až minutách se mění s akcií a dnem: **horizont v událostech není horizont v čase** (viz Briola, sekce 6).
3. **Nevyváženost tříd závisí na horizontu.** LOBCAST (sek. 4.1): $k=1$: nahoru 18 %, beze změny 63 %, dolů 19 %; $k=5$: 32/35/33; $k=10$: 37/25/38. U $k=1$ dává trivialní „vždy beze změny“ přesnost cca 63 %: Ntakaris Tab. 6, štítek 1, má přesnost RR 0,637 při F1 0,268; Tab. 7 SLFN 0,643 při F1 0,327, tedy **vysoká přesnost, ale F1 blízko 1/3**. Proto autoři soustředí na F1. Ale prahy závisí na horizontu, takže **F1 napříč horizonty není srovnatelné** (úloha se mění z „zachytit vzácný pohyb“ na „rozlišit nahoru/dolů“).
4. **Normalizace.** Ntakaris Tab. 6–9 (štítek 5): SLFN F1 33 % (surová data) vs. 46 % (z-score), 43 % (min–max), 43 % (desetinná) → „normalizace zlepšila F1 o téměř 10 p. b.“; lineární RR beze změny (40/43/42/40 %). Text rov. (5) neříká, **z čeho** se průměr a odchylka počítají (z jednoho vzorku? z celého období? z tréninkového dne?). Pokud z celého období včetně testu, je to únik informace. Z textu nelze rozhodnout, **[Z PAMĚTI – ověřit]** v původním kódu autorů/datasetu. DeepLOB používá pro vlastní data 5denní klouzavé okno (sek. III-B) a mimo FI-2010 tak přechází z „statické“ normalizace na „dynamickou“.
5. **Překryv oken a únik.** Reprezentace vzniká po blocích 10 událostí a štítek $k$ používá až $10k$ budoucích událostí; sousední vzorky tedy sdílejí většinu vstupu (DeepLOB: okno 100 stavů) i štítku. Ve FI-2010 je dělení po dnech, takže únik uvnitř dne mezi trénink/test se nekoná, ale **hranice dne** (štítek posledních vzorků dne ukazuje na budoucí vzorky, které už mohou ležet v dalším dni) není v protokolu ošetřena (ODHAD; v textu Ntakarise ani DeepLOB jsem purge/embargo nenašel). Pravidlo z kap. 09, sekce 6: purge + embargo $\ge$ délka štítku i okna.
6. **Žádná cena, žádné náklady.** Data jsou normalizovaná, takže z nich **nejde spočítat P&L** (LOBCAST: „data nelze zpětně dohledat“, sek. 3). Jakákoli „obchodní“ simulace na FI-2010 je proto nemožná; DeepLOB musel přejít na LSE.
7. **Neshoda v počtu.** Abstrakt „≈ 4 000 000 vzorků“ vs. 394 337 reprezentací v textu jsou dvě různé veličiny (události vs. bloky po 10), ale abstrakt je označuje jako „time series samples“. Čtenář, který bere 4 mil. jako počet vzorků pro učení, se mýlí o řád.

---

## 4. Multi-horizon OFI (Kolm, Turiel, Westray, Mathematical Finance 33(4), 2023, 1044–1081; SSRN 3900141)
**Hloubka:** **jen bibliografický záznam a abstrakt z výsledků vyhledávání**; PDF jsem nemohl stáhnout (SSRN blokován v relaci). Všechna čísla a rovnice níže, mimo první větu, jsou **[Z PAMĚTI – ověřit]**.
- Z abstraktu (EconPapers/SSRN): předpovídají se vysokofrekvenční výnosy na více horizontech pro **115 akcií NASDAQ** s nejpodrobnějšími daty knihy; hlavní zjištění: jednoduché „běžné“ sítě na **stacionárních** vstupech odvozených z knihy dosáhnou silné predikce a **modely trénované na toku příkazů (OFI) mají obecně lepší výsledky než ty trénované přímo na surové knize**.
- **[Z PAMĚTI – ověřit]** Vstupem je vícevrstvý OFI (rozšíření Cont–Kukanov–Stoikov 2014 podle Xu–Gould–Howison 2019), tj. pro úroveň $m$ rozdíl příspěvků změn fronty bid a ask; vzorec úrovně 1 máme v `../karticky/cont-2014.md`:
$e_n=\mathbf 1\{P^B_n\ge P^B_{n-1}\}q^B_n-\mathbf 1\{P^B_n\le P^B_{n-1}\}q^B_{n-1}-\mathbf 1\{P^A_n\le P^A_{n-1}\}q^A_n+\mathbf 1\{P^A_n\ge P^A_{n-1}\}q^A_{n-1}$, $\mathrm{OFI}=\sum e_n$ (z kartičky; zdroj jsem znovu nečetl).
- **[Z PAMĚTI – ověřit]** Horizonty v řádu desítek až stovek událostí, regrese výnosu i klasifikace, srovnání MLP/LSTM/CNN-LSTM na OFI vs. surová kniha; výnos je předpovídán na horizontech sdílených napříč akciemi.

**Co z toho plyne pro validaci (úvaha, ne zdroj):**
- **Stacionarita vstupu** je v rozporu s Sirignano–Cont (sek. 1): ti nenašli užitek z normalizace/ transformace vstupu, KTW tvrdí opak, pokud je vstup tok (rozdíly), ne hladina (ceny/objemy). Rozpor není vyřešen: Sirignano–Cont dávají síti 3×LSTM a miliardy vzorků; Zhang a Briola používají 5denní z-score. Kdo má málo dat (naše situace), nemá důvod věřit, že síť „najde svou normalizaci“.
- Pro reprodukovatelnost: KTW má 115 akcií a více období, tedy **širší test než FI-2010**; ale nevím, zda mají purge/embargo a zda zahrnuli náklady. **Neověřeno.**

---

## 5. LOBCAST: robustnost a zobecnění 15 modelů (Prata a kol., arXiv 2308.01915, 2023/24; preprint „under review“ v arXiv verzi)
**Design:** 15 modelů (MLP, LSTM, CNN1, CNN2, CNN-LSTM, DeepLOB, CTABL, BINCTABL, DAIN, TransLOB, DeepLOBATT, DLA, AxialLOB, TLONBoF, ATNBoF) + 2 ensembly; 5 seedů; horizonty $K=\{1,2,3,5,10\}$; metrika F1 (průměr přes horizonty a seedy).
- **Štítek (rov. 1, 2):** $a_+(k,t)=\frac1k\sum_{i=1}^{k}m(t+i)$; třída nahoru $a_+>m(t)(1+\theta)$, dolů $a_+<m(t)(1-\theta)$, jinak stabilní.
- **FI-2010 (robustnost):** poměr 7 dnů trénink+validace (80/20) a 3 dny test (= Setup 2 podle DeepLOB).
- **LOB-2021 / LOB-2022 (zobecnění):** 6 akcií NASDAQ (SOFI, NFLX, CSCO, WING, SHLS, LSTR) vybraných shlukováním t-SNE z 630 akcií; 1.–15. 7. 2021 a 1.–15. 2. 2022 (10 dní každé), vzorek každých 10 událostí, dělení **6-2-2 dnů** (test jen **13.–15. 7. 2021**), z-score; $\theta$ nastaven tak, aby byly třídy vyrovnané při $k=5$ na FI-2010 (sek. „Labelling“: $\theta$ „slouží vyvážení, ne ekonomické interpretaci“).
- **Skóre robustnosti / zobecnění:** $100-(|A|+S)$, kde $A$ je průměrný rozdíl F1 (uváděné $-$ naměřené) a $S$ směrodatná odchylka těchto rozdílů přes horizonty a seedy (sek. 4.4).

**Tab. 2 (F1 %, tvrzené / FI-2010 LOBCAST / LOB-2021 / LOB-2022):**

| Model | tvrzeno | FI-2010 | LOB-2021 | LOB-2022 |
|---|---|---|---|---|
| BINCTABL | 80,1 ± 6,9 | 82,6 ± 7,0 | 61,2 ± 2,7 | 59,2 ± 3,3 |
| DEEPLOB | 78,9 ± 4,4 | 71,4 ± 5,3 | 59,5 ± 3,0 | 59,5 ± 2,9 |
| CTABL | 74,3 ± 5,2 | 69,6 ± 4,3 | 59,7 ± 2,7 | 58,1 ± 3,3 |
| TRANSLOB | 87,3 ± 4,0 | 59,4 ± 2,6 | 57,7 ± 2,9 | 50,4 ± 6,1 |
| LSTM | 63,4 ± 2,1 | 63,4 ± 3,6 | 56,9 ± 4,1 | 56,1 ± 2,8 |
| MLP | 51,8 ± 3,2 | 48,0 ± 2,6 | 55,5 ± 3,9 | 53,1 ± 2,5 |

**Zjištění autorů (číslování podle textu):** (1) velká mezera mezi tvrzeným a naměřeným, v LOB-2021/22 značná; (2) modely jsou velmi citlivé na hyperparametry, **zhruba polovina běhů při hledání hyperparametrů divergovala** (F1 $\le$ 33 %); (3) pořadí se při reprodukci výrazně mění; (4) nejlepší modely nemají nejlepší zobecnění; (5) z šesti nejlepších pět používá pozornost. Celkově: F1 na nových datech jen **48–61 %** (sek. 5), „SOTA modely jsou neověřitelné a nezobecnitelné“.
**Obchodní simulace (SUP, „Profit Analysis“):** testovací dny 13.–15. 7. 2021; 10 událostí = jedna svíčka OHLC (Backtesting.py); **1 akcie na obchod, kapitál 10 000 USD, žádné poplatky, plnění na dalším openu, mid-cena**; signál „nahoru“ = nákup, „dolů“ při držené pozici = prodej (pouze long), „stabilní“ = nic. Výsledek: zisk **jen u LSTR a NFLX**, tedy akcií s nejvyššími kladnými denními výnosy; u SOFI a SHLS (nejvíce záporných) většina modelů ve ztrátě. Autoři: „ziskovost není zaručena“.

**Moje kontroly nad rámec autorů:**
- Pořadí v FI-2010 / LOB-2021 / LOB-2022 podle Tab. 2: šest nejlepších na FI-2010 (BINCTABL, DLA, AxialLOB, DeepLOB, CTABL, DeepLOBATT) je stejná šestice i na LOB-2021, ale na **LOB-2022 vypadne DLA** (pořadí 8, nahradí ho CNN1 na 6.). Tvrzení „nejlepších šest zůstává“ (sek. 4.4, bod 3) platí tedy jen pro LOB-2021.
- Zisk strategie **koreluje s driftem akcie** (autoři sami: nejsilnější korelace se zisky u denních výnosů akcie, slabší s volatilitou). Long-only strategie s malým obratem na rostoucí akcii vydělá i s náhodným signálem; **bez kontrolní strategie „kup a drž“ není z P&L nic poznat** (ODHAD; autoři ji neuvádějí).
- Reprodukce „F1 tvrzené“ pro DeepLOB 78,9 ± 4,4 je shodou čísel **průměr F1 z Tab. II (Setup 2) přes $k=10,20,50$**: $(83{,}40+72{,}82+80{,}35)/3=78{,}86$, směrodatná odchylka $\approx4{,}45$ (výpočet jsem provedl ručně). Takže LOBCAST mění tvrzení z původní studie na jednotný průměr a porovnává s vlastním průměrem přes $K=\{1,2,3,5,10\}$, jehož jednotka je 10 událostí (sekce 3, bod 2), **ne tytéž horizonty**.
- Číselný detail: text sek. 5 píše, že BINCTABL klesne „o přibližně 19,6 % F1“; z Tab. 2 mi vychází rozdíl tvrzeno–LOB-2021 $80{,}1-61{,}2=18{,}9$ a tvrzeno–LOB-2022 $80{,}1-59{,}2=20{,}9$, průměr 19,9. Rozdíl 0,3 p. b. je v rámci zaokrouhlení nebo jiné definice; nelze rozhodnout.

---

## 6. Přesnost není použitelnost: Briola, Bartolucci, Aste (arXiv 2403.09267, „Deep Limit Order Book Forecasting“, 2024)
**Data a protokol (sek. 3–5):** 15 akcií NASDAQ (LOBSTER), 2017–2019, 10 úrovní. Za rok: **45 po sobě jdoucích dní trénink, 5 dní validace (nesouvislé, náhodně vybrané z téhož období jako trénink), 10 po sobě jdoucích dní test**. Normalizace: **5denní klouzavé z-score po rysech** (autoři: odlišné od většiny literatury, která standardizuje celý trénink najednou; brání úniku dat a lépe snáší nestacionaritu). Model: DeepLOB, dávka 32, vstup $100\times40$.
- **Štítek (rov. 2):** pohyb mid-ceny za $\Delta\tau$ aktualizací knihy: $\le-\theta\to-1$, $|{\cdot}|<\theta\to0$, $\ge+\theta\to+1$, kde **$\theta$ je velikost ticku**, horizonty $H_{\Delta\tau}\in\{10,50,100\}$ **jen v počtu aktualizací, nikdy ve fyzickém čase**; použit prostý rozdíl mid-cen (ne log-výnos), aby se zachovala stacionarita a kontrola nad velikostí pohybu.
- **Vyvažování:** trénink: z každého dne náhodně 5 000 vzorků na třídu (nebo tolik, kolik má nejmenší třída, je-li menší než 5 000); validace a test jsou **přirozeně nevyvážené**.
- **Tickové skupiny:** průměrný spread $\langle\sigma\rangle$: malý tick $\langle\sigma\rangle\gtrsim3\theta$, velký tick $\langle\sigma\rangle\lesssim1{,}5\theta$, střední mezi (6 / 3 / 6 akcií: CHTR, GOOG, GS, IBM, MCD, NVDA; AAPL, ABBV, PM; BAC, CSCO, KO, ORCL, PFE, VZ).

**Horizont v čase (Tab. 7, pravděpodobnost, že $\Delta\tau$ událostí proběhne v daném čase):** $H10$ za < 1 s: GOOG 0,76, CHTR 0,46, GS 0,51, IBM 0,57, **MCD 0,00** (u MCD trvá 10 aktualizací vždy $\ge10$ s: 1,00). $H100$: u CHTR 0,81 případů trvá $\ge10$ s, u GOOG jen 0,30. Takže „stejný $H$“ znamená 100× různou fyzickou latenci mezi akciemi (sekce 3, bod 2).

**Nová metrika (rov. 3).** Transakce = otevřená a později uzavřená pozice (ze sekvence předpovědí/ cílů). $PT$ = počet potenciálních transakcí v cílech, $TT$ = počet provedených transakcí z předpovědí, $CT$ = počet provedených transakcí, které odpovídají cílům (průnik množin):
$$p_T=\frac{CT}{PT+TT-CT}.$$
(Jaccardův index.) Příklady v Obr. 11: sekvence s MCC 0,59, F1 0,64 má $p_T=0{,}00$ ($PT=3,TT=1,CT=0$); druhá s MCC 0,11, F1 0,29 má $p_T=1{,}00$ ($3/3/3$). Autoři tím dokládají, že klasické metriky nepostihnou **chronologické umístění** chyb: rozhoduje, zda je u každého pohybu aspoň jedna správná předpověď a žádné předčasné uzavření.

**Výsledky (Tab. 8, první polovina dat; práh pravděpodobnosti 0,3 = žádný práh, pak 0,5 / 0,7 / 0,9):**
- Malý tick, $H10$, bez prahu: $p_T$ pouze 0,06 (CHTR), 0,04 (GOOG), 0,08 (GS), 0,14 (IBM), 0,10 (MCD); MCC 0,08–0,20, F1 0,30–0,46.
- Velký tick, $H50$, bez prahu: BAC $p_T=0{,}11$, MCC 0,43, F1 0,61; KO 0,16 / 0,33 / 0,54; ORCL 0,16 / 0,34 / 0,55; PFE 0,15 / 0,38 / 0,57.
- Zvýšení prahu zvyšuje MCC a F1 (např. BAC H50 při 0,9: MCC 0,69, F1 0,76), ale **$p_T$ klesá k nule** (0,02): vyfiltrováním předpovědí se rozbije sekvence otevření a zavření pozice.
- Velké tickové akcie mají F1 nad 0,45 bez prahu a nad 0,7 s prahy, přesnost přes 0,7 až 0,9 (App. C), ale „dosažení vysokých skóre na tradičních metrikách ještě neznamená akční signál“ (sek. 7.1).
- Závěr autorů: výkon závisí na velikosti ticku; užitek signálu závisí na nízkolatenční infrastruktuře (část 6, Tab. 7).

**Přezkum:**
- Autoři **nepočítají P&L** a odmítají ho jako závislý na nerealistických předpokladech; $p_T$ je proto horní mez použitelnosti, **ne** odhad zisku (nemá poplatky ani spread). Měří jen kvalitu signálu; exekuce (fronta, latence) je zvlášť (kap. 07, 08).
- $p_T$ se počítá jen z první poloviny dat (výpočetní náročnost; popisek Tab. 8).
- Validace je z **náhodných dnů uvnitř tréninkového období**, tedy neochraňuje proti přizpůsobení režimu tréninku (ODHAD). Hyperparametry a výběr epochy se ladí na dnech, které leží uprostřed tréninkového období; pro čistý OOS je tu jen 10 dní testu na rok, v každém ze tří let jiný model (z přečteného textu není jasné, zda je jeden model pro všechny roky).

---

## 7. Převod přesnosti na P&L po nákladech (moje odvození; žádný zdroj)
Zdroje výše **nikde nedávají P&L po nákladech** (DeepLOB: mid bez poplatků; LOBCAST: bez poplatků, plnění na mid; Briola: jen $p_T$; Sirignano–Cont: jen směr). Proto jen elementární rámec, označeno ODHAD.

Nechť $p$ je pravděpodobnost správného směru u obchodu, $\Delta$ střední absolutní velikost pohybu mid-ceny za držení (v cenových jednotkách), $c$ celkové náklady okružního obchodu (spread + poplatek + dopad, v cenových jednotkách). Při symetrických pohybech
$$E[\text{P\&L}]=(2p-1)\Delta-c,\qquad p^*=\frac12\Big(1+\frac{c}{\Delta}\Big).$$
Příklad (ilustrace, ne měření): pohyb o 1 tick, $\Delta=\theta$; agresivní vstup i výstup přes spread $\theta$ stojí $c\ge\theta$ → $p^*\ge1$, **nemožné při jakékoli přesnosti**. Pasivní vstup a agresivní výstup dávají mid-mid ($c\approx0$) jen bez nepříznivého výběru plnění. Přesnost 70 % na 3 třídách může znamenat, že v 63 % případů je správná odpověď „beze změny“ (sekce 3, bod 3), kdy se neobchoduje a $\Delta=0$.
Kroky, které zdroje **nedělají a my bychom museli**: (i) obchodovat jen když $p(\text{nahoru})-p(\text{dolů})$ překročí práh závislý na nákladech (Briola ukazuje, že filtrování ničí sekvenci pozic: $p_T\to0$); (ii) kapitálová náročnost a obrat (denně stovky tisíc událostí); (iii) kontrola proti kupuj-a-drž (LOBCAST: zisk = drift); (iv) kontrola vícenásobného testování (kap. 09, DSR) s $N$ = počet architektur × horizontů × akcií × prahů; (v) test na datech, kde se model neladil (LOBCAST: LOB-2022 je jiné období, ale **stejné** akcie a metodika).

---

## Nesrovnalosti a chyby ve zdrojích
1. **FI-2010: abstrakt vs. text.** „≈ 4 000 000 time series samples“ vs. 394 337 reprezentací (Ntakaris). Jsou to události vs. bloky po 10 (sekce 3, bod 7).
2. **FI-2010: horizont.** Ntakaris „následujících 1, 2, 3, 5, 10 událostí“, ale jednotka je blok 10 událostí; čísla DeepLOB ($k=10,50,100$) se shodují s Ntakarisovými štítky $1,5,10$ (ověřeno číselnou shodou řádků RR a SLFN). DeepLOB tak označuje stejné horizonty v událostech, které Ntakaris v blocích.
3. **DeepLOB rov. (2):** $m_-$ má $k+1$ členů dělených $k$ (formální překlep, sekce 2).
4. **DeepLOB vs. LOBCAST:** „tvrzená“ F1 78,9 ± 4,4 v LOBCAST je průměr F1 přes $k=10,20,50$ ze Setup 2 (mnou přepočteno 78,86 ± 4,45), nikoli výsledek Setup 1; rozdíl 83,4 / 72,8 / 80,35 vs. 77,66 / 74,96 / 76,58 ukazuje, že volba protokolu mění „tvrzenou“ hodnotu o několik p. b. Porovnání s vlastním výsledkem LOBCASTu (71,4) tedy záleží na tom, co se za „tvrzené“ bere.
5. **LOBCAST sek. 4.4 bod 3** (nejlepších šest zůstává) neplatí pro LOB-2022 (DLA vypadne; sekce 5).
6. **LOBCAST „19,6 %“** vs. můj přepočet 18,9–20,9 (průměr 19,9); nerozhodnuto.
7. **Sirignano–Cont:** v sekci 3.2 text odkazuje na „Figure 10“ pro 500 nových akcií, ale popisek pod tabulkou 1 označuje stejný graf jako Figure 9 (a Figure 10 je až v sekci 3.3 pro oba časové testy). Číslování obrázků v textu je posunuté o jedna (kosmetické).
8. **Briola:** Tab. 8 je počítána jen z 50 % dat, tedy $p_T$ nelze přímo srovnat s MCC z celého testu (Obr. 9 v textu).
9. **Rozpor názorů:** Sirignano–Cont (normalizace nepomáhá, použít všechna data, model je stacionární po 18 měsíců) vs. Zhang a Briola (5denní klouzavá normalizace, „nestacionární prostředí“) vs. KTW **[Z PAMĚTI – ověřit]** (stacionární vstupy zásadní). Žádná z prací nedělá pokus, který by rozhodl: každá používá jiný model, jiná data a jiný štítek.

## Syntéza
1. Publikované přesnosti nejsou srovnatelné: **horizont (události/bloky/čas), práh štítku a rozdělení tříd** se mezi studiemi mění a mění i obtížnost úlohy.
2. FI-2010 je 10 dní, 5 akcií, normalizovaný, bez cen: dobrý na rychlé porovnání architektur, **nepoužitelný** k závěrům o zisku. Výsledky z něj se na novějších datech zhoršují o 7 p. b. (DeepLOB) až 20 p. b. (TransLOB, BINCTABL) (LOBCAST).
3. Univerzální a stacionární příznaky jsou nejsilnější empirický argument pro sdružení dat (Sirignano–Cont), ale (a) měří jen směr příští změny, (b) bez nákladů, (c) v jednom režimu 2014–2017.
4. Reprodukce je křehká: polovina běhů při ladění diverguje; pořadí modelů se mění; seedy mění F1 o jednotky p. b. (směrodatné odchylky 2–7 p. b. v Tab. 2).
5. F1 a přesnost ukrývají nevyváženost; MCC/F1 nad 0,5 může mít $p_T\approx0$ (Briola): důležité je **umístění chyb v čase**.
6. Zisk simulace v LOBCAST sleduje drift akcie, ne kvalitu signálu; bez kontroly kupuj-a-drž a bez nákladů je nepoužitelný.
7. Rozumné pravidlo validace (z kap. 09): purge + embargo $\ge$ okno + horizont, normalizace jen z minulosti, test v pozdějším režimu, počet zkoušených architektur započítat do DSR. Literatura to dělá jen částečně (Briola: klouzavá normalizace; purge/embargo jsem v přečtených studiích nenašel).

## Implikace pro náš projekt (BTC/ETH perp, denní horizont, prop firma, malé objemy)
- Nic z této větve nelze přenést přímo: všechny studie mají horizont sekundy až minuty, akcie, nulové poplatky. **Jediný přenositelný poznatek je metodický:** nevěřit hlášeným přesnostem bez (a) purge/embargo, (b) kontroly kupuj-a-drž, (c) nákladů, (d) testu na pozdějším období.
- Při našich objemech (~$10^{-6}$ denního objemu) nás nezajímá dopad, ale **spread a poplatky perpetuálních kontraktů**; $p^*=\tfrac12(1+c/\Delta)$ platí i pro denní horizont, kde $\Delta\gg c$, takže přesnost nad 50 % stačí; ale to je způsob, jak signál **na dennímu horizontu** hodnotit, ne důkaz, že LOB-signál tam je (ODHAD; nic netestováno).
- Univerzálnost (sdružit BTC a ETH, případně další páry) je levná hypotéza k prověření až později, s pozorností na společný tržní faktor.

## Prostudované zdroje
| Zdroj | URL | hloubka čtení |
|---|---|---|
| Sirignano, Cont (2018/19): Universal features of price formation in financial markets: perspectives from Deep Learning (Quantitative Finance 2019) | https://arxiv.org/abs/1803.06917 | celý text kromě literatury, doslova (`pdftotext`) |
| Zhang, Zohren, Roberts (2019): DeepLOB, IEEE Trans. Signal Processing | https://arxiv.org/abs/1808.03668 | sek. III (data, normalizace, štítky), V (Tab. I–IV, simulace, závěr); architektura (IV) jen přelétnuta |
| Ntakaris, Magris, Kanniainen, Gabbouj, Iosifidis (2018): Benchmark dataset for mid-price forecasting of LOB data (J. Forecasting) | https://arxiv.org/abs/1705.03233 | abstrakt, sek. 3.3–3.4 (protokol, rov. 5, 6, 8), sek. 6 (Tab. 6–9) |
| Prata, Masi, Berti, Arrigoni, Coletta, Cannistraci, Vyetrenko, Velardi, Bartolini (2023/24): LOB-based deep learning models for stock price trend prediction: a benchmark study | https://arxiv.org/abs/2308.01915 | sek. 1, 4 (protokol, Tab. 2, závěry), 5 (diskuse), SUP (profit analysis, stock selection); ostatní SUP nečteno |
| Briola, Bartolucci, Aste (2024): Deep Limit Order Book Forecasting: a microstructural guide | https://arxiv.org/abs/2403.09267 | abstrakt, sek. 3–5 (data, štítky, vzorkování), 6 (jen úvod a Tab. 7), 7 (metriky pT, Tab. 8), závěr; příloha jen zběžně |
| Kolm, Turiel, Westray (2023): Deep order flow imbalance: Extracting alpha at multiple horizons from the limit order book, Mathematical Finance 33(4):1044–1081 | https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3900141 (v relaci nedostupné) | **jen bibliografický záznam a abstrakt z výsledků vyhledávání**; text nečten |
| Cont, Kukanov, Stoikov (2014) (jen vzorec OFI přes kartičku) | `../karticky/cont-2014.md` | jen kartička |

ArXiv ID jsem ověřil přímo (stažení a titul): 1803.06917, 1808.03668, 1705.03233, 2308.01915, 2403.09267 odpovídají názvům výše. Pro KTW arXiv verzi jsem nenašel; existuje SSRN 3900141.

## Otevřené otázky → další cyklus
1. **Kolm, Turiel, Westray (2023)**: přečíst celé PDF (žádat povolení hostu SSRN): přesný vícevrstvý OFI, horizonty, zda mají purge/embargo, jaký spread a poplatky a zda dokládají P&L.
2. **Lucchese, Pakkanen, Veraart (2024)**, „The short-term predictability of returns in order book markets: a deep learning perspective“ (Int. J. Forecasting, arXiv 2211.13777 **[Z PAMĚTI – ověřit ID]**): Briola z ní přebírá rolling z-score a štítky; ověřit, zda sama řeší únik a stabilitu v čase.
3. **Cont, Cucuringu, Zhang (2023)**, „Cross-impact of order flow imbalance in equity markets“ (Quantitative Finance, arXiv 2112.13213 **[Z PAMĚTI – ověřit ID]**): zda vícero-asset OFI vysvětlí „univerzálnost“ Sirignano–Cont.
4. **Otázka metodiky:** kdo ze studií prakticky používá purge/embargo (López de Prado) na LOB? Hledat „purged cross-validation limit order book“ (zatím žádná studie nenalezena).
5. **Krypto-LOB ML s náklady**: Fang a kol. (2020) je v kartičce v2B; prověřit, zda existuje reprodukce na BTC/ETH perp s poplatky a financováním.
6. Prověřit skutečnou normalizaci FI-2010 (kód autorů, Kanniainen) a zda se z-score počítá přes celý dataset včetně testu.

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/Kniha příkazů|Kniha příkazů]] · [[Mapa/Pojmy/Order flow|Order flow]] · [[Mapa/Pojmy/Strojové učení|Strojové učení]]
- **Vedlejší kapitoly:** [[knihovna/kvant/18-signaly-naklady|18 Signály, náklady a rychlost obchodování]] · [[knihovna/kvant/20-rl-exekuce-mm|20 RL pro exekuci a market making: kritický pohled]] · [[knihovna/kvant/README|Kvantová znalostní báze („mozek“ – mikrostruktura, HFT,…]]
- **Zmiňuje:** [[knihovna/kvant/09-statistika-preuceni|09 Statistika backtestů a přeučení]] · [[knihovna/kvant/01-lob-tvorba-ceny|01 Anatomie LOB a mechanismy tvorby ceny]] · [[knihovna/karticky/v2B-lob-ml|Vlna 2 – B: Kniha objednávek a ML (5 studií)]] · [[knihovna/karticky/cont-2014|Cont, Kukanov, Stoikov (2014) – The Price Impact of Order Book Events]]
- **Zmiňuje ji:** [[knihovna/kvant/README|Kvantová znalostní báze („mozek“ – mikrostruktura, HFT,…]]
<!-- /souvisi -->
