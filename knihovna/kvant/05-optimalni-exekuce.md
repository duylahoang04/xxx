---
kapitola: 05
tema: Optimální exekuce, dopad metapříkazů a konzistence modelů dopadu
cyklus: 2
datum: 2026-12-17
overeno: cyklus 4 (2026-12-17)
navazuje_na: 01 (sekce 4.2, zákon druhé odmocniny, Tóth 2011), 02 (propagátor)
---

# 05 Optimální exekuce a metapříkazy

**Poznámka k poctivosti čtení.** Zdroje byly čteny nástrojem, který stránku stáhne a vrátí výtah (extrakci) vytvořený menším modelem.
Rovnice a čísla níže jsou z těchto výtahů, ne z doslovného čtení PDF. Kde jsem si hodnotu přepočítal sám, je to řečeno.
Co je z paměti, nese značku **[Z PAMĚTI – ověřit]**.

## 0. Jaký problém řešíme
Kapitola 01 ukázala, že cena reaguje na velký (meta)příkaz konkávně, přibližně $\Delta\propto\sigma\sqrt{Q/V}$.
Praktická otázka exekuce je jiná: **máme splnit objem $X$ do času $T$; jak ho rozdělit v čase**, když
1. rychlé obchodování stojí dopad (dočasný i trvalý),
2. pomalé obchodování nese riziko, že se cena pohne jinak (variance),
3. dopad se po obchodu rozpadá (relaxace), takže pozdější příkazy platí za ozvěnu dřívějších.

Tři rodiny odpovědí: (A) Almgren–Chriss: dopad závisí na **rychlosti** obchodování, kompromis střední hodnota vs. rozptyl.
(B) Obizhaeva–Wang: dopad se drží v knize a **relaxuje** rychlostí $r$. (C) Gatheral: jaké dvojice (tvar dopadu, tvar rozpadu)
vůbec nepřipouštějí cenovou manipulaci. Empirie (Almgren 2005, Bacry 2015) pak říká, co data vybírají.
Cíl: vyřešit zdánlivý rozpor **lineární dopad (AC) vs. odmocninový (Tóth)**.

---

## 1. Almgren–Chriss (2000/2001): diskrétní model, efektivní hranice

**Problém.** Prodat $X$ kusů do času $T$ v $N$ krocích, $\tau=T/N$, $t_k=k\tau$. Střední hodnota nákladů (kompromis s rozptylem) minimalizovaná
přes trajektorii držby.

**Proměnné.** $x_k$ držba v čase $t_k$ ($x_0=X$, $x_N=0$), $n_k=x_{k-1}-x_k$ prodej v $k$-tém intervalu,
$\sigma$ volatilita (v $/\text{kus}/\sqrt{\text{den}}$), $\xi_k$ nezávislé šoky s nulovou střední hodnotou a jednotkovým rozptylem,
$g$ trvalý dopad, $h$ dočasný dopad, $\lambda$ averze k riziku.

**Model (Eq. 1, 2 v článku).**
$$S_k=S_{k-1}+\sigma\tau^{1/2}\xi_k-\tau\,g\!\left(\tfrac{n_k}{\tau}\right),\qquad \tilde S_k=S_{k-1}-h\!\left(\tfrac{n_k}{\tau}\right).$$
Trvalý dopad posouvá „rovnovážnou“ cenu pro všechny další kroky; dočasný zasáhne jen cenu provedení daného kroku.
Lineární varianta (Eq. 6–7): $g(v)=\gamma v$, $h(v)=\varepsilon\,\mathrm{sgn}(n)+\frac{\eta}{\tau}n$,
kde $\varepsilon$ = pevný náklad (půl spreadu + poplatky), $\eta$ = koeficient dočasného dopadu, $\gamma$ = koeficient trvalého.

**Náklad a rozptyl (Eq. 8, 5).**
$$E(x)=\tfrac12\gamma X^2+\varepsilon\sum_k|n_k|+\frac{\tilde\eta}{\tau}\sum_k n_k^2,\quad \tilde\eta=\eta-\tfrac12\gamma\tau;\qquad
V(x)=\sigma^2\sum_k\tau\,x_k^2 .$$
Člen $\tfrac12\gamma X^2$ nezávisí na trajektorii (lineární trvalý dopad je „bezcestný“, viz kap. 3 níže, Gatheral).

**Efektivní hranice E–V (Eq. 14–15).** $\min E(x)$ při $V(x)\le V^*$, ekvivalentně $\min E+\lambda V$.
Pro $\lambda>0$ je kriteriální funkce ryze konvexní, minimum je jedno; hranice je hladká a konvexní, její koncový bod $\lambda=0$ je „naivní“
strategie (konstantní rychlost, TWAP). Krajní případy: minimální dopad (Eq. 9–10) = konstantní rychlost, $E=\tfrac12\gamma X^2+\varepsilon X+\tilde\eta X^2/T$;
minimální rozptyl (Eq. 12–13) = prodat vše v prvním kroku, $V=0$, $E=\varepsilon X+\eta X^2/\tau$.

**Odvození optimální trajektorie (moje vlastní kontrola, souhlasí s Eq. 16–17 z výtahu).**
Derivace $E+\lambda V$ podle $x_j$ (využito $\partial n_j/\partial x_j=-1$, $\partial n_{j+1}/\partial x_j=+1$):
$$-\frac{2\tilde\eta}{\tau}\,(x_{j-1}-2x_j+x_{j+1})+2\lambda\sigma^2\tau\,x_j=0
\;\Rightarrow\;\frac{x_{j-1}-2x_j+x_{j+1}}{\tau^2}=\tilde\kappa^2x_j,\quad \tilde\kappa^2=\frac{\lambda\sigma^2}{\tilde\eta}.$$
Lineární diferenční rovnice druhého řádu; řešení $Ae^{\kappa t}+Be^{-\kappa t}$ s $\kappa$ z podmínky
$\frac{2}{\tau^2}(\cosh\kappa\tau-1)=\tilde\kappa^2$ a s okrajovými podmínkami $x(0)=X$, $x(T)=0$:
$$\boxed{x_j=X\,\frac{\sinh\kappa(T-t_j)}{\sinh\kappa T}},\qquad
n_j=X\,\frac{2\sinh(\kappa\tau/2)}{\sinh\kappa T}\cosh\kappa\!\left(T-t_{j-1/2}\right).$$
Pro $\tau\to0$: $\kappa\approx\sqrt{\lambda\sigma^2/\eta}$ (Eq. 19). Limity (moje kontrola):
$\lambda\to0$ ($\kappa\to0$) dává $x_j\to X(T-t_j)/T$, tedy TWAP; $\kappa T\to\infty$ dává rychlé, téměř okamžité prodání většiny pozice.

**Urgentnost a „poločas“.** $\theta=1/\kappa$ je podle autorů „vnitřní časová škála obchodu“ a **nezávisí na $T$**, jen na likviditě ($\eta$),
volatilitě ($\sigma$) a averzi ($\lambda$). Je-li $T\gg\theta$, trajektorie je skoro exponenciální zlom na začátku; je-li $T\ll\theta$, blíží se TWAP.

**Číselný příklad autorů (Sec. 3.4).** $S_0=50\$$, $X=10^6$, $T=5$ dní, $N=5$, $\sigma=0{,}95$ $/\text{kus}/\sqrt{\text{den}}$ (30 % ročně),
$\varepsilon=1/16$, $\eta=2{,}5\cdot10^{-6}$, $\gamma=2{,}5\cdot10^{-7}$, $\lambda=10^{-6}$. Autoři uvádějí $\kappa\approx0{,}6$/den, $\kappa T\approx3$.
**Můj přepočet:** $\tilde\eta=2{,}375\cdot10^{-6}$, $\tilde\kappa=0{,}616$, z rovnice pro $\kappa$ vychází $\kappa=0{,}607$, $\kappa T=3{,}04$ (souhlasí).
Držba na konci dnů 0..5: $10^6,\ 5{,}42\cdot10^5,\ 2{,}90\cdot10^5,\ 1{,}48\cdot10^5,\ 6{,}2\cdot10^4,\ 0$. Čtenář tedy vidí, že se prodá asi 46 % hned první den.

**Rozšíření a omezení (autoři).** Aritmetická procházka bez driftu; uzavřený tvar jen pro lineární dopad (nelineární = numericky);
bez časové hodnoty peněz; znaménko obchodů konstantní (prodej nikdy nezahrnuje nákup); VaR kriterium není časově konzistentní,
utilitní ($E+\lambda V$) ano. Zisky ze sériové korelace jsou malé ($\approx 19$–$2571$ $/den v jejich tabulce). Parametry v příkladu jsou ilustrační, ne kalibrované.
Více aktiv: Dodatek A, diagonální model dopadu (jen z výtahu).

**Co v modelu chybí:** (1) dopad nemá paměť přes kroky (dočasný zmizí ihned, trvalý se nikdy nerozpadá); (2) výběr lineárního tvaru je
pro tractabilitu, ne z dat; (3) žádná strategická reakce ostatních; (4) žádný fixní náklad na příkaz kromě $\varepsilon$.

---

## 2. Empirie dopadu: Almgren, Thum, Hauptmann, Li (2005)

**Data.** Přibližně 700 000 příkazů (682 562 před filtrem) obchodních oddělení Citigroup, USA, prosinec 2001 – červen 2003 (19 měsíců), po filtru
(S&P 500 a další kritéria) **29 509** příkazů; kotace z TAQ.

**Model.** Realizovaná cena = trvalá + dočasná + šum, s mocninnými funkcemi $g(v)=\pm\gamma|v|^{\alpha}$, $h(v)=\pm\eta|v|^{\beta}$.
Odhady (± 1 směrodatná odchylka): $\alpha=0{,}891\pm0{,}10$, $\delta=0{,}267\pm0{,}22$ (exponent faktoru $\Theta/V$), $\beta=0{,}600\pm0{,}038$.
Autoři **fixují $\alpha=1$** (nelze spolehlivě zamítnout a je bezarbitrážní) a $\delta=1/4$, **$\beta=3/5$**; odmocninový $\beta=1/2$ je
zamítnut na 95 % hladině. Pak (OLS): $\gamma=0{,}314\pm0{,}041$ ($t=7{,}7$), $\eta=0{,}142\pm0{,}0062$ ($t=23$). Finální rovnice:
$$I=\gamma\sigma\frac{X}{V}\left(\frac{\Theta}{V}\right)^{1/4},\qquad J=\frac I2+\mathrm{sgn}(X)\,\eta\,\sigma\left|\frac{X}{VT}\right|^{3/5},$$
$X$ velikost příkazu, $V$ průměrný denní objem, $\Theta$ počet akcií v oběhu, $\sigma$ denní volatilita, $T$ doba provedení (v „objemovém čase“),
$I$ trvalý dopad, $J$ realizovaný dopad (půl trvalého + dočasný).

**Významné.** (i) Trvalý dopad je **lineární** a nezávisí na délce provedení; (ii) dočasný dopad je **konkávní** v *rychlosti* $X/(VT)$ s exponentem 0,6;
(iii) $\beta=3/5$ dává o něco menší náklad než odmocnina pro malé obchody a o něco větší pro velké (autoři).
**Moje poznámka:** autoři sami říkají, že zamítnutí 0,5 je na 95 %, tedy s $\pm0{,}038$ není daleko; odhad závisí na filtrech a na „objemovém čase“.
**Omezení:** jeden broker, Citigroup 2001–2003, hlavně brokerem řízené (algoritmické) provádění, výběr příkazů (viz 29 509 z 682 562).

---

## 3. Gatheral (2010): kdy je model dopadu bezarbitrážní

**Problém.** Jaké dvojice (funkce dopadu $f$, jádro rozpadu $G$) nepřipouštějí cenovou manipulaci (kruhový obchod se záporným očekávaným nákladem)?

**Model (Sec. 2, Eq. 1–2).** $x_t$ držba, $\dot x_t$ rychlost obchodování:
$$S_t=S_0+\int_0^t f(\dot x_s)\,G(t-s)\,ds+\int_0^t\sigma\,dZ_s,\qquad C[\Pi]=\int_0^T\dot x_t\,dt\int_0^t f(\dot x_s)G(t-s)\,ds .$$
Podmínka (Sec. 3): pro každý kruhový obchod ($\int_0^T\dot x_tdt=0$) je $C[\Pi]\ge0$. Pokles pod nulu = cenová manipulace.

**Výsledky (z výtahu).**
- $G\equiv1$ (čistě trvalý dopad): nutně $f(v)=-f(-v)$ a nelineární trvalý dopad je **nekonzistentní** (Cor. 4.2); lineární $f=\eta v$ dává náklad $\tfrac\eta2(x_T-x_0)^2$,
  tedy náklad na kus $\eta|x_T-x_0|$ nezávislý na cestě.
- Exponenciální rozpad $G=e^{-\rho(t-s)}$: bez manipulace jen pro $f\propto v$ (Lemma 4.1). Protipříklad: $f(v)=\sqrt v$, $v_1=0{,}2$, $v_2=1$, $\rho=1$ dává $C=-0{,}001705<0$.
- Mocninný rozpad $G(\tau)=\tau^{-\gamma}$, $0<\gamma<1$: pro $f\propto v^{\delta}$ musí platit $\gamma+\delta\ge1$ (Lemma 5.1).
  Pro $\gamma=0$ plyne $f\propto v$; pro $\gamma=1$ stačí $f(v_1)+f(v_2)\ge0$. Malé rychlosti: $f(\varepsilon v)/f(v)\le\varepsilon^{1-\gamma}/(1-\gamma)$ (Eq. 8).
- Logaritmický dopad je s mocninným rozpadem nekonzistentní (příklad $\gamma=1/2$: $-0{,}0028$).
- Omezený/„divergující“ dopad blízko $v\to1$: potřeba $\gamma\ge\gamma^*=2-\ln3/\ln2\approx0{,}415$ (přepočteno: 0,4150).
- **Empirická vazba (Sec. 6–7):** Bouchaud a kol. $\gamma\approx(1-\alpha)/2$ s $\alpha\approx0{,}2$ (francouzské akcie) ⇒ $\gamma\approx0{,}4$; Almgren a kol. $\delta\approx0{,}6$;
  odmocninový zákon odpovídá $\gamma=\delta=1/2$. Empirické odhady dávají $\gamma+\delta\approx1$, tedy **těsně na hranici** nerovnosti. Kombinace s $\gamma\ge\gamma^*$ dává $\alpha\le1-2\gamma^*\approx0{,}17$.
  Autor poznamenává, že skluz (slippage) nerovnosti zeslabuje a že empiricky jsou „typicky blízko rovnosti“.

**Poznámka k označení:** $\gamma$ u Gatherala je exponent rozpadu, u Almgrena (2005) koeficient trvalého dopadu, u Bacryho exponent. Pozor na záměny.

---

## 4. Obizhaeva–Wang (2013): kniha, odolnost (resilience) a bloky

**Problém.** Jak optimálně rozložit nákup $X_0$ v čase $[0,T]$, když dopad **zůstává v knize a relaxuje**, ne dopad závislý na rychlosti jako u AC.

**Model (z výtahu).** Kniha má blokový tvar s hustotou $q$ (hloubka v kusech na jednotku ceny): nákup $x_0$ posune ask o $x_0/q$ (Sec. 3.1);
trvalý posun midu $\lambda x_0$, $0\le\lambda\le1/q$ (Sec. 3.2). Odolnost $r$ (v článku **$r$, ne $\kappa$**): rozdíl $D_t=A_t-V_t-s/2$ relaxuje, $A_t=V_t+s/2+x_0 k e^{-rt}$,
$k=1/(q\lambda)$ (Eq. 6); nové příkazy přicházejí s intenzitou $rD_t$ (Eq. 7). Náklad bloku $c(x)=[A_t+x/(2q)]x$ (Eq. 13).
$F_t$ nepozorovaná fundamentální hodnota je Brownův pohyb; trader je neutrální k riziku (základní případ; mean-variance v Sec. 8.3).

**Výsledek (Prop. 1–3; v extraktu částečně poškozené koeficienty, uvádím jen jasné části).**
V diskrétním čase (Prop. 1, Eq. 21, rekurze Eq. 23a–c) a ve spojitém limitu (Prop. 2, Eq. 25a–c; Prop. 3):
$$x_0=x_T=\frac{X_0}{rT+2},\qquad \dot X_t=\frac{rX_0}{rT+2}\ \ (0<t<T).$$
Tedy **blok na začátku, spojité obchodování uprostřed konstantní rychlostí, blok na konci**. Čisté náklady (Sec. 7.2): $\tilde J_0=\tfrac\lambda2X_0^2+\frac{k}{rT+2}X_0^2$.
Koeficienty hodnotové funkce (Eq. 26): $a_t=\frac{k}{r(T-t)+2}-\frac\lambda2$, $b_t=\frac{2}{r(T-t)+2}$, $g_t=-\frac{r(T-t)}{2k[r(T-t)+2]}$.

**Moje kontrola čísel z Table 1** ($X_0=10^5$, $T=1$ den, $q=5000$): $r=0{,}5$ → $10^5/2{,}5=40\,000$; střed $0{,}5\cdot10^5/2{,}5\cdot T=20\,000$ (souhlasí s „40 000 / 20 000 / 40 000“);
$r=300$ → $10^5/302=331$, střed $99\,338$ (souhlasí). Poločasy ($\ln2/r$) souhlasí, pokud je obchodní den ≈ 390 min (0,90 min pro $r=300$; 135,2 min pro $r=2$; 1,39 dne pro $r=0{,}5$).
Meze: $r\to0$ dává dva bloky po $X_0/2$; $r\to\infty$ rovnoměrný tok bez bloků.

**Úspora proti konvenční strategii** (rovnoměrné dělení Bertsimas–Lo, $x_n=X_0/(N+1)$, ekvivalentní $r=1$): s $\lambda=0$ úspora 0,33 % (poločas 0,90 min), 1,88 % (5,40 min), 7,41 % (27,03 min);
s $\lambda=1/(2q)$, $r=2$ (poločas 135,16 min) úspora 4,32 %. Parametry jsou **ilustrační, žádná kalibrace** (autoři jen kvalitativně odkazují na empirii resilience).

**Vztah k AC (Sec. 4.4 podle výtahu).** AC penalizuje rychlost (dočasný dopad závislý na $\dot x$), a proto jsou jejich optimální strategie spojité, bez bloků;
OW penalizuje akumulovaný zbytkový dopad, a proto jsou bloky optimální. **Moje interpretace:** je to rozdíl v *tom, co se nepovažuje za dopad* – AC rychlost, OW stav knihy.

**Omezení (autoři):** rovnováha je exogenní (žádné ospravedlnění), blokový tvar knihy, konstantní $r$ (proměnné $r$ v Sec. 8.1), neutralita k riziku v základu.

---

## 5. Empirie metapříkazů: Bacry, Iuga, Lasnier, Lehalle (2015)

**Data.** Cca 400 000 metapříkazů (398 812), evropské trhy, rok 2010, jeden velký broker (~5 % toku evropských investorů); jen plně provedené v jednom dni [OVĚŘENO cyklus 4: Bacry a kol. 2015, Sec. 1, 2.3, Tab. 1].
Metapříkaz = velký příkaz investora provedený posloupností menších.

**Definice (autoři).** Dočasný dopad = dopad na konci provedení ($t_0+T$); „transientní“ = během provedení (konkávní); rozpad po provedení (konvexní);
trvalý = limita na extradenním horizontu.

**Odmocninová regrese.** $\Delta P_T=aR^{\gamma}+\varepsilon$, $R$ = denní participace. Odhady: log-log $\gamma\approx0{,}54$ (Tab. 2, R.1), L2 $\approx0{,}45$, L1 $\approx0{,}40$.
S délkou provedení vychází faktor $1/T^{\gamma}$ s $\gamma\approx0{,}25$ (R.2: koeficienty $-0{,}23$, $-0{,}35$, $-0{,}23$ pro log-log, L2, L1); autoři píšou $\eta\simeq\sqrt R\,/\,T^{0{,}25}$ **[OPRAVENO cyklus 4: bylo $\eta\approx\sqrt{R/T}^{\,0{,}25}$; originál Bacry a kol. 2015, §3.2 pod Tab. 2 (R.2), str. 9: „$\eta\simeq\sqrt R/T^{0.25}$“, a ekvivalentně přes rychlost $r\simeq R/T$ (R'.2): $\eta\simeq\sqrt r\times T^{0.25}$]**. [OVĚŘENO cyklus 4: Bacry a kol. 2015, Tab. 2, R.1–R.2, str. 9: koeficienty 0,54/0,45/0,40 a −0,23/−0,35/−0,23 sedí.]
R² autoři neuvádějí a poznamenávají, že po průměrování bývá zavádějícně vysoké.

**Transientní dopad (během provedení).** $\eta_s\propto s^{\gamma_{tr}}$, $\gamma_{tr}=0{,}64$ celkově; podle délky od ≈0,80 (3–15 min) po ≈0,54 (90–300 min) [OVĚŘENO cyklus 4: Bacry a kol. 2015, rce (7), Fig. 5, Tab. 3; v originále je překlep: v závorce u rce (7) stojí „$\gamma_{(tr)}=0.68$“, v rovnici a popisku Fig. 5 0,64].
**Rozpad.** Pomalý bezprostředně po skončení, potom rychlejší (dva režimy „nelze vyloučit“, těžko identifikovat); exponent rozpadu kolem 0,6 **[OVĚŘENO cyklus 4: Bacry a kol. 2015, Závěr: „We fit power laws on the decay of the impact, and find power around 0.6“]**; je to exponent rozpadu v čase po skončení metapříkazu, nezaměňovat s Gatheralovým $\gamma$ (jinak definovaným kontextem; Bacry jejich srovnání neprovádějí).
Rozpad podle autorů začíná i u velmi dlouhých metapříkazů ještě před koncem provedení (neumějí vysvětlit).
**Denní měřítko.** Po odstranění tržní (beta) složky žádný trvalý dopad na idiosynkratickou složku; zbytkový trvalý efekt „jde k nule do tuctu dnů“ [OVĚŘENO cyklus 4: Bacry a kol. 2015, Závěr, „goes to zero in a dozen of days“; Sec. 5 tuto metodiku přebírá od Brokmann a kol. 2014].
**Antcipace:** trh neanticipuje velikost metapříkazu.

**Hawkesův model dopadu (HIM).** Intenzity nákupů/prodejů: $\lambda^+_t=\mu+\phi*dJ^-_t+f(r_t)$, $\lambda^-_t=\mu+\phi*dJ^+_t+C\int_{t_0}^tf(r_s)\phi(s-t_0)ds$;
jádro $\phi(t)=\alpha(\gamma+t)^b$ ($\gamma=0{,}25$ fixováno), $b\approx-1{,}5$, $\|\phi\|_1\approx0{,}8456$ [OVĚŘENO cyklus 4: Bacry a kol. 2015, Sec. 6, str. 19–20, rce (13)–(14), (18)]; $C\in\{0{,}5;0{,}70;0{,}80;0{,}85\}$ pro čtyři skupiny délek.
Trvalý efekt konstantního toku: $\eta_\infty=f(r)T(1-C)/(1+\|\phi\|_1)$. $C$ = poměr kontrariánské reakce (rozpad) k reakci stádové (zesílení).

**Omezení (autoři).** „Informační znečištění“ (rozhodnutí obchodovat koreluje s exogenním pohybem ceny, odhad je zkreslen); jeden broker, rok, region, hlavně VWAP/TWAP/PoV;
L1 vs. L2 dávají různé exponenty (šikmost); vliv délky těžko oddělit; HIM předpokládá jen mean-reverting reakce („nerealistický předpoklad“);
denní odstranění bety spoléhá na odmocninový model a CAPM beta = 1.

---

## 6. Rozpor lineární (AC) vs. odmocninový dopad: řešení

Zdánlivý rozpor má **čtyři vrstvy**; žádná nevyžaduje, aby jedna strana „nepravdu“ měla.

1. **Jiný objekt.** AC/Almgren 2005: dopad jako funkce **rychlosti** $v=X/(VT)$ (dočasný, per interval) + trvalý lineární v $X/V$.
   Tóth/Bacry: **celkový dopad metapříkazu** na konci provedení jako funkce $Q/V$ (a slabě $T$). To jsou odlišné veličiny; lineárnost AC je v *trvalé* složce, ne v celkovém dopadu.
2. **AC samo je nelineární.** Vlastní empirie Almgrena a kol. (2005) dává $\beta\approx0{,}6$, ne 1; lineární $h$ v článku z 2000 je volba pro uzavřený tvar. Odmocnina a 0,6 jsou si blízké (a Gatheral bere obě jako $\delta\in[0{,}5;0{,}6]$).
3. **Trvalá složka je lineární z důvodu bezarbitráže (Gatheral Cor. 4.2)**, a to je to, co Almgren 2005 našel ($\alpha=0{,}89\pm0{,}10$, fixováno 1). Odmocnina jako **trvalý** dopad by byla manipulovatelná.
   Odmocnina je proto vždy **dočasný/transientní** dopad doprovázený rozpadem; podmínka $\gamma+\delta\ge1$ ji s empirickým $\gamma\approx0{,}4$–$0{,}5$ a $\delta\approx0{,}5$–$0{,}6$ téměř přesně naplňuje (Gatheral Sec. 6–7).
4. **Rozpad řeší zbytek.** Bacry: po metapříkazu klesá dopad zpět, na idiosynkratické složce do dvanácti dnů k nule. To je rozpor s „AC trvalým“ jen zdánlivě:
   AC definuje trvalý dopad na horizontu obchodu (hodiny až dny), ne na týdny; v Almgrenových datech je trvalá složka odhadována proti pozdější ceně, v Bacryho po očištění od tržní složky. Různá definice horizontu a očištění ⇒ různé „trvalé“.

**Nevyřešené (poctivě):** exponent závislosti na délce provedení. Almgren: $T^{-0{,}6}$ (dočasná složka), Bacry: $T^{-0{,}25}$, Tóth (kap. 01): dopad „nezávisí na době provedení v prvním přiblížení“. Tři různé hodnoty.
Možná vysvětlení (ODHAD, netestováno): Almgren mísí trvalou složku, která T nezávisí; Bacry ukazuje, že se v datech jedná o slabý efekt s velkým rozptylem; liší se definice „objemového času“.

---

## Nesrovnalosti a chyby ve zdrojích
1. **Datum AC:** Journal of Risk 3(2), 5–39 uvádí Wikipedia jako 2001 (DOI 10.21314/JOR.2001.041); zadání a mnoho citací říká 2000 (pracovní verze 1999/2000, PDF datováno „Dec 2000“). Citovat jako Almgren & Chriss (2001), prac. verze 2000.
2. **Exponent dočasného dopadu:** Almgren a kol. 2005 zamítají $\beta=1/2$ na 95 % ($\beta=0{,}600\pm0{,}038$); Bacry odhaduje 0,54 / 0,45 / 0,40 podle metody (log-log / L2 / L1); Tóth ~0,5. Rozdíly jsou způsobeny metodou odhadu, daty (broker, region, rok) a definicí proměnné (rychlost vs. celkový $Q/V$).
3. **Závislost na délce provedení** $T$: $-0{,}6$ (Almgren, rychlostní člen), $-0{,}25$ (Bacry), „žádná“ (Tóth). Nevyřešeno.
4. **Trvalý dopad:** Almgren 2005 $\alpha\approx0{,}9$ (fixováno 1), nenulový $\gamma=0{,}314$; Bacry: po očištění o tržní složku nulový po ~12 dnech. Závisí na horizontu a očištění.
5. **Almgren 2005 – zmírnění:** v extraktu je $\delta=0{,}267\pm0{,}22$ s obrovskou chybou a přesto fixováno na $1/4$; rozptyl $\Theta/V$ faktoru není silně podpořen daty (autoři sami fixují).
6. **Gatheral a empirie:** u autora je $\gamma+\delta\approx1$ „téměř rovnost“, což znamená, že empirické odhady leží přímo na hranici; malá chyba v exponentu ($\gamma=0{,}4$ vs. 0,415) by znamenala porušení. Autor vysvětluje slippage; neověřeno.
7. **Označení:** $\gamma$ ve třech zdrojích znamená tři různé věci (koeficient trvalého dopadu / exponent rozpadu / exponent participace); $\kappa$ u AC (urgentnost) vs. $r$ u OW (odolnost) nejsou totéž, i když oba jsou „rychlost relaxace“.
8. **Extrakce Obizhaeva–Wang:** koeficienty Prop. 3 a „konvenční“ náklad v extraktu poškozené; nepoužívat bez ověření v PDF.
9. **Bacry:** zápis $\eta\approx\sqrt{R/T}^{\,0{,}25}$ byl chyba výtahu; originál: $\eta\simeq\sqrt R/T^{0{,}25}$ (**ověřeno cyklus 4**). Překlep v originále: $\gamma_{(tr)}$ 0,64 vs. 0,68 (viz §5). Bacry cituje AC jako Almgren & Chriss (2000), J. Risk 3(2):5–39 a Almgren a kol. (2005b) jako Risk 18:57–62.

---

## Syntéza
1. Exekuce je kompromis dvou sil: náklad dopadu roste s rychlostí, riziko roste s dobou. U AC je řešením $\sinh$ s **jedinou škálou $\theta=1/\kappa$ nezávislou na $T$**; $\lambda\to0$ dává TWAP.
2. AC je lineární kvůli tractabilitě; sama empirie (Almgren 2005) dává konkávní dočasný dopad $\beta\approx0{,}6$ a lineární trvalý. Odmocninový zákon není v rozporu, je to dočasná složka.
3. **Trvalý nelineární dopad je v rozporu s bezarbitráží** (Gatheral); proto je konkávnost vždy spojena s rozpadem a $\gamma+\delta\ge1$.
4. Empirie leží na hranici bezarbitráže ($\gamma\approx0{,}4$–$0{,}5$, $\delta\approx0{,}5$–$0{,}6$); trh „šetří“ manipulaci jen těsně.
5. OW: dopad drží v knize a relaxuje; optimum = blok na začátku + rovnoměrný tok + blok na konci, $x_0=x_T=X_0/(rT+2)$. Rozdíl od AC je v tom, co je penalizováno (rychlost vs. zbytkový stav).
6. Bacry: transientní dopad během provedení $\propto s^{0{,}5\text{–}0{,}8}$, po provedení pomalý rozpad, na denním měřítku žádný trvalý dopad na idiosynkratickou část. To zhruba odpovídá bezarbitrážnímu obrazu s rozpadem.
7. Žádný z modelů nemá uzavřenou kalibraci na krypto; všechna čísla jsou akciová (USA 2001–2003, Evropa 2010).

## Implikace pro náš projekt (jen poznámka)
- Při $Q/V\sim10^{-6}$ je dopad pod jakýmkoli rozumným odhadem spreadu. **ODHAD (hrubý, ne ze dat):** odmocnina s $Y\sim1$ a $\sigma=3\,\%$/den ≈ $3\cdot10^{-5}$ = 0,3 bp; Almgrenova rychlostní formule ($\eta=0{,}142$, $\beta=0{,}6$, $T=1$ den) dává ≈ $1\cdot10^{-6}$ = 0,01 bp.
  Rozdíl 30× vznikne extrapolací o několik řádů pod rozsah dat (Tóth: $Q/V$ od $10^{-4}$) a ukazuje, že na našich objemech je extrapolace neověřená. Dominuje spread, poplatek a skluz, ne dopad.
- Optimální rozdělení (AC, OW) pro nás tedy téměř nemá smysl; relevantní je „kdy“ obchodovat (spread, hloubka, funding), ne „jak rozložit“.
- Pozor: dopad v krypto perp na burze je jiný (funding, likvidace, jiný poměr hloubky ku objemu); akciová čísla nepřenášet.

## Prostudované zdroje
| Zdroj | URL | Hloubka čtení |
|---|---|---|
| Almgren, Chriss (2001, prac. verze 2000), *Optimal execution of portfolio transactions*, J. Risk 3(2) | https://www.smallake.kr/wp-content/uploads/2016/03/optliq.pdf (kopie; DOI 10.21314/JOR.2001.041) | extrakce celého textu nástrojem (model, hranice, trajektorie, příklad, omezení); odvození a příklad jsem přepočetl; ne doslova; **cyklus 4: originál nedostupný (host zablokován), NEOVĚŘENO proti PDF** |
| Almgren, Thum, Hauptmann, Li (2005), *Direct estimation of equity market impact*, Risk | https://www.cis.upenn.edu/~mkearns/finread/costestim.pdf | extrakce (data, odhady, finální rovnice); ne doslova; **cyklus 4: originál nedostupný (host zablokován), NEOVĚŘENO proti PDF; pouze vedlejší potvrzení: Bacry 2015 uvádí Almgren a kol. 2005b s mocninou 0,6 a Risk 18:57–62** |
| Obizhaeva, Wang (2013), *Optimal trading strategy and supply/demand dynamics*, J. Financial Markets 16(1) | https://pages.nes.ru/aobizhaeva/OW-2013.pdf | extrakce (model, Prop. 1–3, Tab. 1–2); koeficienty částečně poškozené; čísla Tab. 1 jsem přepočetl; **cyklus 4: originál nedostupný (host zablokován), NEOVĚŘENO proti PDF** |
| Gatheral (2010), *No-dynamic-arbitrage and market impact*, Quantitative Finance 10(7), 749–759 | https://scispace.com/pdf/no-dynamic-arbitrage-and-market-impact-qft5di1fh4.pdf (kopie; DOI přes RePEc) | extrakce Sec. 2–7; neověřena kopie vůči vydané verzi; **cyklus 4: originál nedostupný (host zablokován); jediné potvrzení: Bacry 2015 cituje Quantitative Finance 10(7):749–759** |
| Bacry, Iuga, Lasnier, Lehalle (2015), *Market impacts and the life cycle of investors orders*, Market Microstructure and Liquidity | https://arxiv.org/abs/1412.0217 (PDF: https://arxiv.org/pdf/1412.0217) | abstrakt + extrakce celého textu (data, regrese, HIM, omezení); **cyklus 4: ověřeno proti originálnímu arXiv PDF (pdftotext, Tab. 1–3, rce 7, 11–18, závěr), kromě Appendixů A–B (důkazy, definice algoritmů)** |
| Tóth a kol. (2011), PRX 1, 021006 | viz kap. 01 | převzato z kap. 01, ne znovu čteno |

## Otevřené otázky → další cyklus
1. **Doslovné ověření** poškozených rovnic OW (Prop. 3, Eq. 26) v originálním PDF (**cyklus 4: nesplněno**: síť sandboxu zablokovala pages.nes.ru, cis.upenn.edu, smallake.kr, math/courant.nyu.edu, mfe.baruch.cuny.edu; je nutné jiné povolené zrcadlo nebo povolení hostu). Zápis u Bacry je v cyklu 4 vyřešen (viz oprava výše).
2. **Nelineární dopad a exekuce:** Almgren (2003), *Optimal execution with nonlinear impact functions and trading-enhanced risk*, Appl. Math. Finance 10(1) [citace jen z Wikipedie; neověřeno].
3. **Transientní dopad a optimální exekuce:** Gatheral, Schied (2013), *Dynamical models of market impact and algorithms for order execution* (Handbook on Systemic Risk) a Alfonsi, Schied, Schulz (2007/2010) [jen jméno z reference u Gatherala; neověřeno].
4. **Krypto empirie:** studie *A Million Metaorder Analysis of Market Impact on the Bitcoin* (arXiv 1412.4503; Donier a Bonart, v3 září 2015 [OVĚŘENO cyklus 4: titulní strana PDF]; v cyklu 4 čten jen abstrakt: čtvercový zákon „na čtyři dekády“, bez čísel koeficientu) – ověřit exponent a koeficient na BTC.
5. **Tři různé exponenty $T$:** nová studie Bouchaud a kol. / Zarinelli, Treccani, Farmer, Lillo (2015), *Beyond the square root: evidence for logarithmic dependence of market impact on size and participation rate* [**OVĚŘENO cyklus 4: Bacry a kol. 2015, seznam literatury, uvádí „In preparation“; obsah studie dosud nečten, tedy tvrzení „testuje odmocninu proti logaritmu“ vychází jen z názvu**] – testuje odmocninu proti logaritmu.
6. Bouchaud, Bonart, Donier, Gould (2018), *Trades, Quotes and Prices* (kniha, kapitoly o dopadu) – jen pokud je dostupná volná verze; **Z PAMĚTI – ověřit** [cyklus 4: NEOVĚŘITELNÉ, zdroj nebyl stahován (kniha, neexistuje oficiální volné PDF dohledané v tomto cyklu)].

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/Gamma a dealeři|Gamma a dealeři]] · [[Mapa/Pojmy/Náklady a skluz|Náklady a skluz]] · [[Mapa/Pojmy/Volatilita|Volatilita]]
- **Vedlejší kapitoly:** [[knihovna/kvant/04-market-making|04 Optimální market making]] · [[knihovna/kvant/06-hawkes|06 Hawkesovy procesy v toku příkazů]] · [[knihovna/kvant/README|Kvantová znalostní báze („mozek“ – mikrostruktura, HFT,…]]
- **Zmiňuje ji:** [[knihovna/kvant/README|Kvantová znalostní báze („mozek“ – mikrostruktura, HFT,…]]
<!-- /souvisi -->
