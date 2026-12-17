---
kapitola: 13
tema: Pokročilé opce, volatilitní plocha a market making v opcích
cyklus: 2
datum: 2026-12-17
navazuje_na: 04 market making; karticky/v2F-gamma-pinning.md; karticky/v3T-gex-praxe.md
---

# 13 Opce, volatilitní plocha, SABR/SVI a inventářové riziko opčního market makera

> Poctivostní poznámka k rozsahu: z plánovaných zdrojů jsem **skutečně přečetl** jen Gatheral–Jacquier (arXiv 1204.0646, přes WebFetch extrakci PDF), Hagan et al. (kopie na univerzitním webu, extrakce zkomolená), Obłój (arXiv 0708.0998), Bakhtiar/Deribit studii (arXiv 2109.02776) a Hedging Cryptocurrency Options (arXiv 2112.06807). Ahmad–Wilmott je za paywallem (jen abstrakt), Carr FAQ a Leland 1985 se mi **nepodařilo otevřít**. Vše označené **[Z PAMĚTI – ověřit]** nebylo ve čtených textech.
> Extrakce WebFetch je sumarizace malým modelem, ne doslovný text; vzorce proto ber jako „odpovídá extrakci“, ne jako opsané z PDF.

## 0. Jaký problém řešíme
Opce nesou informaci o rozdělení budoucí ceny (Breeden–Litzenberger) a umožňují obchodovat **rozptyl** místo směru. Pro market makera je klíčové: (1) jak z kotací udělat bezarbitrážní plochu implikovaných volatilit, (2) z čeho vzniká P&L delta-hedgovaného portfolia (gamma vs theta), (3) jak řídit inventář (vega, gamma, vanna, volga) a (4) jaký tok z hedgingu dealerů vzniká na podkladu (pinning, GEX). Kapitola je teorie a rešerše, nic netestuji.

---

## 1. Black–Scholes a Řekové **[Z PAMĚTI – ověřit]**
Žádný čtený zdroj neobsahoval výčet Řeků; vzorce jsou standardní a dají se odvodit.

Podklad $S$, strike $K$, doba do expirace $\tau$, úrok $r$, dividendový/carry výnos $q$, volatilita $\sigma$.
$$d_{1,2}=\frac{\ln(S/K)+(r-q\pm\tfrac12\sigma^2)\tau}{\sigma\sqrt\tau},\quad C=Se^{-q\tau}N(d_1)-Ke^{-r\tau}N(d_2).$$
Pro Řeky platí ($\varphi$ = hustota $N(0,1)$):
- delta $\Delta_C=e^{-q\tau}N(d_1)$,
- gamma $\Gamma=\dfrac{e^{-q\tau}\varphi(d_1)}{S\sigma\sqrt\tau}$,
- vega $\mathcal V=S e^{-q\tau}\varphi(d_1)\sqrt\tau$,
- theta (call) $\Theta=-\dfrac{S e^{-q\tau}\varphi(d_1)\sigma}{2\sqrt\tau}-rKe^{-r\tau}N(d_2)+qSe^{-q\tau}N(d_1)$,
- vanna $=\partial\Delta/\partial\sigma=\partial\mathcal V/\partial S=-e^{-q\tau}\varphi(d_1)\,d_2/\sigma$,
- volga (vomma) $=\partial\mathcal V/\partial\sigma=\mathcal V\,d_1d_2/\sigma$.

**Identita BS PDE** (bez carry, $q=0$): $\Theta+\tfrac12\sigma^2S^2\Gamma+rS\Delta-rC=0$. Při $r\approx0$ tedy $\Theta\approx-\tfrac12\sigma_{impl}^2S^2\Gamma$ – **theta je „cena za gammu“**.

Krypto specifikum: Deribit opce jsou **inverzní** (vypořádání v BTC/ETH, ne USD). Prostá BS formule neplatí přímo; viz arXiv 2401.00539 (nalezeno vyhledáváním, **nečteno**).

## 2. P&L delta-hedgovaného portfolia: gamma vs theta
**Problém:** Jaký je P&L, když opci koupím/prodám za implikovanou volatilitu $\sigma_i$ a delta-hedguji spojitě, zatímco skutečná volatilita je $\sigma_r$?

**Odvození (vlastní, standardní Itôův argument; NEČTENO z žádného zdroje, ověřit proti Carr/Ahmad–Wilmott):** Dlouhá opce s hodnotou $V(S,t;\sigma_i)$, hedge $-\Delta_i$ kusů podkladu, $r=q=0$. Změna hodnoty portfolia:
$$d\Pi=\Theta_i dt+\tfrac12\Gamma_i (dS)^2=\Theta_i dt+\tfrac12\Gamma_iS^2\sigma_r^2dt \;(\text{po dosazení } (dS/S)^2=\sigma_r^2dt)$$
a protože z PDE $\Theta_i=-\tfrac12\sigma_i^2S^2\Gamma_i$:
$$\boxed{d\Pi=\tfrac12\Gamma_iS^2\,(\sigma_r^2-\sigma_i^2)\,dt.}$$
Tj. dlouhá gamma vydělá, když realizovaná variance převýší implikovanou. Celkový P&L je **závislý na cestě** přes $\Gamma_i S^2$ (integrál $\int\tfrac12\Gamma S^2(\sigma_r^2-\sigma_i^2)dt$), takže pozice s gammou koncentrovanou v místě, kde cena skutečně je, vydělá víc – to je matematický základ pinningu (sekce 8). Variantou je hedge podle $\sigma_r$ (místo $\sigma_i$): dostane se stejný tvar s $\Gamma$ počítanou při jiné volatilitě; zde záleží, který $\sigma$ vstupuje do $\Gamma$ – **toto je právě rozdíl mezi Ahmad–Wilmottem (hedge podle implikované vs skutečné vol; podle abstraktu odvozují střední hodnotu a rozptyl P&L)** a nemohu to potvrdit z textu.
- Ahmad & Wilmott (Wilmott magazine, nedatováno ve čteném): **čten jen abstrakt** – „statistické vlastnosti zisku z delta hedgingu špatně oceněných vanilla opcí nebo hedgovaných s jinou volatilitou; vzorce pro očekávaný zisk a rozptyl zisku pro jednu opci i portfolio opcí na stejném podkladu; návrhy optimálních portfolií“.

**Dopad na diskrétní hedging a náklady:** Leland (1985) – **nečteno**. **[Z PAMĚTI – ověřit]** Leland nahrazuje $\sigma^2$ efektivní $\hat\sigma^2=\sigma^2\bigl(1+\sqrt{2/\pi}\,\frac{k}{\sigma\sqrt{\Delta t}}\bigr)$ (k = round-trip náklad v relativní podobě, $\Delta t$ interval přehedgování). Nesrovnalost viz sekce Nesrovnalosti (pozdější práce Kabanov–Safarian ukázaly, že Lelandova aproximace nemusí platit; **z paměti**).

---

## 3. Smile/skew a jeho dynamika
**Definice:** Implikovaná volatilita $\sigma_{BS}(K,T)$ je číslo, které v BS vrátí tržní cenu. Totální implikovaná variance $w(k,T)=\sigma_{BS}^2T$, log-moneyness $k=\ln(K/F_T)$ (definice dle Gatheral–Jacquier, čteno).
**Dynamika (co se děje se smile, když se pohne spot) – [Z PAMĚTI – ověřit]:**
- *sticky strike:* $\sigma(K)$ se při pohybu spotu nemění; delta v praxi $=\Delta_{BS}$.
- *sticky delta (sticky moneyness):* $\sigma(k)$ se nemění; smile se posouvá se spotem; „skutečná“ delta $=\Delta_{BS}+\mathcal V\,\partial\sigma/\partial S$ (zde vstupuje **vanna**).
- *Ukazatel pro MM:* který režim platí, určuje, jak dobrý je BS delta hedge; rozdíl mezi delta a „smile-adjusted“ delta je přímo $\mathcal V\cdot\partial_S\sigma$. Empirika: Deribit studie (sekce 9) uvádí silnou korelaci změn IV s tokem (viz tam), ale nerozlišuje sticky režimy.

---

## 4. Breeden–Litzenberger a podmínky bezarbitrážnosti
**Čteno (G–J, sekce 2, extrakce):** hustota (rozdělení $\ln(S_T/F)$) je
$$p(k)=\frac{\partial^2 C}{\partial K^2}\Big|_{K=Fe^k}\quad\text{(G–J přisuzují Breeden–Litzenberger; v extrakci bez faktorů }F\text{)},$$
$$p(k)=\frac{g(k)}{\sqrt{2\pi w(k)}}\exp\!\Bigl(-\tfrac12 d_-(k)^2\Bigr),\quad d_\pm(k)=-\frac{k}{\sqrt{w(k)}}\pm\frac{\sqrt{w(k)}}2,$$
$$g(k)=\Bigl(1-\frac{k\,w'(k)}{2w(k)}\Bigr)^2-\frac{w'(k)^2}{4}\Bigl(\frac1{w(k)}+\frac14\Bigr)+\frac{w''(k)}2.$$
(Extrakce byla u prvního členu zkomolená; já uvádím standardní tvar z paměti, kde druhá mocnina patří celé závorce – **[ověřit v PDF]**.)

**Butterfly (Lemma 2.2, čteno v extrakci):** řez je bez butterfly arbitráže ⇔ $g(k)\ge0$ pro všechna $k$ **a** $\lim_{k\to+\infty}d_+(k)=-\infty$.
**Calendar (Lemma 2.1):** s proporcionálními dividendami je plocha bez calendar spread arbitráže ⇔ $\partial_t w(k,t)\ge0$ pro všechna $k,t>0$. (Pro nulové carry v krypto praxi je $F$ forward z futures; pozor na správné $k$.)
**Statická bezarbitrážnost** tedy = butterfly (nezáporná hustota) + calendar (monotónní celková variance v čase) – a Gatheral–Jacquier jejich podmínky pro SVI vyvozují.

## 5. SVI
**Raw SVI (G–J Eq. 3.1, čteno):**
$$w(k)=a+b\Bigl\{\rho(k-m)+\sqrt{(k-m)^2+\sigma^2}\Bigr\},$$
$a\in\mathbb R,\ b\ge0,\ |\rho|<1,\ m\in\mathbb R,\ \sigma>0,\ a+b\sigma\sqrt{1-\rho^2}\ge0$ (nezápornost minima variance).
- Význam: $a$ úroveň, $b$ sklon křídel, $\rho$ náklon (skew), $m$ posun, $\sigma$ zakřivení kolem minima **[interpretace z paměti]**.
- **Křídla:** $w$ je asymptoticky lineární v $|k|$, což je konzistentní s Rogerem Leeovým momentovým vzorcem (čteno v úvodu G–J). Remark 4.3 (SSVI): podmínka $\theta_t\varphi(\theta_t)(1+|\rho|)\le4$ odpovídá Leeově horní mezi 2 pro asymptotický sklon a je nutná.
- **Calendar pro raw SVI (Lemma 3.3):** dostatečná (ne nutná, Remark 3.1) podmínka: jistý polynom 4. stupně (3.7) nemá reálný kořen.
- **Butterfly pro raw SVI:** G–J v Sec. 3.4 píší, že kvůli silné nelinearitě $g$ je obecná podmínka na parametry „seemingly impossible“ → proto zavádějí **SSVI** (surface SVI), kde existují explicitní bezarbitrážní podmínky.
- **Protipříklad (Example 3.1, Axel Vogt, wilmott.com):** $(a,b,m,\rho,\sigma)=(-0{,}0410,\,0{,}1331,\,0{,}3586,\,0{,}3060,\,0{,}4153)$, $t=1$ → záporná hustota ($g<0$ v části domény). Ukazuje, že dobrý fit k datům **nezaručuje** bezarbitrážnost.
- **Fit kvality:** abstrakt: „high fit quality“ na datech SPX (číslo nečteno).
- Remark 4.4: u power-law SSVI ($\varphi(\theta)=\eta\theta^{-\gamma}$) je bezarbitrážnost jen do jisté maximální splatnosti pro některá $\gamma$.

## 6. SABR (Hagan, Kumar, Lesniewski, Woodward 2002)
**Dynamika (čteno v extrakci kopie z univerzity Évry – zdroj zkomolený):**
$$dF=\sigma F^\beta dW_1,\quad d\sigma=\nu\sigma\,dW_2,\quad dW_1dW_2=\rho\,dt,\quad F(0)=f,\ \sigma(0)=\alpha.$$
**Implikovaná vol (asymptotická aproximace):**
$$\sigma_B(K,f)=\frac{\alpha}{(fK)^{\frac{1-\beta}2}\bigl\{1+\frac{(1-\beta)^2}{24}\ln^2\frac fK+\frac{(1-\beta)^4}{1920}\ln^4\frac fK\bigr\}}\cdot\frac z{x(z)}\cdot\Bigl\{1+\Bigl[\frac{(1-\beta)^2}{24}\frac{\alpha^2}{(fK)^{1-\beta}}+\frac{\rho\beta\nu\alpha}{4(fK)^{\frac{1-\beta}2}}+\frac{2-3\rho^2}{24}\nu^2\Bigr]T\Bigr\},$$
$$z=\frac\nu\alpha(fK)^{\frac{1-\beta}2}\ln\frac fK,\qquad x(z)=\ln\frac{\sqrt{1-2\rho z+z^2}+z-\rho}{1-\rho}.$$
ATM: $\sigma_{ATM}=\frac{\alpha}{f^{1-\beta}}\{1+[\dots]T\}$.
**Omezení uvedená autory (čteno):** je to asymptotický rozvoj; vynechání posledního členu časové korekce může dát „relativní chybu přes 3 % v extrémních případech“; zjednodušený tvar je přesný jen když $K$ není příliš daleko od $f$.

**Oprava (Obłój 2008, arXiv 0708.0998, čteno v extrakci):** Hagan et al. $I^0_H$ pro $\beta<1$ používá $\zeta=\frac\nu\alpha\frac{s-K}{(sK)^{\beta/2}}$, což **nekonverguje pro $\beta\to1$** ke správné hodnotě; správně
$$I_B^0(x)=\frac{\nu x}{\ln\frac{\sqrt{1-2\rho z+z^2}+z-\rho}{1-\rho}},\quad z=\frac\nu\alpha\frac{s^{1-\beta}-K^{1-\beta}}{1-\beta},$$
s časovou korekcí $I_H^1$ beze změny. (Označení $s,K,x,\tau$ jsou Obłójova; $s$=forward.)
**Praktický následek (Obłój):** Haganova formule může dávat záporné ceny / zápornou hustotu pro nízké strike při dlouhých splatnostech (příklady: $\tau=15$, $\rho=-33\%$, $\beta=0{,}4$, $\nu=25\%$, ATM 4,25 %; výsledky jen v obrázcích, ne v textu).
**Pro krypto:** $\beta$ a $\rho$ volby pro BTC nemám ze čteného zdroje; není studie, kterou bych přečetl.

## 7. Local vol (Dupire) **[Z PAMĚTI – ověřit; nečteno]**
Pokud existuje difuze $dS=\mu S\,dt+\sigma_{loc}(S,t)S\,dW$, pak z cen call $C(K,T)$:
$$\sigma_{loc}^2(K,T)=\frac{\partial_TC+(r-q)K\partial_KC+qC}{\tfrac12K^2\partial_{KK}C}.$$
Jmenovatel $\propto$ Breeden–Litzenberger hustota → pokud je záporná (viz sekce 4–6), $\sigma_{loc}^2$ není definována. V termínech $w$ (G–J styl) je ekvivalent $\sigma_{loc}^2=\partial_Tw/g(k)$ (**z paměti**; ověřit v Gatheral 2006).

## 8. Dealer gamma a pinning (návaznost)
Z karet (jen úvod přečten): **Pearson–Poteshman–White**: záporná gamma market makerů → vyšší volatilita další den; **Avellaneda–Kasyan–Lipkin**: pinning jen při exponentu dopadu $p>1/2$ a velkém OI vůči objemu; **Barbon et al.**: gamma tlak → reverze posledních 30 min; **GEX (SqueezeMetrics)**: calls $\Gamma\cdot OI\cdot100$, puts $-\Gamma\cdot OI\cdot100$, předpoklad dealeři long cally / short puty; OptionMetrics/DeSimone: nutné rozlišit 4 režimy (GEX × DOOD). Souvislost s §2: dealer s krátkou gammou ($\Gamma<0$) hedguje **ve směru pohybu** (nákup při růstu), tedy zesiluje volatilitu; s dlouhou gammou proti směru. To je důsledek vzorce $d\Pi$ a znaménka $\Gamma$ (vlastní odvození).

## 9. Inventářové riziko opčního market makera a krypto data
**Čteno: arXiv 2109.02776** (Deribit BTC opce; tick obchody 1. 1. 2017–28. 7. 2021, 3 431 071 záznamů, po čištění 3 427 160; 1 833 838 call, 1 593 322 put; analýza hodinově, 2019–7/2021).
- Čistý nákupní tlak $=$ objem iniciovaný kupujícím minus prodávajícím, vážený $|\Delta_{BS}|$; směrová poptávka $D=(A_C-A_P)/2$, volatilitní $V=(A_C+A_P)/2$.
- Koeficient zpoždění změny IV ATM callů: −0,458 (2019), −0,426 (2020), −0,395 (2021), 1% hladina; autoři: zhruba dvojnásobek SPX (~−0,17).
- Volatility learning převažuje ($\alpha_3>\alpha_4>0$ pro OTM, DOTM); poměr $\beta_3/\beta_4\approx3:2$ pro OTM cally (Chen–Wang test).
- Hodinový order imbalance **nepredikuje výnosy**, ale predikuje realizovanou a implikovanou volatilitu (Tab. 5).
- Volatility risk premium $RV-IV\approx-0{,}12$ až $-0{,}15$ pro BTC vs. $-0{,}03$ až $+0{,}002$ pro S&P 500 (Tab. 3) – autoři interpretují jako **limits to arbitrage**: market makeři účtují prémii za náklad hedgingu a inventářové riziko.
- Omezení autorů: korelace ≠ kauzalita, BS pro bitcoin nevhodné, RV = ad hoc okno 15 dní.

**Čteno: arXiv 2112.06807 (Hedging Cryptocurrency Options)** – Deribit opce na BTC, duben 2019–červen 2020; SVI plochy; simulace SVCJ a GARCH-KDE; hedgy Delta, Delta-Gamma, Delta-Vega, minimum-variance.
- 3měsíční opce: multi-instrumentní hedge snižuje tail riziko (SVCJ bullish: $\varepsilon_{rel}$ Delta 44,14 vs Delta-Vega 25,86; backtest 2M, ES5 % −4,34 vs −1,13).
- 1měsíční opce: dodatečné nástroje nepomohly významně.
- Omezení: bez spreadů, ~15 měsíců včetně covid pádu, jen ATM krátké cally, 60 vzorků P&L na režim; náklady hedgingu **neměřeny**.

**Obecné vega/gamma limity makera** – žádný čtený zdroj nepopisuje, jak Deribit market makeři nastavují limity; obecný rámec (vega po splatnostech, gamma v pásmu spotu, vanna/volga u křídel) je **[Z PAMĚTI – ověřit]**.

---

## Nesrovnalosti a chyby ve zdrojích
1. **Hagan et al. (2002) vs. Obłój (2008):** Haganova obecná formule $I^0$ pro $\beta<1$ nekonverguje k $\beta=1$; Obłój uvádí opravu. Obłój navíc píše, že zjednodušená Haganova verze (2.17a)/(A.69c) problém nevykazuje, obecná (A.65) ano → v samotném Haganově článku jsou dvě formule, které nejsou ekvivalentní. Extrakce kopie Hagan et al. ztratila symboly, takže přesný rozdíl v tvaru jsem **nemohl nezávisle porovnat**.
2. **Záporná hustota:** Haganova aproximace dává zápornou hustotu u nízkých strike a dlouhých splatností (Obłój); raw SVI může být také arbitrážní (Vogt příklad v G–J). Dobrý fit ≠ bezarbitrážní.
3. **Hagan–Woodward vs. [1],[4] pro $\nu=0$:** formule se podle Obłója liší „malým, ale trvalým“ rozdílem; bez čísel.
4. **Typografie v $g(k)$:** extrakce G–J dala zkomolený první člen; musím ověřit v PDF, kam patří druhá mocnina.
5. **Rozpor v aplikacích ke krypto datům:** arXiv 2109.02776 říká „BS není vhodné pro bitcoin“, přitom váhy $|\Delta_{BS}|$ a IV z BS jsou jádrem metodiky; 2112.06807 říká, že krátké opce nepotřebují vega hedge, zatímco 2109.02776 ukazuje silnou vegovou/volatilitní reakci na tok.
6. **Zdrojová závislost:** vzorec $\tfrac12\Gamma S^2(\sigma_r^2-\sigma_i^2)dt$ je mé odvození, ne výpis z Carr/Ahmad–Wilmott; za zadání jsem ho ověřit nemohl.

## Syntéza
1. Delta-hedgované opce jsou sázka na rozdíl $\sigma_r^2-\sigma_i^2$, vážený $\tfrac12\Gamma S^2$; theta je cena gammy (z BS PDE).
2. Bezarbitrážní plocha = nezáporná hustota (butterfly) + monotónní celková variance v čase (calendar); fit ≠ bezarbitrážnost.
3. SVI je pohodlná parametrizace, ale raw SVI obecné bezarbitrážní podmínky nemá; SSVI je řešení.
4. SABR (Hagan) je rychlá aproximace s dokumentovaným problémem u nízkých strike a záporné hustoty; Obłójova oprava řeší $\beta\to1$.
5. Dupire/local vol vyžaduje kladnou hustotu; arbitrážní plocha znamená nedefinovanou lokální vol.
6. Krypto opce (Deribit) mají podle jedné studie výrazně záporné $RV-IV$ a silnou reakci IV na tok; interpretace „limits to arbitrage“ je autorská, ne kauzálně prokázaná.
7. Hedging krátkodobých BTC opcí: vega/gamma instrumenty nepomáhají podle simulace/backtestu na 15 měsících – slabá evidence.
8. Dealer gamma z karet je filtr režimu volatility, ne směrový signál (viz karty).

## Implikace pro náš projekt
Obchodujeme perpetuály, ne opce, a naše objemy jsou zanedbatelné. Použitelné je jen: (a) implikovaná vol/skew z Deribitu jako **vstup do režimu volatility** (zdarma, ale nutné kontrolovat bezarbitrážní kvalitu plochy před jakýmkoli odvozením hustoty), (b) znaménko dealerské gammy jako filtr (dle karet), s kritikou GEX. Nic netestováno.

## Prostudované zdroje
| Zdroj | URL | Hloubka čtení |
|---|---|---|
| Gatheral, Jacquier (2014) Arbitrage-free SVI volatility surfaces, Quant. Finance; arXiv 1204.0646v4 | https://arxiv.org/pdf/1204.0646 | Cílená extrakce: Eq. 2.1, 3.1, Lemma 2.1–2.2, 3.3, Ex. 3.1, Rem. 3.1–5.1; ne celé |
| Hagan, Kumar, Lesniewski, Woodward (2002) Managing smile risk, Wilmott Magazine | https://www.maths.univ-evry.fr/pages_perso/crepey/Finance/SABR.pdf | Extrakce vzorců 2.15–2.18 (zkomolená); ne celé |
| Obłój (2008) Fine-tune your smile: correction to Hagan et al., arXiv 0708.0998 | https://arxiv.org/pdf/0708.0998 | Extrakce vzorců a opravy; ne celé |
| Ahmad, Wilmott: Which free lunch would you like today, Sir? | https://wilmott.com/?p=1358 | Jen abstrakt (paywall) |
| Net Buying Pressure and the Information in Bitcoin Option Trades, arXiv 2109.02776 (autoři nezjištěni v extrakci) | https://arxiv.org/pdf/2109.02776 | Extrakce dat a hlavních výsledků |
| Hedging Cryptocurrency Options, arXiv 2112.06807 (autoři nezjištěni) | https://arxiv.org/pdf/2112.06807 | Extrakce abstrakt, data, výsledky |
| Karty v2F-gamma-pinning.md, v3T-gex-praxe.md | knihovna/karticky/ | Jen úvodní části |
| Carr FAQ's in option pricing; Leland 1985; Dupire; Breeden–Litzenberger originál | – | **Nečteno** (Carr: Scribd bez textu) |

## Otevřené otázky → další cyklus
- Přečíst celé Carr & Madan / Carr–Cherny FAQ a Ahmad–Wilmott (nebo jiný volný zdroj) pro ověření vzorce P&L hedge.
- Leland (1985) a Kabanov–Safarian (2003) o transakčních nákladech.
- Gatheral–Jacquier celé: přesné $g(k)$, Lemma 3.3 (3.7), SSVI podmínky.
- Hagan 2002 originál pro porovnání (A.65) vs (2.17a); Hagan–Lesniewski–Woodward 2014 „Arbitrage-free SABR“ (nalezeno, nečteno).
- Inverzní opce (arXiv 2401.00539), kalibrace SABR/SVI na Deribit; autoři a identifikace 2109.02776 a 2112.06807.
- Studie dealerské pozice na Deribitu s DOOD (OptionMetrics/DeSimone) – primárně ověřit.
