---
kapitola: 11
tema: Stochastický počet, modely volatility, realizovaná volatilita a statistické učení bez přeučení
cyklus: 2
datum: 2026-12-17
overeno: cyklus 4 (2026-12-17)
navazuje_na: 06 Hawkes (→ rough volatility); 09 statistika a přeučení (sekce Syntéza)
dalsi: –
---

# 11 Stochastický počet a statistický aparát

> **Pravidlo poctivosti a stav čtení.** Zdroje čte nástroj WebFetch, který vrací výtah od menšího modelu, ne surový text.
> Rovnice níže mají tři statuty:
> **[ZDROJ]** = objevila se ve výtahu ze zdroje, který jsem skutečně stáhl;
> **[ODVOZENO]** = odvodil jsem ji v textu z ověřených stavebních kamenů (odvození je vidět);
> **[Z PAMĚTI – ověřit]** = znám jen z paměti, žádný zdroj jsem nečetl.
> **Cyklus 4 (2026-12-17):** přímé stažení fungovalo jen pro arXiv; MIT, Imperial, NBER, CMU, hastie.su.domains jsou mimo povolené domény relace, proto značky u nich zůstávají. Čísla a identity ověřeny vlastním odvozením, symbolicky (sympy) a Monte Carlem.
> **Důležité selhání:** zadaný hlavní zdroj *The Elements of Statistical Learning* (kap. 3 a 7) se mi **nepodařilo stáhnout**
> (hastie.su.domains/Papers/ESLII.pdf, web.stanford.edu/~hastie/Papers/ESLII.pdf i printing12: všechny „client_error“). Kap. 3 a 7 ESL
> jsem tedy **nečetl**. Sekce 9 stojí na CMU přednáškových poznámkách (Tibshirani) a na odvození; vše ostatní z ESL je označeno z paměti.

## 0. Jaký problém řešíme
Ceny na kryptu se modelují (téměř) vždy jako semimartingaly. Bez aparátu stochastického počtu nelze řádně říct:
(1) proč je rozptyl součtu malých výnosů roven součtu čtverců (kvadratická variace) a proč je odhad volatility z vysokofrekvenčních dat
konzistentní, ale se šumem se kazí; (2) proč log-cena má drift $\mu-\sigma^2/2$ a ne $\mu$; (3) co znamená „reálná“ míra P vs. „oceňovací“ Q
a proč se hodnota derivátu spočítá jako očekávání; (4) kdy je pravděpodobnost dosažení bariéry (cíl / limit ztráty prop firmy) spočitatelná
čistě z martingalu; (5) jaké modely volatility se používají a co je v nich empiricky chybné; (6) jak odhadovat modely s mnoha parametry bez toho,
aby se z šumu stala „edge“ (navazuje na kap. 09: DSR, PBO, purged CV).
Kapitola je teorie a odvození. Nic netestuji ani nenavrhuji strategii.

---

## 1. Brownův pohyb: definice, kvadratická variace, nediferencovatelnost
**Definice [Z PAMĚTI – ověřit; neověřitelné v cyklu 4: zdroj není na arXiv a relace smí jen arXiv]** (standardní; MIT poznámky ji předpokládají z předchozí přednášky, Jacquier ji formálně nedává, jen Lévyho charakterizaci).
$W=(W_t)_{t\ge0}$ je standardní Brownův pohyb, pokud: $W_0=0$; přírůstky $W_t-W_s\sim N(0,t-s)$ pro $s<t$ jsou nezávislé na minulosti
$\mathcal F_s$; trajektorie jsou spojité. **Lévyho charakterizace [ZDROJ: Jacquier, Thm 1.2.12]:** spojitý martingal $M$ s $M_0=0$ a $\langle M\rangle_t=t$ je Brownův pohyb.
**Konstrukce [Z PAMĚTI – ověřit; neověřitelné v cyklu 4: zdroj není na arXiv a relace smí jen arXiv]:** (a) Lévy–Ciesielski: součet $\sum_k \xi_k \int_0^t h_k$ s Haarovými funkcemi a iid $N(0,1)$; (b) Donskerův princip invariance: škálovaná náhodná procházka
$n^{-1/2}\sum_{i\le nt}\xi_i\Rightarrow W$. Pro obchodníka je důležitá (b): BM je limita součtu mnoha malých nezávislých nárazů; pro tok příkazů s dlouhou pamětí (kap. 02, 06) limita **není** BM.

**Kvadratická variace [ZDROJ: Jacquier Thm 1.1.16 + Př. 1.1.18: pro standardní BM $\langle W\rangle_t=t$; ODVOZENO elementární cestou]**
Pro dělení $0=t_0<\dots<t_n=T$ s krokem $\Delta=T/n$ a $Q_n=\sum_i (W_{t_{i+1}}-W_{t_i})^2$:
$$E[Q_n]=\sum_i \Delta=T,\qquad \mathrm{Var}(Q_n)=\sum_i 2\Delta^2=\frac{2T^2}{n}\xrightarrow[n\to\infty]{}0,$$
protože $\mathrm{Var}(Z^2)=2\sigma^4$ pro $Z\sim N(0,\sigma^2)$ a přírůstky jsou nezávislé. Tedy $Q_n\to T$ v $L^2$ a $\langle W\rangle_T=T$. To je rigorózní jádro
heuristiky „$(dW)^2=dt$“ (MIT poznámky ji uvádějí jen heuristicky přes $E[(\Delta B)^2]=\Delta t$).

**Nediferencovatelnost [ODVOZENO]:** $(W_{t+h}-W_t)/h\sim N(0,1/h)$, rozptyl $\to\infty$ pro $h\to0$, takže podíl nekonverguje.
Navíc celkové (první) variace: $\sum|\Delta W|\ge Q_n/\max|\Delta W|\to\infty$, protože $\max|\Delta W|\to0$ (spojitost) a $Q_n\to T$. Cesta tedy nemá konečnou první variaci a
nelze definovat $\int f\,dW$ po trajektoriích (Riemann–Stieltjes) → potřeba Itôova integrálu. Že je trajektorie „nikde diferencovatelná s pravděpodobností 1“, MIT notes jen konstatují **[ZDROJ, bez důkazu]**.
**Reálné omezení:** v datech neexistuje $\Delta\to0$; kvadratická variace z tiků se zkreslí mikrostrukturním šumem (sekce 8).

## 2. Itôův integrál
**Problém:** dát smysl $\int_0^t g(s,\omega)\,dW_s$ pro adaptovaný proces $g$.
**Definice [ZDROJ: MIT Def. 1.2 – formulace přes diferenciál]:** $F(t,B_t)=\int f\,dB+\int g\,dt \iff dF=f\,dB_t+g\,dt$.
**Konstrukce [OVĚŘENO cyklus 4: vlastní odvození: levý konec dává $\sum W_i\Delta W_i\to\tfrac12(W_T^2-T)$, pravý konec $\tfrac12(W_T^2+T)$, protože $\sum W_{i+1}\Delta W_i=\sum W_i\Delta W_i+Q_n$; limita v $L^2$ jako obecná konstrukce zdrojem nepotvrzena]:** pro jednoduché $g=\sum g_i \mathbf 1_{(t_i,t_{i+1}]}$ je $\int g\,dW=\sum g_i (W_{t_{i+1}}-W_{t_i})$ s hodnotou $g_i$ na **levém** konci (informace dostupná v $t_i$); pak limita v $L^2$.
Levý konec je klíčový: odpovídá strategii, která rozhoduje bez znalosti budoucnosti (u Stratonovicha by $g$ musela „vidět“ do budoucnosti).
**Vlastnosti:**
- Martingal [ZDROJ: MIT Thm 2.3, podmínka na $\int g^2$ v extrakci nečitelná]: pro adaptované $g$ s $E\int_0^t g^2ds<\infty$ je $\int_0^t g\,dW$ martingal.
- Itôova isometrie [ZDROJ: MIT Thm 2.5]: $E\big[(\int_0^t\Delta(s)\,dB_s)^2\big]=E\int_0^t\Delta(s)^2\,ds$.
- Příklad [ODVOZENO]: $\int_0^T W\,dW=\tfrac12(W_T^2-T)$. Důkaz: $W_T^2=\sum(W_{i+1}^2-W_i^2)=\sum 2W_i\Delta W_i+\sum(\Delta W_i)^2$; první součet je Itôova suma, druhý $\to T$ (sekce 1).
  Člen $-T/2$ je přesně Itôova korekce; v obyčejném počtu by vyšlo $W_T^2/2$. Potvrzuje i MIT Př. 2.4: $E\int B\,dB=0$ (a $E[W_T^2-T]=0$).
**Použití:** P&L strategie s poziční funkcí $g_t$ je $\int g_t\,dS_t$; isometrie dává rozptyl P&L jako $E\int g^2\sigma^2S^2dt$, tj. riziko roste s kvadrátem pozice.

## 3. Itôovo lemma (s odvozením) a geometrický Brownův pohyb
**Tvrzení [ZDROJ: MIT Thm 1.1; Jacquier Thm 1.1.24]:** pro $dX_t=\mu_t\,dt+\sigma_t\,dW_t$ a $f\in C^{1,2}$
$$df(t,X_t)=\Big(f_t+\mu_t f_x+\tfrac12\sigma_t^2 f_{xx}\Big)dt+\sigma_t f_x\,dW_t.$$
Pro $f(W_t)$: $df=f'(W)\,dW+\tfrac12 f''(W)\,dt$ [ZDROJ: MIT (1.2); Jacquier Rem. 1.1.26].
**Odvození (Taylor) [ZDROJ: schéma MIT; rozepsáno mnou]:**
$$f(t+dt,X+dX)-f(t,X)=f_t\,dt+f_x\,dX+\tfrac12 f_{xx}(dX)^2+f_{xt}\,dt\,dX+\tfrac12 f_{tt}(dt)^2+\dots$$
Pravidla násobení: $(dt)^2=0$, $dt\,dW=0$, $(dW)^2=dt$ (důvod: sekce 1; $dt\,dW\sim dt^{3/2}$, rozptyl $dt^3$). Pak $(dX)^2=\sigma^2(dW)^2=\sigma^2dt$, ostatní členy vypadnou,
a dosazením $dX=\mu\,dt+\sigma\,dW$ vyjde tvrzení. Stejné jako v MIT: odstraní se $dt\,dB$ a $(dt)^2$. Rozdíl proti obyčejnému počtu je jediný člen $\tfrac12\sigma^2f_{xx}\,dt$.

**Geometrický Brownův pohyb (GBM) [ODVOZENO z Itôova lemmatu; v MIT notes explicitně není]:** $dS=\mu S\,dt+\sigma S\,dW$. Pro $f=\ln S$: $f_x=1/S$, $f_{xx}=-1/S^2$:
$$d\ln S=\Big(\mu-\tfrac12\sigma^2\Big)dt+\sigma\,dW,\qquad S_t=S_0\exp\!\Big\{(\mu-\tfrac12\sigma^2)t+\sigma W_t\Big\}.$$
Kontrola s MIT Př. 1.3(iii) [ZDROJ]: řešení $dX=\sigma X\,dB$ je $X_t=\exp(-\tfrac12\sigma^2t+\sigma B_t)$, což je případ $\mu=0$. ✔
**Důsledky:** $E[S_t]=S_0e^{\mu t}$ (z $E e^{\sigma W_t}=e^{\sigma^2t/2}$), ale **medián** $S_0e^{(\mu-\sigma^2/2)t}$ a pro dlouhý horizont s $\mu<\sigma^2/2$ trajektorie padá k 0 skoro jistě, i když očekávání roste.
Pro krypto s $\sigma\approx$ 60–80 % ročně (ODHAD, neměřeno zde) je $\sigma^2/2\approx$ 0,18–0,32 ročně: „volatility drag“ není zanedbatelný. Reálná omezení: skoky, tlusté chvosty, stochastická volatilita (sekce 7) – GBM je jen jazyk, ne model dat.

## 4. Martingaly, věta o volitelném zastavení, bariérové pravděpodobnosti
**Definice [Z PAMĚTI – ověřit; standardní definice, neověřitelné v cyklu 4: zdroj není na arXiv a relace smí jen arXiv]:** $M$ je martingal vůči filtraci $(\mathcal F_t)$, pokud je adaptovaný, $E|M_t|<\infty$ a $E[M_t\mid\mathcal F_s]=M_s$ pro $s\le t$.
**Věta o volitelném zastavení [OVĚŘENO cyklus 4 jen pro omezený případ: vlastní odvození + Monte Carlo bariéry (sekce níže); obecné podmínky stejnoměrné integrability zdrojem nepotvrzeny, neověřitelné v cyklu 4: zdroj není na arXiv a relace smí jen arXiv]:** je-li $\tau$ zastavovací čas a platí $\tau\le T<\infty$ (nebo $M^\tau$ je stejnoměrně integrovatelný, nebo $\tau<\infty$ s omezenými přírůstky), pak $E[M_\tau]=E[M_0]$.
Podmínky jsou podstatné: bez nich věta neplatí. Protipříklad **[ODVOZENO]**: $\tau=\inf\{t:W_t=1\}$ je skoro jistě konečný, $W_\tau=1$, tedy $E[W_\tau]=1\ne0=E[W_0]$ (martingal není omezený).
Obchodní podoba: „zdvojovací“ strategie (dvojnásobek sázky po ztrátě) je martingal bez omezení a obrovská rizika; v reálu brání omezení kapitálu/margin. Žádná zastavovací strategie nevyrobí kladné očekávání z martingalu, pokud věta platí.
**Bariérová pravděpodobnost [ODVOZENO; důkaz vyžaduje větu o zastavení pro omezený martingal]:** $X_t=\mu t+\sigma W_t$ (log-cena nebo ekvita v GBM aproximaci), $\mu\ne0$.
$M_t=\exp(-2\mu X_t/\sigma^2)$ je martingal: Itô s $f=e^{\theta x}$, $\theta=-2\mu/\sigma^2$ dává drift $\mu\theta+\tfrac12\sigma^2\theta^2=0$. ✔ Zastavený na výstupu z $(-a,b)$ je omezený. Z $1=E[M_\tau]$:
$$P(\text{dosáhne }+b\text{ dřív než }-a)=\frac{1-e^{2\mu a/\sigma^2}}{e^{-2\mu b/\sigma^2}-e^{2\mu a/\sigma^2}},\qquad \mu\to0:\ \frac{a}{a+b}.$$
Limita $\mu\to0$ vychází $a/(a+b)$ (ověřeno rozvojem exponenciál). **Význam:** s nulovým driftem je pravděpodobnost „zisk $b$ před ztrátou $a$“ dána jen poměrem vzdáleností; volatilita neovlivní **který** okraj, jen **kdy**.
Neplatí pro spojité hlídání vs. denní uzávěrky (diskrétní pozorování pomíjí průchody uvnitř dne), pro skoky a pro autokorelované výnosy. Pravidla konkrétní prop firmy do kapitoly nepatří (viz `config/ftmo.yaml`).

## 5. Změna míry: Radon–Nikodym a Girsanovova věta
**Radon–Nikodym [ZDROJ: Jacquier Thm 1.2.8]:** pro $Z\ge0$, $E[Z]=1$ je $Q(A)=\int_AZ\,dP$ míra; $E^Q[X]=E[XZ]$; pro $Z>0$ platí $E[Y]=E^Q[Y/Z]$.
**Girsanov [ZDROJ: Jacquier Thm 1.2.10; MIT Thm 3.2, 3.3]:** $Z_t=\exp\{-\int_0^t\Theta_u\,dW_u-\tfrac12\int_0^t\|\Theta_u\|^2du\}$, $dQ/dP|_{\mathcal F_T}=Z_T$; pak $\tilde W_t=W_t+\int_0^t\Theta_u\,du$ je BM pod $Q$.
Jednoduchý případ [ZDROJ: MIT Thm 3.2]: $X_t=W_t+\mu t$ je pod $\tilde P$ s $d\tilde P/dP=\exp(-\mu W_T-\mu^2T/2)$ BM bez driftu. Sjednocení značení: $\Theta\equiv\mu$ konstantní. ✔ Obě verze jsou konzistentní.
Podmínka $E[Z_T]=1$ (aby $Z$ bylo opravdu martingal) nutná: **Novikovova podmínka** $E\exp(\tfrac12\int_0^T\|\Theta\|^2du)<\infty$ je postačující [ZDROJ: Jacquier Rem. 1.2.11, pojmenování; přesné znění v extrakci nečitelné].
**Aplikace [ODVOZENO]:** pro $dS=\mu S\,dt+\sigma S\,dW$ zvolíme $\Theta=(\mu-r)/\sigma$ („tržní cena rizika“, Sharpe), pak pod $Q$: $dS=rS\,dt+\sigma S\,d\tilde W$ a cena deriváty s výplatou $H$ je $e^{-rT}E^Q[H]$.
**Co z toho plyne a co ne:** $Q$ není „skutečná pravděpodobnost“; odhad $\mu$ ($\Theta$) je nejistý a **neovlivňuje** ocenění (volatilita se přenese přes změnu míry). Naopak pro hodnocení strategie potřebujeme P, kde je $\mu$ téměř neodhadnutelné:
směrodatná chyba odhadu $\mu$ z $T$ let je $\sigma/\sqrt T$ **[ODVOZENO: Var($W_T/T$)·σ²=σ²/T]**. Pro $\sigma$=70 % a 5 let je to ≈31 % ročně, tj. u rozumného $\mu$ je to řádově chyba odhadu.
U perpetuálních futures s funding rate a nekompletním trhem (skoky, stochastická vol) $Q$ **není** jednoznačné (jen existuje), dopočet dává interval cen; v kapitole netvrdím, jak funding vstupuje do $\Theta$ (nečteno).

## 6. Feynman–Kac
**Tvrzení [OVĚŘENO cyklus 4: vlastní odvození Itôovým lemmatem (viz níže); BS PDE vychází s reziduem 0 (sympy); Jacquier 3.2.1 nedostupný]:** $u(t,x)=E[e^{-\int_t^Tr\,ds}\,\phi(X_T)\mid X_t=x]$ pro $dX=\mu(X)dt+\sigma(X)dW$ řeší
$$u_t+\mu u_x+\tfrac12\sigma^2u_{xx}-ru=0,\quad u(T,x)=\phi(x).$$
**Odvození směru (PDR ⇒ očekávání) [ODVOZENO z Itôova lemmatu a martingalu]:** aplikuj Itô na $e^{-r(s-t)}u(s,X_s)$ (konstantní $r$): drift je $e^{-r(s-t)}(u_s+\mu u_x+\tfrac12\sigma^2u_{xx}-ru)=0$, zbývá stochastický integrál. Je-li to skutečný martingal
(podmínky integrability, Itôova isometrie z sekce 2), pak $u(t,x)=E[e^{-r(T-t)}u(T,X_T)]=E[e^{-r(T-t)}\phi(X_T)]$. Potřebná je právě integrabilita – jinak jde jen o lokální martingal a identita může selhat (reálná past u modelů s nekonečnými momenty).
**Použití:** ocenění přes PDR i simulaci jsou ekvivalentní; Black–Scholes dostaneme dosazením $\mu=rx$, $\sigma(x)=\sigma x$. U modelů s více faktory (Heston) je PDR 2D, jinde se používá charakteristická funkce.

## 7. Modely volatility
### 7.1 GARCH(1,1) [stacionarita a poločas: OVĚŘENO cyklus 4: vlastní odvození, $E[\sigma^2_{t+k}-\bar\sigma^2]=(\alpha+\beta)^k(\sigma_t^2-\bar\sigma^2)$; podmínky $\omega>0,\alpha,\beta\ge0$ a omezení modelu: Z PAMĚTI – neověřitelné, Bollerslev 1986 není na arXiv]
Pro výnos $r_t=\sigma_t z_t$, $z_t$ iid, $E z=0$, $Ez^2=1$:
$$\sigma_t^2=\omega+\alpha r_{t-1}^2+\beta\sigma_{t-1}^2,\qquad \omega>0,\ \alpha,\beta\ge0.$$
Stacionarita (kovariančně) pro $\alpha+\beta<1$ s $E[r^2]=\omega/(1-\alpha-\beta)$ **[ODVOZENO: vezmi $E$ a dosaď stacionární hodnotu]**. Persistence $\alpha+\beta$ určuje poločas šoku $\ln 0{,}5/\ln(\alpha+\beta)$ (dnů při denních datech).
Omezení: symetrický (nezachytí leverage – u kryptu vazba je nejasná, nečteno), exponenciální pokles autokorelace $r^2$, zatímco empiricky je pokles pomalejší (viz rough vol níže).
### 7.2 Heston [Z PAMĚTI – ověřit; neověřitelné v cyklu 4: zdroj není na arXiv a relace smí jen arXiv (Heston 1993)]
$$dS=\mu S\,dt+\sqrt v\,S\,dW^{(1)},\quad dv=\kappa(\theta-v)\,dt+\xi\sqrt v\,dW^{(2)},\quad d\langle W^{(1)},W^{(2)}\rangle=\rho\,dt.$$
$\kappa$ rychlost návratu, $\theta$ dlouhodobý rozptyl, $\xi$ vol-of-vol, $\rho$ korelace (pro akcie záporná = leverage). Feller: $2\kappa\theta\ge\xi^2$ ⇒ $v$ nedosáhne nuly **[OVĚŘENO cyklus 4: vlastní odvození přes scale funkci $s'(v)=v^{-2\kappa\theta/\xi^2}e^{2\kappa v/\xi^2}$ (sympy); $\int_0 s'=\infty\iff2\kappa\theta/\xi^2\ge1$; Fellerův test jako takový nečten]**.
Vlastnost: afinní model, charakteristická funkce log-ceny je v uzavřené formě (proto kalibrace na opce). Nevýhoda: $v$ je Markov, ergo hladká a s pamětí jen exponenciální; empirická hrubost (7.3) v modelu chybí.
### 7.3 Rough volatility (odkaz na kap. 06)
Gatheral–Jaisson–Rosenbaum (arXiv:1410.3394, **cyklus 4: abstrakt ověřen v plném PDF, text shodný; zbytek nečten**) [ZDROJ, OVĚŘENO cyklus 4: abstrakt PDF]: log-volatilita se chová jako zlomkový Brownův pohyb s Hurstovým exponentem $H$ „řádu 0,1“ na libovolné rozumné škále;
model RFSV se zlepšuje předpovědi realizované volatility; klasické testy persistence mohou na RFSV datech falešně ukazovat dlouhou paměť. Spojitost s HFT a štěpením objednávek je v abstraktu tvrzena.
Mikrostrukturní základ (Hawkesovy procesy blízko kritičnosti → hrubé trajektorie volatility) je v kapitole 06 (El Euch–Fukasawa–Rosenbaum 2016, jen abstrakt); zde nic nového netvrdím.
**Nepřečteno:** přesná definice RFSV, odhady $H$ po aktivech, a zda platí pro BTC/ETH.

## 8. Realizovaná volatilita a mikrostrukturní šum
**Problém:** $[X,X]_T=\int_0^T\sigma_t^2dt$ odhadnu jako součet čtverců přírůstků (RV). Ale pozorujeme $Y_{t_i}=X_{t_i}+\varepsilon_{t_i}$.
**Model [ZDROJ: Zhang–Mykland–Aït-Sahalia (ZMA) 2005, JASA 100, NBER w10111, Sec. 2.1 eq. 4, 6; výtah]:** $X$ je Itôův proces $dX=\mu_t dt+\sigma_t dB_t$; šum $\varepsilon$ iid, střední hodnota 0, rozptyl $\eta^2$, nezávislý na $X$.
**Zkreslení naivní RV [ZDROJ: eq. 10–12]:**
$$E([Y,Y]_T\mid X)=[X,X]_T+2n\eta^2,\qquad \mathrm{Var}([Y,Y]_T\mid X)=4nE\varepsilon^4+O_p(1).$$
Zkreslení roste lineárně s počtem pozorování $n$: čím častěji vzorkujeme, tím hůř. (Intuice **[ODVOZENO]**: přírůstek $\varepsilon_{i+1}-\varepsilon_i$ má rozptyl $2\eta^2$, $n$ přírůstků.)
Odhad šumu [ZDROJ]: $\hat\eta^2=[Y,Y]_T/(2n)$, $\sqrt n(\hat\eta^2-\eta^2)\to N(0,E\varepsilon^4)$. **[OVĚŘENO cyklus 4: vlastní odvození + simulace: $E[Y,Y]=[X,X]+2n\eta^2$ (6000 vs 5998), $\mathrm{Var}=4nE\varepsilon^4$ (36 000 vs 36 990); odhadovaný parametr je tedy $\eta^2$, ne $\eta$]**
**Two-scale estimátor (TSRV) [ZDROJ: eq. 13, 31–33]:** rozdělit mřížku na $K$ podmřížek, průměr $[Y,Y]^{(avg)}=\frac1K\sum_k[Y,Y]^{(k)}$, s $\bar n=(n-K+1)/K$:
$$\widehat{\langle X,X\rangle}_T=[Y,Y]^{(avg)}_T-\frac{\bar n}{n}[Y,Y]^{(all)}_T.$$
Druhý člen odhaduje a odečítá šumové zkreslení $2\bar n\hat\eta^2$.
**Chyby [ZDROJ: Thm 1–4]:** šumová chyba $\frac{K}{\sqrt n}(\dots)\to 2\sqrt{E\varepsilon^4}\,Z$ **[OPRAVENO cyklus 4: bylo $\sqrt{K/n}$; vlastní odvození: $\mathrm{Var}([\varepsilon,\varepsilon]^{avg})\approx4nE\varepsilon^4/K^2$, simulace 39,6 vs 40,0; platí pro průměr podmřížek, u plného TSRV se $\varepsilon^2$ členy ruší a zbývá rozptyl $\approx8n\eta^4/K^2$, simulace 26,6 vs 26,7]**; diskretizační chyba $\to N(0,\sigma^2)$ s $\sigma^2=\tfrac83\int\sigma_t^4dt$ pro ekvidistantní mřížku **[NEPOTVRZENO cyklus 4: vlastní Monte Carlo (σ=1, n=6000, K=30, 2000 běhů) dává pro průměr podmřížek $\mathrm{Var}\approx\tfrac43\tfrac Kn\int\sigma^4$ (0,00645 vs 0,00667), ne $\tfrac83$; $\tfrac83$ je patrně chyba výtahu; ZMA text nedostupný, NBER mimo povolené domény]**. Optimum $K=c\,n^{2/3}$, rychlost $n^{1/6}$ (tedy $n^{-1/6}$ pro chybu), limita smíšeně normální.
Konstanty optimálního $c$ jsou v extrakci nečitelné; nepřevádím je.
**Reálná omezení:** (a) ZMA předpokládají iid šum nezávislý na $X$ – u řádných LOB s priority-based dynamikou to neplatí (šum závisí na spreadu, objemu, směru obchodu; hlavní omezení, v textu rozšířeno až v pozdějších studiích, které jsem nečetl);
(b) žádná empirická data ZMA, jen simulace/konstanty; pro krypto nic spočítáno; (c) kapitola nerozhoduje o vzorkování 5 min vs. 1 min, to je empirická otázka (cyklus 3).

## 9. Statistické učení bez přeučení
> Zdroj ESL ch. 3, 7 **nečten** (viz začátek). Rovnice níže: [ODVOZENO], z CMU poznámek [ZDROJ: Tibshirani, errval.pdf, výtah], nebo [Z PAMĚTI – ověřit] (včetně čísel rovnic ESL, která neuvádím).
### 9.1 Bias–variance
Pro $y=r(x)+\epsilon$, $E\epsilon=0$, $\mathrm{Var}\,\epsilon=\sigma^2$, nezávislý odhad $\hat r$:
$$E\big[(y-\hat r(x))^2\big]=\sigma^2+\big(E\hat r(x)-r(x)\big)^2+\mathrm{Var}(\hat r(x)).$$
[ZDROJ: CMU Sec. 1.2 eq. 2]; důkaz [ODVOZENO]: přičti a odečti $E\hat r$, křížové členy mají nulovou střední hodnotu (nezávislost $\epsilon$ na $\hat r$; $E[\hat r-E\hat r]=0$).
Trénovací chyba je „příliš optimistická“ [ZDROJ: CMU Sec. 1.3], protože model je fitován na týchž datech. Rozdíl (optimismus) pro lineární model s $d$ parametry: $E[\mathrm{Err}_{in}]-E[\mathrm{err}_{train}]=2d\sigma^2/N$ **[OVĚŘENO cyklus 4: vlastní odvození $\tfrac2N\sum\mathrm{Cov}(\hat y_i,y_i)=2\sigma^2\mathrm{tr}(H)/N$ a simulace $N=40,d=6$, 20 000 opakování: 0,296 vs 0,300; ESL nedostupný]** (ESL; z odvození $\frac2N\sum_i\mathrm{Cov}(\hat y_i,y_i)$ a $\mathrm{tr}(H)=d$).
Tím vzniká $C_p=\mathrm{err}+2d\hat\sigma^2/N$ a AIC **[$C_p$: OVĚŘENO cyklus 4: vlastní odvození z optimismu výše; AIC: Z PAMĚTI – neověřitelné, Akaike není na arXiv]** (CMU poznámky tyto vzorce neobsahují).
### 9.2 Ridge a lasso
Ridge: $\hat\beta=\arg\min\|y-X\beta\|^2+\lambda\|\beta\|^2=(X^TX+\lambda I)^{-1}X^Ty$ [OVĚŘENO cyklus 4: vlastní odvození derivací; SVD tvar $X\hat\beta=\sum u_j\frac{d_j^2}{d_j^2+\lambda}u_j^Ty$ číselně potvrzen].
Pro $X=UDV^T$ (SVD) **[ODVOZENO]** je $X\hat\beta_{ridge}=\sum_j u_j\frac{d_j^2}{d_j^2+\lambda}u_j^Ty$: směry s malou $d_j$ (kolineární, málo informace) se potlačí nejvíc. Zkreslení roste, rozptyl klesá.
Lasso: $\min\tfrac12\|y-X\beta\|^2+\lambda\|\beta\|_1$; pro ortonormální $X$ **[ODVOZENO]** řešení je soft-thresholding $\hat\beta_j=\mathrm{sign}(\hat\beta^{ols}_j)\,(|\hat\beta^{ols}_j|-\lambda)_+$ (výběr proměnných). Ridge škáluje, lasso nuluje.
Bayesovské čtení **[OVĚŘENO cyklus 4: vlastní odvození, $-\log$ posterioru $=\|y-X\beta\|^2/2\sigma^2+\|\beta\|^2/2\tau^2$, tedy $\lambda=\sigma^2/\tau^2$; Laplace prior dá $\ell_1$]**: ridge = MAP s Gaussovým priorem, lasso = MAP s Laplaceovým priorem.
**Poznámka k finančním datům:** $\lambda$ se ladí na datech → je to další stupeň volnosti a započítává se do počtu pokusů $N$ z kap. 09. Regularizace snižuje rozptyl odhadu, ale nechrání proti výběru nejlepšího z mnoha modelů.
### 9.3 Křížová validace a její selhání v časových řadách
K-fold [ZDROJ: CMU Sec. 2.3]: $CV_k=\frac1{n_k}\sum_{i\in F_k}(y_i-\hat r^{(-k)}(x_i))^2$, $CV=\frac1K\sum_kCV_k$. Aproximace $\mathrm{Var}(CV)\approx\frac1K\mathrm{Var}(CV_1)$ platí jen pro malé $K$ a nezávislé foldy [ZDROJ: CMU Sec. 2.4] (u $K=n$ jsou foldy silně korelované).
CMU poznámky časové řady **neřeší** [ZDROJ].
**Selhání u časových řad [ODVOZENO logikou + Z PAMĚTI – ověřit konkrétní velikost; v cyklu 4 neověřitelné: ESL/de Prado nejsou na arXiv]:** (i) náhodné foldy míchají minulost a budoucnost → trénuje se na datech po testovacím bodě (look-ahead); (ii) sériová závislost a překrývající se štítky (např. $h$-denní výnos) → testovací pozorování jsou korelovaná s trénovacími sousedy → CV podhodnotí chybu;
(iii) nestacionarita → budoucnost nepodobná průměru minulosti. Léčení: purged CV a embargo (kap. 09), walk-forward.
**Protisměr [ZDROJ: Bergmeir–Hyndman–Koo 2018, CSDA 120, jen abstrakt/souhrn přes ideas.repec]:** pro **čistě autoregresní** modely s nekorelovanými chybami (model obsahuje správný) je standardní K-fold CV platné a podle simulací lepší než out-of-sample hold-out. Platí tedy podmíněně; u modelů se skrytou strukturou nebo selháním specifikace se důvody (i)–(iii) vrací.
Doplněk **[Z PAMĚTI – ověřit; v cyklu 4 neověřitelné: ESL (hastie.su.domains) nedostupný, host mimo povolené domény]** (ESL kap. 7, patrně §7.10): pravidlo jedné směrodatné chyby, a hlavně že **výběr proměnných musí proběhnout uvnitř smyčky CV** (jinak optimistický zkreslený odhad).

---

## Nesrovnalosti a chyby ve zdrojích
1. **MIT 18.S096 lec. 18 (výtah):** řada překlepů: „Brownain“, „negligable“, „Equiavlently“, „natrual“, „varialbes“, „Formalizaing“, „technalities“, „inudced“; v Př. 2.4 „F1“ místo $\mathcal F_{t_1}$; Př. 2.6 cituje „Thm 2.1“, ale výsledek je neočíslován před Thm 2.3; Thm 3.3 míchá $\omega$ a $B$ a má zbloudilou „0“ v mezi; důkaz Thm 1.1 obsahuje nadbytečné „+ ..dtdB_T“.
   Obsahově: **chybí** definice BM, rigorózní kvadratická variace (jen heuristika), explicitní GBM, Feynman–Kac. Tyto části jsem doplnil odvozením a Jacquierovými poznámkami.
2. **Jacquier (Imperial, AMDP):** Thm 1.1.16 „unique unique“; Rem. 1.1.17 „polsarisation“; Thm 1.1.24 má v prvním řádku „f0“ místo $f(0,X_0)$. Přečteno jen prvních 100 000 z 120 000 znaků; Feynman–Kac a Heston neověřeny (jen v obsahu).
3. **ZMA 2005 (NBER w10111, výtah):** (a) odhad šumu popsán jako $\hat\eta=[Y,Y]/(2n)$ s $\sqrt n(\hat\eta-\eta)\to N(0,E\varepsilon^4)$; z eq. 10 plyne $2n\eta^2$, tedy odhadovaný parametr je **$\eta^2$** (překlep v extrakci či ve studii – neověřeno); (b) „chyba řádu $n^{1/6}$“ je ve skutečnosti rychlost $n^{-1/6}$ chyby; (c) Table 1 (koeficienty $1{,}866$, $3{,}611c^2$ pro $I=3$; $1{,}000$, $1{,}5c^2$ pro $I=4$) je ve výtahu nejasná, **nepřebírám**; (d) finite-sample faktor $(1-\bar n/n)^{-1}$ (eq. 41) je v extrakci rozbitý.
4. **CMU Tibshirani errval.pdf:** překlepy („incure“, „sacrificying“, „midly“…), chybějící čtverce v rovnicích (eq. 1 a test-error v Sec. 2.1), $\hat r$ i $\hat{}r$ zaměnitelně. Zdroj nepokrývá AIC, ridge, lasso ani časové řady, i když zadání tuto látku vyžaduje.
5. **Věcný rozpor ve vnímání CV:** Bergmeir et al. (CV je platné pro čisté AR) × obecná praxe „CV na časových řadách nepoužívat“ (kap. 09, purged CV). Rozpor je jen zdánlivý: liší se předpoklady (nekorelované chyby, správně specifikovaný model); u finančních výnosů je splnění těchto předpokladů nepravděpodobné [ODHAD].
6. **ESL:** zadaný zdroj kap. 3 a 7 nebyl přístupný (4 pokusy, vždy chyba serveru). Rovnice AIC, $C_p$, optimismu, ridge, lasso jsou **nečteny ve zdroji**.

## Syntéza
1. Kvadratická variace Brownova pohybu je deterministická ($\langle W\rangle_T=T$); proto $(dW)^2=dt$ a Itôova korekce $\tfrac12\sigma^2f_{xx}$. Z toho drift log-ceny $\mu-\sigma^2/2$.
2. Itôův integrál bere hodnotu integrandu na levém konci (nepředvídavost); isometrie dává rozptyl P&L jako $E\int g^2\sigma^2dt$ (riziko ∝ pozice²).
3. Martingal + věta o zastavení dává bariérové pravděpodobnosti z jednoho vzorce; platí jen za podmínek (omezenost, spojité hlídání, žádné skoky, nezávislé přírůstky).
4. P vs. Q: Girsanov mění drift, ne volatilitu; $\mu$ se z dat odhaduje s chybou $\sigma/\sqrt T$, tedy v krátkých vzorcích nepoužitelně. Q není jednoznačné v nekompletním trhu.
5. Volatilita není konstantní: GARCH/Heston mají exponenciální paměť, data ukazují $H\approx0{,}1$ (rough vol, jen abstrakt) – napojení na kritický Hawkes z kap. 06.
6. Realizovaná vol: naivní RV má zkreslení $2n\eta^2$ roste s frekvencí; TSRV chybu snižuje na rychlost $n^{-1/6}$ (pomalá!) a předpokládá iid šum, který LOB nesplňuje.
7. Bias–variance: trénovací chyba je optimistická o ≈ $2d\sigma^2/N$; regularizace snižuje rozptyl, ale ladění $\lambda$ je další pokus (kap. 09: počítat do $N$).
8. CV je platné jen při nezávislosti/nekorelovaných chybách; v časových řadách vyžaduje purging/embargo a je podmíněně rozumné pro čisté AR; nikdy ne pro výběr z mnoha modelů bez korekce DSR/PBO.

## Implikace pro náš projekt
- (Jen poznámka.) Denní horizont BTC/ETH s 24/7 obchodováním: RV z 5minutových dat je rozumný kompromis mezi šumem a diskretizací **[ODHAD, neměřeno]**; mikrostrukturní šum na maličkých objemech (~1e-6 denního objemu) se do našich fillů prakticky nepromítne, ale do **měření volatility** ano.
- Odhad driftu z krátké historie je statisticky ztracený ($\sigma/\sqrt T$): rozhodování nesmí stát na $\hat\mu$ (propojení s kap. 09: DSR).
- Bariérový vzorec je jen hrubý náhled na pravděpodobnost zásahu limitu; rozhodovat se z něj nesmí (skoky, autokorelace, denní uzávěrky).
- Ladění $\lambda$, délek oken a velikosti KFold do $N$ pokusů (kap. 09); CV jen purged.

## Prostudované zdroje
| Zdroj | URL | Hloubka čtení |
|---|---|---|
| MIT OCW 18.S096 (Fall 2013), Lecture 18 „Itô calculus“ (lecture notes) | https://ocw.mit.edu/courses/18-s096-topics-in-mathematics-with-applications-in-finance-fall-2013/ef2c66c8079ba656210ad1fd4a5e2fa8_MIT18_S096F13_lecnote18.pdf | Celé přes WebFetch výtah (Itô, isometrie, Girsanov); nečteno doslova |
| Jacquier, *Advanced Mathematical Dev. of Probability* (Imperial) | https://www.ma.imperial.ac.uk/~ajacquie/IC_AMDP/IC_AMDP_Docs/AMDP.pdf | Prvních 100 000 z 120 000 znaků, výtah (QV, Itô, Girsanov, RN); FK a Heston nečteny |
| Zhang, Mykland, Aït-Sahalia (2005), JASA 100: „A Tale of Two Time Scales“ (NBER w10111) | https://www.nber.org/papers/w10111.pdf | Výtah (model, TSRV, Thm 1–4); konstanty nečitelné |
| Gatheral, Jaisson, Rosenbaum (2014/2018): „Volatility is rough“ | https://arxiv.org/abs/1410.3394 | Cyklus 4: plný PDF staženo (pdftotext), ověřen abstrakt a $H\approx0{,}1$; zbytek nečten |
| Bergmeir, Hyndman, Koo (2018), CSDA 120: validita CV pro AR | https://ideas.repec.org/a/eee/csdana/v120y2018icp70-83.html | Jen abstrakt/souhrn |
| Tibshirani, CMU „Error and validation“ (poznámky) | https://www.stat.cmu.edu/~ryantibs/advmethods/notes/errval.pdf | Celé přes výtah (bias–variance, CV) |
| Hastie, Tibshirani, Friedman, *ESL* 2nd ed., kap. 3, 7 | https://hastie.su.domains/ElemStatLearn/ | **Nepřečteno** (PDF nedostupné, viz začátek) |

## Otevřené otázky → další cyklus
1. Přímé přečtení ESL kap. 3 (3.4 ridge/lasso) a 7 (7.2–7.4, 7.10) z oficiální verze, ověření vzorců optimismu/AIC a pravidla 1 SE (Hastie–Tibshirani–Friedman 2009).
2. Rough Heston a rough Bergomi: El Euch–Rosenbaum (2019), Bayer–Friz–Gatheral (2016); odhad $H$ pro BTC/ETH.
3. Konzistentní odhad integrované volatility při šumu závislém na LOB: Barndorff-Nielsen–Hansen–Lunde–Shephard (2008, realised kernels), Jacod–Li–Mykland–Podolskij–Vetter (2009, pre-averaging).
4. Girsanov v nekompletních trzích a perpetuálních futures s funding rate: ocenění perp (např. Ackerer–Hugonnier–Jermann 2023) – ověřit.
5. Optional stopping a bariéry při diskrétním hlídání: Broadie–Glasserman–Kou (1997) korekce $e^{\pm0{,}5826\sigma\sqrt{\Delta t}}$ [OVĚŘENO cyklus 4 jen konstanta: $-\zeta(1/2)/\sqrt{2\pi}=0{,}58260$ (mpmath); znění věty a směr posunu bariéry nečteny].
6. Cross-validation v závislých datech: Racine (2000), Burman–Chow–Nolan (1994, h-block CV); porovnání s purged/embargo z kap. 09.

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/Volatilita|Volatilita]] · [[Mapa/Pojmy/Přeučení|Přeučení]] · [[Mapa/Pojmy/Funding a perpetuals|Funding a perpetuals]]
- **Vedlejší kapitoly:** [[knihovna/kvant/10-rozhodovani-hry|10 Rozhodování, pravděpodobnost a teorie her]] · [[knihovna/kvant/12-nizkolatencni-architektura|12 Architektura nízkolatenčních obchodních systémů]] · [[knihovna/kvant/README|Kvantová znalostní báze („mozek“ – mikrostruktura, HFT,…]]
- **Zmiňuje ji:** [[knihovna/kvant/README|Kvantová znalostní báze („mozek“ – mikrostruktura, HFT,…]]
<!-- /souvisi -->
