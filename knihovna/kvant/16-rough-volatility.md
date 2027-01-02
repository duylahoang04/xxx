---
kapitola: 16
tema: Rough volatility a mikrostrukturní základy volatility – H≈0,1, RFSV, rough Heston jako limit Hawkesových procesů, ATM skew T^(H-1/2), kritika odhadu H, krypto
cyklus: 4
datum: 2026-12-17
navazuje_na: 06 Hawkes (kap. 06 §limit k hrubé volatilitě); 13 opce a vol surface; 09 statistika přeučení
---

# 16 Rough volatility a mikrostrukturní základy volatility

> Pravidlo poctivosti: čtyři hlavní zdroje a jeden krypto zdroj jsem stáhl jako originální PDF z arXivu a četl
> doslovně přes `pdftotext` a `grep` (rovnice a čísla níže jsou z těchto textů, číslo rovnice/sekce/strany uvádím).
> Co jsem odvodil sám, je **[ODVOZENO]**. Co jsem nečetl, je **[Z PAMĚTI – ověřit]**. Zejména **Bayer–Friz–Gatheral
> (rBergomi) není na arXivu a nečetl jsem ho**; vše o rBergomi je z paměti. Strojový výstup `pdftotext` občas zkomolí
> zlomky; kde jsem rovnici skládal z roztrhaného textu, je to řečeno.

## 0. Jaký problém řešíme
Tři otázky, které na sebe navazují:
1. **Jak „drsná“ je volatilita?** Gatheral–Jaisson–Rosenbaum (GJR 2014/2018) tvrdí, že $\log\sigma_t$ se chová jako
   fractional Brownian motion s Hurstovým exponentem $H\approx 0{,}1\ll 1/2$, ne jako difuze ($H=1/2$) ani jako
   „dlouhá paměť“ ($H>1/2$).
2. **Odkud by drsnost mohla pocházet?** El Euch–Fukasawa–Rosenbaum (EFR 2016) ukazují, že mikrostruktura
   (téměř nestabilní Hawkesovy procesy, těžký ocas jádra kvůli štěpení metaorderů, asymetrie bid/ask) dává v limitu
   (rough) Heston a páku (leverage). Tím se uzavírá kap. 06 (větvící poměr $n\to1$).
3. **Je to opravdu vlastnost spotové volatility, nebo artefakt odhadu?** Fukasawa–Takabatake–Westphal (FTW 2019)
   a Cont–Das (2022) míří na to, že $H$ se měří z **proxy** (realizované variance), nikoli z latentní $\sigma_t$.
   Spor je v literatuře otevřený; kapitola ho jen popisuje, nerozhoduje.

Význam pro opce (kap. 13): pokud $H<1/2$, ATM skew roste jako mocnina $T^{H-1/2}$ pro $T\to0$, což klasické
stochastické volatility (Heston, SABR) nedávají.

---

## 1. Empirický základ: škálování log-volatility (GJR 2014, §2)

### 1.1 Statistika
Pro log-volatilitu na mřížce kroku $\Delta$ (GJR §2.1, str. 7):
$$m(q,\Delta)=\frac1N\sum_{k=1}^{N}\big|\log\sigma_{k\Delta}-\log\sigma_{(k-1)\Delta}\big|^{q},\qquad N=\lfloor T/\Delta\rfloor,$$
a předpoklad (2.1): $N^{q s_q}\,m(q,\Delta)\to b_q$. Je-li $\log\sigma$ fBM s Hurstem $H$, platí $s_q=H$ pro všechna $q$.
Empiricky (str. 8–9): regrese $\log m(q,\Delta)$ na $\log\Delta$ dává
$$E\big[|\log\sigma_\Delta-\log\sigma_0|^q\big]=K_q\,\Delta^{\zeta_q},\qquad \zeta_q\approx qH \quad(\text{monofraktální škálování; (7.1) v závěru: }K_q\nu^q\Delta^{qH}).$$
- $\sigma_t$ … spotová volatilita (nepozorovaná); $q>0$ … řád momentu; $\Delta$ … lag ve dnech; $K_q$ … moment $q$ standardní normální veličiny
  (pro Gaussovské přírůstky; [ODVOZENO] z toho, že přírůstek fBM je $N(0,\nu^2\Delta^{2H})$).

### 1.2 Čísla (jen z textu GJR)
| Data | Proxy spotové volatility | $H$ |
|---|---|---|
| DAX futures, 1248 dní (2010–2014) | integrovaná variance 10–11 h, model s „uncertainty zones“ | 0,125 |
| Bund futures | totéž | 0,082 |
| S&P (3 540 dní, 2000–2014) | denní realizovaná variance (Oxford-Man) | 0,142 |
| NASDAQ | totéž | 0,139 |
| 21 indexů Oxford-Man (tab. B.1, $\zeta_q/q$) | denní RV | 0,10–0,16 (SPX 0,124–0,128, SSMI až 0,158, STOXX50E $q=3$: 0,101) |

Autoři sami: souhrnný rozsah $H$ je **0,06–0,2** (závěr) resp. 0,08–0,2 (úvod §1.4); v tab. B.2 (dvě poloviny vzorku) nejnižší hodnota 0,059 (AORD) a
$H$ bývá vyšší v druhé půli vzorku, která obsahuje krizi 2008 (§2.6). Přírůstky $\log\sigma_{t+\Delta}-\log\sigma_t$ jsou přibližně normální,
a normální fit pro $\Delta=1$ den přeškálovaný $\Delta^H$ sedí i pro $\Delta=5,25,125$ dní (obr. 2.7).

**Zkreslení proxy (přiznané autory).** Pro S&P/NASDAQ se jako proxy bere **celodenní** RV; „integrace je regularizující operace“, odhad $H$ je proto
zkreslen nahoru (§2.1). Simulace (§3.4, $H=0{,}14$, $\nu=0{,}3$, $\alpha=5\cdot10^{-4}$, 2 000 dní, tick $5\cdot10^{-4}$): jednohodinový odhad dává
$\hat H=0{,}16$, osmihodinové RV dává $\approx0{,}18$. Tedy bias **nahoru** při delším okně, ne dolů; to je opačný směr, než který později vyčítají FTW a Cont–Das (viz §5).

---

## 2. Model RFSV (GJR 2014, §3)

**Definice** (rovnice (3.3), (3.4), str. 14–15). Frakční Ornstein–Uhlenbeck:
$$X_t=\nu\int_{-\infty}^{t}e^{-\alpha(t-s)}\,dW^H_s+m,\qquad \sigma_t=e^{X_t},\quad H<\tfrac12,\ \alpha\ll 1/T,$$
tj. $dX_t=\nu\,dW^H_t-\alpha(X_t-m)\,dt$. Proměnné: $W^H$ … fBM s Hurstem $H$; $\nu>0$ … „vol of vol“ log-volatility; $\alpha>0$ … reverze (velmi pomalá,
čas reverze $1/\alpha\gg T$); $m$ … úroveň. Jde o model Comte–Renault (FSV) s **jediným** rozdílem $H<1/2$ místo $H>1/2$ (str. 15).

**Tvrzení 3.1** (str. 15): pro $\alpha\to0$ je $E[\sup_{t\le T}|X^\alpha_t-X^\alpha_0-\nu W^H_t|]\to0$; na horizontu $T$ se tedy $\log\sigma$ chová jako nestacionární fBM
(zjednodušení $\alpha=0$). Důsledek 3.1: $E|X^\alpha_{t+\Delta}-X^\alpha_t|^q\to\nu^qK_q\Delta^{qH}$.

**Odvozený pohled na „dlouhou paměť“ [ODVOZENO ze (3.5)–(7.1) a §4]**: kovariance je $\mathrm{Cov}[\log\sigma_t,\log\sigma_{t+\Delta}]\approx A-B\Delta^{2H}$ (§4, str. 23), tedy nestacionární
a bez pravé dlouhé paměti, ale klasické odhadovače (GJR §4) na simulovaných datech RFSV hlásí dlouhou paměť. Autoři z toho dělají vysvětlení, proč se „long memory
volatility“ považuje za stylizovaný fakt. K tomu sedí i jejich poznámka (str. 22): mezi horizontem 1 den a 5 let (1250 dní) se parametr měřítka násobí jen $1250^{0{,}14}\approx2{,}7$ — „volatilita přes 1 den vypadá jako volatilita přes dekádu“.

**Předpověď (GJR §5, tab. 5.1).** Poměr $P$ = MSE / rozptyl log-variance. Příklady (5 indexů, okno AR 500 dní): SPX, $\Delta=1$: AR(5) 0,317, AR(10) 0,318, HAR 0,314, RFSV 0,313;
$\Delta=20$: 0,764 / 0,694 / 0,656 / **0,606**; GDAXI2, $\Delta=20$: 0,661 / 0,590 / 0,550 / **0,498**. RFSV je lepší hlavně na delším horizontu, a to s jediným parametrem $H$ (HAR a AR mají koeficienty závislé na horizontu).
Omezení: jde o in-sample předpověď log-RV jednoho indexu na jednom období; nejde o obchodní výsledek a netestuje se tu nic po nákladech.

---

## 3. Mikrostruktura: Hawkes → Heston → rough Heston (EFR 2016)

Toto je přesný protějšek kap. 06; zde jen to, co jsem četl v EFR (arXiv 1609.05177, §2–3, celé znění vět).

### 3.1 Mikroskopický model (EFR §2.1)
Cena po ticích $P_t=N^+_t-N^-_t$ (počty up-ticků a down-ticků), dvourozměrný Hawkes s intenzitou
$$\begin{pmatrix}\lambda^+_t\\ \lambda^-_t\end{pmatrix}=\mu\begin{pmatrix}1\\1\end{pmatrix}+\int_0^t\phi(t-s)\begin{pmatrix}dN^+_s\\ dN^-_s\end{pmatrix}\quad\text{(rovnice (1))},\qquad \phi=\begin{pmatrix}\varphi_1&\beta\varphi_2\\ \varphi_2&\varphi_1+(\beta-1)\varphi_2\end{pmatrix}.$$
Čtyři vlastnosti, které se zakódují: (i) **vysoká endogenita** trhu; (ii) **žádná statistická arbitráž** ($\mu^+=\mu^-$ a $\varphi_1+\varphi_3=\varphi_2+\varphi_4$, tedy stejná střední intenzita up/down);
(iii) **asymetrie likvidity** bid/ask: $\varphi_3=\beta\varphi_2$ s $\beta>1$ (po up-ticku je menší pravděpodobnost dalšího up-ticku než po down-ticku dalšího down-ticku); (iv) **metaordery** = těžký ocas jader.

**Endogenita jako větvící poměr (str. 6–7).** Z clusterové reprezentace: migrant (exogenní příkaz) má v průměru $\sum_{k\ge1}\|\tilde\varphi\|_1^k=\|\tilde\varphi\|_1/(1-\|\tilde\varphi\|_1)$ potomků,
rodina má potomků plus jednoho migranta, takže **podíl endogenních příkazů je $\|\tilde\varphi\|_1$**. Mnohorozměrně se bere spektrální poloměr $S(\int\phi)=\|\varphi_1\|_1+\beta\|\varphi_2\|_1$.
Téměř nestabilní případ: $\phi^T=a_T\phi$, $S(\int\phi)=1$, $a_T\uparrow1$ (Předpoklad 2.1).

### 3.2 Limita s pákou: Heston (Věta 2.1)
Předpoklad 2.2: $T(1-a_T)\to\lambda$, $\mu_T=\mu$, $S(\int x\phi(x)dx)=m<\infty$ (lehký ocas); předpoklad 2.3: technické (omezenost $\psi^T=\sum_k(\phi^T)^{*k}$, derivace jader).
Přeškálovaná cena $\frac1TP^T_{tT}=\frac1T(N^{T,+}_{tT}-N^{T,-}_{tT})$ konverguje v Skorokhodově topologii (v distribuci) na Heston:
$$P_t=\frac{1}{1-(\|\varphi_1\|_1-\|\varphi_2\|_1)}\sqrt{\frac{2}{1+\beta}}\int_0^t\sqrt{X_s}\,dW_s,\qquad
dX_t=\frac{\lambda}{m}\Big((\beta+1)\frac{\mu}{\lambda}-X_t\Big)dt+\frac1m\sqrt{\frac{1+\beta^2}{1+\beta}}\sqrt{X_t}\,dB_t,\ X_0=0,$$
$$d\langle W,B\rangle_t=\frac{1-\beta}{\sqrt{2(1+\beta^2)}}\,dt.$$
(Rovnici jsem skládal z `pdftotext -layout` a `-raw`; zlomky byly roztrhané, struktura odpovídá případu $\beta=1$ shora v textu: $\frac{\lambda}{m}(\frac{2\mu}{\lambda}-X)$. Číslo věty 2.1, str. 9.)
**Klíčový výsledek:** $\beta=1$ (symetrie) dává korelaci 0, tedy žádnou páku; $\beta>1$ dává **zápornou korelaci** $\frac{1-\beta}{\sqrt{2(1+\beta^2)}}<0$. Páka tedy vzniká z asymetrie likvidity (iii), ne z účetní páky firmy.
Jádro tohoto výsledku pro $\beta=1$ je z Jaisson–Rosenbaum [43 v EFR]; já ho nečetl.

### 3.3 Limita s těžkým ocasem: rough Heston (Věta 3.1)
Předpoklad 3.1: existují $\alpha\in(1/2,1)$, $C>0$ tak, že $\alpha x^\alpha\int_x^\infty\lambda_1(s)ds\to C$ ($\lambda_1$ … první vlastní hodnota jádra), a
$T^\alpha(1-a_T)\to\lambda_*>0$, $T^{1-\alpha}\mu_T\to\mu$. Poznámka v textu: **odhadnuté $\alpha$ je v praxi blízko 1/2** (odkazy [8,34] v EFR).
Pak (konvergence jen ve smyslu konečně-rozměrných rozdělení, Poznámka 3.1) se $\sqrt{\tfrac{1-a_T}{\mu_T T^\alpha}}\,P_{tT}$ blíží
$$P_t=\frac{1}{1-(\|\varphi_1\|_1-\|\varphi_2\|_1)}\sqrt{\frac{2}{\beta+1}}\int_0^t\sqrt{Y_s}\,dW_s,$$
$$Y_t=\frac1{\Gamma(\alpha)}\int_0^t(t-s)^{\alpha-1}\lambda\big((1+\beta)-Y_s\big)ds+\frac1{\Gamma(\alpha)}\int_0^t(t-s)^{\alpha-1}\,\lambda\,c_\beta\sqrt{Y_s}\,dB_s,\qquad c_\beta=\sqrt{\tfrac{1+\beta^2}{\lambda_*\mu(1+\beta)}}\ \text{[tvar }c_\beta\text{ z roztrhané extrakce, neověřen]}$$
se stejnou korelací $\frac{1-\beta}{\sqrt{2(1+\beta^2)}}$, kde $\lambda=\alpha\lambda_*/(C\Gamma(1-\alpha))$.
**Pozor:** konstanta pod druhou odmocninou v $dB$ členu je v extrakci textu roztrhaná; přesný tvar (zejména to, co stojí ve jmenovateli a pod odmocninou) **[Z PAMĚTI – ověřit]** — záměrně nezapisuji jako ověřený.
Strukturálně jisté (čteno): jádro $(t-s)^{\alpha-1}$ v obou integrálech, $\alpha\in(1/2,1)$, a **Hölderova regularita $Y$ je $\alpha-1/2-\varepsilon$**; tail exponent $\alpha$ odpovídá Hurstovi $H=\alpha-1/2$ (porovnání s Mandelbrot–van Nessovou reprezentací (8): $\frac1{\Gamma(H+1/2)}\int(t-s)^{H-1/2}dW_s$).
Pro $\alpha\approx1/2$ je $H\approx0$ (hodně drsné). Pro $\alpha=1$ se vrací klasický Heston.

### 3.4 Ověření jinou cestou: rovnice (3) v El Euch–Rosenbaum (arXiv 1609.02108)
Definice rough Hestona (rovnice (3), str. 2):
$$dS_t=S_t\sqrt{V_t}\,dW_t,\qquad V_t=V_0+\frac1{\Gamma(\alpha)}\int_0^t(t-s)^{\alpha-1}\lambda(\theta-V_s)ds+\frac1{\Gamma(\alpha)}\int_0^t(t-s)^{\alpha-1}\lambda\nu\sqrt{V_s}\,dB_s,$$
$\alpha\in(1/2,1)$, korelace $\rho$ mezi $W,B$; trajektorie $V$ mají skoro jistě Hölderovu regularitu $\alpha-1/2-\varepsilon$; $\alpha=1$ je Heston (1). V textu výslovně: „$\alpha=0{,}6$ … Hurstův parametr roven 0,1“.
**Věta 4.1** (str. 17, rov. (23)–(24), pro $\rho\in(-1/\sqrt2,1/\sqrt2\,]$): charakteristická funkce $L_p(a,t)=E[e^{ia\log S_t}]$ je
$$L_p(a,t)=\exp\Big(\theta\lambda\,I^1h(a,t)+V_0\,I^{1-\alpha}h(a,t)\Big),$$
kde $h$ řeší **zlomkovou Riccatiho rovnici**
$$D^\alpha h(a,t)=\tfrac12(-a^2-ia)+\lambda(ia\rho\nu-1)\,h(a,t)+\frac{(\lambda\nu)^2}{2}h^2(a,t),\qquad I^{1-\alpha}h(a,0)=0$$
($I^r$ zlomkový integrál, $D^r$ zlomková derivace řádu $r$, (22)). Ekvivalentní Volterrova rovnice (25): $h(a,t)=\frac1{\Gamma(\alpha)}\int_0^t(t-s)^{\alpha-1}F(a,h(a,s))ds$.
Numericky se řeší frakční Adamsovou metodou (§5). Parametry v jejich obr. 1: $\lambda=2,\ \rho=-0{,}5,\ V_0=0{,}4,\ \nu=0{,}05,\ \theta=0{,}04$; pro $\alpha=1$ je ATM skew v $T$ plochý, pro $\alpha=0{,}6$ **exploduje pro $T\to0$** (jen z obrázku; čísla skew z grafu neuvádím).
**Pozn.:** hodnoty $V_0=0{,}4$ při $\theta=0{,}04$ jsou jejich volba pro ilustraci, ne kalibrace; kalibraci na reálných opcích tento článek nedělá.

---

## 4. ATM skew a rBergomi

**ATM skew** $\psi(\tau)=\partial_k\sigma_{BS}(k,\tau)|_{k=0}$ (GJR §1.3, str. 5): klasické SV modely dávají $\psi$ konstantní pro malé $\tau$ a součet klesajících exponenciál pro velké; **pozorované** S&P skew (20. 6. 2013, neparametrické odhady) je dobře fitováno $\psi(\tau)=A\tau^{-0,4}$ (jejich obr. 1.2).
GJR citují Fukasawu (martingalový rozvoj, §3.3 jeho práce, jen z GJR přečteno): FSV model s fBM s Hurstem $H$ dává pro malé $\tau$
$$\psi(\tau)\sim\tau^{H-1/2}.$$
Pro $H=0{,}1$: $\tau^{-0{,}4}$, což přesně souhlasí s fitem $-0{,}4$ ([ODVOZENO] jen aritmetika $0{,}1-0{,}5=-0{,}4$). Tím GJR také vyvracejí domněnku, že exploze smile pro $\tau\to0$ vyžaduje skoky (str. 5). Fukasawovu práci jsem nečetl; konstantu před mocninou neuvádím.
Pro $H>1/2$ je $\psi$ v $\tau$ rostoucí (GJR, §3 „RFSV vs FSV“), což odporuje datům; Comte–Renault proto musí mít velké $\alpha$ [čteno]. Rough Heston to splňuje ($\alpha=0{,}6$, viz §3.4).

**rBergomi (Bayer–Friz–Gatheral, Quantitative Finance 2016).** [Z PAMĚTI – ověřit celé; nečetl jsem, v arXivu není, ID 1409.3398 z původního zadání je jiný (optomechanika) článek.] Model s forward variance křivkou
$\xi_0(u)$: $v_t(u)=\xi_0(u)\exp\big(\eta\sqrt{2H}\int_0^t(u-s)^{H-1/2}dW_s-\tfrac{\eta^2}{2}\,\text{(korekce martingalu, řádu }t^{2H})\big)$,
$S$ s $dS=S\sqrt{v_t(t)}\,dZ$, $d\langle W,Z\rangle=\rho\,dt$. Výhoda: málo parametrů ($\eta$, $H$, $\rho$, $\xi_0(\cdot)$ lze brát z variančních swapů), škálování ATM skew $\propto T^{H-1/2}$. Nevýhoda: není Markov, ocenění Monte Carlem (Cholesky/hybridní schéma), žádná jednoduchá charakteristická funkce (na rozdíl od rough Hestona).

---

## 5. Kritika: je drsnost vlastností spotové volatility, nebo proxy?

### 5.1 Mechanismus (základní)
Latentní $\sigma_t$ nikdo nepozoruje; měříme **RV** s $m$ intradenními pozorováními. GJR připouštějí integrační bias nahoru (§1.2). FTW a Cont–Das ukazují bias **dolů** způsobený chybou odhadu.
**[ODVOZENO]** z FTW Věty 2.1 (chyba $\epsilon_t=\log\hat\sigma^2_t-\log\int\sigma^2_u du\approx\sqrt{2/m}\,\xi_t$, i.i.d. $N(0,2/m)$): pro přírůstky log-RV je
$$E\big|\Delta\log\hat\sigma^2\big|^2=\underbrace{c\,\Delta^{2H}}_{\text{signál}}+\underbrace{2\cdot\tfrac{2}{m}}_{\text{šum, nezávisí na }\Delta}.$$
Když je šum srovnatelný se signálem pro malé $\Delta$, směrnice $\log m(2,\Delta)$ na $\log\Delta$ je menší než $2H$, a tedy $\hat H<H$. Je to hrubý a jednoduchý argument (nepočítá s korelací chyb s volatilitou, ani s $\Delta$-závislým překryvem oken); důkaz FTW/CD je jemnější.

### 5.2 Fukasawa–Takabatake–Westphal, „Is Volatility Rough?“ (arXiv 1905.04852)
- Model (5): $d\log\sigma^2_u=\kappa_u du+\eta\,dW^H_u$ ($\kappa$ adaptovaný, $H\in(0,1]$), proxy $\hat\sigma^2_t(m,\delta)=\sum_j(\Delta\log S)^2$.
- **Simulace jejich úvodu (obr. 2):** log-vol je **obyčejný OU** s $H=0{,}5$: $d\log\sigma^2=10(-3{,}2-\log\sigma^2)du+0{,}8\,dW$. Regrese GJR (rov. (3)) na RV dává odhady $H=0{,}4016$ (1 s), $0{,}2398$ (1 min) a $\mathbf{0{,}0930\approx0{,}1}$ (5 min). Tj. pravá $H=0{,}5$ a metoda GJR vyprodukuje 0,1.
- **Odhadovač (adaptovaný Whittle):** kvazi-věrohodnost s normální chybou RV (rovnice (6), Věta 2.1: $\sqrt m\,\epsilon_t\to\sqrt2\xi_t$), Whittlova aproximace autokovariance; konzistence ve Větě 2.8 při $(\delta,1/m)\to(0,0)$.
- **Simulační výkon (tab. 1, $T=10$ let, $\delta=1/250$, 100 trajektorií, 5-min RV, $\eta_0=1$ / 2 / 3):** pravé $H_0=0{,}1$ → průměr odhadu 0,105 / 0,097 / 0,093; $H_0=0{,}3$ → 0,300 / 0,297 / 0,296; $H_0=0{,}5$ → 0,492 / 0,499 / 0,499; $H_0=0{,}7$ → 0,702 / 0,714 / 0,704; pro $H_0=0{,}01$ je bias nahoru (0,045 / 0,027 / 0,022), pro $H_0\ge0{,}05$ bez velkého biasu (jejich závěr, str. 9).
- **Empirie (tab. 3, 5-min RV Oxford-Man, 2. 1. 2008–29. 12. 2017):** $\hat H$ = SPX 0,0427; „FTSE 1000“ [sic, v textu FTSE 100] 0,0226; Nikkei 225 0,0593; DAX 0,0355; Russell 3000 0,0393; $\hat\eta$ 2,0–2,9. **„Rougher než v literatuře“** (0,02–0,06 oproti 0,1), tj. odpověď na otázku „je volatilita drsná?“ je **ano, ještě víc**, avšak výslovně „tentativní“: testy zatím nejsou (závěr).
- Tedy FTW kritizují **metodu** GJR (regrese nerozliší hrubé od hladkého), ne závěr $H<1/2$.

### 5.3 Cont–Das, „Rough volatility: fact or artefact?“ (arXiv 2203.13820; správné ID, ne 2206.07229)
- Odhadovač: **normalizovaná $p$-tá variace** podél posloupnosti rozdělení (Def. 4, (4)); diskrétní statistika (5) $W(L,K,\pi,p,t,X)$ s blokovou frekvencí $K$ a vzorkovací $L\gg K$, $\hat H$ z závislosti na $p=1/H$ (bez modelu spotu).
- Simulace brownovské SV (příklad 5) i OU-SV (16): $dY=-\gamma Y dt+\theta dB'$ s $\gamma=\theta=1$, $H=0{,}5$: **tab. 3** (spoty $H=0{,}5$, $L=300\times300$, $K=300$): odhad pro **instantánní** vol medián 0,556 (rozsah 0,528–0,581), pro **realizovanou** medián 0,136 (0,087–0,181). Regrese GJR na RV brownovského modelu: $\hat H_R=0{,}342$ (obr. 11).
- Frakční OU (rov. (17)) pro $H\in\{0{,}05,\dots,0{,}8\}$: odhad ze spotu sleduje pravé $H$, ale **odhad z RV zůstává pod 0,3 pro každé $H$** (0 až 0,3).
- Reálná data: AAPL 1-min RV, 2016: $\hat H\in[0{,}08;0{,}22]$ podle $K$; S&P 500 5-min RV: $[0{,}05;0{,}25]$ (obr. 18, 19). Závěr autorů: nelze zamítnout $H(\sigma)=1/2$ jen z toho, že RV vykazuje $\hat H<1/2$; původ drsnosti „může klidně být chyba odhadu“.
- Omezení: žádný test, který by RV z reálných dat odlišil „hladký spot + šum“ od „drsný spot + šum“; jde jen o důkaz, že samotný signál z RV neplatí jako důkaz.

### 5.4 Střet dvou kritik
FTW a Cont–Das mají **stejné diagnostické** zjištění (regresní $\hat H\approx0{,}1$ z RV je i pro hladký spot), ale **opačné pozitivní** závěry: FTW z modelového odhadu (s opravou chyby) dostávají $H\approx0{,}02$–$0{,}06$, tedy drsně; Cont–Das nepřijímají, že data drsnost dokazují.
Rozhodující otázka je tedy **správná specifikace chyby RV a mikrostrukturního šumu**: FTW předpokládají i.i.d. normální chybu s rozptylem $2/m$ (Věta 2.1, bez mikrostrukturního šumu i skoků); jejich simulace nepoužívají šum. [čteno: model (6) a simulace (15) bez šumu.] GJR pro 1h okno používají odhad s modelem „uncertainty zones“ (tick), který diskretizaci řeší, ale pro denní RV (S&P, NASDAQ) ne.

---

## 6. Krypto: měření $H$ pro Bitcoin

**Takaishi, „Rough volatility of Bitcoin“ (arXiv 1904.12346; čteno doslovně: data/metoda, tab. 1–2, závěr).**
- Data: **tick data Coinbase** (BTC/USD) z Bitcoincharts, **28. 1. 2015–6. 1. 2019**, denní RV z 5-min vzorkování ($M=1440/\delta t$ podílů za den, 24/7 bez přestávek; rovnice (1)–(3)).
- Metoda: MFDFA (multifraktální detrendovaná fluktuační analýza) a metoda „structure function“ (SF, $m(q,\Delta)$ jako u GJR); fit $h(q)$ pro $s\in[80,280]$ (MFDFA) a $\Delta\in[1,40]$ (SF).
- **Tab. 1:** Bitcoin: $h(2)$ MFDFA **0,144**, SF 0,155; $h(1)$ 0,152/0,161; $h(-1)$ 0,167; $h(4)$ 0,129/0,140. SPX: $h(2)=0{,}133$ (MFDFA). Zamíchaná řada (shuffled) dává $h\approx0{,}515$ (Bitcoin), tedy drsnost je z časové korelace, ne z rozdělení.
- $h(q)$ **klesá s $q$** (0,167 → 0,129 u MFDFA), takže **není monofraktální** (na rozdíl od GJR; „multifractality… partly from the distribution“). Tab. 2: $\Delta h$ Bitcoin 0,232 vs SPX 0,132 (hodnoty mají zřejmě význam rozpětí $h(q)$; popis sloupců jsem blíže nečetl).
- Závěr autora: BTC log-volatilita je drsná srovnatelně s akciemi ($\approx0{,}14$), ale multifraktální.
- **Omezení.** (a) Proxy je 5-min RV, tedy přesně ten typ proxy, který kritika v §5 zpochybňuje; číslo 0,144 je tedy **horní mez/smíšená** míra, ne odhad spotového $H$. (b) Bez opravy chyby RV, bez šumu, bez skoků. (c) Úsek 2015–2019 (Coinbase), nezahrnuje 2020+ a perpetuální futures. (d) Tab. 1 ukazuje i stejnou metodu na SPX, takže porovnání BTC vs SPX je vnitřně konzistentní, ale jen z jedné práce.
**Nevyhledané/nečtené kandidáty (uvedeno, ne použito):** arXiv 2608.27575 „Pricing and Calibration of Bitcoin Inverse Options via the Rough Bergomi Model“ a 2511.03314 (multifraktalita BTC); znám jen název z vyhledávače, abstrakt jsem nečetl.

---

## Nesrovnalosti a chyby ve zdrojích
1. **Chybné ID v zadání:** arXiv 2206.07229 je článek o hodnocení síly emocí v řeči (Liu et al.), nikoli Cont–Das. Správně: **2203.13820** (Cont, Das, „Rough volatility: fact or artefact?“, v3 z 10. 7. 2023). Bayer–Friz–Gatheral (rBergomi) **není na arXivu** (ID 1409.3398 v mém pokusu vrátilo optomechaniku); nečetl jsem.
2. **Rozsah $H$ u GJR je uveden dvojmo:** úvod §1.4: 0,08–0,2; závěr: 0,06–0,2; tab. B.2 má 0,059 (AORD) a 0,206 (SSMI, jedna z polovin) — tedy „0,08–0,2“ v úvodu neplatí pro všechny tabulkové hodnoty. Cont–Das cituje u GJR $\hat H_R=0{,}13$, zatímco GJR uvádějí pro S&P 0,142 a v tab. B.1 pro SPX 0,124–0,128. (Různé řádky; nejde o spor, jen o pozor při citování.)
3. **FTW překlepy:** úvod simulační sekce říká „three cases: m=80 and 80×5“ (jsou jen dva); počáteční hodnoty optimalizace „$H_{ini}\in\{0{,}01,0{,}05,1,2,\dots,9\}$“ (zřejmě 0,1…0,9); v tab. 3 záhlaví „FTSE 1000“ vs text „FTSE 100“; „H = 0,0930 ≈ 0,1“ v popisu obr. 2 odpovídá 5 min, ne vždy vyznačeno.
4. **Směr biasu:** GJR tvrdí, že delší okno RV zvyšuje $\hat H$ (0,16 → 0,18), FTW/Cont–Das že chyba odhadu RV snižuje (0,5 → 0,09–0,14). Obojí platí současně a působí opačně; žádný z článků je neskládá do jednoho modelu.
5. **EFR text:** věta 3.1 je v rozporu **jen** v tom, že autoři sami píší $H=\alpha-1/2$ a $\alpha$ „blízko 1/2“, tedy $H$ blízko 0, což je ještě níže než 0,1; v EER se $\alpha=0{,}6$ bere za $H=0{,}1$. Nejde o chybu, ale o zdroj nejistoty, jaké $\alpha$ kalibrace chce.
6. **Doslovnost extrakce:** konstantu v $dB$ členu Věty 3.1 (EFR) nelze z `pdftotext` spolehlivě přečíst; viz §3.3.

## Syntéza
1. **Regrese $\log m(q,\Delta)\sim\log\Delta$ na RV dává $H\approx0{,}1$ pro akcie, a to samo o sobě neprokazuje drsnost spotu** (Cont–Das: $0{,}14$ z RV při pravém $H=0{,}5$; FTW: $0{,}093$ při pravém 0,5).
2. **Modelově založený odhad (FTW) dává $H\approx0{,}02$–$0{,}06$** po korekci na chybu RV; to **podporuje** $H<1/2$, ale předpoklady o chybě (i.i.d. normální, bez šumu a skoků) jsou silné a test chybí.
3. **Mikrostrukturní teorie (EFR) je důkaz možnosti, ne měření:** téměř nestabilní Hawkes + těžký ocas $\alpha\in(1/2,1)$ + asymetrie $\beta>1$ dává rough Heston s korelací $\frac{1-\beta}{\sqrt{2(1+\beta^2)}}<0$ a $H=\alpha-1/2$. Předpokládá, že kalibrovaný $n\to1$ a $\alpha\to1/2$ (z jejich odkazů [8,34]); samotné kalibrace jsem nečetl (jsou v kap. 06).
4. **Rough Heston má semi-uzavřenou charakteristickou funkci** (zlomková Riccati, EER Věta 4.1), tedy kalibraci a ocenění evropských opcí; rBergomi je jednoduchá na parametrizaci, ale bez charakteristické funkce [rBergomi z paměti].
5. **ATM skew $\psi(\tau)\sim\tau^{H-1/2}$** je nezávislý test drsnosti **z opcí** (GJR: $A\tau^{-0,4}$ u SPX 2013); nepotřebuje RV a obchází problém proxy, ale je to měření pod pricing measure $\mathbb Q$ (rozdíl P vs Q GJR přiznávají jako budoucí práci).
6. **Forecast:** RFSV s jediným parametrem $H$ porazí AR/HAR na horizontu 20 dní o 0,05–0,15 v $P$ (tab. 5.1), ale in-sample, jeden index, jedna loss funkce.
7. **Krypto:** jediný čtený krypto zdroj (Takaishi 2019) dává $h(2)=0{,}144$ z 5-min RV, tj. stejný řád jako akcie, s multifraktalitou; stejná kritika proxy se plně vztahuje i na něj.

## Implikace pro náš projekt (jen poznámka)
- Denní horizont BTC/ETH: pro předpověď denní volatility (velikost pozice, stop v ATR) je užitečné vědět, že **log-RV má krátkou, mocninnou paměť** a že jednoparametrický RFSV (GJR) byl v testech srovnatelný s HAR; zda to platí na krypto datech, **není ověřeno**.
- ATM skew z Deribit opcí (kap. 13) lze číst jako empirickou stopu drsnosti ($\tau^{H-1/2}$); nutno hlídat, že na krátkých expiracích dominují jiné efekty (skoky, flow).
- Kritika proxy znamená, že **odhad $H$ z denní RV nelze brát jako přírodní konstantu**; kdybychom jej použili jako vstup, je to ODHAD s neznámým biasem.
- Páka (korelace price–vol záporná) z EFR vychází z asymetrie bid/ask (β); u krypto je páka empiricky jiná (u BTC bývá korelace často slabá/kladná, **[Z PAMĚTI – ověřit]**), takže mikrostrukturní závěry EFR nelze automaticky přenést.
- Nic tu netestujeme ani neimplementujeme.

## Prostudované zdroje
| Zdroj | URL | Hloubka čtení |
|---|---|---|
| Gatheral, Jaisson, Rosenbaum, „Volatility is rough“, Quantitative Finance 18 (2018) / arXiv 1410.3394v1 | https://arxiv.org/abs/1410.3394 | doslovný PDF text: abstrakt, §1.3–1.4, §2.1–2.6, §3 (3.3–3.4, Prop. 3.1, Cor. 3.1, §3.4 simulace), §4 začátek, §5 (tab. 5.1), §6, §7, tab. B.1–B.2 (jen část) |
| El Euch, Fukasawa, Rosenbaum, „The microstructural foundations of leverage effect and rough volatility“, arXiv 1609.05177v1 (Finance & Stochastics 2018 [Z PAMĚTI]) | https://arxiv.org/abs/1609.05177 | doslovný PDF text: abstrakt, §1, §2.1–2.2 (Věta 2.1), §3.1–3.2 (Věta 3.1); důkazy §4 nečteny |
| El Euch, Rosenbaum, „The characteristic function of rough Heston models“, arXiv 1609.02108v1 (Math. Finance 2019 [Z PAMĚTI]) | https://arxiv.org/abs/1609.02108 | doslovný PDF text: abstrakt, §1 (rov. (1)–(3)), §4 (Věta 4.1), §5 začátek a obr. 1; důkazy nečteny |
| Fukasawa, Takabatake, Westphal, „Is Volatility Rough?“, arXiv 1905.04852v2 (Math. Finance 2022 [Z PAMĚTI]) | https://arxiv.org/abs/1905.04852 | doslovný PDF text: abstrakt, §1 (obr. 2), §2.1 (Věta 2.1), §3 (tab. 1–2), §4 (tab. 3), §5; důkazy v dodatcích nečteny |
| Cont, Das, „Rough volatility: fact or artefact?“, arXiv 2203.13820v3 (Sankhya B 2024 [Z PAMĚTI]) | https://arxiv.org/abs/2203.13820 | doslovný PDF text: abstrakt, §1.2, Def. 4 a statistika (5), §4 (tab. 3, obr. 11–16), §5–6; důkazy nečteny |
| Takaishi, „Rough volatility of Bitcoin“, arXiv 1904.12346v1 (Finance Research Letters 2020 [Z PAMĚTI]) | https://arxiv.org/abs/1904.12346 | doslovný PDF text: abstrakt, §2, tab. 1–2, §4 závěr |
| Bayer, Friz, Gatheral, „Pricing under rough volatility“, Quantitative Finance 2016 | https://ssrn.com/abstract=2554754 [Z PAMĚTI – ověřit] | **nečteno** (není na arXivu); rBergomi sekce §4 jen z paměti |
| Fukasawa (martingalový rozvoj, ATM skew $\tau^{H-1/2}$) | – | nečteno; jen jak ho cituje GJR §1.3 |

## Otevřené otázky → další cyklus
1. **Bayer–Friz–Gatheral (2016) „Pricing under rough volatility“** a Bayer, Fukasawa, Nakahara / Bennedsen–Lunde–Pakkanen: ověřit rBergomi rovnice, kalibraci $H$ z opcí; číst a opsat doslova.
2. **Jaisson–Rosenbaum (2016, „Rough fractional diffusions as scaling limits of nearly unstable heavy tailed Hawkes processes“, Ann. Appl. Probab.)** — důkaz $H=\alpha-1/2$ bez páky; propojit s kap. 06.
3. **Bennedsen, Lunde, Pakkanen, „Decoupling the short- and long-term behavior of stochastic volatility“ (JFEC)** — odhad $H$ z 5-min RV s opravou šumu na 2 000+ akciích; protiváha k FTW.
4. **Rogers (2019), „Things we think we know“ / Fukasawa–Takabatake–Westphal** — formální test $H<1/2$ s intervaly spolehlivosti (FTW sami uvádějí chybějící testy).
5. **Krypto s opravou chyby RV:** přímý odhad $H$ (FTW/Whittle nebo Cont–Das) pro BTC/ETH perp 24/7 vzorky 2020+; zdroje dat zdarma (Binance, Bitstamp), bez nákupu; nejprve ověřit dostupnost tick/1-min dat.
6. **Skew z krypto opcí:** Deribit – jestli $\psi(\tau)\sim\tau^{H-1/2}$ platí pro BTC (navázat na kap. 13; zkontrolovat kandidáta arXiv 2608.27575).
7. **Vztah P a Q:** Gatheral et al. přiznali jako budoucí práci; hledat Bayer–Friz–Gatheral a Gatheral–Rosenbaum (2018+) o poměru $H$ z historie a z opcí.

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/Volatilita|Volatilita]] · [[Mapa/Pojmy/Bitcoin|Bitcoin]] · [[Mapa/Pojmy/Gamma a dealeři|Gamma a dealeři]]
- **Vedlejší kapitoly:** [[knihovna/kvant/15-krypto-mikrostruktura|15 Krypto mikrostruktura: perpetuals, likvidace, ADL a cenové…]] · [[knihovna/kvant/17-cross-impact|17 Cross-impact a portfoliová mikrostruktura]] · [[knihovna/kvant/README|Kvantová znalostní báze („mozek“ – mikrostruktura, HFT,…]]
- **Zmiňuje ji:** [[knihovna/kvant/README|Kvantová znalostní báze („mozek“ – mikrostruktura, HFT,…]]
<!-- /souvisi -->
