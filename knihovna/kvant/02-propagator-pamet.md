---
kapitola: 02
tema: Propagátor, dlouhá paměť toku příkazů a efektivita trhu
cyklus: 2
datum: 2026-12-17
overeno: cyklus 4 (2026-12-17)
navazuje_na: 01 (LOB a tvorba ceny; sekce o difuzním paradoxu a MRR modelu)
---

# 02 Propagátor, dlouhá paměť toku příkazů a efektivita trhu

## 0. Jaký problém řešíme
Znaménka tržních příkazů ($\varepsilon_n=\pm1$, nákup/prodej) jsou **silně autokorelovaná s mocninným rozpadem**:
$C(\ell)\sim\ell^{-\gamma}$, $\gamma<1$, takže $\sum_\ell C(\ell)=\infty$ (nekonečná relaxační doba). Kdyby každý
obchod posunul cenu trvale a stejně, byl by dnešní tok předpovídatelný a cena by měla Hurstův exponent $H\approx0{,}7$
(silná neefektivita). Ceny ale vypadají jako téměř náhodná procházka. Otázky:
1. Jaký tvar musí mít vliv jednoho obchodu na cenu v čase (propagátor $G$), aby cena zůstala difuzní?
2. Je to mechanismus „přechodného dopadu“ (cena se vrací), nebo „informace o toku“ (cena se hýbe jen o překvapení)?
3. Co z toho plyne pro odezvu ceny na obchod a pro náklady? (Spread viz kap. 01 a Roll níže.)

Rozlišuj dvě **různé** věci, které se často pletou: (a) paměť znamének $\varepsilon$ (empirický fakt), (b) paměť
velikostí/likvidity (druhý mechanismus u Lillo–Farmer). Efektivitu zajišťuje vzájemné vyrušení, ne neexistence paměti.

---

## 1. Propagátorový model (Bouchaud, Gefen, Potters, Wyart 2004)
**Problém:** vysvětlit difuzivitu ceny při dlouhé paměti znamének, aniž by trhu stačilo „předpokládat efektivitu“.

**Definice (Eq. 12 zdroje):**
$$p_n=\sum_{n'<n}G_0(n-n')\,\varepsilon_{n'}\ln V_{n'}+\sum_{n'<n}\eta_{n'}$$
- $p_n$ = midpoint před obchodem $n$; čas $n$ = **počet obchodů** (event time), ne hodiny;
- $\varepsilon_n=\pm1$ znaménko obchodu (podle toho, zda cena obchodu leží nad/pod předchozím midpointem);
- $V_n$ objem obchodu; závislost na objemu je modelována jako $\ln V$ (slabě rostoucí funkce; pozn. autoři jinde
  testují, jde o aproximaci – viz kap. 03/05 o konkávním dopadu);
- $G_0$ = „holá“ (bare) dopadová funkce = **propagátor** jednoho obchodu;
- $\eta_n$ = nekorelované změny ceny, které nejsou způsobeny obchody (novinky).

**Pozorované veličiny:** $\ell$ = zpoždění v obchodech;
$D(\ell)=\langle(p_{n+\ell}-p_n)^2\rangle$ (variance), $R(\ell)=\langle(p_{n+\ell}-p_n)\,\varepsilon_n\rangle$ (odezva),
$C_0(\ell)\simeq C_0\,\ell^{-\gamma}$, $\ell\ge1$ (Eq. 7). Smíšené korelace $C_1(\ell)\approx\langle\ln V\rangle C_0(\ell)$,
$C_2(\ell)\approx\langle\ln V\rangle^2 C_0(\ell)$ (Eq. 11).

**Odezva (Eq. 14, 17).** Při nekorelovaných znaméncích $R(\ell)=\langle\ln V\rangle G_0(\ell)$. Obecně:
$$R(\ell)=\langle\ln V\rangle G_0(\ell)+\sum_{0<n<\ell}G_0(\ell-n)\,C_1(n)+\sum_{n>0}\big[G_0(\ell+n)-G_0(n)\big]C_1(n)$$
Význam: odezva není holý propagátor; obsahuje i to, že dnešní obchod předpovídá další obchody stejného znaménka.
$G_0$ se z měřené $R$ a $C$ musí **dekonvolvovat** (řešit lineární systém) – proto potřebujeme model.

**Ansatz a podmínka difuzivity (Eq. 22–23).**
$$G_0(\ell)=\Gamma_0\frac{\ell_0^{\beta}}{(\ell_0+\ell)^{\beta}},\qquad 2H=2-2\beta-\gamma\;\Rightarrow\;H=\tfrac12\iff \beta_c=\frac{1-\gamma}{2}.$$
(Vztah $2H=2-2\beta-\gamma$ je převzat ze zdroje; zdroj ho uvádí bez dlouhého odvození.)

**Moje odvození škálování (heuristika, ne z textu):** $D(N)\approx\sum_{k,k'}G(N-k)G(N-k')\,C(k-k')$ (+ příspěvky starších
obchodů se stejným škálováním). Dosazením $G\sim\ell^{-\beta}$, $C\sim|k-k'|^{-\gamma}$ a substitucí $k=Nx$:
$D(N)\sim N^{2}\cdot N^{-2\beta}\cdot N^{-\gamma}\times\iint x^{-\beta}y^{-\beta}|x-y|^{-\gamma}dxdy$. Integrál konverguje pro
$\beta<1,\gamma<1$, takže $D\propto N^{2-2\beta-\gamma}$, tj. $2H=2-2\beta-\gamma$. Důsledky:
- $\beta<\beta_c$ → $H>1/2$ (superdifuze, predikovatelný trend → arbitráž); $\beta>\beta_c$ → $H<1/2$ (mean reversion);
- $\gamma\to1$ ⇒ $\beta_c\to0$ (trvalý dopad, pak dlouhá paměť mizí); $\gamma=0{,}5\Rightarrow\beta_c=0{,}25$; $\gamma=0{,}6\Rightarrow\beta_c=0{,}2$.
- Trh je podle autorů „na kritickém bodě“: $G_0$ je téměř konstantní a $H=1/2$ jen díky jemné rovnováze
  (persistentní tržní příkazy tlačí cenu, limitní příkazy ji vracejí).

**Empirika (data: Paříž, 2001–2002, likvidní akcie; hlavně France Telecom, dále Total, Pechiney, Vivendi, TF1;
Barclays 2002 pro Londýn; přesný počet akcií zdroj neuvádí):**
- FT: $\gamma\approx1/5$ ⇒ $\beta_c\approx2/5$ (text); Total $\gamma\approx2/3$;
- fit v Obr. 9: $\gamma=0{,}24$, $C_0=0{,}20$, $\beta=0{,}42$ (nejlepší fit), $\beta_c\approx0{,}38$, $\ell_0=20$,
  $\Gamma_0=2{,}8\times10^{-3}$ EUR. Naměřené $\beta$ je tedy blízko, ale ne přesně u $\beta_c$ (0,42 vs 0,38);
- $D(1)\approx$ tick; 0,01 EUR ≈ polovina typického spreadu = cena tržního příkazu;
- **Podíl informovaných obchodů je malý:** po posunu o $\nu=0{,}01$ EUR je rozdělení $u_\ell=(p_{n+\ell}-p_n)\varepsilon_n$ téměř
  symetrické → informované obchody jsou „sotva zjistitelné“.
- Mikrostrukturní vysvětlení ($G_0$ klesá od 1 k $G_\infty$): $G_0(t)=(1-G_\infty)e^{-(\Omega+\kappa)t}+G_\infty$,
  $G_\infty=\kappa/(\Omega+\kappa)$ (Eq. 28) – model, ne měření.

**Předpoklady / omezení:** lineární v $\varepsilon\ln V$ (ignoruje konkávnost a závislost na stavu knihy); tok znamének je
exogenní (neodpovídá na cenu); jen jedna $G_0$ pro všechny události; tick/spread určují, co je „tržní příkaz“;
latence a priorita fronty v modelu nejsou; přesný odhad $\beta$ je citlivý na deconvoluci.
*Hloubka čtení: původně extrakce (WebFetch). [OVĚŘENO cyklus 4: PDF arXiv cond-mat/0307332 doslovně, rov. 7, 11, 12, 14, 17, 22–23, 28, Obr. 9 a text sekcí 2–3; všechna čísla (γ, β, β_c, C0, Γ0, ℓ0, ν = 0,01 EUR = polovina spreadu) souhlasí.]*

---

## 2. Dlouhá paměť „efektivního“ trhu (Lillo & Farmer 2004)
**Problém:** je dlouhá paměť znamének v rozporu s efektivitou? A jaké je její měření spolehlivě?

**Data:** London Stock Exchange, elektronický trh SETS, 20 velkých akcií, 1999–2002; jen kontinuální aukce;
efektivní tržní příkazy ≈ 9 mil., limitní ≈ 25 mil., zrušení ≈ 17 mil. Čas = pořadí událostí daného typu.

**Měření (zdroj používá $\alpha$ tam, kde Bouchaud používá $\gamma$):** $\gamma(k)\sim k^{-\alpha}L(k)$, $H=1-\alpha/2$.
- celkově $\alpha\approx0{,}6$ (rozsah $0{,}36<\alpha<0{,}77$), $H\approx0{,}7$;
- periodogram: $H=0{,}695\pm0{,}039$ (tržní příkazy), $0{,}716\pm0{,}054$ (limitní), $0{,}768\pm0{,}059$ (zrušení);
  R/S pro tržní: $0{,}696\pm0{,}032$; objem obchodu $H=0{,}732\pm0{,}075$;
- Loův modifikovaný R/S test zamítá krátkou paměť u ≈89 % (tržní), 97 % (limitní), 96 % (zrušení) podvýběrů;
- vzorková ACF pro Vodafone (tržní): $\alpha=0{,}39$ – autoři sami říkají, že jde jen o „indikaci“.

**Predikovatelnost znaménka:** lineární prediktor $\hat\varepsilon_t=\sum_{i=1}^{N}a_i\varepsilon_{t-i}$, $N\approx50$ (OLS);
při $|\hat\varepsilon_t|\approx0{,}5$ je pravděpodobnost shody dalšího znaménka ≈ 75 %.

**Vyrušení (klíčový výsledek):** cenový dopad je konkávní, $E(r|V)=\mathrm{sign}(V)|V|^{\beta_V}/\lambda$ s
$\beta_V\approx0{,}3$ (Vodafone) a $\lambda$ = parametr likvidity (pozn.: $\beta_V$ je **jiné** $\beta$ než v sekci 1).
Při předvídatelném znaménku se **mění relativní likvidita**: velikost příkazu / objem na protější nejlepší ceně se mění
o ≈20 %; pravděpodobnost „proražení“ best ceny klesá na ≈48 % když predikce sedí a roste na ≈61 % když ne.
Objemy a likvidita mají vlastní dlouhou paměť „v protifázi“ vůči znaménkům; příspěvky tržních příkazů, limitních
příkazů a zrušení mají každý zvlášť $H\approx0{,}5$ (Tab. II). Surrogátní cena $\Delta p_i=\varepsilon_iV_i^{0{,}3}$ (při
$\lambda=1$) má naopak $H\approx0{,}66$ – tedy kdyby se likvidita neměnila, cena by dlouhou paměť zdědila.

**Interpretace autorů:** efektivita je zajištěna **dynamickým přizpůsobením likvidity** (strana poskytující likviditu
reaguje na predikci směru toku), nikoli neexistencí paměti. Zmiňují, že mechanismus Bouchaud a kol. (antikorelované
limitní příkazy) může **koexistovat**; které dominuje, nerozhodnou.

**Omezení (autoři):** ACF je špatný odhadovač $\alpha$; R/S testy jsou sporné (Lo příliš přísný, klasický příliš slabý);
těžké chvosty porušují předpoklady Lova testu; efektivita jen v lineárním smyslu a „zanedbatelná“ autokorelace je
subjektivní; **neodhadují transakční náklady ani zisk**; analýza institucí jen 1 akcie-měsíc (Vodafone, 07/2002);
příčiny dlouhé paměti spekulativní (shlukování zpráv, štěpení velkých příkazů, poskytovatelé trendující).
*Hloubka čtení: původně extrakce. [OVĚŘENO cyklus 4: PDF arXiv cond-mat/0311053 doslovně (kontrola čísel): α≈0,6 (0,36–0,77), H = 0,695/0,716/0,768, R/S 0,696, objem 0,732, Lo test 89/97/96 %, ACF α = 0,39, 75 %, 48/61 %, ≈20 %, β≈0,3, surrogátní H = 0,66, Tab. II. Rov. 9 (tvar E(r|V)) je v textové vrstvě PDF poškozená; tvar s λ potvrzuje jen slovní popis „parametr likvidity λ“.]*

**Důležité upřesnění:** pozdější práce (BFL 2009, sekce 4) přisuzují původ $\gamma$ štěpení velkých skrytých příkazů
(metaorderů) s mocninným rozdělením velikostí $P(V)\sim V^{-(\alpha+1)}$, kde $\alpha=\gamma+1$ (Eq. 4.4 zdroje);
při $\gamma\approx0{,}5$ je $\alpha\approx1{,}5$. [OVĚŘENO cyklus 4: BFL 2009, PDF, rov. 4.2–4.4, $\alpha=\gamma+1$ a text „α = 1,5“.]

---

## 3. MRR/Roll jako krátkopaměťová referenční verze (+ ověření Roll 1984)

### 3.1 Roll (1984): ověření vzorce
Zdroj (Roll 1984, J. Finance, PDF z univerzitního serveru) uvádí doslova: „The covariance is minus the square of
one-half the bid-ask spread“, tedy $\mathrm{Cov}(\Delta p_t,\Delta p_{t+1})=-(s/2)^2=-s^2/4$; variance změn $s^2/2$,
autokorelace $-1/2$ (bez novinek); odhad spreadu $s=2\sqrt{-\mathrm{Cov}}$. N-periodní kovariance zůstává $-s^2/4$.

**Vlastní odvození (kontrola):** $p_t=m_t+c\,q_t$, $m_t$ martingal (novinky), $q_t=\pm1$ nezávislá, rovnoměrná, $c=s/2$.
$\Delta p_t=\Delta m_t+c(q_t-q_{t-1})$. Kovariance sousedních změn: $c^2\mathrm{Cov}(q_t-q_{t-1},\,q_{t-1}-q_{t-2})=-c^2\mathrm{Var}(q_{t-1})=-c^2=-s^2/4$.
Variance: $\sigma_m^2+2c^2$ → bez novinek $s^2/2$ ✓. **Shoda se zdrojem.**
Předpoklady: efektivní trh, stacionarita, nezávislé směry obchodů (**přesně to, co dlouhá paměť znamének porušuje!**),
spread nezávislý na znaménku minulých změn. Empirie Rolla (CRSP 1963–82): průměrný implicitní spread 0,298 % (denní) vs.
1,74 % (týdenní); denní odhady mají záporný průměr v 6 z 20 let; 63,5 % z 46 658 párů kladných – autor to bere
jako důkaz proti dokonalé efektivitě. Odhad je zkreslený dolů v malých vzorcích (~2 % při n=60, až ~6 % při n=21).
*Hloubka čtení: celý článek přes extrakci (WebFetch); rovnice v Appendixu extrakce porušila, ověřeno vlastním odvozením.*

### 3.2 MRR s Markovovými znaménky (Wyart a kol. 2008; BFL 2009 sekce 6.3)
Znaménka: $E[\varepsilon_n|\varepsilon_{n-1}]=\rho\,\varepsilon_{n-1}$ ⇒ $C(\ell)=\rho^\ell$ (exponenciální paměť). Cena obchodu (Wyart Eq. 3):
$$p_{i+1}-p_i=\xi_i+\theta\,[\varepsilon_i-\rho\,\varepsilon_{i-1}],$$
$\xi$ novinky s rozptylem $\Sigma^2$, $\theta$ informační dopad. Midpoint $m_i=p_i-\theta\rho\,\varepsilon_{i-1}$
(Eq. 5), tedy $m_{i+1}-m_i=\xi_i+\theta(1-\rho)\varepsilon_i$ (Eq. 34). Spread $S=2(\theta+\varphi)$, $\varphi$ = kompenzace tvůrce
trhu (Wyart). Důsledky Wyart: $\sigma_1^2=\Sigma^2+\theta^2(1-\rho)^2$ (Eq. 38), $S=2\lambda_\infty R_1+2\varphi$ (Eq. 10) a
empirický vztah $\langle S\rangle=c\,\sigma_1$ (Eq. 32, $c$ nezávislé na akcii; návaznost na kap. 01).
Rozdíl proti Rollovi: Roll má jen přechodnou složku (spread bez informace), MRR rozlišuje trvalý informační $\theta$ a přechodný $\varphi$;
při $\rho>0$ se část $\theta\rho$ dopadu „předvídá“ a nepřenáší do ceny (cena reaguje jen na překvapení znaménka) –
to je v modelovém pojetí **HDIM** (sekce 4), nikoli TIM.

---

## 4. Lineární modely dopadu toku příkazů: TIM vs. HDIM (Taranto, Bormetti, Bouchaud, Lillo, Tóth 2018)
**Problém:** dvě konkurenční lineární reprezentace téhož jevu. Kapitola I (arXiv 1602.02735) je porovnává; kapitola II
(arXiv 1604.07556) **není** srovnání TIM/HDIM (viz Nesrovnalosti), ale model samotného toku znamének.

**TIM (transient impact model) – to je model z oddílu 1 s $\ln V\to1$ (Eq. 1–2):**
$$m_t=\sum_{t'<t}\big[G(t-t')\varepsilon_{t'}+\eta_{t'}\big]+m_{-\infty},\qquad r_t=G(1)\varepsilon_t+\sum_{t'<t}\tilde G(t-t')\varepsilon_{t'}+\eta_t,\;\;\tilde G(\ell)=G(\ell+1)-G(\ell).$$
Každé znaménko má předem danou dozvukovou trajektorii; $\eta$ je nezávislé.

**HDIM (history dependent impact model) – cena se hýbe jen o „překvapení“ znaménka (Eq. 6):**
$$r_t=G(1)\,(\varepsilon_t-b_t)+\eta_t,\qquad b_t=-\sum_{\ell>0}\frac{G(\ell)}{G(1)}\varepsilon_{t-\ell}$$
($b_t$ = očekávané znaménko podle historie; pokud je to nejlepší predikce, je cena martingal – „efektivita z konstrukce“.)
Zobecnění $\kappa_{\pi',\pi}(\ell)$ pro dva typy událostí; volbou $\kappa_{\pi',\pi}(\ell)=G_{\pi'}(\ell)$ se TIM stane speciálním případem HDIM (Eq. 10).

**Kalibrace:** systém odezva–korelace (stejný jako BGPW Eq. 17, jen index $G(1)$ místo $G(0)$):
$R(\ell)=\sum_{0<n\le\ell}G(n)C(\ell-n)+\sum_{n>0}[G(n+\ell)-G(n)]C(n)$, rovněž $S(\ell)=\sum_{n\ge0}G(n)C(n-\ell)$, $R(\ell)=\sum_{0\le i<\ell}S(i)$ (Eq. 3).
Predikce TIM1 pro záporné zpoždění (cena před obchodem nemá předvídat znaménko), Eq. 5: $R_{\rm TIM1}(-\ell)=-\sum_{0<i\le\ell}\sum_{n\ge0}G(n)C(n+i)<0$ – to je testovatelný rozdíl proti datům.
**Konstrukce DAR (autoregresní model znamének):** $C(\ell)\sim\ell^{-\gamma}$, váhy $\lambda_\ell\sim\ell^{(\gamma-3)/2}$ a
$G(\ell)\sim\ell^{-\beta}$ s $\beta=(1-\gamma)/2$ – tedy **táž** podmínka jako v sekci 1, odvozená nezávisle z modelu znamének.
Zdroj sám žádnou „podmínku bez arbitráže“ jako samostatný vzorec nepíše; martingalová vlastnost je v HDIM vestavěna.

**Dva typy událostí:** C = událost mění cenu, NC = nemění. Dvoudruhové modely **výrazně zlepšují** fit, hlavně u
akcií s velkým tickem; HDIM je **o málo** lepší než TIM („marginal“); u velkých ticků HDIM2 nepřináší zisk (kernely
malé); u AAPL HDIM2 mírně zlepšuje odezvu v záporném zpoždění i signature plot.
**Data:** únor–duben 2013 (63 obchodních dnů), 50 nejobchodovanějších akcií NYSE/NASDAQ, 9:30–15:30, tick 0,01 USD.
MSFT (velký tick): průměrný spread 1,00 ticku, $P(\pi=C)=0{,}08$, $C_{NC,C}(1)\approx0{,}95$.
AAPL (malý tick): spread 9,14 ticku, $P(\pi=C)=0{,}69$. Signature-plot parametry $(D_{LF},D_{HF})$: TIM1 MSFT (0,65; 1,13),
AAPL (0,58; 0,46); TIM2 MSFT (0,54; 0), AAPL (0,56; 0,41); HDIM2 AAPL (0,6; 0,39). Tvar $G$: malý tick klesá
monotónně, velký tick nejdřív roste a pak klesá.
**Omezení (autoři):** lineární ⇒ nezachytí konkávní (odmocninový) dopad velkých metaorderů; tok je „rigidní“ (nereaguje
na cenu); jen 2 typy událostí; Gaussova faktorizace 3–4bodových korelací v HDIM2; TIM2 dává $G_{NC}(1)>0$, což je
v rozporu s vlastní interpretací; ~3 měsíce z jedné epochy.

**Část II (1604.07556) – MTD model:** pravděpodobnost dalšího stavu $X_t$ (4 stavy: znaménko × C/NC):
$P(X_t=i|X_{t-1}=i_1,\dots,X_{t-p}=i_p)=\sum_{g=1}^{p}\lambda_g\,q^{g}_{i_g,i}$, $\lambda_g\ge0$, $\sum\lambda_g=1$ (Eq. 1–3).
Silně vázaná verze (11 parametrů, $\lambda_g=N_\beta g^{-\beta}$; MLE) dává $\beta=2{,}38$ (MSFT), $2{,}21$ (AAPL) – **jiné $\beta$**
(exponent vah toku znamének, ne propagátoru). Slabě vázaná (GMM, ~500 parametrů pro $p=100$) je konvexní. Out-of-sample
(10denní okno, posun po 1 dni) ztráta EPE pro MSFT: model A (nepodmíněný) 1,928; B (silný MTD) 1,199; C (slabý MTD) 1,181.
Data: MSFT, AAPL (+BAC, GE, CSCO, AMZN pro out-of-sample); roky zdroj v čteném výtahu neuvádí. Omezení: kernel míchá štěpení
příkazů a skutečnou reakci trhu, takže nejde o čistou impulzní odezvu; chybí proměnné (nerovnováha knihy).
*Hloubka čtení: původně extrakce. [OVĚŘENO cyklus 4: PDF 1602.02735v1 doslovně: rov. 1, 2, 3, 5, 6, 10, kalibrační systém, Tab. 1 hodnoty (AAPL 9,14 tick, MSFT 1,00 tick, P(π=C) 0,69/0,08, C_NC,C(1)≈0,95, D_LF/D_HF všech modelů); PDF 1604.07556v1: rov. 1–4, β = 2,38/2,21, 11 vs. ~1 300 vs. 500 parametrů, Tab. 1 EPE 1,928/1,199/1,181, trénink 10 dní.]*

---

## 5. Hlubší sjednocení: čtyři popisy jednoho jevu (syntéza modelů 1–4)
| Pohled | Jak vzniká $H=1/2$ | Zdroj |
|---|---|---|
| Přechodný dopad (TIM) | $G\sim\ell^{-\beta}$, $\beta=(1-\gamma)/2$ – dopad se rozpadá přesně tak rychle, jak paměť znamének roste | BGPW, Taranto I |
| Dynamická likvidita | velikost/likvidita se mění v protifázi s predikovatelným znaménkem | Lillo–Farmer |
| HDIM (překvapení) | cena reaguje jen na $\varepsilon_t-b_t$, matematicky martingal | Taranto I |
| Štěpení metaorderů | $\gamma=\alpha-1$ z rozdělení velikostí skrytých příkazů (kap. 03) | BFL 2009 (čten jen částečně) |

---

## Nesrovnalosti a chyby ve zdrojích

### N1. Vyřešeno: MRR odezva $\theta(1-\rho^\ell)$ vs. $\theta(1-\rho^2)$ (nesrovnalost z kap. 01)
Zdroje (čteno): Wyart a kol. 2008 (arXiv physics/0603084; [OVĚŘENO cyklus 4: PDF doslovně, rov. 3, 5, 10, 32, 34, 36, 38]) Eq. 36: $R_\ell=\theta(1-\rho^\ell)$ s $R_\ell=\langle\varepsilon_i(m_{i+\ell}-m_i)\rangle$ **pro midpoint**
$m_i=p_i-\theta\rho\varepsilon_{i-1}$. BFL 2009 (arXiv 0809.0822) Eq. 6.10 ([OVĚŘENO cyklus 4: PDF doslovně, rov. 6.8 a 6.10 přesně takto]): $R_\ell=\theta(1-\rho^2)$, „$\forall\ell$“, konstantní, s Eq. 6.8
$\theta[\varepsilon_n-\rho\varepsilon_{n-1}]$.

**Odvození.** (a) Midpoint, $m_{i+1}-m_i=\xi_i+\theta(1-\rho)\varepsilon_i$: $R_\ell=\sum_{k=i}^{i+\ell-1}\theta(1-\rho)\rho^{k-i}=\theta(1-\rho^\ell)$ ✓ (Wyart; $R_1=\theta(1-\rho)$, $R_\infty=\theta$).
(b) **Cena obchodu** $p$, $p_{i+1}-p_i=\xi_i+\theta(\varepsilon_i-\rho\varepsilon_{i-1})$: $\langle\varepsilon_i(p_{i+\ell}-p_i)\rangle=\theta[\rho^{\ell-1}+(1-\rho)\sum_{j=0}^{\ell-2}\rho^j-\rho^2]=\theta[\rho^{\ell-1}+1-\rho^{\ell-1}-\rho^2]=\theta(1-\rho^2)$ ✓ (BFL), nezávisle na $\ell\ge1$.
Konzistence: $p_{i+\ell}-p_i=(m_{i+\ell}-m_i)+\theta\rho(\varepsilon_{i+\ell-1}-\varepsilon_{i-1})$, korelace s $\varepsilon_i$ dává $\theta(1-\rho^\ell)+\theta\rho^\ell-\theta\rho^2=\theta(1-\rho^2)$ ✓.
**Závěr:** obě formule jsou správné, ale pro **různé veličiny**. Vzorec $\theta(1-\rho^\ell)$ platí pro odezvu **midpointu**
(to je veličina relevantní pro propagátor a modely 1, 4); $\theta(1-\rho^2)$ platí pro odezvu **ceny obchodu** $p$. BFL ve čteném textu označují levou stranu Eq. 6.8 jako $m$, ale vzorec je pro $p$ – pravděpodobně notační sklouznutí. Kdo použije 6.10 pro midpoint, dostane špatný (nerostoucí) tvar odezvy a špatný limit $R_\infty=\theta(1-\rho^2)\ne\theta$.
[OVĚŘENO cyklus 4: arXiv PDF 0809.0822, rov. 6.10 doslova $R_\ell=\theta(1-\rho^2)$, $\forall\ell$, hned po rov. 6.8–6.9 pro $m_n$; tedy nejde o chybu extrakce, ale o notační nedůslednost samotných BFL (vzorec platí pro cenu obchodu, ne midpoint). Tištěnou verzi nemám; neověřeno, zda ji opravili.]

### N2. Kap. 02 zadání vs. realita: Taranto II není srovnání TIM/HDIM
arXiv 1604.07556 je „Part II: The Mixture Transition Distribution model“, tedy model znamének; TIM vs. HDIM je v Part I (1602.02735).

### N3. Lillo–Farmer vs. citace u BGPW
BGPW píší, že Lillo & Farmer našli $\gamma\approx1/2$ pro Vodafone. Lillo–Farmer uvádějí celkově $\alpha\approx0{,}6$ ($H\approx0{,}7$) a pro Vodafone
tržní příkazy z ACF $\alpha=0{,}39$ (jen „indikace“). Nejde o tutéž metodu/vzorek (periodogram vs. ACF), proto čísla 0,39 – 0,5 – 0,6 nejsou slučitelná bez specifikace. Rozptyl $\gamma$ mezi akciemi je velký (BGPW: 0,2 – 0,7).

### N4. Taranto I vnitřní nesrovnanosti (podle čtení)
- Úvod: HDIM „vždy (mírně) lepší“ než TIM pro malé ticky; Sec. 4.3.2: u [18] (6-event) vyšly HDIM mírně horší pro malé ticky; autoři to nesladí.
- Popisek Tab. 1 „průměrný tick (bp)“ vs. hlavička „poměr tick/cena“; „APPL“ v popiscích Obr. 3, 5–7; ve čteném textu se ztrácí tilda u $\tilde G$.
- [OVĚŘENO cyklus 4: PDF 1602.02735, sekce 2, před rov. 3] Záporná je **diferencovaná** funkce $\tilde G(\ell)=G(\ell+1)-G(\ell)$ (tj. $G$ klesá), ne $G$ samotná; původní podezření na rozpor bylo chybou extrakce, ne studie.

### N5. Jednotný $\beta$ v literatuře
Symbol $\beta$ znamená 4 různé věci: exponent propagátoru (BGPW, Taranto), exponent konkávního dopadu $E(r|V)\sim V^{\beta_V}$ (Lillo–Farmer, $\approx0{,}3$), exponent vah MTD ($\approx2{,}2$–$2{,}4$) a $\psi$ v BFL (Eq. 5.1, $\psi\approx0{,}3$ LSE). Při porovnávání čísel pozor.

### N6. BGPW: $\beta$ nalezené vs. kritické
V Obr. 9: $\beta=0{,}42$ (fit) vs. $\beta_c\approx0{,}38$ – mírná odchylka, kterou autoři tlumočí jako „blízko kritického bodu“. Nejde o chybu; je to ale důvod neříkat, že empirie $\beta=\beta_c$ potvrdila přesně.

---

## Syntéza
1. Znaménka tržních příkazů mají dlouhou paměť ($\gamma\approx0{,}2$–$0{,}7$ podle akcie, $H\approx0{,}7$; LSE 1999–2002, Paříž 2001–02) – robustní empirický fakt, ale odhad $\gamma$ je citlivý na metodu.
2. Cena přesto zůstává difuzní. Podmínka v modelu přechodného dopadu: $\beta=(1-\gamma)/2$ (BGPW; ověřeno i heuristicky; nezávisle v DAR konstrukci Taranto I). Trh je u hrany $H=1/2$.
3. Odezva $R(\ell)$ ≠ propagátor $G$; nutná dekonvoluce. Kdo čte „impact curve“ jako $G$, dělá chybu (vliv autokorelace znamének).
4. TIM a HDIM jsou ekvivalentní popisy téhož, HDIM je mírně lepší a bere efektivitu jako vestavěnou; u velkých ticků rozhoduje rozlišení C/NC událostí.
5. Efektivita se dá vysvětlit (i) rozpadem dopadu, (ii) dynamickou likviditou (Lillo–Farmer); které dominuje, data neurčují. Obě vedou k tomu, že **lineární predikce ceny ze znamének je nulová**, ne že předpověď znamének je k ničemu: samotná znaménka jsou předvídatelná (≈75 % při silném signálu).
6. Roll platí jen za nezávislých směrů; s $\rho>0$ nebo mocninnou pamětí je třeba MRR/propagátor. Midpoint a cena obchodu mají různé odezvy (N1).
7. Efektivita v těchto studiích = linearita + absence autokorelace; **žádná z nich neodhaduje čistý zisk po nákladech**.
8. Lineární modely selhávají pro velké metaordery (konkávní dopad) – kap. 03.

## Implikace pro náš projekt (BTC/ETH perp, denní horizont, ~1e-6 denního objemu, prop firma)
- Propagátor žije v řádu obchodů/minut; náš denní horizont ho „přečká“: přechodný dopad se rozpadne, zbytek je trvalý nebo šum. Pro kalibraci nákladů je podstatný spread + vlastní dopad (při 1e-6 objemu zanedbatelný, ODHAD, neověřeno na krypto datech).
- Dlouhá paměť znamének na krypto burzách **v tomto cyklu neověřena** (studie jsou o akciích LSE/Paříž/US). Nepřenášet $\gamma,\beta$ na BTC bez měření.
- Roll na denních datech je silně zkreslený (Roll sám: denní vs. týdenní 0,298 % vs. 1,74 %); nepoužívat jako odhad spreadu.
- Nic testovat ani navrhovat v této kapitole.

## Prostudované zdroje
| Zdroj | URL | Hloubka čtení |
|---|---|---|
| Bouchaud, Gefen, Potters, Wyart 2004, Quant. Finance 4(2), „Fluctuations and response in financial markets“ | https://arxiv.org/abs/cond-mat/0307332 (pdf) | PDF doslovně (cyklus 4): Eq. 7, 11, 12, 14, 17, 22–23, 28, Obr. 9, sekce 2–3 |
| Lillo & Farmer 2004, Stud. Nonlinear Dyn. Econometrics 8(3), „The long memory of the efficient market“ | https://arxiv.org/abs/cond-mat/0311053 (pdf) | PDF: kontrola všech čísel kapitoly (cyklus 4); sekce 1–5 nečteny souvisle |
| Taranto, Bormetti, Bouchaud, Lillo, Tóth 2018, Quant. Finance, „Linear models for the impact of order flow on prices I“ | https://arxiv.org/abs/1602.02735 | PDF doslovně (cyklus 4): rov. 1–6, 10, Tab. 1, signature plot parametry; zbytek extrakce |
| Taranto a kol. 2018, „… II: The Mixture Transition Distribution model“ | https://arxiv.org/abs/1604.07556 | PDF doslovně (cyklus 4): rov. 1–4, Tab. 1, parametry β, EPE; zbytek extrakce |
| Bouchaud, Farmer, Lillo 2009, „How markets slowly digest changes in supply and demand“ | https://arxiv.org/abs/0809.0822 | PDF (cyklus 4): rov. 4.2–4.4, 5.1 (ψ ≈ 0,3), 6.6–6.11 doslovně; zbytek extrakce / nečteno |
| Wyart, Bouchaud, Kockelkoren, Potters, Vettorazzo 2008, Quant. Finance 8(1), „Relation between bid-ask spread, impact and volatility“ | https://arxiv.org/abs/physics/0603084 | PDF doslovně (cyklus 4): Eq. 3, 5, 10, 32, 34, 36, 38 |
| Roll 1984, J. Finance 39(4), „A simple implicit measure of the effective bid-ask spread“ | https://www.bauer.uh.edu/rsusmel/phd/roll1984.pdf | extrakce; vzorec ověřen vlastním odvozením; **PDF v cyklu 4 nedostupné (host zablokován, HTTP 403) – NEOVĚŘITELNÉ** |

Pozn. k metodě: veškeré čtení šlo přes WebFetch, který vrací shrnutí malým modelem, ne doslovný text; číselné hodnoty a rovnice jsou proto jen tak spolehlivé jako tato extrakce.

## Otevřené otázky → další cyklus
1. **Metaordery jako původ $\gamma$:** Tóth, Palit, Lillo, Farmer 2015 (J. Econ. Dyn. Control, „Why is equity order flow so persistent?“) – [OVĚŘENO cyklus 4: existuje, je citována jako ref. [10] v arXiv 1604.07556 – J. Econ. Dyn. Control 51, 218–239]; Bouchaud, Bonart, Donier, Gould (kniha 2018, sekce o propagátoru) – ověřit.
2. **Latentní LOB a lineární dopad:** Donier, Bonart, Mastromatteo, Bouchaud 2015 „A fully consistent, minimal model for non-linear market impact“ – [OVĚŘENO cyklus 4: arXiv 1412.0141, Quant. Finance 15(7), 1109–1121 (ref. [13] v arXiv 1604.07556)].
3. **Přechod lineární → odmocninový dopad:** Bucci, Benzaquen, Lillo, Bouchaud, „Crossover from linear to square-root market impact“, Phys. Rev. Lett. 122, 108302 (2019), arXiv 1811.05230 – [OPRAVENO cyklus 4: bylo „Bucci, Mastromatteo, Eisler, Lillo, Bouchaud 2019/2020 (Quant. Finance)“ – špatní autoři i časopis; metadata z arXiv API, text nečten].
4. **Propagátor včetně dalších událostí knihy (limitní příkazy, zrušení):** Eisler, Bouchaud, Kockelkoren 2012 „The price impact of order book events: market orders, limit orders and cancellations“ – [OVĚŘENO cyklus 4: existuje, arXiv 0904.0900, Quant. Finance 12(9); metadata z arXiv API, text nečten]. Nezaměňovat s Cont, Kukanov, Stoikov (arXiv 1011.6402, J. Financ. Econometrics 12(1), 47–88) – podobný název.
5. **Krypto:** existuje měření $\gamma$ a $G$ na BTC/ETH (spot i perp) na úrovni událostí? Hledat v arXiv q-fin.TR; zatím nepotvrzeno.
6. Zbytek BFL 2009 sekce 6.4.2+ (vztah $G$–$C$ a diffusivity v tomto zdroji) dočíst.

## Položky [Z PAMĚTI – ověřit]
- Odkazy v „Otevřené otázky“ 1–4: cyklus 4 ověřil existenci a metadata (1, 2, 4 potvrzeno; 3 opraveno), obsah studií stále nečten.
- BFL Eq. 6.10: arXiv verze potvrzena doslova (cyklus 4); vydaná verze nedostupná, mohou existovat opravy.

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/Gamma a dealeři|Gamma a dealeři]] · [[Mapa/Pojmy/Korelace|Korelace]] · [[Mapa/Pojmy/Bitcoin|Bitcoin]]
- **Vedlejší kapitoly:** [[knihovna/kvant/01-lob-tvorba-ceny|01 Anatomie LOB a mechanismy tvorby ceny]] · [[knihovna/kvant/03-asymetricka-informace|03 Asymetrická informace a adverse selection]] · [[knihovna/kvant/README|Kvantová znalostní báze („mozek“ – mikrostruktura, HFT,…]]
- **Zmiňuje ji:** [[knihovna/kvant/README|Kvantová znalostní báze („mozek“ – mikrostruktura, HFT,…]]
<!-- /souvisi -->
