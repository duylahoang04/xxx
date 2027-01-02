---
kapitola: 01
tema: Anatomie limitní knihy příkazů (LOB) a mechanismy tvorby ceny
cyklus: 1
datum: 2026-12-17
navazuje_na: –
dalsi: 02 propagátor a dlouhá paměť
---

# 01 Anatomie LOB a mechanismy tvorby ceny

## 0. Jaký problém řešíme
Cena na burze s kontinuální aukcí nevzniká „rovnováhou nabídky a poptávky“ v učebnicovém smyslu. Vzniká jako
vedlejší produkt **párování jednotlivých příkazů** v limitní knize. Otázky kapitoly:
1. Co přesně je LOB jako matematický objekt a jaká pravidla určují, kdo s kým obchoduje.
2. Jak se z toku příkazů (limitní, tržní, zrušení) stane pohyb ceny.
3. Proč je dopad obchodu na cenu **konkávní** (odmocninový), ale cena přesto zůstává difuzní (téměř martingal),
   ačkoli tok příkazů má dlouhou paměť.
4. Proč spread a volatilita nejsou nezávislé (S ≈ c·σ₁).

---

## 1. Formální definice LOB (Gould a kol. 2013)
- **Příkaz:** $x = (p_x, \omega_x, t_x)$, kde $p_x$ je cena, $\omega_x$ velikost ($\omega_x>0$ prodej, $\omega_x<0$ nákup),
  $t_x$ čas zadání.
- **Rozlišovací parametry:** velikost lotu $\sigma$ (nejmenší obchodovatelné množství, $\omega_x \in \{\pm k\sigma\}$)
  a tick $\pi$ (nejmenší povolený cenový krok).
- **Kniha:** $L(t)$ = množina aktivních příkazů v čase $t$; $B(t)$ nákupní, $A(t)$ prodejní.
- **Nejlepší ceny:** bid $b(t)=\max_{x\in B(t)} p_x$, ask $a(t)=\min_{x\in A(t)} p_x$.
- **Spread** $s(t)=a(t)-b(t)$, **mid** $m(t)=\tfrac12[a(t)+b(t)]$.
- **Relativní cena:** $\delta_b(p)=b(t)-p$, $\delta_a(p)=p-a(t)$ (vzdálenost od nejlepší kotace v tickách).
- **Hloubka na ceně $p$:** $n_b(p,t)=\sum_{x\in B(t),\,p_x=p}\omega_x \le 0$, analogicky $n_a(p,t)\ge 0$.
  Časově průměrná hloubka $\bar n_b(p,t_1,t_2)=\frac{1}{t_2-t_1}\int_{t_1}^{t_2} n_b(p,t)\,dt$.
- **Typy událostí:** limitní příkaz (přidá likviditu), tržní / marketable příkaz (bere likviditu, páruje se proti
  protistraně v pořadí priority), zrušení (odebere likviditu bez obchodu).

### Pravidla priority (kdo dostane plnění)
| Pravidlo | Princip | Kde |
|---|---|---|
| Cena-čas (FIFO) | lepší cena, pak dřívější čas | většina akciových burz, krypto burzy |
| Pro-rata | na stejné ceně podle velikosti | některé futures (např. krátké úrokové kontrakty) |
| Cena-velikost | na stejné ceně větší dřív | NASDAQ OMX PSX (od 10/2010, podle Gould) |

Důsledek FIFO: **pozice ve frontě má hodnotu** (kdo je vepředu, má menší adverse selection) → téma kap. 07.

### Stylizovaná fakta (Gould 2013; čísla z druhé části studie čtena jen ve výtahu → ověřit)
- Příchody limitních příkazů závisí na **relativní** ceně, ne absolutní; maximum obvykle na $\delta=0$
  (Tokio uvnitř spreadu).
- Rozdělení vzdálenosti umístění je mocninné, exponent se liší po trzích: Paříž ~0,6, LSE ~1,5, Šen-čen 1,15–1,72.
- Průměrný profil hloubky má „hrb“ (maximum 1–3 ticky od nejlepší ceny), u velmi likvidních (SPY) maximum přímo na best.
- **Zrušeno je 70 % až > 80 % příkazů**, v FX studiích > 99,99 %. Viditelná kniha je tedy hlavně „kotace“, ne závazek.
- Skrytá likvidita (iceberg, dark pool) → viditelný LOB je neúplný.

---

## 2. Model „nulové inteligence“ jako fronty (Cont, Stoikov, Talreja 2010)
**Problém:** dá se dynamika knihy popsat bez strategických agentů jen čistě statisticky tak, aby šlo
počítat pravděpodobnosti krátkodobých událostí z aktuálního stavu knihy?

**Model:** cenová mřížka $1..n$, $X_p(t)$ = počet příkazů na ceně $p$ (znaménko = strana).
- $p_A(t)=\inf\{p: X_p(t)>0\}$, $p_B(t)=\sup\{p: X_p(t)<0\}$, fronty indexované vzdáleností
  $Q^B_i(t)=X_{p_A(t)-i}(t)$, $Q^A_i(t)=X_{p_B(t)+i}(t)$.
- Nezávislé Poissonovy procesy:
  - limitní příkazy ve vzdálenosti $i$: intenzita $\lambda(i)$,
  - tržní příkazy: intenzita $\mu$,
  - zrušení ve vzdálenosti $i$: intenzita $\theta(i)\,x$, kde $x$ je počet příkazů ve frontě (každý příkaz se ruší nezávisle).
- Mocninný tvar: $\lambda(i)=\dfrac{k}{i^{\alpha}}$.
- Celkový počet příkazů $N(t)=\sum_i |X_i(t)|$ je proces zrodu a zániku s porodností $\le \bar\lambda=\sum_i\lambda(i)$
  a úmrtností $\mu_i = 2\mu + i\theta$ → ergodický (stacionární rozdělení existuje).

**Odhad z dat:** $\hat\lambda(i)=N_l(i)/T$; $(k,\alpha)$ nejmenšími čtverci přes $i=1..5$;
$\hat\mu=\frac{N_m}{T}\frac{S_m}{S_l}$; $\hat\theta(i)=\frac{N_c(i)\,S_c}{T\,Q_i\,S_l}$
($S_m,S_l,S_c$ průměrné velikosti tržních, limitních a zrušených příkazů; jednotka = průměrný limitní příkaz).

**Čísla (Tokio, Sky Perfect Communications, L2 5 úrovní):**
$\hat\lambda(1..5)=1{,}85;\ 1{,}51;\ 1{,}09;\ 0{,}88;\ 0{,}77$, $\hat\theta(1..5)=0{,}71;\ 0{,}81;\ 0{,}68;\ 0{,}56;\ 0{,}47$,
$\hat\mu=0{,}94$, $k=1{,}92$, $\alpha=0{,}52$.

**Hlavní výsledek:** pravděpodobnosti krátkodobých událostí z Laplaceových transformací časů prvního průchodu
(řetězové zlomky). Pravděpodobnost, že další pohyb midu je **nahoru**, při spreadu 1 tick a stavu
(a = příkazy na asku, b = na bidu):

| a \ b | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| 1 | 0,500 | 0,336 | 0,259 | 0,216 | 0,188 |
| 2 | 0,664 | 0,500 | 0,407 | 0,348 | 0,307 |
| 3 | 0,741 | 0,593 | 0,500 | 0,437 | 0,391 |
| 5 | 0,812 | 0,693 | 0,609 | 0,548 | 0,500 |

Interpretace: tenká fronta na jedné straně → cena se pohne směrem k ní (vyčerpá se dřív). To je teoretický základ
„imbalance“ signálů. Model dále dává: pravděpodobnost plnění limitního příkazu dřív, než se pohne mid, a
pravděpodobnost „udělat spread“ (plnění na obou stranách).
Kontrola: realizovaná volatilita na 370 obchodech, data 0,0219, model 0,0228 ± 0,0003.

**Předpoklady a omezení (autoři):** žádní strategičtí obchodníci, **žádná dlouhá paměť toku**, jednotková velikost
příkazů, Poissonovské časy. Jedna akcie, jeden vzorek. → Model ignoruje přesně to, co řeší kap. 3 a 4.

---

## 3. Tvorba ceny: tři pohledy

### 3.1 Informační pohled (asymetrická informace)
**Kyle (1985)** ve formě podle Bouchaud–Farmer–Lillo (rov. 3.2, čteno doslova):
$$p_{t+1}-p_t=\lambda\,[\Phi_t+\xi_t]+\eta_t,\qquad \Phi_t=\beta\,[p_\infty-p_t]$$
- $\Phi_t$ podepsaná poptávka insidera, $\xi_t$ poptávka šumových obchodníků, $\eta_t$ zprávy a neobchodní změny,
  $p_\infty$ konečná cena známá insiderovi, $\lambda$ (Kyleova lambda) = citlivost ceny na čistý tok, $\beta$ agresivita insidera.
- Cena relaxuje exponenciálně k $p_\infty$; dopad vypadá „permanentně“.
- **[Z PAMĚTI – ověřit v kap. 03]** v jednoperiodickém Kyleovi $\lambda=\dfrac{\sigma_v}{2\sigma_u}$
  ($\sigma_v$ nejistota hodnoty, $\sigma_u$ směrodatná odchylka šumového toku): čím víc šumu, tím hlubší trh.

**Glosten–Milgrom (1985)** **[Z PAMĚTI – ověřit v kap. 03]**: market maker kotuje
$a=\mathbb E[V\mid \text{další obchod je nákup}]$, $b=\mathbb E[V\mid \text{prodej}]$. Spread existuje i bez nákladů
čistě kvůli **adverse selection**: plnění samo nese informaci.

### 3.2 Mikrostrukturní šum (odraz bid–ask)
**Roll (1984)** **[Z PAMĚTI – ověřit]**: když se obchody střídavě plní na bidu a asku,
$\operatorname{Cov}(\Delta p_t,\Delta p_{t-1})=-s^2/4$, tedy $s = 2\sqrt{-\operatorname{Cov}(\Delta p_t,\Delta p_{t-1})}$.
Záporná autokorelace výnosů na velmi krátkém horizontu je tedy mechanická, ne „návrat k průměru“.

**MRR (Madhavan–Richardson–Roomans 1997)**, čteno doslova ve Wyart 2008 a BFL 2009:
$$\mathbb E[\varepsilon_i\mid\varepsilon_{i-1}]=\rho\,\varepsilon_{i-1},\qquad
p_{i+1}-p_i=\xi_i+\theta\,[\varepsilon_i-\rho\,\varepsilon_{i-1}],\qquad \langle\xi_i^2\rangle=\Sigma^2$$
- $\varepsilon_i=\pm1$ znaménko obchodu, $\rho$ autokorelace znamének, $\theta$ informační obsah **překvapení**
  v toku, $\xi_i$ veřejné zprávy.
- Kotace: $a_i=p_i+\theta(1-\rho\varepsilon_{i-1})+\phi$, $b_i=p_i+\theta(-1-\rho\varepsilon_{i-1})-\phi$
  → spread $S=2(\theta+\phi)$, $\phi$ = zpracovací náklad.
- Odezva $R_\ell=\langle\varepsilon_i(m_{i+\ell}-m_i)\rangle=\theta(1-\rho^\ell)$ (Wyart, App. 1),
  $\sigma_1^2=\Sigma^2+\theta^2(1-\rho)^2$.
- Klíčová myšlenka: cenu hýbe jen **nepředvídatelná část** toku ($\varepsilon_i-\rho\varepsilon_{i-1}$).
  Tak se dá skloubit předvídatelný tok s nepředvídatelnou cenou.
- Pozn.: BFL rov. 6.10 uvádí $R_\ell=\theta(1-\rho^2)$. **Vyřešeno v kap. 02:** obě formule platí, ale pro jiné veličiny – Wyart pro mid, BFL pro cenu obchodu (BFL v rov. 6.8 značí cenu $m$, ale vzorec odpovídá $p$).

### 3.3 Statistický pohled: dlouhá paměť a přechodný dopad (Bouchaud, Farmer, Lillo 2009)
**Empirie:** znaménka tržních příkazů mají dlouhou paměť
$$C(\tau)=\langle\varepsilon_t\varepsilon_{t+\tau}\rangle\sim\tau^{-\gamma}L(\tau),\quad 0<\gamma<1$$
- Vodafone (LSE): autokorelace nad šumem i po $10^4$ obchodech (~10 dní).
- LSE (20 akcií): $H\approx0{,}7$, $\gamma\approx0{,}6$ (průměr 0,57); Paříž $\gamma=0{,}2$–$0{,}7$.
- Vztah k Hurstovu exponentu: $H=1-\gamma/2$.

**Proč (Lillo–Mike–Farmer):** velké „metapříkazy“ se rozsekají na malé kusy. Když mají velikosti metapříkazů
Paretův chvost $P(V)\sim \alpha/V^{\alpha+1}$, plyne $\gamma=\alpha-1$. Pozorováno $\alpha\approx1{,}5$
(blokové obchody LSE $P(V>x)\sim x^{-3/2}$) → $\gamma\approx0{,}5$, souhlasí s měřeným 0,57 vs. předpověď 0,59.
Stejní členové burzy (kódy) mají autokorelaci o řád vyšší než trh → paměť nese **rozsekávání**, ne napodobování.

**Paradox efektivity:** kdyby každý obchod měl permanentní dopad $f(v)$ (rov. 6.2:
$r_n=\varepsilon_n f(v_n;\Omega_n)+\eta_n$), pak $\mathbb E[r_n r_{n+\tau}]\sim\tau^{-\gamma}$ → předvídatelné výnosy,
což trh nepřipustí. Řešení: **dopad musí být přechodný** a klesat právě tak, aby kompenzoval paměť toku.
Jednoduchá verze (rov. 6.13–6.14, $0\le\alpha<1$):
$$m_n=\sum_{k<n}\alpha^{\,n-k-1}\varepsilon_k f(v_k;\Omega_k)+\sum_{k<n}\eta_k,\qquad
R_\ell=\alpha^{\ell-1}\mathbb E[f],\qquad V_\ell=2\,\mathbb E[f^2]\frac{1-\alpha^\ell}{1-\alpha^2}+\Sigma^2\ell$$
Citace (BFL): trhy mohou být informačně efektivní jen v prvním řádu, ve druhém řádu nutně neefektivní.

**Propagátorový model (Bouchaud a kol. 2004)** **[Z PAMĚTI – ověřit v kap. 02]**:
$$p_t=\sum_{t'<t}G(t-t')\,\varepsilon_{t'}\,\ln v_{t'}+\sum_{t'<t}\eta_{t'},\qquad G(\ell)\sim\ell^{-\beta}$$
a cena je difuzní (žádná předvídatelnost) právě když $\beta=(1-\gamma)/2$. „Liquidity providers“ svým
protisměrným kotováním vyrábějí klesající jádro $G$.

---

## 4. Dopad obchodu (market impact)

### 4.1 Jednotlivé příkazy: silně konkávní
$$\mathbb E[r\mid v]=\frac{v^{\psi}}{\lambda}$$
- $\psi\approx0{,}3$ na LSE (AZN, DGE, LLOY, SHEL, VOD), Paříž ~0,4, agregace za den/15–30 min ~0,5.
- Likvidita $\lambda\sim M^{\delta}$ (M = tržní kapitalizace), $\delta\approx0{,}4$.
- **Proč konkávní:** selektivní braní likvidity (rov. 6.1): $\mathbb E[r\mid v]=P(+\mid v)\,\mathbb E[r]$. U AZN ~87 %
  tržních příkazů, které hnou cenou, má přesně velikost protější nejlepší fronty. Obchodníci posílají velký příkaz
  hlavně když je fronta malá. Konkávnost tedy není tvar knihy, ale **chování** (virtuální dopad z knihy je lineární).
- Agregovaný dopad $R(Q,N)=\mathbb E[R_N\mid Q_N=Q]$ je s rostoucím N lineárnější a plošší.

### 4.2 Metapříkazy: zákon druhé odmocniny (Tóth a kol. 2011)
$$\Delta(Q)=Y\,\sigma\,\sqrt{\frac{Q}{V}}$$
- $Q$ objem metapříkazu, $V$ denní objem, $\sigma$ denní volatilita, $Y=\mathcal O(1)$. Obecně $\Delta\propto Q^{\delta}$, $\delta\in[0{,}4;0{,}7]$.
- Data: Almgren a kol. (~700 000 příkazů US) $\delta\approx0{,}6$; Moro (Madrid 0,5, Londýn 0,7);
  CFM futures (~500 000 obchodů 2007–2010) $\delta\approx0{,}5$ malý tick, 0,6 velký tick, pro $Q/V$ od $10^{-4}$ po jednotky %.
- **Důsledky:** dopad nezávisí na kapitalizaci ani na době provedení (v prvním přiblížení); mezní dopad
  $\partial\Delta/\partial Q\propto Q^{-1/2}$ diverguje pro malé Q → **likvidita je „kriticky“ vzácná**: malé objemy jsou drahé relativně k velikosti.
- **Vysvětlení – latentní kniha:** skutečná (neviditelná) nabídka a poptávka kolem ceny má lineární profil
  $\rho_{st}(u)\approx b\,u$, takže $Q=\int_{p_0}^{p_0+\Delta}V_+(p)\,dp=b\Delta^2/2 \Rightarrow \Delta\approx\sqrt{2Q/b}$.
  Dynamika latentní hustoty (reakce–difuze):
  $$\partial_t\rho_\pm(u,t)=\tfrac12\partial_u^2[D(u)\rho_\pm]-\nu_\infty(u)\rho_\pm+\lambda(u),\qquad \rho_\pm(u<0)=0$$
  tok obchodů $J=\tfrac12\partial_u[D\rho]_{u=0}$, $b=2J/D(0)$; pro uniformní případ
  $\rho_{st}(u)=\rho_\infty(1-e^{-u/u^*})$, $\rho_\infty=\lambda/\nu_\infty$, $u^*=\sqrt{D/2\nu_\infty}$.
  Heuristicky $b\sim J/\sigma^2 \Rightarrow \Delta\propto\sigma\sqrt{Q/J}$.
- Řády: tick ~0,05 %, $u^*\sim2\,\%$; viditelná kniha ~$10^{-5}$ tržní kapitalizace vs. denní obrat ~$10^{-3}$ →
  **viditelná kniha je zlomek skutečné likvidity**. Životnost latentních příkazů pomalých hráčů „pár dní“.
- Simulace: po dokončení metapříkazu cena relaxuje na ~0,75 maximálního dopadu (pro $\gamma=0{,}5$); průměrná cena
  provedení ≈ $\Delta_T/(1+\delta)$.
- **Omezení (autoři):** jednotkové objemy, Poisson; naivní odhad z „křivky nabídky“ podhodnocuje dopad ~2×;
  efektivní $\delta$ závisí na délce provedení vůči životnosti latentních příkazů.

---

## 5. Spread a volatilita jsou svázané (Wyart a kol. 2008)
**Problém:** proč je spread u některých titulů široký a jinde úzký? Je to konkurence, nebo nutnost?

**Odvození (break-even market makera):** zisk tvůrce trhu na obchod
$g_L=\frac{\langle vS\rangle}{2\langle v\rangle}-\hat\lambda\frac{\langle vR_1(v)\rangle_v}{\langle v\rangle}$
(polovina spreadu mínus nepříznivý pohyb po plnění; $\hat\lambda$ zesílení dopadu v čase).
Konkurence tlačí $g_L\to0$. S empirickými vztahy
$\sigma_1^2=a\bar R_1^2+\Sigma^2$ ($a\approx10{,}9$, $\Sigma^2\approx0$, R² 0,96),
$\langle vS\rangle=b\langle v\rangle\langle S\rangle$ ($b\approx1{,}02$),
$\langle vR_1\rangle=b'\langle v\rangle\bar R_1$ ($b'\approx1{,}80$) vychází
$$\boxed{\ \langle S\rangle=c\,\sigma_1,\qquad c=\frac{2\hat\lambda\,b'}{\sqrt a\,b}\ }$$
- $\sigma_1$ = volatilita **na obchod** (ne za čas!), $\langle S\rangle$ průměrný spread.
- Empirie: Paříž (68 akcií 2002) $c\approx1{,}58$ (R² 0,96); France Telecom 1,69; Hang Seng futures 1,53;
  indexové futures 1,17; NYSE (155 akcií 2005) 1,32. **Celkově $c\approx1{,}2$–$1{,}6$.**
- Protože $\sigma=\sigma_1\sqrt{\nu}$ ($\nu$ = počet obchodů za čas), vztah **neplatí** pro volatilitu za čas.
- Pozn.: text uvádí „$b'\approx0{,}53$“, ale s vlastním $c\approx1{,}53$ sedí jen $b'=1{,}80$ → překlep ve studii.
- **Omezení:** velkotickové akcie (fronty ~100× větší než obchod) mez porušují; univerzalita $b,b'$ je předpoklad;
  NYSE intercept $2\phi\approx1{,}3$ bp = zpracovací náklady.
- **Výklad:** spread je cena za adverse selection. Kdo kotuje, je fakticky krátký volatilitu (souvisí s v7 zásadou 12).

---

## 6. Syntéza (co si z kapitoly pamatovat)
1. LOB = fronty s prioritou. Většina příkazů se zruší; viditelná kniha je malý vzorek latentní likvidity.
2. Tok příkazů má **dlouhou paměť** ($\gamma\approx0{,}5$) kvůli rozsekávání metapříkazů s Paretovými velikostmi.
3. Cena je přesto téměř martingal, protože **dopad je přechodný** a likviditu dodávající strana ho „vyrovnává“
   (efektivita jen v prvním řádu).
4. Dopad: jednotlivý příkaz ~$v^{0,3}$ (selektivní chování), metapříkaz ~$\sigma\sqrt{Q/V}$ (latentní kniha, kritická likvidita).
5. Spread ≈ (1,2–1,6) × volatilita na obchod: spread není volný parametr, je to pojistka proti adverse selection.
6. Modely nulové inteligence (Cont–Stoikov–Talreja) umí krátkodobé pravděpodobnosti ze stavu front, ale ignorují paměť a strategii.

## 7. Implikace pro náš projekt (jen poznámka, nic netestujeme)
- Naše objemy na BTC perp jsou ~$10^{-6}$ denního objemu → odmocninový dopad zanedbatelný. Náklad = spread + poplatek + skluz ve stresu.
- Imbalance (tabulka CST) dává pravděpodobnost jen pro **další tick** – souhlasí s naším zjištěním (signál žije sekundy).
- Wyart: v klidném trhu je spread malý, ve stresu roste s volatilitou na obchod → stres test skluzu (v7 zásada 12) je teoreticky podložený.

## 8. Prostudované zdroje
| Zdroj | Odkaz | Hloubka čtení |
|---|---|---|
| Gould, Porter, Williams, McDonald, Fenn, Howison (2013) *Limit order books*, Quantitative Finance | https://arxiv.org/abs/1012.0349 | ~1/3 doslova (definice, priority), zbytek výtah → čísla stylizovaných faktů ověřit |
| Bouchaud, Farmer, Lillo (2009) *How markets slowly digest changes in supply and demand*, Handbook of Financial Markets | https://arxiv.org/abs/0809.0822 | doslova do sekce 6.4.1 (~70 %); Glosten–Milgrom, Roll, propagátor nečteny |
| Wyart, Bouchaud, Kockelkoren, Potters, Vettorazzo (2008) *Relation between bid-ask spread, impact and volatility in order-driven markets*, Quantitative Finance 8(1) | https://arxiv.org/abs/physics/0603084 | celé doslova |
| Cont, Stoikov, Talreja (2010) *A stochastic model for order book dynamics*, Operations Research 58(3):549–563 | https://ideas.repec.org/a/inm/oropre/v58y2010i3p549-563.html | celé doslova (volná kopie scispace) |
| Tóth, Lemperière, Deremble, de Lataillade, Kockelkoren, Bouchaud (2011) *Anomalous price impact and the critical nature of liquidity*, Physical Review X 1, 021006 | https://arxiv.org/abs/1105.1694 | ~70 % doslova |
| Dříve: Cont, Kukanov, Stoikov (2014) OFI | `../karticky/cont-2014.md` | celé (dřívější cyklus) |

## 9. Otevřené otázky → další cyklus
1. **Kap. 02:** Bouchaud, Gefen, Potters, Wyart (2004) *Fluctuations and response in financial markets* – přesný
   propagátor, odvození $\beta=(1-\gamma)/2$; Lillo–Farmer (2004) *The long memory of the efficient market*;
   Taranto a kol. (2018) *Linear models for the impact of order flow on prices* (TIM vs HDIM).
2. **Kap. 03:** Kyle 1985 a Glosten–Milgrom 1985 doslova (volné kopie nebo skripta), PIN (Easley–O'Hara) a VPIN, kritika VPIN (Andersen–Bondarenko).
3. Je odmocninový zákon platný i na kryptu? Hledat empirii BTC/ETH (metapříkazy, likvidace).
4. Huang–Lehalle–Rosenbaum (2015) *Queue-reactive model* – intenzity závislé na stavu fronty (oprava hlavního omezení CST).
5. Velký vs. malý tick: jak tick mění dynamiku (Dayri–Rosenbaum, „uncertainty zones“).
6. Doplnit volně dostupnou učebnici: Bouchaud, Bonart, Donier, Gould (2018) *Trades, Quotes and Prices* (ověřit legální volnou verzi) a Cartea–Jaimungal–Penalva (ověřit dostupnost).

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/Gamma a dealeři|Gamma a dealeři]] · [[Mapa/Pojmy/Volatilita|Volatilita]] · [[Mapa/Pojmy/Kniha příkazů|Kniha příkazů]]
- **Vedlejší kapitoly:** [[knihovna/kvant/02-propagator-pamet|02 Propagátor, dlouhá paměť toku příkazů a efektivita trhu]] · [[knihovna/kvant/README|Kvantová znalostní báze („mozek“ – mikrostruktura, HFT,…]]
- **Zmiňuje:** [[knihovna/karticky/cont-2014|Cont, Kukanov, Stoikov (2014) – The Price Impact of Order Book Events]]
- **Zmiňuje ji:** [[knihovna/kvant/09-statistika-preuceni|09 Statistika backtestů a přeučení]] · [[knihovna/kvant/19-ml-lob-validace|19 Strojové učení na limitní knize: co z publikovaných čísel platí]] · [[knihovna/kvant/README|Kvantová znalostní báze („mozek“ – mikrostruktura, HFT,…]]
<!-- /souvisi -->
