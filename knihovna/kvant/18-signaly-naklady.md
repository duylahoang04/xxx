---
kapitola: 18
tema: Optimální obchodování se signály a náklady (aim portfolio, rychlost obchodování, alpha decay, exekuce se signálem, implementační deficit vs. obrat)
cyklus: 4
datum: 2026-12-17
navazuje_na: 05 (optimální exekuce, transientní dopad Obizhaeva–Wang / Gatheral), 09 (statistika, přeučení)
---

# 18 Signály, náklady a rychlost obchodování

**Poznámka k poctivosti čtení.** Originální PDF z arXivu jsem stáhl `curl` a četl `pdftotext -layout` + `grep`/výřezy: Lehalle–Neuman (1704.00847), Chan–Sircar–Zimbidis (2507.17162), Neuman–Voß (2002.09549), Bechler–Ludkovski (1409.2618).
**Hlavní zdroje této kapitoly (Gârleanu–Pedersen, Cartea–Jaimungal, Collin-Dufresne–Daniel–Sağlam, Novy-Marx–Velikov) se mi nepodařilo stáhnout**: hostitelé NBER, SSRN, Oxford ORA, NYU a CBS jsou v této relaci zablokovaní (HTTP 403 / DNS). Jejich obsah je buď (a) rekonstruován z doslovného textu sekundárního článku, který GP řešení přepisuje (Chan et al., sekce 2), nebo (b) z paměti a nese značku **[Z PAMĚTI – ověřit]**. Co je moje vlastní odvození, je tak označeno a je zkontrolováno numericky.

## 0. Jaký problém řešíme
Kapitola 05 řešila: máme splnit pevný objem $X$ do času $T$. Zde je otázka jiná a pro nás důležitější: **máme předpověď výnosu (signál) a obchodování stojí peníze; jak rychle a jak daleko od „ideální“ pozice se smíme pohybovat?** Bez nákladů bychom držely pozici úměrnou signálu (Markowitz). S náklady je ta pozice drahá a signál navíc vyprchává (alpha decay). Zdroje dávají tři odpovědi:
1. Gârleanu–Pedersen (GP): pozice se táhne **částečně** k „cílové“ pozici (aim), která je vážený průměr dnešní a očekávaných budoucích Markowitzových pozic. Rychlost tahu určují náklady a riziko.
2. Lehalle–Neuman (LN), Neuman–Voß (NV): stejný problém při **exekuci** velkého příkazu, kde signál mění tempo a může vést i k nákupu při prodejním příkazu.
3. Novy-Marx–Velikov (NMV): empirický pohled; zisk strategie po nákladech závisí na **obratu**, nikoli na hrubé alfě.

---

## 1. Gârleanu–Pedersen: aim portfolio a rychlost obchodování

**Stav zdroje.** Původní článek (JF 2013, NBER w15205) jsem nenačetl (403). Níže jsou rovnice z **doslovného textu Chan–Sircar–Zimbidis (CSZ), sekce 2.1–2.6**, kteří GP model přepisují (pro jeden aktivum, jeden prediktor; CSZ ho označují jako GP 2013, 2016, tedy směs dvou článků, viz Nesrovnalosti). Struktura „aim a rychlost“ odpovídá GP, mechanismus převzatý z CSZ.

**Model (CSZ rov. 1–7).** Pozice $q_t$, obchodní rychlost $u_t$:
$$dq_t=u_t\,dt\quad(1),\qquad TC_{\text{inst}}(u_t)=\tfrac K2u_t^2\quad(2),$$
trvalý (přetrvávající) dopad $l_t$ s rozpadem $\beta$ a likviditou $\lambda$:
$$dl_t=-\beta l_t\,dt+\lambda\,dq_t\quad(3),\qquad dP_t=\alpha_t\,dt+\sigma\,dB_t\quad(5),$$
$$\alpha_t=\bar\alpha+x_t,\qquad dx_t=-\kappa x_t\,dt+\sqrt{\eta}\,dW_t\quad(6).$$
Proměnné: $x_t$ je signál (střední očekávaný výnos na jednotku času) s mean-reversion $\kappa$ (poločas $\ln2/\kappa$), $\gamma$ averze k riziku, $\rho$ diskont, $K$ koeficient dočasných nákladů. Cíl (text pod rov. 7):
$$\max_u\ \mathbb E\!\int_0^\infty e^{-\rho s}\Big(q_sx_s-\beta q_sl_s-\lambda q_su_s-\tfrac\gamma2\sigma^2q_s^2-\tfrac K2u_s^2\Big)ds .$$
Platí (CSZ, sekce 2.5, ansatz 12): $v=-\tfrac12A_{qq}q^2+\tfrac12A_{ll}l^2+\tfrac12A_{xx}x^2+A_{ql}ql+A_{qx}qx+A_{xl}xl+A_0$, optimální rychlost $u^*=\frac1K(\lambda q+v_q+\lambda v_l)$ a po úpravě
$$u^*=r\,(\text{aim}_t-q),\qquad r=\tfrac1K(A_{qq}-\lambda-\lambda A_{ql}),\quad \text{aim}_t=\frac{(A_{ql}+\lambda A_{ll})l_t+(A_{qx}+\lambda A_{xl})x_t}{A_{qq}-\lambda-\lambda A_{ql}}\quad(20).$$
**Rychlost $r$ je tedy sama funkcí nákladů a rizika, cíl je funkcí signálu (a případně aktuálního dopadu $l$).**

**Případ bez trvalého dopadu ($\lambda=\beta=0$), CSZ rov. 21 a text pod ní.** Algebraický systém má uzavřené řešení:
$$A_{qq}=\tfrac K2\Big(\sqrt{\rho^2+\tfrac{4\gamma\sigma^2}{K}}-\rho\Big),\quad A_{qx}=\frac{1}{\kappa+\rho+A_{qq}/K},\quad A_{xx}=\frac{A_{qx}^2}{K(2\kappa+\rho)}.$$
(Zápis $A_{qx}$ v PDF je „$1/(\kappa+\rho+A_{qq}/K)$“, což jsem ověřil dosazením do druhé rovnice systému 21.)

**Moje odvození (z výše uvedených rovnic; není to přepis).** Označme $r=A_{qq}/K$. Z kvadratické rovnice $A_{qq}^2/K+\rho A_{qq}=\gamma\sigma^2$ plyne $\gamma\sigma^2=A_{qq}(r+\rho)$ a $r=\tfrac12\big(\sqrt{\rho^2+4\gamma\sigma^2/K}-\rho\big)$. Cíl pak je
$$\text{aim}_t=\frac{A_{qx}}{A_{qq}}x_t=\frac{x_t}{A_{qq}(r+\rho+\kappa)}=\underbrace{\frac{x_t}{\gamma\sigma^2}}_{m_t\ \text{(Markowitz)}}\cdot\frac{r+\rho}{r+\rho+\kappa}.$$
Interpretace: $\frac{r+\rho}{r+\rho+\kappa}=\int_0^\infty (r+\rho)e^{-(r+\rho)s}e^{-\kappa s}ds$, tedy aim je **vážený průměr očekávaných budoucích Markowitzových pozic** $\mathbb E[m_{t+s}]=e^{-\kappa s}m_t$ s váhami $e^{-(r+\rho)s}$. Přesně tuto větu (aim = vážený průměr současné a budoucích očekávaných Markowitzových pozic) uvádí GP jako hlavní výsledek **[Z PAMĚTI – ověřit v originálu, Theorem 1 / Proposition 2]**; zde plyne z CSZ rovnic pro OU signál.

**Důsledky pro „alfu s různým poločasem rozpadu“.** Mějme více signálů $x^{(i)}$ s rychlostmi $\kappa_i$ a stejnou $r$. Díky lineárnímu řešení (superpozice, odpovídá GP s vektorem prediktorů **[Z PAMĚTI – ověřit]**) platí
$$\text{aim}=\sum_i m^{(i)}_t\,\frac{r+\rho}{r+\rho+\kappa_i}.$$
- Rychle se rozpadající signál ($\kappa_i\gg r+\rho$) dostane váhu $\approx(r+\rho)/\kappa_i$, tedy téměř nulovou: nevyplatí se za ním běhat, než se pozice dotáhne, signál už je pryč.
- Pomalý signál ($\kappa_i\ll r+\rho$) dostane váhu blízko 1.
- Hranice $K\to0$ (zadarmo) dává $r\to\infty$ a váha $\to1$ pro všechny: Markowitz.
- Hranice $K\to\infty$: $r\to0$, $r=\tfrac12(\sqrt{\rho^2+4\gamma\sigma^2/K}-\rho)\approx\gamma\sigma^2/(K\rho)$ (rozvoj pro velké $K$), pozice se téměř nehýbe.
- Pro $\rho\to0$: $r=\sigma\sqrt{\gamma/K}$. Rychlost přizpůsobení tedy roste s volatilitou a averzí k riziku a klesá s odmocninou nákladu.

**Odvozená statistika obratu (moje odvození, ověřeno simulací).** Pro $\lambda=0$ je $u=r(c\,x-q)$ s $c=\text{aim}/x$ a $\mathrm{Var}(x)=\eta/(2\kappa)$. Spektrální/korelační výpočet dává
$$\mathrm{Var}(q)=c^2\mathrm{Var}(x)\frac{r}{r+\kappa},\qquad \mathbb E[u^2]=r^2c^2\mathrm{Var}(x)\frac{\kappa}{r+\kappa}.$$
Simulace (Euler, $\kappa=0{,}3,\ \eta=1,\ r=0{,}7,\ c=2$, $4\cdot10^5$ kroků): $\mathbb E[u^2]=1{,}007$ vs vzorec $0{,}980$; $\mathrm{Var}(q)=4{,}74$ vs $4{,}67$ (odchylka v rámci šumu simulace, zhruba 3 %). Znamená to: **obrat (rychlost obchodů) roste s $\kappa$ ve tvaru $\kappa/(r+\kappa)$ a očekávané kvadratické náklady $\tfrac K2\mathbb E[u^2]$ jsou přímo spočitatelné z parametrů signálu**. Rychlejší signál generuje víc obratu, ale pozice jej stejně nestíhá.

**Předpoklady a omezení (GP / CSZ).** Aritmetické ceny (Brownův pohyb, ne geometrický), kvadratické náklady $\tfrac K2u^2$ (proti poplatkům ve tvaru $|u|$ nebo spreadu), konstantní $\sigma$ a $K$, lineární dopad, nekonečný horizont, mean-variance kritérium, signál známe (parametry $\kappa,\eta$ neodhadujeme). Pro nenulové $\lambda,\beta$ CSZ píší, že systém (13)–(19) „in general, no closed-form solution“; unikátní kladné řešení existuje pro dostatečně velké $\gamma$ (poznámka pod rov. 19, odkaz na GP). Pro malý dopad zavádějí rozvoj v $\theta$ (sekce 2.6), nultý řád = GP bez dopadu.

**Stochastická volatilita (CSZ sekce 6, doslova).** Oprava druhého řádu při rychle mean-reverting volatilitě zvyšuje v simulaci $T=2$ roky průměrný PnL o **53,27 bps** proti konstantní-vol strategii při $Y_0=0{,}4$; při pomalém faktoru (Tabulka 2) průměr 34,3 bps při $Z_0=0{,}1$ (směrodatná odchylka 235,8 bps) a 0,68 bps při $Z_0=0{,}6$. **Jde o syntetické simulace s parametry bez vazby na reálná data** (např. $\gamma=5,\ K=1$) a o PnL v jednotkách modelu; použitelné jen jako řád citlivosti.

---

## 2. Režimy likvidity (Collin-Dufresne–Daniel–Sağlam)
**Stav zdroje.** Nenačteno (SSRN/JFE nedostupné). Z doslovného textu CSZ, Tabulka 1: model „Collin-Dufresne et al. (2020)“ je spojitý/diskrétní, ceny Markovský přepínací model, kvadratické náklady, žádný trvalý dopad, mean-variance cíl, analytické řešení. Zbytek je z paměti.
- **[Z PAMĚTI – ověřit]** Likvidita (koeficient nákladů) se přepíná mezi režimy podle Markovova řetězce; optimální aim a rychlost závisí na očekávaných **budoucích** nákladech. Když se čeká zlevnění obchodování, je optimální počkat s dotahováním; když se čeká zdražení, dotahovat dřív.
- Rozdíl proti GP: GP má konstantní $K$; zde $K_t$ náhodné, takže „rychlost“ $r$ není konstanta.
- Praktický záchytný bod: pokud se náklady mění po režimech (např. spread, hloubka knihy v asijské vs americké seanci), je taková $K_t$ první kandidát na rozšíření; nic jsem neověřil číselně.

---

## 3. Lehalle–Neuman: signál v exekuci s transientním dopadem

**Hloubka čtení:** abstrakt, Sekce 1–4 (model, věty, empirie), část důkazů vynechána. Všechny rovnice níže jsou přepsané z PDF.

**Problém.** Prodat $x>0$ do času $T$. Cena bez dopadu má drift = signál:
$$dP_t=I_t\,dt+dM_t,\qquad S_t=P_t+\int_{\{s<t\}}G(t-s)\,dX_s\quad(2.2),$$
kde $I$ je homogenní Markovův proces (signál), $M$ martingal, $X_t$ držba, $G$ jádro rozpadu dopadu, $G(0)=\lim_{t\downarrow0}G(t)$. Očekávané náklady plus riziko (rov. 2.4/2.6 pro deterministické strategie):
$$\int_0^T\!\!\int_0^t \mathbb E_\iota[I_s]\,ds\,dX_t+\tfrac12\iint G(|t-s|)\,dX_s\,dX_t+\phi\int_0^TX_t^2dt .$$
**Věta 2.3:** pro kladně definitní $G$ existuje nejvýše jeden minimalizér. **Věta 2.4:** $X^*$ je minimum, právě když existuje konstanta $\lambda$ taková, že
$$\int_0^t\mathbb E_\iota[I_s]\,ds+\int G(|t-s|)\,dX^*_s-2\phi\int_0^tX^*_s\,ds=\lambda\quad\forall t\in[0,T]\quad(2.7).$$
**OU signál a exponenciální jádro (Coroll. 2.7):** $dI_t=-\gamma I_t\,dt+\sigma\,dW_t$ (2.8), $G(t)=\kappa\rho e^{-\rho t}$, $\phi=0$; řešení (2.9) je **lineární v $x$ i v $\iota$** (explicitní tvar je v PDF; pdftotext jej rozbil, proto jej nepřepisuji celý). Důležité tvrzení textu k Obr. 1: je-li počáteční signál proti směru obchodu ($\iota>0$ při prodeji), obchodování **začíná nákupem** a rychlost později mění znaménko; je-li signál po směru, většina zásob se prodá před $T/2$. Strategie tudíž **není monotónní**, což LN označují za možnou price manipulation (Remark 2.10), v rozporu s bezsignálním případem (Gatheral–Schied–Slynko, Thm 2.20 citovaný v LN).

**Okamžitý dopad (Sekce 3, rámec Cartea–Jaimungal).** $G=\kappa\delta_0$, $S_t=P_t-\kappa r_t$, cíl
$$V^r=\mathbb E\Big[C_T-\phi\int_t^TX_s^2ds+X_T(P_T-\varrho X_T)\Big]\quad(3.3).$$
HJB (3.4), řešení (3.5) $V=c-xp+v_0+xv_1+x^2v_2$, optimální rychlost (Prop. 3.2)
$$r^*_t=-\frac1{2\kappa}\Big(2v_2(t)X_t+\int_t^Te^{\frac1\kappa\int_t^sv_2(u)du}\,\mathbb E_{t,\iota}[I_s]\,ds\Big).$$
Pro OU signál (Coroll. 3.3) se $\mathbb E_{t,\iota}[I_s]=I_te^{-\gamma(s-t)}$. Při $\phi=\varrho=0$ (Remark 3.4, rov. 3.6):
$$r^*_t=-\frac{I_t}{2\kappa\gamma}\big(1-e^{-\gamma(T-t)}\big).$$
Čtení: rychlost prodeje je **úměrná okamžitému signálu a faktoru $1-e^{-\gamma(T-t)}$**, tj. součtu očekávaného driftu přes zbývající horizont. Kladný signál (cena poroste) znamená zpomalit prodej, nebo i nakupovat. To je to samé, co v GP dělá $\frac{r+\rho}{r+\rho+\kappa}$: **jak daleko do budoucna má signál váhu, určuje jeho poločas rozpadu** ($\gamma$ zde, $\kappa$ v GP).

**Důležitý rozdíl mezi dvěma rámci (Remark 3.6).** Transientní dopad dává **časově nekonzistentní** problém: opakované řešení na $[t,T]$ s novým $I_t$ neminimalizuje původní funkcionál. Strategie (2.9) používá jen $I_0$; adaptivní verze je jen aproximace (Remark 2.9). Pro okamžitý dopad je strategie adaptivní a konzistentní.

**Empirie (Sekce 4).** NASDAQ OMX Stockholm, 13 akcií, leden–září 2013, 180 obchodních dnů, „více než 9 miliard“ transakcí (text úvodu; Tabulka 2 uvádí 359 tis. až 927 tis. spárovaných obchodů na akcii, takže „9 miliard“ je v rozporu s tabulkou, viz Nesrovnalosti). Signál = nerovnováha nejlepších kotací (imbalance). Odhady OU (sekce 4.2, text): na škále 35 s neboli 7 obchodů $\gamma\approx0{,}92$, $\sigma\approx0{,}22$; okamžitý dopad $\kappa$ děleno průměrným spreadem je kolem 0,1 (Tabulka 9). Tabulka 3 a Obr. 9: HF proprietary traders obchodují více po směru nerovnováhy, HF market makeři méně, institucionální brokeři jsou na signál nejméně citliví. **Neprokázáno, že signál je po nákladech ziskový**; LN výslovně říkají, že nejde o ekonometrickou studii.

---

## 4. Neuman–Voß: signál-adaptivní exekuce s dočasným i transientním dopadem

**Hloubka čtení:** abstrakt, sekce 1–4 (věta, ilustrace), důkazy nečteny. Odpovídá na otevřenou otázku LN.

Cena $P$ nese obecný signál $A$ (konečná variace); skutečná cena $=P_t-\kappa Y^u_t-\lambda u_t$ s transientní distorzí $Y$ a rychlostí rozpadu $\rho$. Cíl (2.6):
$$J(u)=\mathbb E\Big[\int_0^T(P_t-\kappa Y^u_t)u_t\,dt-\lambda\int_0^Tu_t^2dt+X^u_TP_T-\phi\int_0^T(X^u_t)^2dt-\varrho(X^u_T)^2\Big].$$
**Věta 3.2:** existuje jediná optimální strategie, v **zpětnovazebním lineárním tvaru** (3.6)
$$\hat u_t=v_0(T-t)\Big[v_1(T-t)X_t+v_2(T-t)Y_t+\tfrac1{2\lambda}\,(\text{očekávané budoucí změny signálu, vážené}\ \tfrac{S_{4,3}}{S_{4,4}},\tfrac{G_3}{G_3})\Big],$$
kde $v_i$ plynou z maticové exponenciály $S(t)=e^{Lt}$, $L$ matice 4×4 (3.1). Hlavní sdělení (text pod větou): **transientní zkreslení ceny $Y$ je sám o sobě predikátor budoucí změny ceny**; strategie vyvažuje využití signálu proti nákladu transientní výchylky. Pro OU signál (4.1)–(4.2) jsou parametry ilustrace $\kappa=\gamma=\rho=1,\ \lambda=0{,}5,\ \phi=0{,}1,\ \varrho=10,\ \iota=1,\ \beta=0{,}1,\ \sigma=0{,}5$, $T=10$, $x=10$. Je to jen ilustrace na vymyšlených parametrech. Zjištění z Remark 3.4: pro $\kappa\to0$ se vrací LN (Markovovský případ) a Belak et al. (2017).

**Vztah ke GP.** NV vybudovali konečně-horizontový, signál-adaptivní protějšek GP (jak sami píší v Remark 2.1.2). Struktura je shodná: lineární zpětná vazba na pozici, na dopad a na očekávané budoucí driftové signály.

---

## 5. Cartea–Jaimungal: tok objednávek jako signál (z paměti) a Bechler–Ludkovski
**Cartea–Jaimungal 2016 (Math. Financ. Econ. 10(3):339–364)**: PDF nedostupný (Oxford ORA 403). **[Z PAMĚTI – ověřit]** Výsledek je Almgren–Chriss exekuce opravená o vážený průměr budoucího očekávaného čistého order flow přes horizont. Search snippet (web search, nikoli čtení textu) uvádí totéž. LN sekce 3 přepisuje stejný rámec (okamžitý dopad + Markovův signál) a jeho výsledek (3.6) tomu odpovídá strukturou (vážená suma očekávaného signálu), takže kvalitativně je to ověřeno; přesné vzorce Cartea–Jaimungal ne.

**Bechler–Ludkovski (arXiv 1409.2618).** Hloubka čtení: abstrakt, úvod, sekce 2 (model). Order flow imbalance $Y$ jako OU, $dY_t^0=-\beta Y^0_t\,dt+\sigma\,dW_t$ (2), exekuce posouvá $Y$ rov. (3): $dY_t=-\beta Y_t\,dt-\phi(\dot x_t)\,dt+\sigma\,dW_t$. Náklad je $\int(g(\dot x_s)+\kappa Y_s^2+\lambda(x_s))ds$ (5), kde $\kappa Y^2$ je adverse selection při nevyvážené knize; horizont $T_0$ je endogenní. Rozdíl: zde order flow **není alfa, ale nákladový faktor** (toxicita), a zdroj sám říká, že OU je kompromis před kalibrací. Odhad stacionárního rozptylu $\sigma^2/(2\beta)\in[0{,}01;0{,}2]$ je uvedený jako očekávaný rozsah, ne jako měření.

---

## 6. Obrat, implementační deficit a náklady anomálií (Novy-Marx–Velikov)
**Stav zdroje.** NBER w20721 (RFS 2016, „A Taxonomy of Anomalies and Their Trading Costs“) nenačteno (403). Vše níže **[Z PAMĚTI – ověřit]**:
- Autoři berou anomálie (cca 20 známých akciových) a odhadují náklady z efektivních spreadů z odhadu Hasbroucka/Corwin–Schultz stylu; zjištění: **náklady rostou s obratem a zisk po nákladech klesá**; strategie s nízkým obratem přežívají, vysoký obrat ne.
- Mitigační techniky (buy/hold spready, tj. pásmo netrhat pozici, dokud signál neklesne pod širší práh) snižují obrat a náklady při nepatrně nižší hrubé alfě. **Konkrétní čísla (kolik bps, kolik anomálií přežilo) neuvádím, nemám je ověřená.**
- Souvislost s GP: buy/hold spread je heuristika, která je ekvivalentem „neobchoduj za signálem, jehož $\kappa$ je velké“ (viz sekce 1); GP ji odvozuje optimálně pro kvadratické náklady, NMV ji ukazují empiricky pro lineární náklady.

**Implementační deficit.** Obecná definice (Perold): rozdíl mezi výnosem papírového a skutečného portfolia **[Z PAMĚTI – ověřit]**. V rámci modelu ze sekce 1 je očekávaná cena obchodování na jednotku času $\tfrac K2\mathbb E[u^2]=\tfrac K2r^2c^2\mathrm{Var}(x)\frac{\kappa}{r+\kappa}$ (moje odvození), ale **celý deficit je nezávislý na hrubé alfě jen přes $c$**. Hrubý výnos aim portfolia roste s $c\cdot\mathrm{Var}(x)$, náklady s $c^2$; z toho je vidět, proč je velikost pozice u signálu s drahými obchody sublineární (kvadratické náklady přerostou lineární zisk). Konkrétní optimum $c$ jsem neřešil (to je právě GP aim).

---

## Nesrovnalosti a chyby ve zdrojích
1. **LN, Remark 2.8 vs úvod sekce 3.** Remark 2.8 říká, že pro $\rho\to\infty$ se dopad blíží okamžitému (Dirac), úvod sekce 3 říká „$G_\rho$ converges to Dirac's delta as $\rho\to0$“. Správně je $\rho\to\infty$ (rychlý rozpad); $\rho\to0$ by znamenalo trvalý dopad. Překlep v LN.
2. **LN, Obr. 2 a 3.** Text říká $X_0=10$, popisky obrázku $X_0=0$. Parametry Obr. 1 ($\gamma=0{,}9$) a Obr. 2 ($\gamma=0{,}1$) se liší faktorem 9, i když Obr. 1 prý „odpovídá empirickým parametrům z konce sekce 4.2“ ($\hat\gamma\approx0{,}92$); NV píší, že jejich $\beta=0{,}1$ je „podobný parametrům v [29]“. Tedy rychlost rozpadu signálu se v textech liší o řád a jednotka času není jasná (LN odhad je v „obchodech/35 s“, ilustrace v „bezrozměrném čase“).
3. **LN, úvod.** „9 miliard transakcí“ vs Tabulka 2 (stovky tisíc spárovaných obchodů na akcii, přibližně 8 milionů celkem). Řádově nesedí (pravděpodobně chybně „9 million“); neověřil jsem v jiné verzi.
4. **CSZ uvádějí GP „2013, 2016“ jako jeden model.** GP 2013 (JF) má kvadratické náklady a dopad v nákladové funkci, GP 2016 (JET, „Dynamic portfolio choice with frictions“) je obecnější; CSZ rovnice (3) s $\beta,\lambda$ nepochází z JF 2013 **[Z PAMĚTI – ověřit]**. Nelze tedy brát CSZ část s dopadem jako přepis GP 2013.
5. **CSZ, pdftotext.** Rovnice (21) vyšla v extrakci rozbitě; ověřil jsem ji algebraicky z řešení, které je v textu uvedené.
6. **Cartea–Jaimungal vs LN.** CJ používá okamžitý dopad a smooth terminal penalty (LN to potvrzují v úvodu), GSS/LN transientní dopad s fuel constraint; strategie nejsou přímo srovnatelné (Remark 3.6).

## Syntéza
1. **Aim = zředěný Markowitz**: faktor $\frac{r+\rho}{r+\rho+\kappa}$ (z CSZ rovnic, GP struktura) zmenšuje pozici podle poločasu signálu. Signál s poločasem hluboko pod dobou dotažení pozice má téměř nulovou hodnotu.
2. **Rychlost $r$ je daná poměrem rizika a nákladů**: $r=\tfrac12(\sqrt{\rho^2+4\gamma\sigma^2/K}-\rho)$. Nelze ji volit libovolně rychlou „podle signálu“.
3. **Obrat je spočitatelný**: $\mathbb E[u^2]=r^2c^2\mathrm{Var}(x)\kappa/(r+\kappa)$ (moje odvození, numericky ověřeno), takže náklady můžeme modelově odhadnout před obchodováním.
4. **V exekuci signál mění i znaménko**: LN ukazují, že při silném protisignálu je optimální nakoupit při prodejním příkazu. V praxi omezení (nesmí nakupovat) mění řešení; Bechler–Ludkovski mají omezení $\dot x\ge0$ (Remark 1).
5. **Transientní dopad je sám prediktor** (NV): opakované obchodování zkresluje cenu a tím vytváří vlastní krátkodobý signál; ignorovat jej lze jen při malých objemech.
6. **Časová nekonzistence** (LN Remark 3.6): u transientního dopadu přepočítávání plánu v čase není stejné jako původní optimální plán.
7. **Empirie je slabá**: LN mají 13 švédských akcií z 2013 a jen kvalitativní důkaz, NV a CSZ jsou syntetické simulace. Žádný z přečtených zdrojů nedává reálná čísla pro krypto.
8. **NMV (z paměti)**: v praxi rozhoduje obrat a práh obchodování, ne hrubá alfa; čísla chybí.

## Implikace pro náš projekt
BTC/ETH perp na denním horizontu přes prop firmu, objem kolem $10^{-6}$ denního objemu: dopad ($K,\lambda$) je zde zanedbatelný, **dominují poplatky, spread, funding a slippage při vstupu**, což jsou náklady lineární v $|u|$, ne kvadratické, takže GP rovnice nelze použít přímo. Z kvalitativních výsledků použitelné pro rozhodnutí: (a) váha signálu klesá s jeho rychlostí rozpadu vůči době, za kterou umíme pozici změnit; (b) stojí za to mít pásmo neobchodování (NMV, z paměti). Nic jsem netestoval.

## Prostudované zdroje
| Zdroj | URL | Hloubka čtení |
|---|---|---|
| Lehalle & Neuman, *Incorporating Signals into Optimal Trading*, Finance & Stochastics 2019 (arXiv v3, 2018) | https://arxiv.org/abs/1704.00847 | abstrakt, sekce 1–4 doslova (PDF text), důkazy nečteny |
| Chan, Sircar, Zimbidis, *Optimal Trading under Instantaneous and Persistent Price Impact, Predictable Returns and Multiscale Stochastic Volatility* (2025) | https://arxiv.org/abs/2507.17162 | abstrakt, sekce 1–2.6, 6, 7, Tabulka 1 doslova (GP přepis) |
| Neuman & Voß, *Optimal Signal-Adaptive Trading with Temporary and Transient Price Impact*, SIAM J. Fin. Math. 2022 | https://arxiv.org/abs/2002.09549 | abstrakt, sekce 1–4 doslova, důkazy nečteny |
| Bechler & Ludkovski, *Optimal Execution with Dynamic Order Flow Imbalance* (2014) | https://arxiv.org/abs/1409.2618 | abstrakt, úvod, sekce 2 doslova; zbytek nečten |
| Gârleanu & Pedersen, JF 2013, NBER w15205 | https://www.nber.org/papers/w15205 | **nenačteno (403), jen z paměti a přes CSZ** |
| Cartea & Jaimungal, Math. Financ. Econ. 2016 | doi:10.1007/s11579-016-0162-z (SSRN 2557457) | **nenačteno (403), jen search snippet + paměť** |
| Collin-Dufresne, Daniel, Sağlam, JFE 2020 | SSRN | **nenačteno, jen řádek v Tabulce 1 CSZ + paměť** |
| Novy-Marx & Velikov, RFS 2016, NBER w20721 | https://www.nber.org/papers/w20721 | **nenačteno (403), jen z paměti** |

## Otevřené otázky → další cyklus
1. Přečíst originál **GP 2013** (Theorem 1, vícesložkové alfy, Tab. 1 se 3 faktory): povolit hosta nber.org nebo použít Pedersenovu stránku; ověřit tvrzení o aim jako váženém průměru a vzorec rychlosti pro matici nákladů.
2. **Cartea–Jaimungal 2016**, přesný vzorec exekuce s order flow a jejich empirie (Nasdaq).
3. **Collin-Dufresne–Daniel–Sağlam 2020**: jak se mění aim při přepínání nákladů; numerika.
4. **Novy-Marx–Velikov 2016**: čísla (obrat, náklady, mitigace) a vztah k lineárním nákladům; navazuje na kap. 09 (přeučení při výběru anomálií).
5. **GP s lineárními (spread) náklady**: Muhle-Karbe–Reppen–Soner (2017, „A primer on portfolio choice with small transaction costs“) a Ekren–Muhle-Karbe (2019, „Portfolio choice with small temporary and transient price impact“, arXiv 1705.00672) **[Z PAMĚTI – ověřit autory a rok]**; relevantní pro náš případ lineárních poplatků.
6. **Abi Jaber–Neuman 2022** (arXiv 2211.00447): obecný propagátor se signálem, vazba na kap. 02.

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/Náklady a skluz|Náklady a skluz]] · [[Mapa/Pojmy/Gamma a dealeři|Gamma a dealeři]] · [[Mapa/Pojmy/Order flow|Order flow]]
- **Vedlejší kapitoly:** [[knihovna/kvant/17-cross-impact|17 Cross-impact a portfoliová mikrostruktura]] · [[knihovna/kvant/19-ml-lob-validace|19 Strojové učení na limitní knize: co z publikovaných čísel platí]] · [[knihovna/kvant/README|Kvantová znalostní báze („mozek“ – mikrostruktura, HFT,…]]
- **Zmiňuje ji:** [[knihovna/kvant/README|Kvantová znalostní báze („mozek“ – mikrostruktura, HFT,…]]
<!-- /souvisi -->
