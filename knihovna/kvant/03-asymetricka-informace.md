---
kapitola: 03
tema: Asymetrická informace a adverse selection (Kyle, Glosten–Milgrom, PIN, VPIN)
cyklus: 2
datum: 2026-12-17
overeno: cyklus 4 (2026-12-17)
navazuje_na: 01 anatomie LOB (priorita fronty, adverse selection u limitních příkazů)
dalsi: toxicita toku v krypto perpetuálech, vliv funding/likvidací
---

# 03 Asymetrická informace a adverse selection

**Poznámka k metodě čtení.** Zdroje byly čteny přes nástroj WebFetch, který vrací *sumarizaci* stránky malým modelem, ne
doslovný text. Rovnice níže jsou proto buď (a) přepsané ze sumarizace a v ní vyznačené jako „přesné“, nebo (b) moje vlastní
odvození, které je tak označeno. Původní články Kyle (1985) a Glosten–Milgrom (1985) jsou placené; čteno z volných
skript/slidů a z OCR kopie GM. Co je jen z paměti, je označeno **[Z PAMĚTI – ověřit]**.

## 0. Jaký problém řešíme
Když na trhu existují obchodníci, kteří vědí víc než market maker (MM), musí MM z toku příkazů **odhadovat hodnotu aktiva**
a tím se cena posouvá. Otázky kapitoly:
1. Kolik informace se při obchodu přenese do ceny a jak velký je dopad (Kyleovo $\lambda$)?
2. Proč vzniká spread i bez nákladů na transakci a bez averze k riziku (Glosten–Milgrom)?
3. Dá se z pozorovaného toku odhadnout podíl informovaných obchodů (PIN) a z toho „toxicita“ (VPIN)?
4. Je VPIN spolehlivý ukazatel, nebo jen zakódovaná volatilita/objem (Andersen–Bondarenko)?

Vazba na kap. 01: adverse selection je důvod, proč má pozice ve frontě cenu a proč MM rozšiřují spread, když roste podíl
informovaného toku.

---

## 1. Kyle (1985): jedna aukce

**Problém:** jeden informovaný obchodník zná budoucí hodnotu $v$, obchoduje spolu s šumovými obchodníky; MM vidí jen součet
a nastaví cenu tak, aby měl nulový očekávaný zisk.

**Zdroje čtení:** Brunnermeier, slidy Princeton (2007), Duke Module1_5 (2025), Liu (2025, poznámky ke Kyleovi) a preprint
arXiv 1809.03885 (Çetin 2018, sekce 1, rov. 1.1–1.3; PDF doslovně, cyklus 4). Všechny sumarizace se shodují.

**Proměnné.**
- $v\sim N(p_0,\Sigma_0)$ hodnota aktiva (velikost informační výhody = $\Sigma_0$),
- $u\sim N(0,\sigma_u^2)$ poptávka šumových obchodníků, nezávislá na $v$,
- $x$ poptávka informovaného, $y=x+u$ agregovaný tok, který vidí MM,
- cenové pravidlo $p=p_0+\lambda y$, strategie $x=\beta(v-p_0)$.

**Podmínky rovnováhy.**
1. Informovaný maximalizuje $E[(v-p)x\mid v]=(v-p_0)x-\lambda x^2$ (šum $u$ má střední hodnotu 0, takže $E[p\,x]$ obsahuje $\lambda x^2$).
   Podmínka prvního řádu: $x=\dfrac{v-p_0}{2\lambda}$, tedy $\beta=\dfrac{1}{2\lambda}$.
2. MM: $p=E[v\mid y]$. Při normálním rozdělení je to lineární projekce, takže
$$\lambda=\frac{\mathrm{Cov}(v,y)}{\mathrm{Var}(y)}=\frac{\beta\Sigma_0}{\beta^2\Sigma_0+\sigma_u^2}.$$

**Řešení.** Dosazením $\beta=1/(2\lambda)$ do podmínky MM (moje algebra, výsledek odpovídá všem čtyřem zdrojům):
$$\lambda=\tfrac12\sqrt{\Sigma_0/\sigma_u^2}=\frac{\sigma_v}{2\sigma_u},\qquad \beta=\sqrt{\sigma_u^2/\Sigma_0}=\frac{\sigma_u}{\sigma_v},$$
kde $\sigma_v^2\equiv\Sigma_0$. **Ověřeno:** $\lambda=\sigma_v/(2\sigma_u)$ potvrzují Liu (rce 16), Brunnermeier, Duke (zdroje 403, NEOVĚŘITELNÉ v cyklu 4) a
[OPRAVENO cyklus 4: bylo „arXiv 2307.09392 (rce 1.2 a text)“; rov. 1.2 a text λ = σ/(2σ_ν) jsou v Çetin 2018, arXiv 1809.03885, sekce 1; Çetin–Larsen 2307.09392 tuto rovnici nemá, jen pevný bod (3.7) $T(\beta)=(\beta^2\Sigma_0\Delta+\sigma_u^2)/(2\Delta\beta\Sigma_0)$, z něhož pro $\Delta=1$ vychází stejné $\beta$ a $\lambda$]. Vlastní symbolický výpočet cyklus 4: $\lambda=\sqrt{\Sigma_0}/(2\sigma_u)$, $\beta=\sigma_u/\sqrt{\Sigma_0}$, $\Sigma_1=\Sigma_0/2$ – OK.

**Cenová informativnost.** Posteriorní rozptyl $\mathrm{Var}(v\mid y)=\Sigma_0-\beta\lambda\Sigma_0$; protože $\beta\lambda=\tfrac12$,
$$\Sigma_1=\tfrac12\Sigma_0.$$
Polovina informace se do ceny dostane **bez ohledu na $\sigma_u$** (Duke, Liu rce 18). Více šumu tedy neskrývá víc: insider
obchoduje agresivněji ($\beta\propto\sigma_u$), cena je pak stejně informativní, jen hlubší trh ($1/\lambda\propto\sigma_u$).

**Zisky (část z vlastního odvození).**
- Očekávaný zisk insidera: $\tfrac12\beta\Sigma_0=\tfrac12\sigma_u\sqrt{\Sigma_0}$ (Duke; Çetin 2018, arXiv 1809.03885, rov. 1.3: $\beta\sigma^2/2=\sigma\sigma_\nu/2$ — stejné) [OPRAVENO cyklus 4: bylo přisouzeno arXiv 2307.09392].
- Očekávaná ztráta šumových obchodníků: $E[u\,(p-v)\ldots]$ vychází jako $\lambda\sigma_u^2=\tfrac12\sigma_u\sqrt{\Sigma_0}$ **(vlastní výpočet, v čteném textu není; symbolicky potvrzeno cyklus 4: $\lambda\sigma_u^2=\tfrac12\sigma_u\sqrt{\Sigma_0}$)**.
  Zisk insidera = ztráta šumu, MM má nulový zisk: hra s nulovým součtem. To je nákladový obraz adverse selection.

**Interpretace.** $1/\lambda$ = hloubka trhu; roste s množstvím šumového toku a klesá s informační asymetrií.
$\lambda$ je tedy teoretický základ „Kyleova lambda“ regresí $\Delta p=\lambda\,\text{OF}+\varepsilon$ (kap. 02).

**Předpoklady / reálná omezení:** normalita, jeden informovaný, risk-neutral MM s nulovým ziskem, tržní příkazy vyhodnocené
v jedné dávce (žádný LOB, žádná priorita fronty, žádná latence), šum nezávislý na $v$, $\lambda$ konstantní (nevysvětluje
intradenní změnu hloubky). Reálný $\lambda$ je empiricky velmi proměnlivý a závisí na režimu; **v čtených zdrojích není žádné
empirické číslo**.

---

## 2. Kyle (1985): více aukcí a spojitý čas

**Diskrétní $N$ aukcí (Çetin–Larsen, arXiv 2307.09392, Věta 2.1 = Kyle, rov. 2.4 [OVĚŘENO cyklus 4: PDF doslovně, všechny čtyři vzorce včetně $\lambda_n\alpha_n<1$ a $\alpha_N=0$]; Brunnermeier).** Interval $\Delta$, $\alpha_N=0$:
$$\lambda_n=\frac{\beta_n\Sigma_{n-1}}{\beta_n^2\Sigma_{n-1}\Delta+\sigma_u^2},\quad
\Sigma_n=\frac{\Sigma_{n-1}\sigma_u^2}{\beta_n^2\Sigma_{n-1}\Delta+\sigma_u^2},$$
$$\alpha_{n-1}=\frac{1}{4\lambda_n(1-\alpha_n\lambda_n)},\quad
\beta_n=\frac{1-2\alpha_n\lambda_n}{2\Delta\lambda_n(1-\alpha_n\lambda_n)},$$
s podmínkou druhého řádu $\lambda_n\alpha_n<1$ a cenou $\Delta p_n=\lambda_n(\Delta u_n+\Delta x_n)$. Pro $N=1$ ($\alpha_1=0$) dostaneme
$\beta_1=1/(2\Delta\lambda_1)$, tj. výsledek z kap. 1. Také platí $\lambda_n=\beta_n\Sigma_n/\sigma_u^2$ ([OVĚŘENO cyklus 4: Çetin–Larsen, důkaz B.1: „Eq. (3.18) in Kyle (1985)“, $\hat\lambda_n=\hat\beta_n\hat\Sigma_n/\sigma_u^2$; numericky potvrzeno i pro $N=2$).
Intuice: insider se „brzdí", protože jeho dnešní obchod posouvá cenu i pro všechny budoucí aukce (Brunnermeier).

**Spojitý čas (čteno v Back-formulaci, ne v původním Kyleově textu).** Zdroj: Khedher a kol., skripta winterschool UvA
(StocLiq20), sekce 3.1, případ konstantní volatility šumu. Toky: $dY_t=\theta_t\,dt+\sigma\,dZ_t$, $P_t=E[v\mid\mathcal F^Y_t]$,
$\theta_t=\beta_t(v-P_t)$.
- $dP_t=\lambda\,dY_t$, **$\lambda=\sqrt{\Sigma_0/\tau_T}$**, $\tau_T=\sigma^2T$, tedy $\lambda=\sigma_v/\sigma$ s $\sigma_v^2=\Sigma_0/T$.
- Posteriorní rozptyl: $d\Sigma_t=-\lambda^2\sigma^2dt$, tedy $\Sigma_t=\Sigma_0\,(T-t)/T$ (lineární pokles).
- Insider: $\theta^*_t=\dfrac{\sigma^2}{\lambda\,\int_t^T\sigma^2du}\,(v-P_t)=\dfrac{v-P_t}{\lambda\,(T-t)}$.
- Cena $dP_t=\dfrac{v-P_t}{T-t}\,dt+\lambda\sigma\,dZ_t$ — **Brownovo most**; $P_t\to v$ v $L^2$ (Věta 1 ve zdroji).
- Očekávaný zisk insidera $\Sigma_0/\lambda=\sqrt{\Sigma_0\tau_T}$.

**Odvození lineárního poklesu $\Sigma_t$** (moje, z rce $d\Sigma=-\lambda^2\sigma^2dt$ a konstantního $\lambda$):
$\Sigma_t=\Sigma_0-\lambda^2\sigma^2t=\Sigma_0-\Sigma_0 t/T$. Požadavek $\Sigma_T=0$ přesně určuje $\lambda$.

**Rozdíl oproti jedné aukci.** S $T=1$, $\sigma=\sigma_u$ je spojitý $\lambda=\sqrt{\Sigma_0}/\sigma_u$, tj. **dvakrát větší** než
$\tfrac12\sqrt{\Sigma_0}/\sigma_u$ v jedné aukci; zisk insidera $\sqrt{\Sigma_0}\sigma_u$ je **dvojnásobný** (z uvedených vzorců; moje
srovnání). Jedna aukce prozradí 1/2 informace, spojitý čas všechnu do konce $T$. Přesné znění Kyleových vět a čísel
rovnic v původním článku **NEOVĚŘITELNÉ cyklus 4 (článek placený, volná kopie nedostupná)**; Kyle (1985) Econometrica 53, 1315–1335 [OVĚŘENO cyklus 4: bibliografie Çetin 2018 [21] a Çetin–Larsen; číslo sešitu (6) neověřeno]. Spojitý čas: vzorce λ, Σ_t, θ*, Brownův most a zisk Σ0/λ jsou vlastním výpočtem konzistentní (cyklus 4: $\int_0^T \Sigma_t/(\lambda(T-t))dt=\Sigma_0/\lambda$), ale zdroj Khedher a kol. nebylo možné stáhnout (403).

**Omezení:** $\lambda$ konstantní v čase (jen kvůli konstantnímu $\sigma$; Khedher a kol. ukazují jiné chování při stochastické $\sigma_t$),
insider ví, že cena je lineární; v realitě více insiderů (Holden–Subrahmanyam 1992, J. Finance 47, 247–270 [OVĚŘENO cyklus 4: Çetin 2018, ref. [19], text: „allow multiplicity of insiders having the same information“]), přeměnu informace urychluje konkurence.

**Stabilita.** Çetin a Larsen (arXiv 2307.09392) ukazují, že Kyleova rovnováha je lokálně stabilní (při iterativním
učení insidera i MM) jen pro $N\in\{1,2\}$ a pro $N\ge3$ není stabilní (Věty 4.1, 5.5; abstrakt; [OVĚŘENO cyklus 4: PDF doslovně, Tab. 1: N=1 superatraktivní, N=2 atraktivní, N≥3 odpuzující]; vlastní numerika: koeficient $\hat\beta_3=1{,}36512$ pro $N=3$ souhlasí s PDF). Praktický význam: rovnováha je
referenční benchmark, ne popis učení reálných účastníků.

---

## 3. Glosten–Milgrom (1985): kotace jako podmíněné očekávání

**Problém:** vysvětlit spread **jen z adverse selection**, bez nákladů na transakci, rizika zásob a monopolu MM.

**Zdroj čtení:** OCR kopie článku (edegan.com, sumarizace WebFetch; symboly částečně znehodnocené), plus poznámky Liu.
Rovnice (3), (8)–(11), Prop. 1–4 níže jsou podle čtení; dosazení do příkladu je moje.

**Pravidla.** Soutěživí risk-neutral MM, jedno aktivum s hodnotou $V$, obchodníci přicházejí sekvenčně a obchodují jednu jednotku.
Část $\gamma$ je informovaná (znají $V$), zbytek likviditní obchodníci. (Článek značí podíl insiderů $\alpha$; zde $\gamma$, aby se
nepletlo s PIN.) MM nastaví ceny tak, aby měli **nulový očekávaný zisk z každého obchodu**:
$$A_t=E[V\mid \text{info}_t,\ \text{příchod nákupu}],\qquad B_t=E[V\mid \text{info}_t,\ \text{příchod prodeje}]\quad(\text{rce 3}).$$
Prop. 1 (čtená): $B_t\le E[V\mid\text{info}_t]\le A_t$, striktně pokud existuje adverse selection. Spread není poplatek, ale
informační důsledek toho, že nákup je signál dobré zprávy.

**Odvození v nejjednodušším případě (moje).** $V\in\{V_L,V_H\}$, $P(V_H)=\pi$. Likviditní obchodník nakupuje/prodává
s pravděpodobností $\tfrac12$ (odpovídá „neelastické" variantě v článku). Pak
$P(\text{buy}\mid V_H)=\gamma+\tfrac{1-\gamma}{2}=\tfrac{1+\gamma}{2}$, $P(\text{buy}\mid V_L)=\tfrac{1-\gamma}{2}$, a Bayes dává
$$\frac{\pi_+}{1-\pi_+}=\frac{\pi}{1-\pi}\cdot\frac{1+\gamma}{1-\gamma}\ \ (\text{po nákupu}),\qquad
\frac{\pi_-}{1-\pi_-}=\frac{\pi}{1-\pi}\cdot\frac{1-\gamma}{1+\gamma}\ \ (\text{po prodeji}).$$
$$A=V_L+(V_H-V_L)\pi_+,\quad B=V_L+(V_H-V_L)\pi_-.$$
Pro $\pi=\tfrac12$: $\pi_\pm=\tfrac{1\pm\gamma}{2}$, takže **spread $A-B=\gamma\,(V_H-V_L)$**. Číselně $V_L=1$, $V_H=11$,
$\gamma=0{,}2$: $A=7$, $B=5$, spread 2 (ilustrace, ne výsledek z článku; hodnoty 1/11 jsou z jeho příkladu).
Po každém obchodu se $\pi$ aktualizuje a kotace se posouvají: **posteriory tvoří Markovovu martingalu**, ceny transakcí také
(Prop. 2 podle čtení). Nákup po nákupu posouvá obě kotace nahoru → **cena nese informaci o toku**, což je základ pro price impact.

**Další výsledky (čtené, nízká jistota u přesného znění).**
- Prop. 2: sekvence cen transakcí je martingal, první diference nejsou autokorelované při čisté adverse selection.
- S transakčním nákladem $c$ vzniká záporná autokorelace $R=-\beta/(\delta+\beta^2)$ (rce 6, význam $\beta,\delta$ nejasný z OCR) a míří k nule, když roste podíl adverse selection ve spreadu. **Praktický závěr:** velikost záporné autokorelace v cenách odlišuje náklady od adverse selection.
- Elastický případ: kvadratické rovnice (rce 9, 11); při $\gamma=0{,}3$ ve zvoleném příkladu nemá ask řešení (záporný diskriminant) — trh se pro nákup „zhroutí"; bid existuje. Ukazuje, že spread může explodovat nebo trh zmizet při velké asymetrii (srov. $\varepsilon=0$ v PIN).
- Prop. 4: při vyrovnaném toku se beliefs MM a obchodníka sbližují.

**Rozdíl vůči Kyle:** GM je sekvenční, vstupují jednotliví obchodníci s diskrétním rozhodnutím; MM kotuje bid/ask s pevnou velikostí;
Kyle je dávková, velikost je spojitá a cena lineární. GM vysvětluje **spread**, Kyle **hloubku**.

**Omezení:** jedna jednotka na obchod, soutěžící MM bez inventářového rizika, žádné cancel/latence, informovaný obchodník
nemění velikost; empirická kalibrace v čtených zdrojích chybí.

---

## 4. PIN (Easley–Kiefer–O'Hara–Paperman 1996)

**Problém:** z denních počtů nákupů/prodejů odhadnout (a) pravděpodobnost informační události a (b) podíl informovaných obchodů.

**Zdroje čtení:** EKOP (1996, J. Finance 51(4):1405–1436) **sám nečten** (jen metadata). Struktura a PIN: Easley–López de Prado–O'Hara
(2012, working-paper kopie Stern, sekce 1, rce 6; sumarizace). Věrohodnostní funkce: z OCR kopie Easley–Hvidkjaer–O'Hara (název „Is information risk a determinant of asset returns?“; rok neověřen) přes SciSpace,
**rekonstruovaná z poškozeného textu** — **NEOVĚŘITELNÉ cyklus 4 (SciSpace a Stern PDF nedostupné, 403)**; tvar je konzistentní se stromem popsaným výše (vlastní kontrola: součet pravděpodobností = 1, PIN = $\alpha\mu/(\alpha\mu+\varepsilon_b+\varepsilon_s)$).

**Strom.** Informační událost nastane s pravděpodobností $\alpha$; je-li, špatná zpráva $\delta$, dobrá $1-\delta$.
Informovaní přicházejí s intenzitou $\mu$ (kupují po dobré, prodávají po špatné zprávě). Neinformovaní přicházejí denně s intenzitou
$\varepsilon_b$ (nákup) a $\varepsilon_s$ (prodej); v ELO se klade $\varepsilon_b=\varepsilon_s=\varepsilon$.

**Věrohodnostní funkce pro den s $B$ nákupy, $S$ prodeji** $\theta=(\alpha,\delta,\mu,\varepsilon_b,\varepsilon_s)$:
$$L(\theta\mid B,S)=(1-\alpha)\,\mathcal P(B;\varepsilon_b)\,\mathcal P(S;\varepsilon_s)
+\alpha\delta\,\mathcal P(B;\varepsilon_b)\,\mathcal P(S;\mu+\varepsilon_s)
+\alpha(1-\delta)\,\mathcal P(B;\mu+\varepsilon_b)\,\mathcal P(S;\varepsilon_s),$$
kde $\mathcal P(k;r)=r^ke^{-r}/k!$. Přes $I$ dní nezávislé: $L(\theta\mid M)=\prod_{i=1}^{I}L(\theta\mid B_i,S_i)$ (rce 4 ve zdroji).
Maximalizuje se numericky.

**PIN.** (ELO rce 6, ověřeno) pro symetrický případ
$$\mathrm{PIN}=\frac{\alpha\mu}{\alpha\mu+2\varepsilon},$$
obecně $\alpha\mu/(\alpha\mu+\varepsilon_b+\varepsilon_s)$ (podle EKOP/SciSpace kopie, rekonstrukce). Čitatel = očekávaná intenzita informovaného toku,
jmenovatel = celková intenzita příkazů.

**Spojení se spreadem.** ELO uvádějí kotace (rce 2–5): bid = očekávaná hodnota podmíněná prodejem s korekcí o pravděpodobnost špatné zprávy, ask zrcadlově,
spread = součet obou korekcí; $\mu=0$ ⇒ bid = ask = prior; $\varepsilon=0$ ⇒ kotace v extrémech, trh se zavře. Zjednodušené odvození (moje, $\delta=\tfrac12$,
hodnoty $V_H,V_L,\bar V=(V_H+V_L)/2$, první obchod dne):
$P(G\mid\text{buy})=\alpha\frac{\mu+\varepsilon}{\alpha\mu+2\varepsilon}$, $P(B\mid\text{buy})=\alpha\frac{\varepsilon}{\alpha\mu+2\varepsilon}$, odtud
$$A-\bar V=\tfrac{V_H-V_L}{2}\cdot\frac{\alpha\mu}{\alpha\mu+2\varepsilon},\qquad \text{spread}\ (\text{první obchod})=(V_H-V_L)\frac{\alpha\mu}{\alpha\mu+2\varepsilon}=(V_H-V_L)\cdot\mathrm{PIN}.$$
[OPRAVENO cyklus 4: bylo jmenovatel $\mu+2\varepsilon$ (chyba v mém odvození: nepočítal jsem, že informovaný přichází jen s pravděpodobností $\alpha/2$ na každou stranu; ověřeno symbolicky, pravděpodobnosti dávají součet 1). Správně: spread prvního obchodu dne je přesně $(V_H-V_L)\cdot$PIN (symetrický případ $\delta=\tfrac12$, $\varepsilon_b=\varepsilon_s$), tedy PIN je s tímto spreadem přímo úměrný.] Spread je rostoucí v $\alpha\mu$ a klesající v $\varepsilon$.

**Omezení (ELO sekce 1–2).** Odhad MLE směsi Poissonů je v aktivním trhu těžký (numerické přetečení, trh s tisíci obchody denně,
objemy přicházejí ve shlucích po zprávě). Odhad vyžaduje klasifikaci obchodů (Lee–Ready) a **předpokládá nezávislé dny, jednu informační událost za den,
konstantní $\mu$, $\varepsilon$**. Žádné čtené empirické číslo PIN pro krypto.

---

## 5. VPIN (Easley, López de Prado, O'Hara 2012, RFS 25(5):1457–1493)

**Zdroj čtení:** pracovní verze „Flow toxicity…" z NYU Stern (con_035928.pdf), sekce 1–2 a empirika, do cca 100 000 znaků ze 106 618 (sumarizace);
RFS verze nečtena.

**Problém:** PIN je nepoužitelný na HF datech; potřebujeme odhad toxicity bez MLE v „objemovém čase".

**Konstrukce.**
1. **Objemové koše.** Obchody se řadí do košů (buckets) stejného objemu $V$; ELO volí $V=\tfrac1{50}$ průměrného denního objemu.
   Každý koš = jedno informační období → vzorkování v objemovém, ne hodinovém čase.
2. **Bulk volume classification (BVC).** V koši $\tau$ s minutovými svíčkami $i$, $Z$ = CDF $N(0,1)$, $\sigma_{\Delta P}$ směrodatná odchylka změn ceny (rce 7):
$$V^B_\tau=\sum_i V_i\,Z\!\left(\frac{P_i-P_{i-1}}{\sigma_{\Delta P}}\right),\qquad V^S_\tau=V-V^B_\tau.$$
   Vrací **zlomkové objemy**, ne označené obchody (na rozdíl od Lee–Ready).
3. **VPIN** (rce 9), $n=50$ košů, klouzavě (zahodit nejstarší, přidat nový):
$$\mathrm{VPIN}=\frac{\sum_{\tau=1}^{n}|V^S_\tau-V^B_\tau|}{nV}\ \approx\ \frac{\alpha\mu}{\alpha\mu+2\varepsilon}.$$
4. **CDF(VPIN):** empirické CDF přes vzorek; práh $CDF>0{,}9$ = „toxický" (relativní, ne absolutní hladina).

**Proč aproximace PIN.** Moje algebra z textu: očekávaný počet obchodů v koši je $\alpha\mu+2\varepsilon$ a očekávaná absolutní nerovnováha $\approx\alpha\mu$
(ELO připisují Easley–Engle–O'Hara–Wu 2008; čten jen přes sumarizaci, symboly zdroje garbled). Podíl je $\alpha\mu/(\alpha\mu+2\varepsilon)$ = PIN.
Aproximace platí, když je klasifikace přesná a $|V^S-V^B|$ je nevychýlená; $E|X|\ge|E X|$ — absolutní hodnota je při šumu **kladně vychýlená**
(moje poznámka: BVC chyba zvedá VPIN i bez informovaných).

**Empirie (čtená, ELO).**
- E-mini S&P 500 (2008–2011): průměr VPIN 0,2251, směr. odchylka 0,0576 (Tab. 2).
- Flash crash 6. 5. 2010: $CDF(\mathrm{VPIN})>0{,}9$ nejméně 2 hodiny před pádem a zůstalo vysoké.
- Korelace $\log$VPIN s absolutním výnosem v příštím koši $\rho=0{,}400$ pro (50, 250), $N=44\,537$.
- 51,84 % vstupů do horního 5%-kvantilu následovalo absolutní výnos >0,75 % při (50, 250); 78,57 % při (10, 350).
- WTI: CDF(VPIN) přes 0,9 v 9:53 dne 5. 5. 2011; WTI ztratila >8 %.
- VPIN je silně autokorelovaný (AR(1) ≈ 0,996).

**Omezení uvedená autory.** BVC klasifikuje objem špatně; výsledky závisí na parametrech; VPIN **není směrový**
(„indicates toxicity-induced volatility", pozn. 20); ne každá volatilita je toxická (zemní plyn 8. 6. 2011 při nízkém VPIN);
teorie nezahrnuje více HF market makerů. **Střet zájmů:** VPIN je ochranná známka Tudor Investment Corp., autoři mají patentovou přihlášku a finanční zájem (pozn. na 1. straně).

---

## 6. Kritika: Andersen & Bondarenko (2014, J. Financial Markets 17:1–46)

**Zdroj čtení:** CREATES WP 2011-50 (revize květen 2013), prvních ~100 000 ze 120 000 znaků; **nečtena** sekce 7.2 a závěr (sek. 8).

**Data:** E-mini S&P 500, CME Globex, leden 2008–červenec 2010 (CME DataMine), průměrný denní objem 42 320 kontraktů, koš $V=40\,000$ (~1/50), $L=50$ košů,
časové svíčky 60 s (sek. 2–4).

**Hlavní tvrzení (s čísly ze zdroje).**
- **Flash crash.** TR-VPIN (tick rule) vzrostl z <0,40 na ~0,53 před 13:30 (začátek pádu), ale **nebyl na historickém maximu**; maxima dosáhl až po pádu.
  Úroveň 0,53 překročil dříve v 26 dnech (4,3 %); BV-VPIN překročil úroveň z 13:30 v 49 dnech (8,1 %). Pozn. 5: tvrzení ELO, že VPIN vrcholil do 14:30, je „misguided".
- **Citlivost na start koše.** 400 různých počátečních bodů: pásmo TR-VPIN v průměru ~10 % šířky, až ~20 % mediánu; předkrachové hodnoty 0,52–0,56 (sek. 7.1).
- **Vztah k objemu a volatilitě.** Korelace TR-VPIN (δ=60 s) s objemem 0,62 a s VIX 0,24 (Tab. 2, uspořádání sloupců nejasné z textu). Tab. 4: adj. $R^2$ TR-VPIN
  pro předpověď absolutních výnosů ≈ 2 % (1 perioda) a 8 % (50 period); samotné VIX 21,5 % a 79 %. Po kontrole objemu je TR-VPIN „if anything, negatively related" k budoucí volatilitě (Nález 9; koef. −0,01 v reg. 6).
- **Klasifikace.** TR-VPIN silně koreluje s benchmarky „neinformovaných" (U1/U2-VPIN) → klasifikační pravidlo téměř nerozhoduje o časové variabilitě (Nález 5).
- **BV-VPIN (sek. 6, Tab. 5–6).** Korelace s VIX 0,56 (vs. 0,24 u TR); $R^2$ 11,09 % (1 per.) a 39,26 % (50 per.). ELO to čtou jako unikátní toxickou informaci;
  AB říkají, že je to **volatilita zabudovaná do konstrukce** (BVC používá velikost $|\Delta P|/\sigma$).
- **CDF transformace** zeslabuje extrémy; $R^2$ klesá „marginally, but uniformly" (sek. 6.2).

**Omezení vlastní studie:** 2,5 roku, jediný flash crash, Gaussovo BVC, citlivost na start koše. Závěr: použití jakéhokoli ukazatele toxicity má záviset na jeho výkonu oproti vhodným benchmarkům.

---

## 7. Krypto: jediný čtený zdroj

**Mavropoulos, Ersan, Demir (2026), J. Risk Financial Manag. 19(1):59** (MDPI, open access; čteno ~100 000 ze 120 000 znaků, přes sumarizaci).
- Data: BTC/USD z Bitstamp, tick-by-tick, 1. 11. 2019–15. 9. 2020 (320 dní), 6 693 051 obchodů (3 205 310 kupních, 3 487 741 prodejních; směr už v datech).
- VPIN podle ELO: minutové svíčky, koš = 1/50 průměrného denního objemu, $n=50$; hlavní nastavení „1-50-50", robustnost 1-50-250 a 1-5-5.
- Průměr denního VPIN 23,7 %. Fáze I covidu (15. 2.–31. 5. 2020) o ~4,2 p.b. (~19 %) vyšší než před covidem, rozsah 14,8–51,4 % (SD 6,6 %) vs. 11,4–33,4 % (SD 5 %). Fáze II se nelišila významně.
- Růst nových případů: koef. 1,047 (adj. $R^2$ 0,134); s kontrolami 0,817. Adj. $R^2$ s kontrolami 0,57–0,60.
- Omezení autorů: jedna burza (Bitstamp), denní agregace, krátký vzorek kolem pandemie; data jen na vyžádání; VPIN je citlivý na implementaci.
- **Omezení pro nás:** studie měří *úroveň* VPIN a vztah k ne-tržní proměnné (covid), **ne** predikci pohybu ceny; hledané studie
  „Bitcoin wild moves: VPIN and price jumps" (Kitvanitphasu a kol.?) **jsem nenašel/nečetl** **[NEOVĚŘITELNÉ cyklus 4: existenci jsem nehledal; nesmí se citovat bez ověření]**.

---

## Nesrovnalosti a chyby ve zdrojích
1. **Faktor 2 mezi jednou aukcí a spojitým časem.** Jedna aukce: $\lambda=\sigma_v/(2\sigma_u)$ (Liu, Duke, Çetin 2018 arXiv 1809.03885 rov. 1.2, Brunnermeier); spojitý čas: $\lambda=\sqrt{\Sigma_0/\tau_T}=\sigma_v/\sigma$ (Khedher a kol., s $\sigma_v^2=\Sigma_0/T$). Při $T=1$ je spojitý $\lambda$ dvojnásobek. Není to chyba, ale hrozí záměna „Kyleova $\lambda$" v literatuře; v každé studii je třeba ověřit, který model se kalibruje.
2. **Značení PIN.** EKOP 1996 má $\varepsilon_b,\varepsilon_s$ (jmenovatel $\alpha\mu+\varepsilon_b+\varepsilon_s$), ELO 2012 symetrické $\varepsilon$ (jmenovatel $\alpha\mu+2\varepsilon$); v GM se $\alpha$ používá pro **podíl informovaných obchodníků**, v EKOP pro **pravděpodobnost informační události** — nepřenášet bez překladu.
3. **VPIN a objem/volatilita.** ELO: VPIN přidává informaci o toxicitě a signalizoval flash crash ≥2 h předem; AB: pre-crash VPIN nebyl rekordní, silně závisí na objemu a start-bucketu, kontrolou objemu nezbývá prediktivní hodnota u TR-VPIN. Spor není vyřešen v čtených textech; nezávislé potvrzení nebylo hledáno.
4. **Klasifikace.** ELO: Lee–Ready dává jiné výsledky než BVC (kvůli misklasifikaci); AB: TR-VPIN je téměř nezávislý na pravidle (Nález 5) a bránit BVC je „disputed" (pozn. 15). Dva autoři se přímo neshodují o tom, které pravidlo je přesnější.
5. **Garbled symboly.** Liu rce 17 (zisk insidera) v extrakci znehodnocena; GM rce 6 ($R=-\beta/(\delta+\beta^2)$) a Prop. 3 z OCR nespolehlivé; EKOP/SciSpace věrohodnostní funkce rekonstruována čtecím modelem. Volba 0,53 a 0,9 jako prahů je v ELO empirická, bez teoretického odvození.
6. **Překlepy.** Liu: „linar", „belif", „specultor", „Excatly" (jen typografie). Duke slidy dávají $\beta=\sqrt{\sigma_u^2/\Sigma_0}$ (správně), v textu Brunnermeiera je $\beta_n\Delta t_n$ vs. $\beta_n\Delta$ — jen značení intervalu.

---

## Syntéza
1. **Kyle:** jedna aukce prozradí přesně polovinu informace, bez ohledu na množství šumu; $\lambda\propto\sigma_v/\sigma_u$ a zisk insidera = ztráta šumového toku. Hloubka je endogenní: víc šumu → hlubší trh.
2. **Spojitý čas:** cena je Brownovo most, $\lambda$ konstantní, $\Sigma_t$ lineárně klesá, informace se vyřeší do $T$; spojitý model je „agresivnější" než jedna aukce (2× $\lambda$).
3. **Glosten–Milgrom:** spread vzniká z Bayesova učení MM z obchodu; v nejjednodušším případě $A-B=\gamma(V_H-V_L)$; ceny transakcí jsou martingal, kotace se posouvají po tocích.
4. **PIN** je parametrický odhad podílu informovaných příkazů ($\alpha\mu/(\alpha\mu+2\varepsilon)$); spread prvního obchodu dne je v symetrickém případě $(V_H-V_L)\cdot$PIN (viz opravené odvození, cyklus 4), a MLE je v HF nepraktické.
5. **VPIN** nahrazuje MLE objemovým časem a BVC; formálně je to průměrná relativní absolutní nerovnováha bucketů, **není směrový**, silně autokorelovaný (0,996), s potenciálním zkreslením z abs. hodnoty a klasifikace.
6. **Kritika AB:** VPIN je citlivý na start koše a klasifikaci, silně koreluje s objemem, a po kontrole objemu nemusí mít přírůstkovou prediktivní sílu; spor s ELO není rozhodnut.
7. **Krypto:** jediná čtená studie (Bitstamp, 2019–2020) ukazuje, že VPIN existuje a mění se se stresem, ne že předpovídá pohyb.

## Implikace pro náš projekt
(Jen poznámky, nic netestováno.) Při obchodování BTC/ETH perp s ~1e-6 denního objemu nejsme v pozici, kde by náš tok posouval Kyleovo $\lambda$;
adverse selection nás ovlivní hlavně přes **kvalitu plnění** (kdo je na druhé straně) a spread v okamžiku vstupu, ne přes dopad. VPIN pro krypto perpy
vyžaduje trade-by-trade data s direction flagem a definici objemu v kontraktech/USD; denní horizont naše rozhodování nezávisí na intradenní toxicitě,
ale denní agregace VPIN může sloužit jako režimový ukazatel (nutno nejdřív ověřit proti benchmarkům podle AB). Před jakýmkoli použitím ověřit Kyleovo $\lambda$
vs. odhad z dat (kap. 02).

## Prostudované zdroje
| Zdroj | URL | Hloubka čtení |
|---|---|---|
| Liu (2025), poznámky ke Kyle (1985), jedna aukce | https://ronming1303.github.io/documents/Kyle_1985_.pdf | celé (sumarizace), rce 1–18; **cyklus 4: NEOVĚŘITELNÉ (host zablokován, 403)** |
| Jiang, Duke Module1_5 (2025), Kyle jedna aukce | https://sites.duke.edu/xjiang/files/2025/06/Module1_5.pdf | sekce Kyle (sumarizace); **cyklus 4: NEOVĚŘITELNÉ (403)** |
| Brunnermeier (2007), slidy Princeton, statický i dynamický Kyle | https://markus.scholar.princeton.edu/document/82 | sekce Kyle (sumarizace); spojitý čas neobsažen; **cyklus 4: NEOVĚŘITELNÉ (403)** |
| Çetin (2018), „Mathematics of market microstructure under asymmetric information“, arXiv 1809.03885 | https://arxiv.org/pdf/1809.03885 | PDF doslovně (cyklus 4): sekce 1 (rov. 1.1–1.3), 2–3 (kontrola); filtrování a můstky nečteny; spojitý Kyle–Back výsledek v dostupném textu nenalezen |
| Çetin, Larsen (2023), arXiv 2307.09392 „Is Kyle's equilibrium model stable?" | https://arxiv.org/pdf/2307.09392 | PDF doslovně (cyklus 4): abstrakt, Tab. 1, rov. 2.1–2.6, Věta 2.1, 3.7–3.8, Věty 4.1, 5.1, 5.5, důkaz B.1 |
| Khedher a kol., skripta UvA (StocLiq20), Kyle se stochastickou volatilitou | https://staff.fnwi.uva.nl/a.khedher/winterschool/12StocLiq20.pdf | sekce 2–3.1 (sumarizace); **cyklus 4: NEOVĚŘITELNÉ (403); vzorce ověřeny vlastním výpočtem** |
| Glosten–Milgrom (1985), JFE 14(1):71–100, OCR kopie | https://www.edegan.com/pdfs/Glosten%20Milgrom%20%281985%29%20-%20Bid%20Ask%20and%20Transaction%20Prices%20in%20a%20Specialist%20Market%20with%20Heterogeneously%20Informed%20Trades.pdf | sekce 2–3, Prop. 1–4 (sumarizace OCR); **cyklus 4: NEOVĚŘITELNÉ (host zablokován, HTTP 403)** |
| Easley, Hvidkjaer, O'Hara (kopie PIN věrohodnosti, SciSpace) | https://scispace.com/pdf/is-information-risk-a-determinant-of-asset-returns-8uthpgb1u0.pdf | rce 3–5 (OCR, rekonstrukce); **cyklus 4: NEOVĚŘITELNÉ (host zablokován, HTTP 403)** |
| Easley, López de Prado, O'Hara (2012), RFS 25(5), pracovní verze Stern | https://www.stern.nyu.edu/sites/default/files/assets/documents/con_035928.pdf | sekce 1–2, empirika (cca 100 000 / 106 618 znaků); **cyklus 4: NEOVĚŘITELNÉ (host zablokován, HTTP 403)** |
| Andersen, Bondarenko (2014), J. Financ. Markets 17:1–46, CREATES WP 2011-50 | https://repec.econ.au.dk/repec/creates/rp/11/rp11_50.pdf | ~100 000 / 120 000 znaků; chybí 7.2 a závěr; **cyklus 4: NEOVĚŘITELNÉ (host zablokován, HTTP 403)** |
| Mavropoulos, Ersan, Demir (2026), JRFM 19(1):59 | https://www.mdpi.com/1911-8074/19/1/59 | ~100 000 / 120 000 znaků; **cyklus 4: NEOVĚŘITELNÉ (host zablokován, HTTP 403)** |
| Easley, Kiefer, O'Hara, Paperman (1996) JF 51(4):1405–1436 | https://econpapers.repec.org/RePEc:bla:jfinan:v:51:y:1996:i:4:p:1405-36 | **jen metadata (nečteno)** |
| Kyle (1985) Econometrica 53(6) | (placeno; nečteno) | **nečteno** |

## Otevřené otázky → další cyklus
1. Primární čtení Kyle (1985) a EKOP (1996) přes volné univerzitní kopie, ověřit rovnice, číslování a $\lambda$ ve spojitém čase.
2. Easley, López de Prado, O'Hara (2012) RFS verze vs. pracovní verze: změny parametrů a prahů.
3. Easley, Engle, O'Hara, Wu (2008) „Time-varying arrival rates of informed and uninformed trades" — odhad $\alpha\mu$ a $\varepsilon$ v čase.
4. Duarte & Young (2009) „Why is PIN priced?" — rozklad PIN na asymetrii a iliquiditu (nezávislé na ELO).
5. Abad & Yagüe (2012), Wei, Gerace, Frino (2013) — alternativy BVC/VPIN a jejich přesnost **[Z PAMĚTI – ověřit existenci; cyklus 4 nehledáno]**.
6. Studie VPIN na kryptu s predikcí skoků (hledat konkrétně, např. na SSRN/arXiv q-fin.TR): ověřit zdroj, burzu a design testu out-of-sample.
7. Rozhodnout spor ELO vs. AB pomocí novějších nezávislých replikací.

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/Gamma a dealeři|Gamma a dealeři]] · [[Mapa/Pojmy/Volatilita|Volatilita]] · [[Mapa/Pojmy/Zprávy a události|Zprávy a události]]
- **Vedlejší kapitoly:** [[knihovna/kvant/02-propagator-pamet|02 Propagátor, dlouhá paměť toku příkazů a efektivita trhu]] · [[knihovna/kvant/04-market-making|04 Optimální market making]] · [[knihovna/kvant/README|Kvantová znalostní báze („mozek“ – mikrostruktura, HFT,…]]
- **Zmiňuje ji:** [[knihovna/kvant/10-rozhodovani-hry|10 Rozhodování, pravděpodobnost a teorie her]] · [[knihovna/kvant/README|Kvantová znalostní báze („mozek“ – mikrostruktura, HFT,…]]
<!-- /souvisi -->
