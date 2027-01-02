---
kapitola: 07
tema: Fronty, priorita a stavově závislé modely knihy (queue-reactive, Cont–de Larrard, hodnota pozice, velký tick, mikrocena)
cyklus: 2
datum: 2026-12-17
overeno: cyklus 4 (2026-12-17)
navazuje_na: 01 (Cont–Stoikov–Talreja 2010 a jeho omezení)
---

# 07 Fronty, priorita a stavově závislé modely knihy

> **Poctivostní poznámka k metodě čtení.** Všechny zdroje jsem četl přes nástroj WebFetch, který vrací *shrnutí* stránky
> vytvořené menším modelem, ne doslovný text PDF. Rovnice a čísla níže jsou tedy „přepsaná ze shrnutí čtené stránky“
> a **nejsou doslovně ověřena proti sazbě PDF**. Kde shrnutí samo upozornilo na překlep nebo nekonzistenci, je to v sekci
> „Nesrovnalosti“. Hloubka čtení je u každého zdroje uvedena v tabulce na konci. Co je z mé paměti, je označeno
> **[Z PAMĚTI – ověřit]**.

## 0. Jaký problém řešíme
V kap. 01 jsme viděli model Cont–Stoikov–Talreja (CST): příchody limitních příkazů, zrušení a tržních příkazů jsou
Poissonovy procesy, jejichž intenzity závisí jen na **vzdálenosti od protistrany**, ne na tom, **jak dlouhá fronta už na
ceně stojí**. To je hlavní omezení: žádná stavová závislost. Reálně ale:
1. Když je fronta na best ceně dlouhá, lidé do ní přidávají méně a rušení je častější; když je krátká, hrozí posun ceny.
2. Při FIFO má místo ve frontě hodnotu (méně adverse selection, vyšší pravděpodobnost plnění).
3. U **velkotickových** instrumentů (spread je téměř vždy 1 tick) se cena mění jen vyčerpáním celé fronty, takže
   dynamika ceny **je** dynamika front.
4. Z velikostí front (imbalance) se dá odvodit lepší odhad budoucí ceny než midprice.

Kapitola: (1) queue-reactive model, (2) Cont–de Larrard: z front k difuzi a volatilitě, (3) hodnota pozice ve frontě,
(4) velký vs. malý tick a „uncertainty zones“, (5) mikrocena.

---

## 1. Queue-reactive model (Huang, Lehalle, Rosenbaum 2015)
**Problém:** simulovat knihu tak, aby intenzity událostí závisely na **aktuální velikosti fronty** (a případně dalších front),
a z toho získat simulátor i nástroj pro odhad nákladů exekuce.

**Proměnné.** Stav $X(t)=(q_{-K},\dots,q_{-1},q_1,\dots,q_K)$, $K=3$ cenové úrovně na stranu (6 front); $q_i$ = velikost
fronty v jednotkách **průměrné velikosti události** $\mathrm{AES}_i$ (zaokrouhleno nahoru). Skoky jsou o ±1. Stavový prostor
$\Omega=\mathbb N^{2K}$; u modelu III navíc referenční cena: $\mathbb N^{2K}\times\delta\mathbb N$.

**Generátor (spojitý Markovův řetězec):**
$$Q_{q,q+e_i}=f_i(q),\quad Q_{q,q-e_i}=g_i(q),\quad Q_{q,q}=-\sum_{p\neq q}Q_{q,p},\quad Q_{q,p}=0\ \text{jinak}.$$
**Model I:** $f_i(q)=\lambda^L_i(q_i)$ (vložení), $g_i(q)=\lambda^C_i(q_i)+\lambda^M_i(q_i)$ (zrušení + tržní příkaz);
symetrie $\lambda_i=\lambda_{-i}$. **Model II$^a$:** $\lambda^L_{\pm2},\lambda^C_{\pm2}$ závisejí navíc na $\mathbf 1_{q_{\pm1}>0}$.
**Model II$^b$:** $\lambda^L_{\pm1},\lambda^C_{\pm1}$ závisejí na $q_{\pm1}$ a na funkci $S_{m,l}(q_{\mp1})$ (protější fronta
kategorizovaná prahy $m=4\,\mathrm{AES}_1$, $l=9\,\mathrm{AES}_1$ [OVĚŘENO cyklus 4: HLR Sec. 2.4, Fig. 6]).

**Ergodicita (Thm 2.1):** platí při Předp. 1 (záporný drift pro velké $q_i$) a Předp. 2 (celková příchozí intenzita omezena
konstantou $H$) → existuje invariantní rozdělení, které se porovnává s empirickými rozděleními front.

**Referenční cena $p_{ref}$:** požadavek $p_{ref}=(p_1+p_{-1})/2$. Lichý spread (v tickách): $p_{ref}=$ mid. Sudý spread:
mid $\pm$ tick/2, podle toho, který je blíž předchozí $p_{ref}$. **Model III:** když nastane cenově relevantní událost
při $q_{\pm1}=0$, posune se $p_{ref}$ o $\delta$ s pravděpodobností $\theta$; po posunu se kniha s pravděpodobností
$\theta^{reinit}$ znovu vylosuje z invariantního rozdělení. Kalibrace: $\theta=0{,}7$, $\theta^{reinit}=0{,}85$ [OVĚŘENO cyklus 4: HLR Sec. 3.1 a 4.1].

**Odhad.** Události = změny velikosti fronty; zaznamenává se čekací doba $\Delta t$, typ události a velikost fronty před ní.
$$\hat\Lambda_i(n)=\big(\overline{\Delta t\mid q_i=n}\big)^{-1},$$
násobeno empirickým podílem typů událostí při $q_i=n$ (MLE, intervaly spolehlivosti z CLT).

**Data.** France Telecom (FT) a Alcatel-Lucent, Euronext Paris, leden 2010 – březen 2012, 5 úrovní, bez první a poslední
hodiny [OVĚŘENO cyklus 4: HLR Sec. 2.2.1; $K=3$ viz Sec. 2.3.2]. Tab. 1: příkazů/den 159 250 (FT) a 129 400 (ALU); obchodů/den 7 282 a 8 626; průměrný spread 1,43 a 1,99 tiku.
Tab. 2: pro FT ATS = 637 akcií, $\mathrm{AES}_1=836$, $\mathrm{AES}_2=1068$, $\mathrm{AES}_3=1069$ akcií. Velký tick = průměrný
spread pod ≈ 2,5 tiku [OVĚŘENO cyklus 4: HLR, pozn. pod čarou 1; Tab. 1–2 sedí včetně ATS 637 a AES 836/1068/1069]. Invariantní rozdělení vzorkováno po 30 s.

**Odhadnutý tvar intenzit (kvalitativně):**
- vložení na $q_{\pm1}$: zhruba konstantní ve velikosti fronty, nižší v 0;
- vložení na $q_{\pm2}$: klesající;
- zrušení na $q_{\pm1}$: rostoucí a konkávní do ≈ 25 AES, pak plochá/mírně klesající; na $q_{\pm3}$ zhruba lineární nad $3\,\mathrm{AES}_3$;
- tržní příkazy na $q_{\pm1}$: exponenciálně klesající s velikostí fronty.
(Intuice: tržní příkazy a rušení „vyhánějí“ příliš krátké/dlouhé fronty k rovnováze → stacionarita.)

**Výsledky a omezení (autoři):**
- Model I reprodukuje empirická rozdělení front (Fig. 3); II$^a$ dobře popisuje společné rozdělení $(q_1,q_2)$ (Fig. 5).
- II$^b$ bez pohybu $p_{ref}$ postrádá hmotu ve stavech, kdy jsou obě první fronty malé; přidání pohybu $p_{ref}$ (model III) to opravuje.
- **Mechanická volatilita:** maximálně 5 bps vs. 14 bps empiricky (FT); poměr návratu k průměru $\eta$ je 0,08 čistě z knihy vs. 0,39 empiricky [OVĚŘENO cyklus 4: HLR 2015, Sec. 3.1.2, str. 10; platí pro $\theta=1$, $\theta^{reinit}=0$, tj. maximum čistě knižního modelu] → kniha sama nevysvětlí volatilitu, pomáhá až stochastický posun $p_{ref}$.
- Pravděpodobnosti plnění mohou být mírně nadhodnoceny (Předp. 3–4 ignorují prioritu ve frontě).
- Jen dvě akcie (v textu jen FT); **žádná historická autokorelace toku příkazů** (tedy žádná dlouhá paměť, viz kap. 02).
- Simulační příklad: $n_{total}=60\,\mathrm{AES}_1$, 20 intervalů po 10 min, 2000 běhů.

**Vztah k CST (kap. 01):** CST má intenzity závislé na ceně (vzdálenosti), nikoli na velikosti fronty; QR to opravuje, ale zachovává
markovskost (bez paměti toku) a diskretizaci front na AES.

---

## 2. Cont & de Larrard (2013): z front k difuzi a volatilitě
**Problém:** u velkotickových aktiv se cena mění, když se vyčerpá fronta na bid/ask. Lze z parametrů toku příkazů analyticky
spočítat dobu mezi změnami ceny, pravděpodobnost pohybu nahoru a volatilitu?

**Model.** Stav $X_t=(s^b_t,q^b_t,q^a_t)\in\delta\mathbb Z\times\mathbb N^2$; spread je stále 1 tick ($s^a=s^b+\delta$), všechny
objemy 1. Tržní nákup/prodej s intenzitou $\mu$, limitní příkaz na best s intenzitou $\lambda$, zrušení $\theta$ (konstanty,
Poisson). Tržní příkazy i zrušení ubírají z fronty stejně, takže každá fronta má „narození“ $\lambda$ a „úmrtí“ $\mu+\theta$.
Po vyčerpání jedné fronty se cena posune o tick a nová dvojice front $(q^b,q^a)$ se losuje z rozdělení $f$ (po pohybu nahoru)
nebo $\tilde f$ (dolů), $\tilde f(x,y)=f(y,x)$. Cena se mění, když řetězec $(q^b_t,q^a_t)$ dosáhne osy.

**Výsledky (rovnice přepsané ze shrnutí čtené stránky):**

*Doba do změny ceny (Prop. 1):*
$$\mathbb P[\tau>t\mid q^a_0=a,q^b_0=b]=\sqrt{r^{\,a+b}}\;\psi_a(t)\,\psi_b(t)=r^{(a+b)/2}\psi_a(t)\psi_b(t),\quad r=\frac{\mu+\theta}{\lambda},\quad
\psi_n(t)=\int_t^\infty \frac nu\, I_n\!\big(2\sqrt{\lambda(\theta+\mu)}\,u\big)\,e^{-u(\lambda+\theta+\mu)}\,du,$$
**[OPRAVENO cyklus 4: bylo $r^{a+b}$ a $I_n(2\sqrt{\lambda(\theta+\mu)u})$; originál Cont–de Larrard 2013, rce (3)–(4), str. 8 (zkontrolováno na obrázku stránky): $\sqrt{(\frac{\mu+\theta}{\lambda})^{a+b}}$ a $I_n(2\sqrt{\lambda(\theta+\mu)}\,u)$, $u$ je mimo odmocninu]**.
$I_n$ = modifikovaná Besselova funkce. Chvost doby: index 2 pro $\lambda<\mu+\theta$, index 1 pro $\lambda=\mu+\theta$ [OVĚŘENO cyklus 4: Prop. 1, str. 8; pro $\lambda=\mu+\theta$ je navíc $E[\tau]=\infty$].
[OVĚŘENO cyklus 4: tvar odpovídá mému nezávislému odvození hitting time pro birth–death proces; paper je v tomto správně.]

*Pravděpodobnost pohybu nahoru, vyvážený případ $\lambda=\mu+\theta$ (Prop. 2):*
$$\varphi(n,p)=\frac1\pi\int_0^\pi\Big(2-\cos t-\sqrt{(2-\cos t)^2-1}\Big)^{p}\,\frac{\sin(nt)\cos(t/2)}{\sin(t/2)}\,dt,$$
okrajové podmínky $\varphi(0,p)=0$, $\varphi(n,0)=1$; výsledek **nezávisí na parametrech toku** [OVĚŘENO cyklus 4: Prop. 2, rce (7)–(8), str. 11].

*Přírůstky ceny (Prop. 3)* [OVĚŘENO cyklus 4: CdL str. 11–13; jmenovatel $p_n$ je v originále 2]: $\mathrm{Cov}(X_1,X_k)=(2p_{cont}-1)^{k-1}$, kde $p_{cont}=\mathbb P[X_2=\delta\mid X_1=\delta]$.
Podmíněná pravděpodobnost: $p_n(x,y)=\tfrac12\big[1+(2p_{cont}-1)^{n-1}(2p_1(x,y)-1)\big]$. První autokorelace je záporná právě když
$p_{cont}<1/2$ (autoři to vážou na $\sum_i\sum_{j\ge i}f(i,j)>1/2$). Tj. u velkého ticku vzniká **bid-ask bounce / mean reversion** čistě z mechaniky front.

*Difuzní limita.* Předpoklady: $f$ symetrická, hloubka $D(f)=\sum_i\sum_j ij\,f(i,j)<\infty$.
- **Věta 1 (vyvážený případ $\lambda=\mu+\theta$):**
$$\frac{s_{\,n\log n\cdot t}}{\sqrt n}\ \Longrightarrow\ \delta\sqrt{\frac{\pi\lambda}{D(f)}}\;W_t,$$
$W$ standardní Brownův pohyb [OVĚŘENO cyklus 4: CdL Thm 1, str. 14; $D(f)=\sum_i\sum_j ij f(i,j)$ rce (9)]. Cena je tedy difuze s $\sigma=\delta\sqrt{\pi\lambda/D(f)}$ v přeškálovaném čase (škála $n\log n$ kvůli těžkému chvostu doby mezi pohyby).
- **Věta 2 ($\lambda<\mu+\theta$):**
$$\frac{s_{nt}}{\sqrt n}\ \Longrightarrow\ \frac{\delta}{\sqrt m}\,W_t,\qquad m=\sum_i\sum_j m(i,j)f(i,j),\quad
m(x,y)=\int_0^\infty\!dt\Big[\int_t^\infty\!\psi_x(u)du\Big]\Big[\int_t^\infty\!\psi_y(u)du\Big],$$
kde $m$ je očekávaná doba do zasažení osy [OVĚŘENO cyklus 4: CdL Thm 2, str. 16].
- **Praktické vzorce volatility:** (13) $\sigma=\delta\sqrt{n\pi\lambda/D(f)}$, $n$ = počet příkazů v okně $\tau_2$;
(14) $\sigma^2=(\tau/\tau_0)(\pi\lambda/m)\delta^2$. (Faktor $\pi\lambda$ ve (14) patří k Větě 1, ne 2: viz Nesrovnalosti.)
- Intuice: volatilita roste s $\sqrt{\lambda/D(f)}$ – rychlostí příchodů limitních příkazů a klesá s hloubkou knihy za best.
Stacionární rozdělení $q_t$ není explicitně dáno; používá se jen $f$ (rozdělení po pohybu).

**Empirie.** Citigroup, General Electric, General Motors, 26. 6. 2008 (jeden den). Podíl času se spreadem 1 tik: 98,82 %, 98,80 %, 98,71 % [OVĚŘENO cyklus 4: CdL Tab. 2].
Odhady $\hat\lambda$ vs. $\hat\mu+\hat\theta$ (dávky po 100 akciích za sekundu): Citi 2204 vs. 2331; GE 317 vs. 325; GM 102 vs. 104 [OVĚŘENO cyklus 4: CdL Tab. 3]
(tj. $\lambda<\mu+\theta$, ale těsně). Porovnání 10min volatility s $\sqrt{\lambda/D(f)}$ pro akcie Dow Jones: hrubá shoda (číselná hodnota $\delta$ a koeficientu ve shrnutí není).

**Omezení (autoři).** Konstantní Poisson intenzity, spread 1 tik, jednotkové objemy, žádné mezery v knize, aproximace „rezervoáru“ pro fronty za best,
IID předpoklad o frontách po pohybu ceny (nutný pro Sekci 4), symetrické $f$. Pozn.: intenzity nezávisejí na velikosti fronty – to
přesně opravuje QR (kap. 1 výše). Chvost doby mezi pohyby je těžký → klasická difuze platí až po přeškálování.

---

## 3. Hodnota pozice ve frontě (Moallemi & Yuan 2017)
**Problém:** při FIFO a speed race má limitní příkaz hodnotu závislou na pozici $q$. Kolik?

**Model.** Jedna (ask) strana, tick i spread = 1, ceny fixní po horizont, riziko-neutrální agent, nulová úroková míra, pozice $q$ spojitá. Hodnota příkazu
$$V_t=\mathbb E\big[(P^A-P)\,\mathbf 1_{FILL}\mid\mathcal F_t\big]=\alpha_t(\delta_t-AS_t),$$
$\alpha_t=\mathbb P(FILL\mid\mathcal F_t)$ (pravděpodobnost plnění), $\delta_t=P^A-P_t$ (prémie za likviditu: ask minus „fair“ cena),
$AS_t=\mathbb E[P_{\tau^*}-P_t\mid\mathcal F_t,FILL]$ (adverse selection při plnění). $P_t$ je martingal.
Dynamika: $P_t=P_0+\lambda\sum u_i+\sum J_k$, tj. $\delta_t=\delta_0-\lambda\sum u_i-\sum J_k$; obchody jako Poisson($\mu$) s IID velikostmi $u$ (hustota $f$, $\mathbb E u=0$),
cenové skoky Poisson($\gamma$) s IID $J$ ($\mathbb E J=0$), **lineární dopad $\lambda$**; zrušení s intenzitou $\eta^+$ odstraní zlomek $\ell$ fronty ($q\to\ell q$), neinformativní.
Uniformizační konstanta $\zeta=\mu+\gamma+\eta^+$; $\sigma_P^2=\mu\lambda^2\sigma_u^2+\gamma\sigma_J^2$.
Pravidla: obchod $u\ge q$ → plnění; $0\le u<q$ → $q\to q-u$; $u<0$ → $q$ beze změny; kladný skok → plnění za $\delta-J$; záporný skok → zrušení příkazu.

**Rovnice hodnoty (Lemma 1):**
$$V(q,\delta)=\tfrac\mu\zeta\mathbb E_u\!\big[\mathbf 1_{0\le u<q}V(q-u,\delta-\lambda u)+\mathbf 1_{u\ge q}(\delta-\lambda u)+\mathbf 1_{u<0}V(q,\delta-\lambda u)\big]
+\tfrac\gamma\zeta\mathbb E_J\!\big[\mathbf 1_{J>0}(\delta-J)\big]+\tfrac{\eta^+}\zeta\mathbb E_\ell[V(\ell q,\delta)].$$
**Věta 1:** $V(q,\delta)=\alpha(q)\,\delta-\beta(q)$ (lineární v $\delta$); $\alpha$ řeší Volterrovu rovnici (rce 6), $\beta$ rce 7 (explicitní tvar jsem nečetl).
**Věta 2:** $\alpha(q)$ nerostoucí v $q$; $\beta(q)/\alpha(q)>0$ (adverse selection kladná); pro $\eta=0$ platí $\alpha(q)\to p_J^+$, $\beta(q)\to\bar J^+$ při $q\to\infty$.
**Věta 3 (exponenciální velikosti obchodů $f(u)=\tfrac\theta2e^{-\theta|u|}$, bez zrušení):**
$\alpha(q)=p_J^+ +\frac{\mu(1-p_J^+)}{\mu+2\gamma}e^{-bq}$ (tvar podle rce 25 – viz Nesrovnalosti), $\beta(q)$ je součet tří členů s $e^{-bq}$ a $qe^{-bq}$ (shrnutí je uvádí; konstantu $b$ nelze podle shrnutí jednoznačně určit).

**Empirie (NASDAQ ITCH, 22 obchodních dní, srpen 2013, BAC kalibrace).** $\mu\approx0{,}81$–$2{,}25$ obchodů/min, průměrná velikost skoku ≈ 0,8–1,25 tiku, $\lambda\approx3{,}5$–6 (jednotky dle tabulky), $\delta_0=0{,}8$ tiku (půlspread + rebate 0,3 tiku).
Rozdíl hodnoty přední vs. průměrná pozice: ≈ 0,26 tiku (9. 8.), ≈ 0,21 tiku (20. 8.); autoři: srovnatelné se spreadem.
Backtest (30 dní, 1000 náhodných umělých příkazů/den, 10:00–15:30, fundamentální cena = mid 1 min po plnění) – model vs. simulace, např. BAC: hodnota příkazu 0,14 vs. 0,14; plnění 0,62 vs. 0,60; adverse selection 0,57 vs. 0,57. PBR: hodnota −0,03 vs. −0,04 (záporná!), AS 0,85 vs. 0,89. Další akcie: CSCO, GE, F, INTC, PFE, EEM, EFA, hodnoty 0,03–0,13 tiku.
**Omezení:** konstantní spread, žádná časová hodnota, riziková neutralita, exogenní cena, neinformativní rovnoměrná zrušení (ne pro pro-rata), lineární trvalý dopad, nekonečně malý příkaz bez vlastního dopadu, jedna burza, jedna velkotická akcie v kalibraci, hrubý proxy fundamentální ceny (1 min), agregace obchodů 2 ms.
Praktický závěr: pozice ve frontě stojí zlomek tiku; u malého příkazu na likvidní burze se to **dá vyčíslit jako $\alpha(q)\delta-\beta(q)$**, ne jen kvalitativně.

---

## 4. Velký vs. malý tick, implicitní spread (Dayri & Rosenbaum 2015; Robert & Rosenbaum)
**Velký tick (definice Eisler–Bouchaud–Kockelkoren, citována u D&R):** spread je téměř vždy roven jednomu ticku. Prahová hodnota v QR: průměrný spread < ≈ 2,5 tiku.

**Model s uncertainty zones (Robert & Rosenbaum 2011, J. Financial Econometrics 9(2):344–366; použit v D&R).**
- H1: efektivní cena $X_t=X_0+\int_0^t a_u\,du+\int_0^t\sigma_{u-}\,dW_u$.
- H2: poslední obchodní cena se posune o tick ($P\pm\alpha$, $\alpha$ = hodnota ticku) teprve když $X_t$ opustí zónu šířky $2\eta\alpha$ okolo půlticku, tedy na úrovních $P\pm(\alpha/2+\eta\alpha)$.
- H3: spread je konstantní $=\alpha$.
- Odhad: $\hat\eta=N^{(c)}/(2N^{(a)})$ ($N^{(a)}$ = počet jednotickových alternací, $N^{(c)}$ = pokračování) [OVĚŘENO cyklus 4: DR, Sec. 2; v originále je to konzistentní odhad jen pro tick $\alpha\to0$ (odkaz na Robert–Rosenbaum 2011), čemuž chybí zmínka v kapitole]. Rekonstrukce efektivní ceny: $X_{t_i}=P_{t_i}-\mathrm{sign}(P_{t_i}-P_{t_{i-1}})(\tfrac12-\eta)\alpha$.
- **Implicitní spread** $=2\eta\alpha$ (šířka zóny kupuj/prodej; $0<\eta\le1$). Pro malé $\eta$ je tick „příliš velký“ (mnoho alternací → bounce, kupující platí víc než by odpovídalo).

**Empirický vztah (Sec. 3.4):** $\eta\alpha\sim\sigma/\sqrt M+\phi$ ($\sigma$ denní volatilita efektivní ceny, $M$ obchodů/den); regrese
$\sigma=p_1\eta\alpha\sqrt M+p_2S\sqrt M+p_3$ (rce 4), tab. 2: $p_1\approx0{,}67$–$1{,}67$, $p_2\approx0{,}02$–$0{,}13$, $R^2$ 0,73–0,97 [OVĚŘENO cyklus 4: DR 2015, rce (4), Tab. 2; $p_1$ nejméně 0,67 (BUS5), nejvíce 1,67 (SP); $p_2$ 0,02 (EURO) až 0,13 (ESX)].
**Argument rovnováhy (Sec. 4):** očekávaný ex-post zisk/ztráta tržního příkazu $\alpha/2-\eta\alpha$; zisk market makera $\alpha/2-\sigma/\sqrt M$ ⇒ $\eta\alpha\sim\sigma/\sqrt M$.
**Optimální tick (Sec. 5.2)** [OVĚŘENO cyklus 4: DR rce (7), (10)]: $\eta=1/2$ (spread stále ≈ 1 tick), údajně stejné pro všechna aktiva. Predikce změny ticku: $\eta\sim\eta_0(\alpha_0/\alpha)^{1-\beta/2}$ (rce 7, zjednodušená; plná rce 5 viz zdroj), optimální hodnota ticku $\alpha\sim\alpha_0(2\eta_0)^{1/(1-\beta/2)}$ (rce 10); $\beta$ souvisí s latentní likviditou.
**Data:** 10 futures (BUS5, DJ, EURO, SP, Bobl, Bund, DAX, ESX, Schatz, CL; CBOT, CME, EUREX, NYMEX), 15. 5. – 31. 12. 2009, ms časové značky (QuantHouse). Podíl obchodů se spreadem 1 tik: 72,7 % (DAX) až 99,6 % (SP) [OVĚŘENO cyklus 4: DR Tab. 1; nejnižší hodnota je 72,7 % (DAX), CL 75,7 %; období 15. 5.–31. 12. 2009, QuantHouse].
**Omezení:** jen ≈ 7 měsíců 2009 a 10 futures; „optimální“ je diskutabilní; předpovědi závisí na stabilitě $p_1,p_2$ a $\beta$; metoda neplatí přímo pro **malý tick**; některé výsledky jen asymptoticky.
**Malý tick:** spread je několik ticků, fronty na best jsou krátké, cenu určuje spíše vložení/zrušení uvnitř spreadu než vyčerpání; model CdL (spread = 1) se nehodí, QR s více úrovněmi a $p_{ref}$ je vhodnější. Podrobnosti Robert–Rosenbaum jsem **nečetl** (jen přes D&R a abstrakt/metadata) **[Z PAMĚTI – ověřit]**: konkrétní asymptotické vlastnosti odhadu $\eta$ [cyklus 4: částečně potvrzeno z DR: odhad je konzistentní pro $\alpha\to0$; ostatní vlastnosti NEOVĚŘITELNÉ, protože R–R 2011 nebyl stažen (oup.com/RePEc, host blokován/placený)].

---

## 5. Mikrocena (Stoikov 2018)
**Problém:** mid je v prostředí s nerovnováhou front zkreslený odhad budoucí ceny; vážený mid $M^w=I\,P^a+(1-I)P^b$ není martingal.

**Definice (podle slidů Gatheral60, ne podle článku).** Stav $\mathcal F_t=(M_t,I_t,S_t)$: $M=(P^b+P^a)/2$, $S=(P^a-P^b)/2$ (pozn.: polovina spreadu), $I=Q^b/(Q^b+Q^a)$. Čas $\tau_1,\tau_2,\dots$ = okamžiky změny midu.
$$P^i_t=\mathbb E[M_{\tau_i}\mid\mathcal F_t],\qquad P^{micro}_t=\lim_{i\to\infty}P^i_t.$$
Předpoklad 2: dynamika přírůstků nezávisí na úrovni $M$: $\mathbb E[M_{\tau_1}-M_t\mid M_t,I_t,S_t]=g^1(I_t,S_t)$.
**Rozklad:**
$$P^i_t=M_t+\sum_{k=1}^{i}g^k(I_t,S_t),\qquad g^1(I,S)=\mathbb E[M_{\tau_1}-M_t\mid I,S],\quad g^{i+1}(I,S)=\mathbb E[g^i(I_{\tau_1},S_{\tau_1})\mid I,S].$$
Každé $P^i$ je martingal (věž podmíněných střední hodnot); mikrocena je tedy martingal a Markov.
**Diskrétní odhad:** $I\in\{1..n\}$, $S\in\{1..m\}$, skoky midu $k\in K=\{k:0<|k|\le 2m\}$; matice přechodů $Q$ (bez změny midu), $R_1$ (změna), $R_2$ (nový stav po změně) odhadnuty z dat. Slidy: $g^1=(1-Q)^{-1}R_1 k$, $B=1-Q^{-1}R_2$ řídí rekurzi (**zápis na slidech nejasný/zkomolený**). Věta o konvergenci: pokud $B$ má striktně kladné prvky a $B^k\to W$ s $Wg^1=0$, limita existuje; spektrální tvar $P^{micro}=M+\sum_{i\ge2}\exp(\lambda_i)B_i\,g^1$ – **slidy ho vykreslují nečitelně**, nepřebírám.
**Hračkové modely:** (1) mid nezávisí na imbalanci, spread 1: $P^{micro}=M$; (2) Brownova imbalance na $[0,1]$, spread 1: $P^{micro}=M+I-\tfrac12$.
**Srovnání s váženým midem** (moje algebra): $M^w=M+(I-\tfrac12)(P^a-P^b)=M+(I-\tfrac12)\,2S$. Mikrocena tedy obecně není lineární v $I$; při $S$ = 1 tik a toy modelu (2) dává posun $I-\tfrac12$ tiku (polovina rozsahu váženého midu).
**Empirie:** BAC (velký tick) a CVX (malý tick), březen 2011 (bid/ask kotace). Slidy ukazují $G^*=P^{micro}-M$ jako funkci $(I,S)$; out-of-sample: $G^*$ odhadnuté z 1. března porovnáno s průměrem $M_{t+60}-M_t$ po 3 dny a s horizonty 1, 5, 10 min za celý březen. **Čísla slidy neuvádějí (jen grafy)**; kvantitativní tvrzení článku „předpovídá lépe než mid a vážený mid“ jsem tedy ověřil jen z abstraktu na RePEc.
**Omezení:** Markovovská aproximace ve stavu $(I,S)$ (jen nejlepší úroveň, bez hloubky, toku obchodů, paměti toku); diskretizace imbalance; stacionarita přechodových matic; odhad pro každý instrument zvlášť; žádné čísla o stabilitě; latence – informace je k dispozici jen pro toho, kdo vidí knihu rychle.

---

## Nesrovnalosti a chyby ve zdrojích
(Z textu shrnutí; každá položka je podezření, nikoli ověřená oprava, protože nemám doslovné PDF.)
**Cont–de Larrard 2013**
- **[VYŘEŠENO cyklus 4: chyba byla ve výtahu, ne v paperu; viz oprava v §2]** Rce (3) / Prop. 1: exponent u $r$. Z Besselova tvaru plyne $r^{(a+b)/2}$ s $r=(\mu+\theta)/\lambda$ (ekvivalentně $r^{a+b}$ s $r=\sqrt{(\mu+\theta)/\lambda}$); originál to tak má. Moje vlastní úvaha: hitting time pro náhodnou procházku s „narozením“ $\lambda$ a „úmrtím“ $\nu=\mu+\theta$ má hustotu $\tfrac nt(\nu/\lambda)^{n/2}I_n(2\sqrt{\lambda\nu}\,t)e^{-(\lambda+\nu)t}$ **[Z PAMĚTI – ověřit]**; také argument Besselovy funkce v přepisu ($u$ uvnitř odmocniny) vypadá nekonzistentně.
- Sekce 4: „$\lambda+\theta\le\mu$“ je zjevně míněno $\lambda\le\mu+\theta$ (jinak odporuje vyváženému případu) [OVĚŘENO cyklus 4: překlep je v originále, str. 13].
- Rce (14) obsahuje $\pi\lambda$, které patří k Větě 1 (vyvážený případ), ne k Větě 2 [OVĚŘENO cyklus 4: překlep je v originále, str. 17; Věta 2 má pouze $1/m$].
- Prop. 3: pro $p_n$ důkaz používá $n\ge2$. **[OPRAVENO cyklus 4: bylo „vzorec pro $p_n$ je zkomolený (jmenovatel má být 2)“; originál má jmenovatel 2 správně, chyba byla výtahu.]**
- Pořadí $(q^a,q^b)$ vs. $(q^b,q^a)$ v Sec. 2.3; číslování tabulek („Table 2.2/2.1“ místo 3/2); „$V^a_i$ (resp. $V^a_i$)“ má být $V^b_i$; různé pravopisné chyby.
- Empirie: $\lambda<\mu+\theta$ v Tab. 3 platí jen o 1–6 % (např. 2204 vs. 2331) – blízko vyváženého případu, takže „která věta platí“ závisí na šumu odhadu; navíc jediný den (26. 6. 2008).
**Huang–Lehalle–Rosenbaum 2015**
- Sec. 2.1: normalizační součet pro $Q_{q,q}$ zapsán jako $\sum_{q\in\Omega,p\ne q}$ (duplicitní $q$), má být $\sum_{p\ne q}$ [OVĚŘENO cyklus 4: překlep v originále, str. 4].
- Stav měřen v jednotkách události, ale vzorec používá celočíselné $q_i$ (AES až při odhadu).
- „Model H$^a$“ místo II$^a$; „Table 5.5“ místo Table 2 [OVĚŘENO cyklus 4: v textu Sec. 5.5 „Table 5.5“, popisek „Table 2“]; ve Sec. 2.4.5–2.4.6 nejednoznačný popis „II$^b$“ vs. „Model III“ ve Fig. 8.
- Věcně: mechanická volatilita 5 bps vs. 14 bps empiricky; $\eta=0{,}08$ vs. 0,39 → model čistě z knihy podhodnocuje volatilitu i mean reversion; to autoři přiznávají.
**Moallemi–Yuan 2017**
- Thm 3: konstanta $b$ definována jinak ve znění ($(\gamma+\zeta)\theta/(\mu/2+\gamma)$) a v důkazu ($\gamma\theta/(\gamma+\mu/2)$); koeficient $\mu/(\mu/2+\gamma)$ v rce 10 vs. $\mu/(\mu+2\gamma)$ v rce 25 se liší faktorem 2.
- Thm 2, důkaz část 3: „$\alpha(q)$ je rostoucí“ odporuje části 2; mez integrálu $\int_\infty^q$ má být $\int_q^\infty$.
- Sec. 2.3, případ 2(b): „$J_k>0$“ má být $J_k\le0$; $V(\delta,q)$ vs. $V(q,\delta)$; Tab. 3 „EMM“ místo EEM.
**Dayri–Rosenbaum 2015**
- Ref. [5] strany „92–20“ (asi 92–120); ref. [12] „stockss“; Tab. 1/3 „DAX“ vs. text „Dax“.
- Věcně: tvrzení, že $p_3$ je zanedbatelné, je slabě podpořeno (intervaly spolehlivosti v Tab. 2 často pokrývají nulu v širokém rozsahu).
**Stoikov 2018 (slidy)**
- Příklad se „záporným posunem po zrušení ask“ má ve slidech nekonzistentní ceny (ask pod bidem).
- Nesrovnalost definic: slidy definují $S=(P^a-P^b)/2$ (polovina spreadu), jinde bývá $S$ celý spread – pozor při srovnání s jinou literaturou.
**Mezi autory (věcné)**
- CST (kap. 01) vs. QR: CST intenzity nezávisí na velikosti fronty; QR ukazuje, že závisí (zrušení rostou, tržní klesají exponenciálně s velikostí fronty). Cont–de Larrard drží intenzity konstantní; Moallemi–Yuan také (konstantní $\mu,\gamma$) a zrušení neinformativní (jednotná). Tedy tři modely vycházejí z různých předpokladů o stejné věci.
- Difuzní limita CdL vyžaduje škálu $n\log n$ (vyvážený případ), kdežto QR/Moallemi–Yuan s dlouhodobou volatilitou nepracují; volatilita „čistě z knihy“ (QR: 5 bps vs. 14 bps) tedy zůstává nevyřešena.

## Syntéza
1. **Stavová závislost je nutná.** CST (kap. 01) předpokládá intenzity nezávislé na velikosti fronty; QR to empiricky vyvrací (zrušení rostou, tržní příkazy exponenciálně klesají s velikostí fronty).
2. **U velkého ticku je cena funkcí front.** Cont–de Larrard: cena se mění vyčerpáním fronty; $\sigma=\delta\sqrt{\pi\lambda/D(f)}$ (vyvážený případ) – volatilita roste s rychlostí příchodů, klesá s hloubkou.
3. **Záporná autokorelace přírůstků ceny** u velkého ticku je mechanická ($p_{cont}<1/2$), nikoli informační.
4. **Modely z knihy podhodnocují volatilitu** (QR: 5 vs. 14 bps) → nutný stochastický posun referenční ceny, tedy informace mimo fronty.
5. **Pozice ve frontě je ocenitelná:** $V=\alpha(q)\delta-\beta(q)$; u velkotickových akcií je rozdíl přední vs. průměrná pozice ≈ 0,2–0,3 tiku, tedy řádu spreadu.
6. **Tick určuje režim.** $\eta$ a implicitní spread $2\eta\alpha$ shrnují, jak moc je tick „velký“; optimum $\eta=1/2$. Pro malý tick modely se spreadem 1 neplatí.
7. **Mikrocena $M+\sum_k g^k(I,S)$ je martingal a Markov;** vážený mid není martingal. Praktická vyčíslitelnost vyžaduje odhad přechodových matic.
8. **Společné omezení:** všechny jsou markovské (bez dlouhé paměti toku, kap. 02), s jednotkovými příkazy a bez strategických agentů; kvantitativní tvrzení (čísla) jsou z 1–2 akcií/futures a krátkých období.

## Implikace pro náš projekt
BTC/ETH perp na denním horizontu, objemy ~1e-6 denního objemu: queue priorita, hodnota pozice ve frontě a mikrocena jsou řádově sekundové/minutové jevy; na denním horizontu jsou
relevantní jen nepřímo (náklady vstupu: spread + malé slippage, zda maker vs. taker). Velký tick vs. malý tick: BTC/ETH perp na velkých burzách mají spread často 1 tick (velký tick) – což by znamenalo, že
modely CdL/QR jsou relevantnější než pro akcie s malým tickem; **nic netestováno, jen poznámka**. Čísla z akcií (Paříž 2010–12, NASDAQ 2013) nelze přenášet na krypto bez vlastních dat.

## Prostudované zdroje
| Zdroj | URL | Hloubka čtení |
|---|---|---|
| Huang, Lehalle, Rosenbaum (2015) *Simulating and analyzing order book data: the queue-reactive model*, JASA 110(509) **[Z PAMĚTI – ověřit: časopis a ročník; cyklus 4: arXiv PDF údaj o časopisu neobsahuje, ponecháno]** | https://arxiv.org/pdf/1312.0563 | celé, ale jen WebFetch-shrnutí (rovnice 2.1–2.3, Tab. 1–2, výsledky); **cyklus 4: čísla (Tab. 1–2, 5/14 bps, 0,08/0,39, $\theta$, $\theta^{reinit}$, $K$, prahy) a generátor ověřeny proti originálnímu arXiv PDF; důkazy (Sec. 5) nečteny** |
| Cont, de Larrard (2013) *Price dynamics in a Markovian limit order market*, SIAM J. Financial Math. 4(1) **[Z PAMĚTI – ověřit: časopis]** | https://arxiv.org/pdf/1104.4596 | celé, ale jen WebFetch-shrnutí (Prop. 1–3, Věty 1–2, Tab. 1–3); rovnice (3) a (14) podezřelé; **cyklus 4: Prop. 1–3, Věty 1–2, rce (3), (4), (7), (9), (13), (14), Tab. 2–3 ověřeny proti originálnímu arXiv PDF; rce (3) a (4) opraveny; důkazy čteny jen zběžně** |
| Moallemi, Yuan (2017) *A model for queue position valuation in a limit order book* | https://drupalgsb-test.paas.cc.columbia.edu/sites/default/files-efs/pubfiles/25461/queue-value-2016.pdf (zrcadlo Columbia GSB); SSRN verze neotevřena | celé, WebFetch-shrnutí (Lemma 1, Věty 1–3, Tab. 3); rce 6–8 explicitně nečteny; **cyklus 4: NEOVĚŘITELNÉ proti PDF (host Columbia GSB blokován sítí sandboxu; arXiv verze není), čísla i nesrovnalosti zůstávají z výtahu** |
| Dayri, Rosenbaum (2015) *Large tick assets: implicit spread and optimal tick size*, Market Microstructure and Liquidity 1(1) **[Z PAMĚTI – ověřit: časopis]** | https://arxiv.org/pdf/1207.6325 | celé, WebFetch-shrnutí (model, rce 4–10, Tab. 1–3); **cyklus 4: rce (4), (5)–(10), Tab. 1–2 a odhad $\eta$ ověřeny proti originálnímu arXiv PDF** |
| Robert, Rosenbaum (2011) *A new approach for the dynamics of ultra-high-frequency data: the model with uncertainty zones*, J. Financial Econometrics 9(2):344–366 | https://ideas.repec.org/a/oup/jfinec/v9y2011i2p344-366.html | jen bibliografie/výsledek vyhledávání; obsah převzat z Dayri–Rosenbaum; **cyklus 4: shoda s DR potvrzena (H1–H3, odhad $\eta$); originál nestažen** |
| Stoikov (2018) *The micro-price*, Quantitative Finance 18(12):1959–1966, DOI 10.1080/14697688.2018.1489139 | https://ideas.repec.org/a/taf/quantf/v18y2018i12p1959-1966.html; slidy: https://www.ma.imperial.ac.uk/~ajacquie/Gatheral60/Slides/Gatheral60%20-%20Stoikov.pdf | jen abstrakt (RePEc) + slidy autora (Gatheral60); článek ani SSRN 2970694 nečteny; **cyklus 4: NEOVĚŘITELNÉ proti PDF (ideas.repec.org, ma.imperial.ac.uk, SSRN nejsou dostupné)** |

## Otevřené otázky → další cyklus
1. Přečíst doslovně Cont & de Larrard (2013) a ověřit rce (3), (14) a konstantu v Větě 1; porovnat s Cont & de Larrard (2010) / Cont–Kukanov–Stoikov (2014).
2. Doslova Stoikov (2018): přesný tvar odhadu $G^*$, spektrální vzorec a čísla out-of-sample.
3. Moallemi–Yuan: explicitní rce 6–8 a oprava Věty 3 (konstanta $b$, faktor 2).
4. Robert & Rosenbaum (2011): odhad $\eta$, asymptotika; srovnání s Dayri–Rosenbaum pro krypto perpetuály.
5. Nutná studie: Huang–Lehalle–Rosenbaum na krypto datech? (Jen otázka ke čtení – nikoli test.) Existuje literatura o QR/queue modelech pro BTC (např. Cont, Cucuringu, Zhang 2021 *Cross-impact of order flow imbalance*; Kolm, Turiel, Westray 2021 *Deep order flow imbalance* **[Z PAMĚTI – ověřit]**)?
6. Gould et al. (2013), Cont–Stoikov–Talreja: srovnat předpoklady o stavové závislosti intenzit s empirií QR (Huang–Lehalle–Rosenbaum Fig. 3, 5).

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/Volatilita|Volatilita]] · [[Mapa/Pojmy/Gamma a dealeři|Gamma a dealeři]] · [[Mapa/Pojmy/Order flow|Order flow]]
- **Vedlejší kapitoly:** [[knihovna/kvant/06-hawkes|06 Hawkesovy procesy v toku příkazů]] · [[knihovna/kvant/08-latence-hft|08 Fragmentace trhu, latence a HFT závody]] · [[knihovna/kvant/README|Kvantová znalostní báze („mozek“ – mikrostruktura, HFT,…]]
- **Zmiňuje ji:** [[knihovna/kvant/README|Kvantová znalostní báze („mozek“ – mikrostruktura, HFT,…]]
<!-- /souvisi -->
