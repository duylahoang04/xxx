---
kapitola: 04
tema: Optimální market making (Avellaneda–Stoikov, Guéant–Lehalle–Fernandez-Tapia, Cartea et al.)
cyklus: 2
datum: 2026-12-17
overeno: cyklus 4 (2026-12-17)
navazuje_na: 01 anatomie LOB a tvorba ceny
dalsi: 05
---

# 04 Optimální market making

Pozn. k poctivosti: zdroje jsem četl přes nástroj WebFetch, který vrací **shrnutí/extrakci** PDF, ne doslovný text. Extrakce
řeckých symbolů je u Avellaneda–Stoikov (AS) poškozená; rovnice níže jsou proto buď (a) převzaté z extrakce a
**zkontrolované vlastním odvozením či číselným přepočtem** (značeno „ověřeno výpočtem“), nebo (b) označené
**[Z PAMĚTI – ověřit]**. Doslovné čtení celých PDF se nekonalo.

## 0. Jaký problém řešíme
Market maker (MM) vystavuje bid a ask. Vydělává spread, ale drží zásobu (inventory) $q$, která je vystavena pohybu ceny,
a obchoduje s protistranami, z nichž část je informovaná. Otázky:
1. Jak zvolit vzdálenost kotací od „férové“ ceny jako funkci zásoby, času a volatility?
2. Jak vzniká **rezervační cena** posunutá od midu podle zásoby?
3. Co se stane s uzavřenými vzorci, když přidáme tvrdé limity zásoby (GLF) a krátkodobý informovaný tok / alfa (Cartea a kol.)?
4. Které předpoklady jsou nereálné a jak se parametry kalibrují?

---

## 1. Avellaneda & Stoikov (2008), Quantitative Finance 8(3), 217–224
Hloubka čtení: celé PDF z autorovy stránky (NYU) přes extrakci WebFetch; výsledky tabulek 1–3 jsem přepočetl. **Cyklus 4: originální PDF se nepodařilo stáhnout (host math.nyu.edu zablokován, HTTP 403) – číslování rovnic a překlepy NEOVĚŘITELNÉ.** Samotné vzorce (rezervační ceny, spread, spready 1,49/1,35/3,02) jsou v cyklu 4 znovu ověřeny nezávislým symbolickým/numerickým výpočtem (sympy): $r^a,r^b$ souhlasí přesně; průměrné spready vycházejí 1,4908 / 1,3489 / 3,0217.

### 1.1 Model
- Mid cena: $dS_u=\sigma\,dW_u$, $S_t=s$ (aritmetický Brownův pohyb bez driftu; geometrickou verzi autoři zavrhují, protože
  vede k neomezeným užitkům – poznámka pod čarou). Nulový úrok.
- Užitek CARA: $\max\; E_t[-\exp(-\gamma(X_T+q_T S_T))]$, $\gamma>0$ averze k riziku, $X$ hotovost, $q_t=N^b_t-N^a_t$ zásoba,
  na konci se zásoba likviduje v $S_T$ (bez nákladů).
- Kotace: bid $p^b=s-\delta^b$, ask $p^a=s+\delta^a$, 1 akcie na příkaz, aktualizace spojitě a zdarma.
- Plnění: poissonovské s intenzitou $\lambda^{a}(\delta^a)$, $\lambda^{b}(\delta^b)$, klesající ve vzdálenosti. Konkrétně
  $\lambda(\delta)=A e^{-k\delta}$ (Sekce 2.5: odvozeno z mocninného rozdělení velikostí obchodů s exponentem ≈1,4–1,53
  [Gopikrishnan 2000; Maslow–Mills 2001; Gabaix 2006, citované v AS] a logaritmického dopadu obchodu na cenu).

### 1.2 Rezervační cena při „zmrazené“ zásobě
Hodnotová funkce agenta, který nekotuje (zásoba $q$ drženo do $T$):
$v(x,s,q,t)=-e^{-\gamma x}\exp\!\big(-\gamma q s+\tfrac12\gamma^2q^2\sigma^2(T-t)\big)$ (extrakce vynechala část $\gamma$; tvar jsem
odvodil a potvrdil).
Rezervační cena prodeje $r^a$ je řešení $v(x+r^a,s,q-1,t)=v(x,s,q,t)$, nákupu $r^b$ řešení $v(x-r^b,s,q+1,t)=v(x,s,q,t)$.
Vlastní odvození (ověřeno výpočtem; značí $\tau=T-t$):
$$r^a=s+\tfrac12(1-2q)\gamma\sigma^2\tau,\qquad r^b=s+\tfrac12(-1-2q)\gamma\sigma^2\tau,$$
$$r=\tfrac12(r^a+r^b)=s-q\gamma\sigma^2(T-t).$$
Interpretace: $q>0$ (long) posune rezervační cenu pod mid → MM chce prodávat, kotace se posunou dolů; $q<0$ naopak.
Posun roste s rizikem $\gamma\sigma^2\tau$.

### 1.3 HJB a optimální kotace
Pro $u(s,x,q,t)=\sup E_t[-\exp(-\gamma(X_T+q_T S_T))]$:
$$u_t+\tfrac12\sigma^2u_{ss}+\max_{\delta^b}\lambda^b(\delta^b)\big[u(s,x-s+\delta^b,q+1,t)-u\big]+\max_{\delta^a}\lambda^a(\delta^a)\big[u(s,x+s+\delta^a,q-1,t)-u\big]=0,$$
$u(s,x,q,T)=-\exp(-\gamma(x+qs))$. Ansatz $u=-e^{-\gamma x}e^{\theta(s,q,t)}$ redukuje rovnici na $\theta$ s $\theta(s,q,T)=\gamma q s$ (v extrakci
chybělo $\gamma$ a znaménka; rekonstruováno).
Podmínka prvního řádu dává implicitní vztah (AS rov. 18–19):
$$s-r^b=\delta^b-\tfrac1\gamma\ln\!\Big(1-\gamma\frac{\lambda^b(\delta^b)}{\lambda^{b\prime}(\delta^b)}\Big)$$
a analogicky pro ask. Pro $\lambda=Ae^{-k\delta}$ je $\lambda/\lambda'=-1/k$, tedy
$$\delta^b=(s-r^b)+\tfrac1\gamma\ln(1+\tfrac\gamma k),\qquad \delta^a=(r^a-s)+\tfrac1\gamma\ln(1+\tfrac\gamma k)$$
(odvozeno z uvedeného vztahu, ověřeno). Sečtením:
$$\boxed{\;\delta^a+\delta^b=\gamma\sigma^2(T-t)+\tfrac2\gamma\ln\!\Big(1+\frac\gamma k\Big)\;}\qquad r(s,q,t)=s-q\gamma\sigma^2(T-t).$$
Pozn.: AS tyto vzorce získávají **aproximací** $\theta=\theta_0+q\theta_1+\tfrac12q^2\theta_2$ (rozvoj v $q$ do 2. řádu), nejde o přesné řešení HJB.
Rezervační cena z přesného $\theta$: $r^b=[\theta(s,q+1,t)-\theta(s,q,t)]/\gamma$ **[znaménka a $1/\gamma$ z extrakce]**.
Limity: $\gamma\to0$ dává $\tfrac2\gamma\ln(1+\gamma/k)\to 2/k$, tedy rizikově neutrální spread $2/k$ (vlastní odvození).

### 1.4 Simulace v AS
Parametry: $s=100$, $T=1$, $\sigma=2$, $dt=0{,}005$, $q_0=0$, $k=1{,}5$, $A=140$, 1000 běhů; benchmark = symetrická strategie kolem midu se stejným
průměrným spreadem.

| $\gamma$ | strategie | zisk (průměr) | sm. odch. zisku | konečné $q$ (sm. odch.) |
|---|---|---|---|---|
| 0,1 | inventory | 65,0 | 6,6 | 2,9 |
| 0,1 | symetrická | 68,4 | 12,7 | 8,4 |
| 0,01 | inventory | 68,6 | 8,7 | 5,1 |
| 0,01 | symetrická | 68,8 | 12,8 | 8,7 |
| 1 | inventory | 31,4 | 5,0 | 1,7 |
| 1 | symetrická | 44,0 | 11,0 | 5,1 |

Čísla jsou z extrakce AS (tab. 1–3); **průměrné spready 1,49 / 1,35 / 3,02 jsem přepočetl** podle vzorce výše s průměrem $(T-t)=0{,}5$:
$20\ln(1{,}0667)+0{,}2=1{,}49$; $200\ln(1{,}00667)+0{,}02=1{,}35$; $2\ln(1{,}667)+2=3{,}02$ – sedí.
Závěr: inventářová strategie nesnižuje střední zisk dramaticky, ale výrazně snižuje rozptyl zisku a zásoby. **Je to simulace
v modelu, který sám generuje data (stejná $A,k$, Brown, Poisson) – nejde o empirický test.**

### 1.5 Předpoklady a reálná omezení (AS)
- Mid je martingal bez autokorelace, bez driftu a bez skoků; **žádný adverse selection**: pořadí protistrany je nezávislé na budoucím pohybu ceny.
- Intenzity jsou deterministické, konstantní, závislé jen na vzdálenosti; nezávislé na volatilitě, denní době, stavu knihy.
- Kotace lze měnit spojitě a zdarma; jedna akcie; bez poplatků; MM nemá vlastní dopad na cenu.
- Žádný limit zásoby (viz §2), likvidace v $S_T$ bez nákladů, konečný horizont $T$ (u nepřetržitě obchodovaného trhu umělý; AS nabízejí i variantu
  s nekonečným horizontem a diskontem $\omega$, kterou jsem nemohl z poškozené extrakce spolehlivě rekonstruovat – **[Z PAMĚTI – ověřit]** podmínka $\omega>\tfrac12\gamma^2\sigma^2(q_{max}+1)^2$ uvedená extrakcí; **NEOVĚŘITELNÉ cyklus 4: PDF AS nedostupné (403)**).
- Časový krok musí být větší než typický tick a dost malý, aby dvojitá plnění byla vzácná (AS sekce 3.3).
- Nemodeluje se **priorita ve frontě, latence ani tick** (diskrétní ceny); optimální kotace je spojitá, reálná je na mřížce.

---

## 2. Guéant, Lehalle, Fernandez-Tapia (2013), Math. Financ. Econ. 7(4), 477–507 (arXiv 1105.3115 v5)
Hloubka čtení: PDF arXiv v5 přes extrakci WebFetch (model, věty, asymptotika, extenze, backtest); důkazy nečteny. [OVĚŘENO cyklus 4: PDF arXiv 1105.3115v5 doslovně: Prop. 1–5, Věty 1–2, Prop. 3, sekce 5.1, 5.2, 6.6, 7; kontrola vzorců níže.]

### 2.1 Problém a změna
Stejný základ jako AS (mid $dS=\sigma dW$, $\lambda(\delta)=Ae^{-k\delta}$, CARA), ale **zásoba je omezená $|q|\le Q$**: na hranici se
kotace na straně, která by limit porušila, zruší. HJB je pak soustava $2Q+1$ rovnic (po jedné na $q$) a lze ji **přesně** převést na lineární ODE.

### 2.2 Přesné řešení
Substituce $u(t,x,q,s)=-\exp(-\gamma(x+qs))\,v_q(t)^{-\gamma/k}$ s
$$\alpha=\tfrac{k}{2}\gamma\sigma^2,\qquad \eta=A\Big(1+\tfrac\gamma k\Big)^{-(1+k/\gamma)}$$
dává lineární systém $\dot v_q=\alpha q^2 v_q-\eta(v_{q-1}+v_{q+1})$, $v_q(T)=1$, tj. $v(t)=\exp(-M(T-t))\mathbf 1$ s třídiagonální maticí $M$
(diagonála $\alpha q^2$, mimo-diagonála $-\eta$) [OVĚŘENO cyklus 4: GLF Prop. 1–2; ODE $\dot v_q=\alpha q^2v_q-\eta(v_{q-1}+v_{q+1})$ s okrajovými rovnicemi pro $\pm Q$ je v originále doslova, $\alpha=\tfrac k2\gamma\sigma^2$, $\eta=A(1+\gamma/k)^{-(1+k/\gamma)}$, $u=-\exp(-\gamma(x+qs))v_q^{-\gamma/k}$]. Optimální kotace (Věta 1 [OVĚŘENO cyklus 4: GLF Thm 1, platí pro $q\ne Q$ (bid), $q\ne-Q$ (ask)]):
$$\delta^{b*}(t,q)=\tfrac1k\ln\frac{v_q}{v_{q+1}}+\tfrac1\gamma\ln\!\big(1+\tfrac\gamma k\big),\quad
\delta^{a*}(t,q)=\tfrac1k\ln\frac{v_q}{v_{q-1}}+\tfrac1\gamma\ln\!\big(1+\tfrac\gamma k\big),$$
spread $\psi^*=\delta^{a*}+\delta^{b*}=-\tfrac1k\ln\frac{v_{q+1}v_{q-1}}{v_q^2}+\tfrac2\gamma\ln(1+\tfrac\gamma k)$.

### 2.3 Asymptotika $T\to\infty$ (Věta 2) a uzavřená aproximace
Kvótace konvergují k časově nezávislým limitám, které závisí na $f^0$ – kladném vlastním vektoru nejmenšího vlastního čísla $M$:
$\delta^{b}_\infty(q)=\tfrac1\gamma\ln(1+\tfrac\gamma k)+\tfrac1k\ln\frac{f^0_q}{f^0_{q+1}}$ (ask symetricky).
Spojitá aproximace (Prop. 3): $\tilde f^0(x)\propto\exp(-\tfrac12\sqrt{\alpha/\eta}\,x^2)$ (gaussián v $q$) [OVĚŘENO cyklus 4: GLF Prop. 3 a následující aproximace – vzorec s $(2q\pm1)/2$ a odmocninou je v originále totožný], tedy
$$\delta^b_\infty(q)\approx\tfrac1\gamma\ln\!\big(1+\tfrac\gamma k\big)+\tfrac{2q+1}{2}\sqrt{\frac{\sigma^2\gamma}{2kA}\Big(1+\frac\gamma k\Big)^{1+k/\gamma}},\quad
\delta^a_\infty(q)\approx\tfrac1\gamma\ln\!\big(1+\tfrac\gamma k\big)-\tfrac{2q-1}{2}\sqrt{\cdots},$$
$$\psi_\infty(q)\approx\tfrac2\gamma\ln(1+\tfrac\gamma k)+\sqrt{\cdots}.$$
**Kontrola:** dosazením $\ln(f_q/f_{q+1})=\tfrac12\sqrt{\alpha/\eta}\,(2q+1)$ a definic $\alpha,\eta$ vychází přesně uvedený vzorec (ověřeno výpočtem). Aproximace je dobrá pro malá $|q|$, horší u hranic.
**Číselný příklad (vlastní přepočet z parametrů GLF):** $\sigma=0{,}3$ tick/√s, $A=0{,}9$ s⁻¹, $k=0{,}3$ tick⁻¹, $\gamma=0{,}01$ tick⁻¹:
$\tfrac1\gamma\ln(1+\gamma/k)\approx3{,}28$ tick, odmocnina $\approx0{,}068$ tick. Půl-spread je tedy téměř celý dán „rizikově-neutrální“ složkou a **posun podle zásoby
(~0,07 ticku na jednotku $q$) je řádově menší než tick**. To je důležité: v praxi zaokrouhlení na tick řízení zásoby často zcela maskuje (GLF ve svém backtestu zaokrouhlují).

### 2.4 Extenze v GLF
- **Drift $\mu$:** ODE získá člen $-\beta q$, $\beta=k\mu$; limitní bid se posune o ≈ $-\mu/(\gamma\sigma^2)$ a ask o $+\mu/(\gamma\sigma^2)$ (aproximace) [OVĚŘENO cyklus 4: GLF sekce 5.1, Prop. 4, $\beta=k\mu$; bid $-\mu/(\gamma\sigma^2)$, ask $+\mu/(\gamma\sigma^2)$].
- **Adverse selection / dopad (parametr $\xi$):** $dS=\sigma dW+\xi dN^a-\xi dN^b$ (cena skočí o $\xi$ po každém plnění). Kvótace se posunou o $\xi/2$, spread se rozšíří o $\xi$,
  $\eta\to\eta e^{-k\xi/2}$ [OVĚŘENO cyklus 4: GLF Prop. 5, i terminální podmínka $v_q(T)=e^{-k\xi q^2/2}$, kterou kapitola neuvádí]. Je to jednoduchý, ale **parametrický** model informovaného toku.
- **Srovnávací statika (GLF §6):** vyšší $\sigma^2$ rozšiřuje spread; vyšší $A$ ho zužuje; vyšší $k$ ho zužuje; vliv $\gamma$ je nejednoznačný.
- **Backtest (§7):** France Telecom, 15. 3. 2012; velikost příkazu = průměrná velikost obchodu (1105 akcií), kvótace zaokrouhlené na tick, obnova po $\Delta t$.
  Autoři uvádějí P&L ≈ 1400 EUR (osa Obr. 11 do 1400, přesná koncová hodnota nečitelná z textové vrstvy) vs. naivní strategie 1. úrovně (Obr. 12, osa −600 až 200 EUR; [OPRAVENO cyklus 4: bylo „−600 až 800“, horní mez osy naivní strategie je 200, ne 800; přesná koncová hodnota z textu PDF nezjistitelná]), ale výslovně že jde jen o ilustraci modelu, ne o hodnocení. [OVĚŘENO cyklus 4: FT 15. 3. 2012, 10:00–16:00, ATS = 1105, kvótace zaokrouhleny na tick; $\gamma$ zvoleno libovolně tak, aby zásoba zůstala v ±10 ATS.] **Jeden titul, jeden den, in-sample – bez statistické vypovídací hodnoty.**

### 2.5 Vztah k AS (podle GLF)
AS kvótace jsou podle GLF jen Taylorovým rozvojem 1. řádu v čase u $T$; daleko od $T$ jsou optimální kvótace téměř nezávislé na $t$ (konvergence k §2.3).
GLF tvrdí, že u AS bez limitu zásoby je optimalita a přípustnost kvótací **otevřený problém** [OVĚŘENO cyklus 4: GLF závěr, doslova „no proof of optimality is available … admissibility … open problem“].

---

## 3. Cartea, Jaimungal, Ricci (2014), SIAM J. Financial Math. 5(1), 415–444 (DOI 10.1137/130911196)
**Pozor – identifikace:** uživatelem uvedený název „Buy low sell high: a HFT perspective“ je jiná práce (Cartea–Jaimungal–Ricci, SSRN 2012, viz Otevřené otázky; nečtena).
Přečtený a legální soubor (Oxford ORA) nese název **„Algorithmic Trading, Stochastic Control, and Mutually-Exciting Processes“** a je pozdější vývoj téhož
týmu. Hloubka čtení: extrakce modelu, HJB, vět o kvótacích, kalibrační přílohy a simulační tab. 1 (WebFetch); důkazy nečteny.

### 3.1 Model (adverse selection přes drift a Hawkesovy intenzity)
- Mid: $dS_t=\alpha_t\,dt+\sigma dW_t$ (s $\upsilon=0$), kde **krátkodobá alfa**
  $d\alpha_t=-\zeta\alpha_t dt+\sigma_\alpha dB_t+\varepsilon^+dM^+_t-\varepsilon^-dM^-_t$ — vlivné nákupní tržní příkazy zvedají drift, prodejní jej snižují,
  s návratem k nule rychlostí $\zeta$.
- Tržní příkazy přicházejí jako vzájemně se vzrušující (Hawkesův) proces: $d\lambda^\mp_t=\beta(\theta-\lambda^\mp_t)dt+\eta\,dM^\mp_t+\nu\,dM^\pm_t$,
  podmínka ergodicity $\beta>\rho(\eta+\nu)$; každý příkaz je „vlivný“ s pravděpodobností $\rho$.
- Plnění limitního příkazu v $\delta^\pm$ od midu: $\Lambda^\pm=\lambda^\pm h^\pm(\delta;\kappa)$, $h=e^{-\kappa\delta}$ nebo $(1+\kappa\delta)^{-\alpha}$; hloubka $\kappa^\pm_t$ je sama stochastická
  (reverze k $\vartheta$ se skoky).
- Cíl: $\sup E[X_T+q_TS_T-\phi\int_t^Tq_s^2ds]$ — **riziko-neutrální s kvadratickou penalizací zásoby** $\phi$ (ne CARA jako AS/GLF).
- Wealth: $dX=(S+\delta^+)dN^+-(S-\delta^-)dN^-$. Ansatz $\Phi=x+qs+g(t,q,\alpha,\lambda,\kappa)$.

### 3.2 Výsledek
Pro exponenciální plnění je optimum přesně $\delta^\pm=\max\{\tfrac1{\kappa^\pm}[S^\pm_{q\lambda}g-S^\pm_\lambda g],0\}$ (Prop. 6, dle extrakce).
Obecně je rozvoj v malých parametrech ($\phi$, $\alpha$, $E\varepsilon$):
$\delta^{\pm*}=\delta^\pm_0+\alpha\delta^\pm_\alpha+\ldots$; rizikově neutrální půl-spread $\delta_0>0$ řeší $\delta h'(\delta)+h(\delta)=0$.
Pro $h=e^{-\kappa\delta}$ vychází $\delta_0=1/\kappa$ (vlastní odvození) – **shoduje se s AS/GLF limitou $\gamma\to0$**, kde půl-spread je $1/k$.
Uzavřené vzorce (Cor. 4, rov. 16–17) pro symetrické parametry obsahují $E[\int\alpha]$ a člen $(1\mp2q)(T-t)$ – extrakce u koeficientu $B(\delta_0;\kappa)$ nespolehlivá, vzorec zde nepřepisuji **NEOVĚŘITELNÉ cyklus 4: Oxford ORA zablokováno (403), originál CJR nelze stáhnout; na arXiv tato práce není (hledáno API)**.
Kvalitativně: kladná alfa → ask se rozšíří (ochrana proti vyzobnutí) a bid se zúží (směrový vstup); člen zásoby tlačí $q$ k nule.

Simulace (5 min, 5000 replikací, cena 100, $\phi\in\{10^{-5},2\cdot10^{-5},4\cdot10^{-5}\}$, náklad likvidace 1 bp a 10 bp): s alfou správně specifikovanou
průměrné P&L ≈ 14,1 (sm. odch. 7,0) při $\phi=10^{-5}$; s ignorovanou alfou **−3,8 (2,8)**; při špatně zadaném $\rho=0$ −4,3. Kvalitativní závěr autorů: MM
bez předpovědi krátkodobé alfy je „vytlačen z trhu“. **Čísla pocházejí z vlastního generujícího procesu modelu, ne z reálných dat.**
Kalibrace (Příloha A, INTC, jedna hodina; $\rho=1$ předpokládáno): $\hat\beta=3774$, $\hat\theta=0{,}22$, $\hat\eta=2766$, $\hat\nu=54$ (jednotky dle extrakce nejasné).

---

## 4. Cartea & Wang, „Market Making with Alpha Signals“ (preprint 2020, nepublikovaný v mém zdroji)
Hloubka čtení: extrakce abstraktu, modelu, popisu dat; HJB-QVI zmíněno, numerické řešení nečteno.
- Mid je **čistý skokový proces** $dS=\sigma(dJ^+-dJ^-)$ ($\sigma$ = 1 tick), skoky jsou dvojitě stochastické Poissonovy s intenzitami $\mu^\pm=(\alpha)^\pm+\theta$;
  alfa $d\alpha=-\kappa\alpha dt+\xi dW+\eta^+(dM^{0+}+dM^+)-\eta^-(dM^{0-}+dM^-)$ (tržní příkazy ostatních i vlastní plnění zvedají alfu).
- MM řeší kvazi-variační nerovnost (limitní **i tržní** příkazy, penalizace $\phi q^2$, likvidace $q(S-\mathrm{sign}(q)\Upsilon_{MO}-\psi q)$). **Není uzavřené řešení**; řeší se numericky;
  limitní příkaz se zadá, pokud $\Upsilon_{LO}+\tilde h(t,\alpha+\eta^+,q-1)>\tilde h(t,\alpha+\eta^+,q)$ (indikátorové pravidlo).
- Data: 10 titulů na Nasdaq (COST, CSCO, EBAY, EXPE, GILD, MSFT, ORCL, PYPL, QCOM, VRTX), 10:00–15:30, 11. 2. 2019 – **jediný den kalibrace**; simulace $T=300$ s pro CSCO, EBAY, GILD.
- Závěr autorů: vyšší tolerance k riziku zásoby zvyšuje očekávaný zisk ze signálu (více spekulativních obchodů).

---

## 5. Ho & Stoll (1981), J. Financial Economics 9, 47–73 [OVĚŘENO cyklus 4: GLF ref. [17], „Optimal dealer pricing under transactions and return uncertainty“, JFE 9(1), 47–73]
**Nečteno** (zdroj není volně dostupný; nezkoušel jsem pirátské kopie). Z paměti **[Z PAMĚTI – ověřit; obsah studie cyklus 4 stále nečten, citace ověřena jen přes GLF]**: první model dealera jako
optimalizátora zásoby s rizikovou averzí, spread = kompenzace za držení zásoby a za adverse selection; GLF a AS se na něj odvolávají (GLF abstrakt: „similar to the one introduced by Ho and Stoll [17] and formalized mathematically by Avellaneda and Stoikov [3]“ – [OVĚŘENO cyklus 4]).

---

## 6. Rozbor předpokladů a reálných omezení (shrnutí napříč zdroji)
| Předpoklad | Kde | Problém v realitě |
|---|---|---|
| Brownův mid bez driftu a skoků | AS, GLF | Mid na tick-úrovni je skokový (Cartea–Wang); krátkodobá předvídatelnost toku (CJR) |
| Poissonovo plnění s $\lambda=Ae^{-k\delta}$ | AS, GLF | Tok je shlukovaný (Hawkes, CJR $\hat\eta\gg\hat\theta$); $A,k$ závisejí na režimu, ne konstantní |
| Nezávislost plnění a budoucí ceny | AS | Plnění je informační událost – **adverse selection**; GLF ji přidávají jako konstantní skok $\xi$, CJR jako stochastický drift |
| Spojitá zdarma obnova kotací | AS, GLF | Latence, poplatky za zrušení, **priorita ve frontě** (FIFO, viz kap. 01) – model ji neobsahuje vůbec |
| Spojitá cena | AS, GLF | Tick: u GLF-parametrů je posun zásoby ~0,07 ticku → zaokrouhlení rozhoduje |
| CARA, likvidace v midu bez nákladů | AS, GLF | Konec dne/horizontu: reálná likvidace stojí spread + dopad (Cartea–Wang to modelují) |
| Jednotková velikost příkazu | AS, GLF | Reálné velikosti kolísají; GLF v backtestu používají průměrnou velikost |
Latenci, frontovou prioritu a tick v těchto čtyřech zdrojích nenacházím modelované; **nemám k nim z těchto zdrojů žádná čísla** (viz otevřené otázky).

### Kalibrace
- **AS:** $A,k$ z teoretického odvození (rozdělení velikostí obchodů + log dopad) nebo fit $\lambda$ na pozorovaných plněních; $\sigma$ z mid cen. Samotný odhad $k$ AS v textu empiricky neprovádějí (jen simulační hodnoty 1,5 / 140).
- **GLF:** parametry ($\sigma=0{,}3$, $A=0{,}9$, $k=0{,}3$, $\gamma=0{,}01$) jsou ilustrační; podrobný postup odhadu v mé extrakci chybí – **nezjištěno**.
- **CJR:** Hawkesovy parametry odhadnuty z jedné hodiny dat INTC (okno 2 s, předpoklad $\rho=1$); autoři sami říkají, že kalibrace s $\rho<1$ zůstala na později.
- **Cartea–Wang:** odhad na jednom dni (10 titulů), Tab. 1–2.

## Nesrovnalosti a chyby ve zdrojích
1. **AS rov. 7:** v extrakci je rezervační cena nákupu s faktorem $(1-2q)$; správně $(-1-2q)$ (potvrzeno vlastním odvozením – jen tak vychází rov. 8). Překlep nebo chyba extrakce – **nelze rozlišit bez originálu**.
2. **AS sekce 3.3:** „kotace v čase T“ má být v čase $t$; znaménkové konvence pro hotovost (bid strana) nejsou konzistentní mezi vzorcem $dX$ a popisem simulace (dle extrakce).
3. **AS vs. GLF:** AS spread $\gamma\sigma^2(T-t)+\tfrac2\gamma\ln(1+\gamma/k)$ je 1. řád v čase; GLF ukazují, že u dlouhého horizontu se spread blíží konstantě (§2.3) a že optimalita AS bez limitu zásoby není dokázána (tvrzení GLF).
4. **Různé účelové funkce:** AS/GLF = CARA užitek; CJR/Cartea–Wang = riziko-neutrální + $\phi q^2$. $\gamma$ a $\phi$ nejsou přímo převoditelné; GLF to v pozn. pod čarou zmiňují. Srovnávat „optimální spread“ napříč pracemi proto bez převodu nelze.
5. **CJR – datování:** soubor má na první straně „published July 22, 2014“, ale Příloha A uvádí kalibraci na datech **29. 1. 2018** (INTC). Časově to nemůže být konzistentní s publikací z 2014; buď jde o pozdější revizi/chybně nahraný soubor, nebo překlep. Nelze rozhodnout bez originálu. **Pozn. hlavního výzkumníka [Z PAMĚTI – ověřit]:** práce s tímto názvem vyšla podle mé paměti v *SIAM Review* 60(3), 2018; „Buy low, sell high: a high frequency trading perspective“ je jiná práce ze *SIAM J. Financial Mathematics* 5 (2014). Datování 2018 by tedy sedělo a chyba je spíš v přiřazení časopisu a roku.
6. **Identifikace práce:** uživatelem zadaná „Buy low sell high“ vs. skutečně přečtená SIFIN 2014 (viz §3); čísla z jedné nelze připisovat druhé.
8. **GLF vnitřní nesrovnalost (nalezeno cyklus 4):** sekce 6.6 říká, že přímý efekt $\xi$ je „přidat $2\xi$ ke každé kvótě“, ale vzorce v Prop. 5 a v téže sekci dávají $+\xi/2$ ke každé kvótě (spread $+\xi$); správně je $\xi/2$ (konzistentní s Prop. 5 a s kapitolou), „2ξ“ je pravděpodobně překlep autorů.
9. **Kapitola vs. AS tabulky:** hodnoty zisků/sm. odchylek z Tab. 1–3 AS NEOVĚŘITELNÉ (PDF nedostupné); ověřeny jen spready.
7. **CJR – koeficient $B(\delta_0;\kappa)$** v extrakci neúplný (čitatel nejasný); neopisuji.

## Syntéza
1. Jádro MM modelů je **jednoduché**: rezervační cena $s-q\gamma\sigma^2\tau$ a půl-spread $\tfrac1\gamma\ln(1+\gamma/k)$ + člen rizika. Při $\gamma\to0$ zbude $1/k$ – cena likvidity je dána jen sklonem plnění.
2. Zásoba posouvá kotace **málo** (u GLF parametrů ~0,07 ticku na kus), spread je dominován $k$ a $\gamma$. Řízení zásoby je druhořadé vůči správnému spreadu a ochraně proti informovanému toku.
3. Limit zásoby $Q$ (GLF) udělá z nestabilního AS problému dobře definovaný lineární systém s přesným řešením a gaussovskou asymptotikou – **to je nejpoužitelnější uzavřený výsledek kapitoly**.
4. Zásadní zjednodušení je **vyloučení adverse selection**. Když ho přidáme (GLF $\xi$, CJR drift/Hawkes, Cartea–Wang alfa), spread musí růst a MM, který signál ignoruje, má v modelu záporné P&L (CJR: −3,8 vs. +14 v jejich simulaci).
5. Veškerá kvantitativní evidence v těchto zdrojích je **simulační nebo jedno-denní/jedno-titulová** (AS simulace, GLF 1 den FT, CJR 1 h INTC, CW 1 den). Žádná z nich nedokládá ziskovost v realitě po nákladech.
6. Priorita fronty, latence a tick – nejdůležitější praktické faktory – tyto modely neobsahují; jejich ekonomika je jinde (kap. 07 plánovaná).
7. Kalibrace $A,k$ je slabé místo: parametry nejsou stabilní v čase a závisí na režimu; v textu nenacházím robustní postup odhadu.

## Implikace pro náš projekt (jen poznámka, nic netestováno)
Obchodování BTC/ETH perp na denním horizontu s objemem ~1e-6 denního objemu je **poziční / taker-případ, ne market making**: nejsme v pozici, kde bychom kotovali oboustranně
a řídili zásobu; frontovou prioritu a latenci nemáme. Použitelné je (a) jako **model nákladů**: půl-spread a $k$ jako odhad ceny likvidity, kterou platíme jako taker; (b) jako varování,
že obchod proti informovanému toku (adverse selection) je reálný náklad i pro limitní příkazy; (c) jako vodítko pro maker vstupy: fill pravděpodobnost klesá exponenciálně ve vzdálenosti – ale
parametr $k$ musí být odhadnut na datech burzy (ne z těchto prací).

## Prostudované zdroje
| Zdroj | URL | Hloubka čtení |
|---|---|---|
| Avellaneda & Stoikov (2008), *High-frequency trading in a limit order book*, Quantitative Finance 8(3) | https://math.nyu.edu/~avellane/HighFrequencyTrading.pdf | celé (extrakce WebFetch, symboly poškozené); tab. 1–3 přepočteny; **cyklus 4: PDF nedostupné (403), vzorce ověřeny sympy** |
| Guéant, Lehalle, Fernandez-Tapia (2013), *Dealing with the inventory risk*, Math. Financ. Econ. 7 | https://arxiv.org/abs/1105.3115 , https://arxiv.org/pdf/1105.3115v5 | PDF doslovně (cyklus 4): abstrakt, Prop. 1–5, Věty 1–2, Prop. 3, sekce 5.1, 5.2, 6.6, 7, závěr, reference; důkazy nečteny |
| Cartea, Jaimungal, Ricci, *Algorithmic Trading, Stochastic Control, and Mutually-Exciting Processes* (pravděpodobně SIAM Review 60(3), 2018 [Z PAMĚTI – ověřit; cyklus 4 NEOVĚŘITELNÉ – ORA zablokováno]; soubor uvádí 2014) | https://ora.ox.ac.uk/objects/uuid:a43beae7-ed40-4848-b092-6aa1aef4ae96/files/m1969a15b75797755bb674aaeeb4db70b | model, HJB, věty o kvótech, příloha A, tab. 1 (extrakce); důkazy nečteny; **cyklus 4: NEOVĚŘITELNÉ (host zablokován, HTTP 403)** |
| Cartea & Wang, *Market Making with Alpha Signals* (preprint 2020) | https://ora.ox.ac.uk/objects/uuid:c2ba6656-8eab-4b2e-a24a-e9e842d1378f/files/s41687h481 | abstrakt, model, data (extrakce); numerické výsledky nečteny; **cyklus 4: NEOVĚŘITELNÉ (host zablokován, HTTP 403)** |
| Ho & Stoll (1981), JFE 9(1), 47–73 | – | nečteno; citace ověřena přes GLF ref. [17] (cyklus 4) |

## Otevřené otázky → další cyklus
1. **Doslovné čtení originálu AS** (rov. 7, 16–17, 25, 30, infinite-horizon) – ověřit překlepy zjištěné z extrakce.
2. **Cartea, Jaimungal, Ricci (2014), „Buy low, sell high: a high frequency trading perspective“, SIAM J. Financial Math. 5** – skutečně přečíst, ověřit vazbu na přečtený soubor a datování (nesrovnalost 5).
3. **Kalibrace $A,k$**: hledat volné práce o odhadu intenzity plnění v LOB; kandidát Cont, Kukanov, Stoikov (2014) „The price impact of order book events“, arXiv 1011.6402 [OVĚŘENO cyklus 4: arXiv API, J. Financial Econometrics 12(1), 47–88; metadata, text nečten]. Učebnice Cartea–Jaimungal–Penalva není volná – nepoužita.
4. **Priorita fronty a latence v MM**: Moallemi & Yuan (2017) *A model for queue position valuation in a limit order book* **[Z PAMĚTI – ověřit; cyklus 4 nehledáno]**; Huang, Lehalle, Rosenbaum (2015) *Simulating and analyzing order book data: the queue-reactive model* (arXiv 1312.0563 [OVĚŘENO cyklus 4: arXiv API, název souhlasí; časopis JASA neověřen]).
5. **MM v kryptu / perpetuálech**: empirické studie fill-rate a adverse selection na krypto burzách (hledat arXiv q-fin.TR) – zatím nic nečteno.
6. **Převod $\gamma\leftrightarrow\phi$** mezi CARA a kvadratickou penalizací (Cartea–Jaimungal–Penalva, kap. o MM – kniha nepoužita; hledat volný ekvivalent).

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/Gamma a dealeři|Gamma a dealeři]] · [[Mapa/Pojmy/Latence|Latence]] · [[Mapa/Pojmy/Kniha příkazů|Kniha příkazů]]
- **Vedlejší kapitoly:** [[knihovna/kvant/03-asymetricka-informace|03 Asymetrická informace a adverse selection]] · [[knihovna/kvant/05-optimalni-exekuce|05 Optimální exekuce a metapříkazy]] · [[knihovna/kvant/README|Kvantová znalostní báze („mozek“ – mikrostruktura, HFT,…]]
- **Zmiňuje ji:** [[knihovna/kvant/README|Kvantová znalostní báze („mozek“ – mikrostruktura, HFT,…]]
<!-- /souvisi -->
