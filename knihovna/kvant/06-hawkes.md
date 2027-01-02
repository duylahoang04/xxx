---
kapitola: 06
tema: Hawkesovy procesy v toku příkazů – větvící poměr, endogenita, kritičnost, limit k hrubé volatilitě
cyklus: 2
datum: 2026-12-17
overeno: cyklus 4 (2026-12-17)
navazuje_na: 01 anatomie LOB; karta karticky/v2L-hawkes-likvidace.md
dalsi: –
---

# 06 Hawkesovy procesy v toku příkazů

> Pravidlo poctivosti: rovnice a čísla jsou z textů, které jsem skutečně četl (přes WebFetch, který vrací
> výtah z celého PDF, ne doslovný přepis; u každého zdroje je hloubka uvedena v tabulce na konci). Co jsem odvodil
> sám, je označeno **[ODVOZENO]** (a lze to ověřit v pár řádcích). Co znám jen z paměti: **[Z PAMĚTI – ověřit]**.
> Velikosti čísel z obrázků zdrojů (ne z textu) nejsou uvedena.

## 0. Jaký problém řešíme
Události v toku příkazů (obchody, změny mid-price, zrušení) **nepřicházejí jako Poissonův proces**: shlukují se.
Dvě vysvětlení: (a) shluky vyrábí **vnější** zprávy (exogenní), (b) příkazy samy vyvolávají další příkazy
(algoritmy reagují na algoritmy, štěpení objednávek, stop-lossy) – **endogenní** dynamika. Hawkesův proces je
nejjednodušší model, který tyto dvě složky odděluje jedním číslem, **větvícím poměrem** $n$.
Otázky kapitoly:
1. Co přesně $n$ znamená a odkud se bere vztah „$n$ = podíl endogenních událostí“.
2. Jak se $n$ odhaduje a **jak moc výsledek závisí na volbě jádra a na datech** (zde je spor autorů).
3. Je trh „kriticky“ blízko $n=1$ (Hardiman–Bercot–Bouchaud), nebo $n\approx0{,}7$–$0{,}8$ (Filimonov–Sornette)?
4. Proč $n\to1$ vede k limitu, který připomíná Hestonův / hrubý volatilitní model (Jaisson–Rosenbaum).

---

## 1. Definice a základní vlastnosti

### 1.1 Jednorozměrný model
Čítací proces $N(t)$ s podmíněnou intenzitou
$$\lambda(t)=\mu+\int_{-\infty}^{t}\varphi(t-s)\,dN(s)=\mu+\sum_{t_i<t}\varphi(t-t_i).$$
- $\mu>0$ … základní (exogenní) intenzita, $[1/\text{s}]$.
- $\varphi(\tau)\ge0$, $\tau>0$ … jádro (kernel): o kolik se intenzita zvýší $\tau$ po události. Kauzální a $L^1$-integrovatelné.
- **Větvící poměr** $n=\|\varphi\|_1=\int_0^\infty\varphi(\tau)\,d\tau$ (v Bacry a kol. 2015 značeno $\|\Phi\|$; v mnohorozměrném
  případě spektrální poloměr matice $\|\varphi^{ij}\|_1$). Čteno v: Bacry–Mastromatteo–Muzy (BMM) 2015 §2; Hardiman a kol. (HBB) 2013.
- Mnohorozměrná verze (BMM 2015): $\lambda^i_t=\mu^i+\sum_{j=1}^D\int_{-\infty}^t\varphi^{ij}(t-t')\,dN^j_{t'}$.
  Stabilita $\|\Phi\|<1$.

### 1.2 Režimy (BMM 2015, HBB 2013)
$n<1$ stacionární (podkritický); $n=1$ kritický („kvazi-stacionární“); $n>1$ explozivní.
Střední intenzita pro $n<1$: $\Lambda=\mu/(1-n)$ (HBB 2013, doslova).

### 1.3 Shluková (větvící) interpretace a proč $n$ = podíl endogenních událostí **[ODVOZENO]**
Každá „imigrační“ událost (z Poissonova procesu o intenzitě $\mu$) má potomky; počet přímých potomků jedné události je
Poisson se střední hodnotou $n$ a časy potomků mají hustotu $\varphi(\tau)/n$. Potomci mají potomky nezávisle (Galton–Watson).
Pro $n<1$:
- střední velikost celého shluku (včetně předka) $=\sum_{k\ge0}n^k=\dfrac1{1-n}$,
- rychlost událostí $\Lambda=\mu\cdot\dfrac1{1-n}$ (shoduje se s HBB),
- podíl imigrantů mezi všemi událostmi $=\mu/\Lambda=1-n$, tedy **podíl endogenních (potomků) $=n$**.
Tento výsledek stojí i v Filimonov–Sornette (FS) 2012: „v podkritickém případě se $n$ rovná podílu endogenních událostí“ (čteno).
Interpretační varování: „endogenní“ je zde **pojem modelu** (událost, kterou vyvolala jiná událost téhož procesu), ne kauzální
důkaz; vnější zprávy, které samy shlukují, se v čistě jednorozměrném modelu mohou zaměnit za endogenní vazbu (viz §5).

### 1.4 Jádra
| Jádro | Tvar | $n$ | Podmínka | Zdroj |
|---|---|---|---|---|
| Exponenciální | $\varphi(t)=\alpha e^{-\beta t}$ (FS 2012, HBB), nebo $\alpha\beta e^{-\beta t}$ (BMM) | $\alpha/\beta$ resp. $\alpha$ | $n<1$ | FS 2012, HBB 2013, BMM 2015 |
| Mocninné (BMM) | $\varphi(t)=\dfrac{\alpha\beta}{(1+\beta t)^{1+\gamma}}$ | $\alpha/\gamma$ | $\alpha<\gamma$, $\Lambda=\mu\,\dfrac{\gamma}{\gamma-\alpha}$ | BMM 2015 |
| Mocninné s ořezem (HBB) | $\varphi(\tau)=\Theta(\tau-\tau_0)\,\phi_0\,\tau_0^{\varepsilon}\,\tau^{-(1+\varepsilon)}$ | $\phi_0/\varepsilon$ | $\varepsilon>0$ | HBB 2013 |

Kontrola $n$ pro mocninná jádra **[ODVOZENO]**: $\int_{\tau_0}^\infty\phi_0\tau_0^\varepsilon\tau^{-1-\varepsilon}d\tau=\phi_0/\varepsilon$ ✓;
$\int_0^\infty\frac{\alpha\beta}{(1+\beta t)^{1+\gamma}}dt=\alpha/\gamma$ ✓.
**Markovovost exponenciálního jádra:** $d\lambda_t=-\beta(\lambda_t-\mu)\,dt+\alpha\beta\,dN_t$ (BMM 2015 píše
$d\lambda_t=-\beta\lambda_t dt+\alpha\beta\,dN_t$ pro variantu bez $\mu$, tj. s přeškálováním; přesné znění viz §Nesrovnalosti). Proto je věrohodnost
spočitatelná lineárním průchodem dat.
Mocninné jádro se v HBB a v Mark–Sila–Weber (2022) **aproximuje součtem exponenciál** se škálami $\xi_i=\tau_0m^i$
(HBB: $m=5$, $M=15$; Mark a kol.: $m=2$, $M=10$).

**Co mocninné jádro znamená:** čítací proces má dlouhou paměť, Hurstův exponent počtů $H=\tfrac12+\varepsilon$ (HBB, DFA).
Pro $\gamma\in(0,\tfrac12)$ (BMM, Jaisson 2015 cit.) je blízkokritické chování netriviální; pro exponent chvostu $1+\gamma<2$ (tj. $\gamma<1$) BMM zdůrazňují, že jsou mimo
předpoklady Jaisson–Rosenbaum (viz §4) **[OPRAVENO cyklus 4: bylo „$\gamma<2$“; originál BMM 2015, §2.3.6, str. 18: „do not allow for φ to have a power-law decay with an exponent strictly smaller than 2“, tj. exponent $1+\gamma<2$]**.

---

## 2. Odhad
### 2.1 Maximální věrohodnost (MLE)
$$\ln L(\theta)=\sum_i\ln\lambda(t_i|\theta)-\int_0^T\lambda(t|\theta)\,dt\quad\text{[OVĚŘENO cyklus 4: BMM 2015, rce (70), str. 40; FS 2015, rce (9)]}.$$
Pro exponenciální jádro je to O(N) rekurzí [OVĚŘENO cyklus 4: BMM 2015, App. C.1, str. 40–41; FS 2015 u rce (9): O(N) i pro aproximované mocninné jádro; Ogata 1978 / Ozaki 1979 jen jako citace, **nečteno**].
HBB maximalizují věrohodnost (jejich rov. 14) přes $\theta=\{\mu,n,\varepsilon,\tau_0\}$ v **dvouměsíčních oknech** 1998–2011.
FS 2012: okna 10/20/30 minut, krok 5 minut, uvnitř regulérní obchodní doby; simulační směrodatné chyby: $\mu$ 1,4 %, $n$ 0,6 %, $\beta$ 3,5 %.
Mark a kol.: MLE s 500 počátečními odhady (kvůli lokálním maximům).

### 2.2 Neparametrický odhad / Wiener–Hopf (BMM 2015)
Z kovariancí se jádro získá inverzí vztahu $\hat\Psi=(I-\hat\Phi)^{-1}-I$ (v Laplaceově oblasti) a Wiener–Hopfovy rovnice
$g=\chi+\chi*g$ (čteno ve výtahu; $g$ je podmíněná intenzita/kovariance, $\chi$ jádro-rezolventa; **přesné definice $g,\chi$ jsem nečetl**
 – ověřit v Bacry a kol. 2012, Bacry–Muzy 2016). Použito na Euro-Bund, EuroStoxx a data úrovně I knihy.
Výhoda: nepředpokládá tvar jádra. HBB jej používají jako kontrolu parametrického odhadu (škály kroku $h$: 0,001 s pro 2009, 0,01 s pro 2005/06, 0,1 s pro 1998).

### 2.3 Jednoduchý neparametrický odhad $n$ pro 1-D (BMM 2015)
V extrahovaném textu: $\|\Phi\|\approx 1-\big(V[N_T]/E[N_T]\big)^{1/2}$ **[OVĚŘENO cyklus 4: takto doslova v BMM 2015, rce (64), str. 23 (vizuálně zkontrolováno na obrázku stránky), tedy nejde o chybu výtahu, ale o překlep paperu]**. **Tato podoba je chybná**: pro $n<1$ je $V/E\ge1$, pravá strana by byla záporná.
**[ODVOZENO/ověřit]**: asymptoticky pro velké $T$ je $V[N_T]/E[N_T]\to(1-n)^{-2}$ (standardní výsledek pro Hawkesův proces s $L^1$-jádrem
s konečným druhým momentem; **[OVĚŘENO cyklus 4: z BMM 2015, rce (23) při $z=0$: $\hat c(0)=\Lambda/(1-\|\Phi\|)^2$ a $\hat c(0)\simeq V[N_T]/T$ (text pod rce 64)]**), tedy $n\approx1-\big(E[N_T]/V[N_T]\big)^{1/2}$. Jde o překlep paperu (cyklus 4) – viz Nesrovnalosti.
Praktický význam: odhad bez jádra, ale funguje jen pro velké $T$ a pro stacionární data (jinak sezónnost zvyšuje $V$ a tedy $n$).

---

## 3. Empirika a **spor o hodnotu $n$**

### 3.1 Co kdo naměřil
| Studie | Data | Jádro / metoda | Výsledek $n$ |
|---|---|---|---|
| **FS 2012** (Quantifying reflexivity) | E-mini S&P 500 (CME), 5. 1. 1998 – 29. 8. 2010; 24 309 652 změn mid-price (z 298 586 423 obchodů, 2 431 967 666 záznamů) | exp. jádro, MLE, okna 10–30 min | Q1/1998–Q2/2000 ≈ 0,3; Q3/2000–Q3/2002 0,3→0,6; Q4/2002–Q4/2006 0,6→0,7; od Q1/2007 0,7–0,8 (špičky ≈ 0,9); flash crash 6. 5. 2010: ≈ 0,95 (před tím ≈ 0,72) |
| **HBB 2013** (Critical reflexivity) | E-mini S&P 500, změny mid-price, RTH 09:30–16:15, 1998–2011 | mocninné jádro s ořezem, MLE, dvouměsíční okna, detrendování intradenní sezónnosti; kontrola neparametricky | $n$ kolísá kolem **1** bez trendu; $\varepsilon\approx0{,}15$ (stabilní); $\tau_0$ klesá zhruba exponenciálně (rychlejší obchodování) |
| **BMM 2015** (přehled) | Euro-Bund, 75 dní 2009 (Bacry a kol.) | neparam. | $\|\Phi\|$ velmi blízko 1, mocninný chvost $\gamma\approx0$ |
| BMM 2015 citují Da Fonseca–Zaatour | tržní příkazy | exp. jádro, GMM | $\alpha\ge0{,}9$ (často $\ge0{,}95$), $\beta\in[0{,}02;0{,}1]$ |
| **FS 2015** (Apparent criticality) | syntetika + E-mini | opakuje HBB postup na simulacích | tvrdí, že HBB výsledek $n\approx1$ vzniká metodickými artefakty; jejich $n\approx0{,}7$–$0{,}8$ platí |
| **Mark–Sila–Weber 2022** | BitMEX **XBTUSD**, všechny provedené obchody, 1. 3. – 1. 5. 2019, ms časy; události = změny mid-price způsobené tržními příkazy; střední intenzita 0,08 /s | exp. a mocninné jádro, MLE, 4h okna | **≈ 0,8**, kolem této hodnoty osciluje, „trvale významně pod 1“; $\varepsilon$ obvykle $<0{,}5$ |

Další čísla z citací: komodity (cukr, pšenice, Brent; Filimonov a kol. 2014, citováno v Mark a kol., **nečteno**) $n\approx0{,}4$–$0{,}7$.

### 3.2 Kde je rozpor a proč (shrnutí FS 2015, čteno)
Autoři FS 2015 uvádějí, že odhad $n\approx1$ lze vyrobit ze skutečně podkritických dat těmito způsoby:
- **Odlehlé hodnoty u mocninného jádra:** 1 % outlierů (velikost M=2× max) přidá ≈ 0,28, tj. ze skutečného 0,7 vyjde $\approx0{,}98$; při M=5 stačí 0,17 %. Exponenciální jádro je robustní.
- **Chybná specifikace jádra:** je-li pravdivé jádro Omoriho a fituje se aproximované mocninné, $n$ je nadhodnoceno o ≥ 0,2 (pro $n>0{,}3$); opačně je podhodnoceno o <0,07.
- **Okrajové efekty:** pro malé $\varepsilon\le0{,}2$ je odhad podhodnocen; pro $\varepsilon\ge0{,}5$ a $n=0{,}99$ vychází $\ge0{,}9$.
- **Více lokálních maxim věrohodnosti:** příklad globální $n=0{,}0751$ (S=2,09·10⁵) vs. lokální $n=1{,}1054$ (S=2,85·10⁵).
- **Svazkování časových razítek:** náhodné rozprostření v $\Delta=1$ ms u dat zaokrouhlených na sekundu dává **falešné $n\approx0{,}856$ i pro čistý Poissonův proces** ($n=0$). [OVĚŘENO cyklus 4: FS 2015, Sec. 4.5 / Fig. 12–13; podmínka z originálu: hodnota 0,856 platí pro data seskupená do balíčků po 1 s s průměrně ≈6,8 událostí na balíček a závisí na této velikosti balíčku; stejnou hodnotu dá i Hawkes s $n=0{,}5$.]
- **Nestacionarita / spojování režimů:** spojení $n_1=0{,}5$ a $n_2=0{,}2$ dá odhad $n=1$; rozdíl 40 % v $\mu$ dává ≈ 0,9 při pravdě 0,5; 60 % dává 1. Spojené čisté Poissonovy řady (pravda $n=0$) dávají $\approx1$ za 1998–2012. Intradenní U-sezónnost, vynechání noci a kolísání intenzity z dne na den (faktor 2–5 uvnitř dvouměsíčního okna) $n$ nadhodnocují.
- **Doporučení FS 2015:** testovat kalibraci na syntetice se známým $n$; kontrolovat robustnost vůči $\Delta$; hledat globální maximum; nesdružovat režimy; krátká okna (desítky minut); testy reziduí samy nestačí (mohou nezamítnout špatný model).

### 3.3 Obrana HBB a argument z opačné strany (HBB 2013, čteno)
- Zvýšení $n$ u FS 2012 přisuzují použití **exponenciálního jádra na 30minutových oknech**; simulace kritických dat s mocninným jádrem **reprodukují rostoucí podkritické $n$**. Reálné změny: nikoli $n$, ale **ořez $\tau_0$** (shluky se zkracují).
- Podpora z neparametrického odhadu (BMM 2015 přehled): u Bundu i S&P $n$ blízko 1 a mocninný chvost $\gamma\approx0$.
- BMM 2015 sami uvádějí, že exponenciální jádro **vychyluje $\|\Phi\|$ nahoru** u pomalého mocninného jádra (odkaz na HBB) – ale také že FS popisují další vychýlení od outlierů, okrajů a nestacionarity. Obě strany tedy uznávají metodická rizika vychýlení.

### 3.4 Moje poctivé shrnutí sporu (ODHAD, ne výsledek studie)
Dnes nelze ze čtených zdrojů rozhodnout mezi $n\approx0{,}7$–$0{,}8$ a $n\approx1$. Nesrovnatelnost: jiná jádra, jiná okna (30 min vs. 2 měsíce), jiné zacházení se sezónností. Společné jádro tvrzení: **$n$ je vysoké (≥ 0,7), většina změn mid-price je ve smyslu modelu endogenní, a $n$ je silně závislé na specifikaci**. Číselná hodnota $n$ proto není „fyzikální konstanta“, ale vlastnost páru (data, odhadnout).

---

## 4. Limita nestabilního Hawkesova procesu → Heston a hrubá volatilita
### 4.1 Jaisson & Rosenbaum (2015, Ann. Appl. Probab. 25(2)), čteno: abstrakt, model, věty, omezení
**Model:** $\lambda^T_t=\mu+\int_0^t\varphi^T(t-s)\,dN^T_s$ na $[0,T]$, $T\to\infty$, proces začíná v $t=0$ (není stacionární).
**Předpoklad 1:** $\varphi^T=a_T\varphi$, $a_T<1$, $a_T\to1$; $\int\varphi=1$, $m=\int s\varphi(s)\,ds<\infty$; $\varphi$ diferencovatelná, $\varphi'$ omezená a integrovatelná.
**Podmínka (3):** $T(1-a_T)\to\lambda>0$; $d_0=m/\lambda$.
- $T(1-a_T)\to\infty$: přeškálovaný proces je asymptoticky deterministický (Věta 2.1).
- $T(1-a_T)\to0$: rozptyl exploduje (mimo záběr).
**Věta 2.2:** $C^T_t=\lambda^T_{tT}(1-a_T)\Rightarrow X$, silné řešení
$$X_t=\int_0^t(\mu-X_s)\tfrac{\lambda}{m}ds+\sqrt{\tfrac\lambda m}\int_0^t\sqrt{X_s}\,dB_s,$$
tedy CIR; počty $V^T_t=\frac{1-a_T}{T}N^T_{tT}\Rightarrow\int_0^tX_s\,ds$ (integrovaná CIR).
**Cenový model:** $P_t=N^+_t-N^-_t$ ze dvourozměrného Hawkesova procesu, $\int(\varphi_1+\varphi_2)=1$ (Věta 3.1) →
$dC_t=(2\mu/\lambda-C_t)\tfrac\lambda m\,dt+\tfrac1m\sqrt{C_t}\,dB^1_t$, $dP_t=\dfrac{1}{1-\|\varphi\|_1}\sqrt{C_t}\,dB^2_t$ – **Hestonův model**.
**Význam $n$:** správná pozorovací škála je $T\sim1/(1-\|\varphi\|_1)$. **Jádro s těžkým chvostem** $\varphi\sim x^{-(1+\alpha)}$, $0<\alpha<1$ (Návrh 2.3): škála $T\sim(1-\|\varphi\|_1)^{-1/\alpha}$, limita typu Mittag–Lefflerova rozdělení; autoři výslovně říkají, že je to **heuristika, nedokázáno**; limita není semimartingal.
**Omezení (autoři):** omezenost $\rho^T$ je jen dostatečná podmínka; konstantní $\mu$ (bez sezónnosti); $T(1-a_T)\to0$ vyloučeno; shoda se stylizovanými fakty je argument věrohodnosti, ne empirický test; zmiňují probíhající spor, zda jsou odhady u $\|\varphi\|_1=1$ vychýlené (tj. téma §3).
**Pozn.:** v paperu **nevystupuje Hurstův exponent** (výtah to potvrzuje).

### 4.2 Navazující práce (jen abstrakt)
El Euch–Fukasawa–Rosenbaum (arXiv 1609.05177, preprint, v1; cyklus 4: čten abstrakt, Ass. 3.1 a Thm 3.1, důkazy nečteny): mikroskopický Hawkesův model s třemi stylizovanými fakty (vysoká endogenita, nepřítomnost arbitráže, asymetrie nákup/prodej) → v dlouhém horizontu Hestonův model s leverage efektem; přidání meta-příkazů → **hrubý Heston** (leverage + hrubá volatilita).
Konkrétní vztah mezi chvostem jádra $\alpha$ a Hurstovým exponentem ($H=\alpha-\tfrac12$ pro $\alpha\in(\tfrac12,1)$) **[OVĚŘENO cyklus 4: El Euch–Fukasawa–Rosenbaum 2016, Ass. 3.1, Thm 3.1 a text pod rce (8): „the tail exponent α corresponds to a Hurst parameter α−1/2“; trajektorie $Y$ má Hölderovu regularitu $\alpha-\tfrac12-\varepsilon$; v praxi prý $\alpha$ blízko 1/2, odkaz na BM 2012 a HBB 2013]**. Pozn.: HBB naměřili $\varepsilon\approx0{,}15$ (krátké lagy), tedy mimo $(\tfrac12,1)$; blíže $\tfrac12$ je jen $\varepsilon\approx0{,}45$ z dlouhých lagů – tvrzení „$\alpha$ blízko 1/2“ v EFR tak platí jen pro dlouhé lagy.

**Implikace pro čtení empirie:** HBB naměřili $\varepsilon\approx0{,}15$ (a $\varepsilon\approx0{,}45$ v dlouhých lazích přes DFA), BMM $\gamma\approx0$. To je **mimo** režim Jaisson–Rosenbaum, který vyžaduje $m<\infty$ (tj. chvost těžší než $x^{-2}$); BMM 2015 tuto neslučitelnost sami zmiňují (jádra s $\gamma<2$ mimo škálovací podmínky JR). Spojení „empirické jádro → hrubá volatilita“ tak **není** v čtených zdrojích rigorózně uzavřeno.

### 4.3 Bacry–Jaisson–Muzy (2016, Quantitative Finance, odhad pomalu klesajících jader) – **nečteno**
Zadání uvádí; ve fázi čtení jsem se k němu nedostal. Obsah ani čísla neuvádím. Viz Otevřené otázky.

---

## 5. Co v těch modelech nefunguje (omezení, shrnutí)
- **Jednorozměrnost** míchá směr a typ událostí: nákupy a prodeje, tržní/limitní příkazy, zrušení mají různé jádra; BMM 2015 uvádějí v mnohorozměrné analýze **antidiagonální** jádra pro změny ceny (po nárůstu ceny následuje pokles) a **inhibici** – to lineární Hawkes (s nezápornými jádry) neumí.
- **Odchylka od nulové inhibice:** nelineární Hawkes (inhibice) ztrácí analytickou zvládnutelnost (BMM).
- **Jednoznačnost Wiener–Hopfa** nezaručuje existenci Hawkesova procesu při silné inhibici (BMM).
- **Sezónnost a nestacionarita:** BMM citují Lallouache–Challet: fit na celý den slabý, na hodinu dobrý. FS 2015: sezónnost a spojování oken $n$ nafukují. HBB: detrendování $w(t)=1/R(t)$.
- **Rozlišení časových razítek** (FS 2015: svazkování → falešné $n\approx0{,}86$ u Poissonu). Pro krypto burzy s ms/μs časem je méně akutní, ale u dat zaokrouhlených na sekundu zásadní.
- **Události = změny mid-price (HBB, FS, Mark)**: jde o volatilitní proxy, ne o objem (HBB); Mark a kol. vynechali ≈ 15 % změn z limitních příkazů a zrušení.
- **Kritický případ vyžaduje $\mu=0$** („proces bez předků“, Brémaud–Massoulié); fity dávají malé $\mu>0$ (HBB to přičítají ořezání chvostu dvouměsíčním oknem).
- **Žádný z těchto zdrojů neměří latenci ani market impact ani prioritu fronty**; dopad na obchodování je nepřímý (jen přes intenzitu a shlukování).

---

## Nesrovnalosti a chyby ve zdrojích
1. **Hodnota $n$: ≈0,7–0,8 (FS 2012, FS 2015) vs. ≈1 (HBB 2013, BMM 2015 pro Bund/S&P).** Stejná data (E-mini S&P 500, 1998–2011), jiný odhad – viz §3. Příčiny podle obou stran: HBB: exp. jádro na krátkých oknech dává podle jejich simulací zdánlivě rostoucí podkritické $n$ i při skutečně kritickém procesu; FS 2015: mocninné jádro + outliery + nestacionarita vychýlí $n$ nahoru. **Nerozhodnuto.** (BMM 2015 uznávají oba mechanismy.)
2. **Trend endogenity:** FS 2012 – $n$ roste 0,3 → 0,8 (1998–2010). HBB 2013 – $n\approx1$ bez trendu; mění se $\tau_0$. Tj. opačné závěry o „rostoucí reflexivitě“.
3. **FS 2012 – abstrakt vs. tělo:** **[OPRAVENO cyklus 4: bylo „abstrakt a tělo si odporují“]**. Doslovný abstrakt: „only 70% in 1998 to less than 30% since 2007 of the price changes resulting from some revealed exogenous information“, tj. exogenní podíl klesl z 70 % na <30 %, což je **v souladu** s tělem ($n\approx0{,}3$ v 1998, 0,7–0,8 od 2007, „více než 70 % endogenních“). Nesrovnalost neexistuje; šlo o špatné pochopení výtahu. Formulace abstraktu je jen nešťastná.
4. **FS 2012 – truncation bias** (autoři sami): krátká okna ignorují dřívější události → $n$ podhodnoceno, $\mu$ nadhodnoceno. Takže 0,7–0,8 může být **spodní odhad**. To je částečně v souladu s HBB.
5. **HBB 2013 – crossover:** úvod „asi pět minut“, sekce DFA „10–20 minut“ ($L\approx1000$ s); u prací o volatilitě „≈ 1 den“ (vysvětleno tlustými chvosty 5minutových výnosů) [OVĚŘENO cyklus 4: HBB 2013, Sec. I a Sec. III.C; $H\approx0{,}63$ pod 1000 s, $H\approx0{,}95$ nad]. Vnitřní nekonzistence časové škály potvrzena.
6. **HBB 2013 – hodnoty $n$** v textu nejsou číselně uvedeny, jen z grafu (Fig. 1 a popisek: „fluctuates around the critical value n = 1“) [potvrzeno cyklus 4]. Tvrzení „$n\approx1$“ je tedy čtené z obrázku, ne z tabulky.
7. **BMM 2015 – odhad $\|\Phi\|\approx1-(V/E)^{1/2}$:** viz §2.3, výraz dává pro $V>E$ záporné $n$. **[OVĚŘENO cyklus 4: překlep je v originálu, rce (64), str. 23; správně $(E/V)^{1/2}$.]** Totéž: BMM rce (8) uvádí $d\lambda_t=-\beta\lambda_t\,dt+\alpha\beta\,dN_t$ bez $\mu$, ačkoli $\lambda_t=\mu+\Phi*dN$ (rce 2–3); správně $d\lambda_t=-\beta(\lambda_t-\mu)dt+\alpha\beta\,dN_t$ (původ Markov. vlastnosti, Prop. 2).
8. **BMM 2015 – parametrizace exponenciálního jádra** používá $\alpha\beta e^{-\beta t}$ (takže $n=\alpha$), kdežto FS 2012/HBB $\alpha e^{-\beta t}$ ($n=\alpha/\beta$). Symboly $\alpha,\beta$ nejsou mezi pracemi zaměnitelné. Pozor při porovnání (BMM citují Da Fonseca–Zaatour s $\alpha\ge0{,}9$: je to $n$, ne původní $\alpha$).
9. **Mark–Sila–Weber 2022:** délka okna (60 min) zvolena simulací při $\bar n=0{,}8$; tedy hodnota $0{,}8$ je částečně vstupem do výběru okna (oni sami upozorňují). Navíc: jen 1 burza, 2 měsíce, 1 kontrakt.
10. **Jaisson–Rosenbaum vs. empirie:** teorie vyžaduje $m=\int s\varphi<\infty$; empirická jádra mají $\gamma\approx0$–0,15 (viz §4.2). Heuristika pro těžké chvosty je nedokázaná.
11. **El Euch a kol. 1609.05177:** v PDF je uvedeno „arXiv:1609.05177v1 [q-fin.TR] 16 Sep 2016“, bez časopisu (cyklus 4). Neuvádím tedy publikační údaje.

## Syntéza
1. $n=\|\varphi\|_1$ je podíl „potomků“ mezi událostmi; $1/(1-n)$ je střední velikost shluku. Při $n=0{,}8$ je shluk v průměru 5 událostí, při $n=0{,}95$ 20 [ODVOZENO].
2. Empiricky je $n$ u mid-price změn nejméně ≈ 0,7–0,8 (E-mini S&P, FS), možná ≈ 1 (HBB, Bund); pro BTC (BitMEX XBTUSD, 2 měsíce 2019) ≈ 0,8.
3. **Hodnota $n$ není robustní:** závisí na jádru, oknu, sezónnosti, časovém rozlišení, outlierech (FS 2015: falešné 0,86 u Poissonu, 0,98 místo 0,7). Bez simulační kalibrace se jí nedá věřit.
4. Spor 0,7 vs. 1 je nevyřešený ve čtené literatuře; shoda je v tom, že endogenita je velká.
5. Blízkost $n\to1$ vyvolává škálovou limitu (CIR/Heston; Jaisson–Rosenbaum), tj. mikroskopické vysvětlení stochastické volatility; spojení s hrubou volatilitou existuje jako výsledek pro rozšířený model (jen abstrakt čten), ne pro naměřená jádra ($\gamma<2$).
6. Čtený krypto důkaz je **slabý** (jedna burza, dva měsíce, rok 2019, jedna proměnná); navazující karta (v2L) se opírá o krátké datasety z roku 2021–2026, uvedené jako popisné.
7. Hawkes popisuje **shlukování událostí (čas)**, ne **směr** cen; sám neříká nic o očekávaném výnosu (HBB měří jen volatilitní proxy – změny mid-price).
8. Změna $n$ jako „indikátor kritičnosti“ před krizí (FS 2012: 0,72→0,95 před/při flash crashi) stojí na **jednom případu**; není to ověřený prediktor.

## Implikace pro náš projekt (krátce, nic netestováno)
- Denní horizont, ~1e-6 denního objemu, perpy BTC/ETH: **Hawkesovy intenzity nejsou pro přímé obchodování použitelné** (latence, mikrosekundové škály, žádný dokázaný směrový signál); mohly by sloužit nanejvýš jako **popisná míra shlukování rizika** (např. na denních agregátech počtu likvidací/velkých pohybů).
- Pokud se někdy použije, pak jen po simulační kalibraci (FS 2015) a s odhadem $n$ ve více specifikacích (exp. vs. mocninné, krátká vs. dlouhá okna); jedno číslo $n$ nebrat jako fakt.
- Praktický rizikový poznatek: shluky mají velikost $\approx1/(1-n)$; při vysoké endogenitě po první události nelze předpokládat „návrat k normálu“ rychle – shoduje se s kartou v2L (po likvidační kaskádě menší pozice). Žádná nová pravidla zde nenavrhuji.

## Prostudované zdroje
| Zdroj | URL | Hloubka čtení |
|---|---|---|
| Bacry, Mastromatteo, Muzy (2015): *Hawkes processes in finance*, Market Microstructure and Liquidity 1(1) [časopis: **Z PAMĚTI – ověřit**] | https://arxiv.org/abs/1502.04592 | výtah z PDF (znaky 0–100 000 z 120 000, tj. do §7.3; přílohy a závěr nečteny); definice, kernely, odhad, empirie, omezení; **cyklus 4: rce (8), (21), (30)–(32), (63), (64), (70) a §3 ověřeny proti originálnímu PDF** |
| Hardiman, Bercot, Bouchaud (2013): *Critical reflexivity in financial markets: a Hawkes process analysis*, Eur. Phys. J. B 86 [časopis: **Z PAMĚTI – ověřit**] | https://arxiv.org/abs/1302.1405 | výtah z PDF (model, odhad, výsledky, závěr, omezení); čísla z grafů nejsou; **cyklus 4: jádro, $n$, $\varepsilon$, $m=5,M=15$, $w(t)=1/R(t)$, $h$, DFA ověřeny proti originálnímu PDF** |
| Filimonov, Sornette (2012): *Quantifying reflexivity in financial markets: towards a prediction of flash crashes*, Phys. Rev. E 85 [časopis: **Z PAMĚTI – ověřit**] | https://arxiv.org/abs/1201.3572 | výtah z PDF (model, data, výsledky, omezení); **cyklus 4: abstrakt, data, okna, regimy $n$, flash crash ověřeny proti originálnímu PDF** |
| Filimonov, Sornette (2015): *Apparent criticality and calibration issues in the Hawkes self-excited point process model: application to high-frequency financial data*, Quantitative Finance [časopis: **Z PAMĚTI – ověřit**] | https://arxiv.org/abs/1308.6756 | výtah z PDF (znaky 0–100 000 z 108 687; závěrečných ≈ 8 700 znaků nečteno); **cyklus 4: všechna čísla v §3.2 ověřena proti originálnímu PDF** |
| Jaisson, Rosenbaum (2015): *Limit theorems for nearly unstable Hawkes processes*, Ann. Appl. Probab. 25(2) | https://arxiv.org/abs/1310.2033 | výtah z PDF (abstrakt, model, Věty 2.1–2.2, 3.1, Návrh 2.3, omezení); důkazy nečteny; **cyklus 4: rovnice Věty 2.2, 3.1, Prop. 2.3 ověřeny proti originálnímu PDF** |
| El Euch, Fukasawa, Rosenbaum (2016): *The microstructural foundations of leverage effect and rough volatility* | https://arxiv.org/abs/1609.05177 | abstrakt; **cyklus 4: + Ass. 3.1, Thm 3.1, text o Hurstově exponentu (originální PDF)** |
| Mark, Sila, Weber (2022): *Quantifying endogeneity of cryptocurrency markets*, Eur. J. Finance 28(7) | https://infoscience.epfl.ch/record/278329/files/Mark-Sila-Weber-EJoF-2022.pdf | výtah z PDF (celý text čitelný, čísla z obr. 9–10 nejsou)  **cyklus 4: NEOVĚŘITELNÉ proti PDF (host infoscience.epfl.ch blokován sítí sandboxu); čísla v §3.1 a Nesrovnalosti 9 zůstávají z výtahu**|
| Bacry, Jaisson, Muzy (2016): *Estimation of slowly decreasing Hawkes kernels: application to high-frequency order book dynamics*, Quantitative Finance | – | **nečteno** |
| Navazující karta v2L (Çağlar a kol. 2026: BTC kniha, $n\approx0{,}75$ na Coinbase, 12 dní 2021 – podle karty) | knihovna/karticky/v2L-hawkes-likvidace.md | jen číslo z karty; primární zdroj **nečten** (sekundární informace) |

## Otevřené otázky → další cyklus
1. **Číst celý BMM 2015** (zvláště Příloha C: odhad, Wiener–Hopf, definice $g,\chi$, přesný tvar odhadu $V/E$ a závěr) a opravit §2.2–2.3.
2. **Bacry, Jaisson, Muzy (2016, Quant. Finance)** – odhad pomalu klesajících jader (to rozhodne, zda $\gamma\approx0$ je artefakt).
3. **Rozhodnout spor** n≈0,7 vs. 1: replikace FS 2015 simulace (nikoli zde, v dalším cyklu, s pravidly „nic netestovat“ uvolněnými), případně Rambaldi–Bacry–Lillo / Lallouache–Challet [Z PAMĚTI – ověřit, citováno v BMM].
4. **El Euch–Fukasawa–Rosenbaum (2018, Math. Finance?)** [Z PAMĚTI – ověřit]: plné znění vztahu chvostu jádra a Hurstova exponentu; **El Euch–Rosenbaum (2019) rough Heston**.
5. **Krypto:** primární čtení Çağlar–Güldoğan–Swishchuk (arXiv 2611.20839) a Seuma (2607.27070) místo karty; Mark–Sila–Weber replikace na delším vzorku než dva měsíce 2019, více burz.
6. **Mnohorozměrný Hawkes pro nákup/prodej a pro BTC perp likvidace** – existují publikované odhady antidiagonálních jader pro krypto? (nenalezeno ve vyhledávání).
7. Jak se $n$ chová při **změně rozlišení** (agregace do vteřin/minut) – FS 2015 ukazují falešné $n$ při svazkování; jak to ovlivní denní agregaci?

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/Hawkesův proces|Hawkesův proces]] · [[Mapa/Pojmy/Gamma a dealeři|Gamma a dealeři]] · [[Mapa/Pojmy/Volatilita|Volatilita]]
- **Vedlejší kapitoly:** [[knihovna/kvant/05-optimalni-exekuce|05 Optimální exekuce a metapříkazy]] · [[knihovna/kvant/07-fronty-priorita|07 Fronty, priorita a stavově závislé modely knihy]] · [[knihovna/kvant/README|Kvantová znalostní báze („mozek“ – mikrostruktura, HFT,…]]
- **Zmiňuje:** [[knihovna/karticky/v2L-hawkes-likvidace|Vlna 2 – L: Hawkes, likvidační kaskády, Slippage-at-Risk (4…]]
- **Zmiňuje ji:** [[knihovna/kvant/README|Kvantová znalostní báze („mozek“ – mikrostruktura, HFT,…]]
<!-- /souvisi -->
