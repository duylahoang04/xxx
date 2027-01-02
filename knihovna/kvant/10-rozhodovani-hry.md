---
kapitola: 10
tema: Rozhodování, pravděpodobnost a teorie her (Bayes, Kelly, optimální zastavení, aukce, Kyle/GM jako hry)
cyklus: 2
datum: 2026-12-17
overeno: cyklus 4 (2026-12-17)
navazuje_na: 03 asymetrická informace (Kyle, Glosten–Milgrom); knihovna/v7-poznatky-zscored.md zásada 4 (ruina je konečný stav)
dalsi: Kelly s parametrickou nejistotou a omezením drawdownu; Kelly s časovým limitem (cíl do termínu)
---

# 10 Rozhodování, pravděpodobnost a teorie her

**Poznámka k metodě čtení (důležité).** Všechny zdroje byly čteny nástrojem WebFetch, který vrací *sumarizaci* stránky malým
modelem, ne doslovný text. U každé rovnice je proto uvedeno, zda je (a) převzata ze sumarizace čteného zdroje, (b) moje
vlastní odvození (označeno **[MOJE ODVOZENÍ]**; ověřeno algebrou nebo krátkým numerickým výpočtem, ne simulací trhu),
nebo (c) jen z paměti **[Z PAMĚTI – ověřit]**. Čísla v ilustracích označených „ILUSTRACE“ jsou volená parametry, nikoli
data; **ODHAD**, žádná tvrzení o trzích. Nic zde není backtest ani návrh strategie.

> **Ověření cyklus 4.** Cyklus 4 (2026-12-17): síťová politika relace povolila jen arXiv; originály (NBER, UMD, FCA, CFTC, davidhbailey.com, Duke, Berkeley, gwern, UCLA, Stanford, UBC) vrátily HTTP 403 / nelze přeložit, WebFetch také. Žádný z originálů tedy nebyl doslovně přečten. Všechny vzorce kapitoly byly znovu odvozeny a čísla přepočtena (stdlib Python); jedině nezávislý arXiv zdroj: Busseti, Ryu, Boyd, „Risk-Constrained Kelly Gambling“, arXiv:1603.06183, §4 rov. (6). Verdikty „OVĚŘENO“ níže znamenají ověření odvozením, ne doslovné srovnání s původní studií.

---

## 0. Jaký problém řešíme
Jane Street styl uvažování stojí na pěti nástrojích, které se stále vracejí: (1) **aktualizace přesvědčení** po každém
pozorování, (2) **očekávaná hodnota** s ohledem na to, co se dá přežít, (3) **velikost sázky** (Kelly), (4) **kdy přestat
čekat** (optimální zastavení) a (5) **co ví protistrana** (aukce, prokletí vítěze, signalizace). Kapitola formalizuje
tyto nástroje a ke konci je napojuje na dva naše konkrétní problémy:
- jak se velikost pozice chová, když účet má **absorpční bariéru** (limit ztráty prop firmy) a cílovou hranici zisku (sekce 4),
- jak se Kyle a Glosten–Milgrom (kap. 03) čtou jako **hry s neúplnou informací** (sekce 7).

---

## 1. Bayesovská aktualizace

### 1.1 Princip a sekvenčnost
**Problém:** máme neznámý parametr $\theta$ (např. pravděpodobnost, že signál vyjde ziskově; střední výnos). Po každém
pozorování $x_t$ chceme přesvědčení upravit tak, aby nezáleželo na pořadí a nepřeceňovali jsme malý vzorek.

$$p(\theta\mid x_{1:t})\;\propto\;p(x_t\mid\theta)\,p(\theta\mid x_{1:t-1}).$$
Včerejší posterior je dnešní prior. Pro nezávislá pozorování je výsledek **stejný**, ať data zpracujeme po jednom nebo
najednou (to je jen násobení věrohodností) [standardní vlastnost; OVĚŘENO cyklus 4: odvozením, $p(\theta\mid x_{1:t})\propto p(\theta)\prod_i p(x_i\mid\theta)$ nezávisí na pořadí; citace zdroje nenalezena, ponechána jako obecná znalost].

### 1.2 Beta–binomický model (konjugovaný prior pro „úspěšnost“)
**Definice.** $\theta\in(0,1)$ pravděpodobnost úspěchu jednoho pokusu, prior $\theta\sim\mathrm{Beta}(\alpha,\beta)$, data:
$k$ úspěchů z $n$ pokusů (binomická věrohodnost).

$$\theta\mid k,n\;\sim\;\mathrm{Beta}(\alpha+k,\ \beta+n-k),\qquad E[\theta\mid k,n]=\frac{\alpha+k}{\alpha+\beta+n}.$$
[OVĚŘENO cyklus 4: odvozením a numerickou integrací, Beta(15,7): střed 0,6818, $P(\theta>0{,}5)=0{,}9608$; Beta(24,16): 0,6000 a 0,9002, tedy tabulka níže souhlasí; literární citace nenalezena] (zdroj Murphy neobsahuje beta–binomický model; ověřeno čtením
sumarizace, kde se nevyskytuje). Odvození je jednořádkové **[MOJE ODVOZENÍ]**: věrohodnost $\theta^k(1-\theta)^{n-k}$ krát
prior $\theta^{\alpha-1}(1-\theta)^{\beta-1}$ je jádro $\mathrm{Beta}(\alpha+k,\beta+n-k)$.
Posteriorní střed je vážený průměr priorního středu $\alpha/(\alpha+\beta)$ a výběrové frekvence $k/n$, s váhou dat
$n/(\alpha+\beta+n)$. Pseudo-pozorování: $\alpha+\beta$ je „síla priorů“ v počtu pokusů.

**ILUSTRACE (výpočet mimo zdroje, numerická integrace):** 14 ziskových z 20 obchodů.
| Prior | Posterior | Střed | $P(\theta>0{,}5\mid\text{data})$ |
|---|---|---|---|
| Beta(1,1) (plochý) | Beta(15,7) | 0,682 | 0,961 |
| Beta(10,10) (silný, střed 0,5) | Beta(24,16) | 0,600 | 0,900 |

Rozdíl mezi 68 % a 60 % z téhož vzorku ukazuje, že **na malém vzorku rozhoduje prior**; plochý prior je ve skutečnosti
silné tvrzení („žádná znalost trhu“). Upozornění: $\theta>0{,}5$ ještě neznamená kladné očekávání po nákladech
(záleží na poměru zisku a ztráty).

### 1.3 Normální–normální model (střední výnos, známý rozptyl)
**Definice.** $x_i\sim N(\mu,\sigma^2)$ nezávislé, $\sigma^2$ známý; prior $\mu\sim N(\mu_0,\sigma_0^2)$. Přesnost
$\lambda=1/\sigma^2$, $\lambda_0=1/\sigma_0^2$. **Čteno (Murphy, Conjugate Bayesian analysis of the Gaussian distribution,
rce 19–20, 29, 30, 32, 33, 36):**
$$\lambda_n=\lambda_0+n\lambda,\quad \sigma_n^2=\frac{1}{1/\sigma_0^2+n/\sigma^2},\quad
\mu_n=\frac{n\bar x\lambda+\mu_0\lambda_0}{\lambda_n}=w\,\bar x+(1-w)\mu_0,\ \ w=\frac{n\lambda}{\lambda_n}.$$
Jedno pozorování: $\mu_1=\mu_0+(x-\mu_0)\dfrac{\sigma_0^2}{\sigma^2+\sigma_0^2}$ (rce 32). Prediktivní rozdělení nového
pozorování: $x\mid D\sim N(\mu_n,\ \sigma_n^2+\sigma^2)$ (rce 36): **rozptyl predikce = šum + nejistota parametru**.

**Tržní ILUSTRACE** (volené parametry, **ODHAD**, ne data): strategie měla za 1 rok střední roční výnos $\bar x=40\,\%$ při
$\sigma=60\,\%$ (tj. směrodatná chyba průměru $se=\sigma/\sqrt n=0{,}6$), prior $\mu_0=0$.
| Směrodatná odchylka priorů $\sigma_0$ | váha dat $w=\sigma_0^2/(\sigma_0^2+se^2)$ | posteriorní střed $\mu_1$ | posteriorní sd |
|---|---|---|---|
| 0,2 (skeptický: tak velké výnosy jsou vzácné) | 0,10 | 4 % | 0,19 |
| 0,5 (vlažný) | 0,41 | 16 % | 0,38 |
Z 40 % pozorovaných zbylo po zpracování 4–16 %. To je **bayesovský popis jevu „dobrý backtest se po spuštění zhorší“**:
vybíráme výsledky podle toho, že jsou vysoké, a vysoké pozorování obsahuje i kladný šum (viz též prokletí vítěze, sekce 6).
Ověření: stejné číslo vychází z rce 32 (prvního pozorování s $\sigma^2$ nahrazeným $se^2$).

**Důsledek pro rozhodování:** při znalosti $\sigma$ je posteriorní střed $\mu_n$ jediná veličina, kterou potřebuje
očekávaný logaritmický růst (sekce 3.3, protože je lineární v $\mu$); nejistota $\sigma_n$ ho dále neposouvá, ale
rozšiřuje rozptyl predikce.

### 1.4 Omezení bayesovského přístupu
- Výsledek závisí na priorech (tabulka výše) a na správnosti modelu věrohodnosti; ve finančních řadách je rozdělení výnosů
  těžko-chvostové a rozptyl **není** známý (model s konstantním $\sigma$ je optimistický).
- Model předpokládá stacionární $\mu$. Pokud se výhoda rozpadá (v7, zásada: „výhoda časem zmizí“), je třeba model s driftem
  $\mu_t$ (Kalmanův filtr) — z čteného zdroje nelze; **[Z PAMĚTI – ověřit; cyklus 4: NEOVĚŘITELNÉ, zdroj k Kalmanovu filtru nebyl nalezen mezi dostupnými]**.

---

## 2. Očekávaná hodnota a rozhodování za nejistoty
**Problém:** kdy je správné rozhodovat podle $E[X]$ a kdy ne?

- **Racionální volba:** maximalizovat $E[u(W)]$ pro nějakou užitkovou funkci $u$; střední hodnota $E[W]$ odpovídá
  neutralitě k riziku. Neutrální hráč se nevyhýbá ruině, takže pro opakované sázky se vsazuje „vše“ na kladné $E$.
- **Neergodicita:** časový průměr růstu jednoho účtu ($\frac1N\log V_N/V_0$) se liší od průměru přes paralelní světy
  ($E[V_N]/V_0$). Kelly (1956) definuje právě časový průměr:
  $G=\lim_{N\to\infty}\frac1N\log\frac{V_N}{V_0}$ (čteno, přesné znění v sekci 3.1).
- **Absorpční stav** (ruina, vyřazení prop firmou) se musí do rozhodnutí zahrnout explicitně: kladná $E[\text{zisk}]$ při
  nenulové šanci na absorpci není sama o sobě dostatečná. Ústřední bod: v7 zásada 4 „Ruina je konečný stav.
  Optimalizujeme šanci, že účet přežije, ne průměr. Prop limity jsou absorpční hranice“ (přečteno z `v7-poznatky-zscored.md`;
  zdrojem té zásady je TikTok série, neověřeno — zde slouží jen jako zadání problému, ne jako zdroj tvrzení).
- **Hodnota informace** (Bayes): rozhodnutí lze odložit a koupit pozorování, pokud očekávané zlepšení rozhodnutí převýší
  cenu čekání; formálně je to optimální zastavení (sekce 5). Metodu rozhodovacích stromů z čteného zdroje nelze doložit.

---

## 3. Kellyho kritérium

### 3.1 Kelly (1956): informační rychlost a růst kapitálu
**Zdroj čten:** Kelly, "A New Interpretation of Information Rate", Bell System Technical Journal 35(4), 1956 (kopie
homepage.sns.it; sumarizace WebFetch, vybrané pasáže). **Značení Kellyho (pozor: $p$ = pravděpodobnost chyby!)**.

- [OVĚŘENO cyklus 4: odvozením, maximalizace $q\log_2(1+\ell)+p\log_2(1-\ell)$ dává $\ell^*=q-p$ a $G_{\max}=1+p\log_2p+q\log_2q$ (numericky pro $p=0{,}1$: 0,531004 oběma způsoby); nefér kurzy $G_{\max}=H(\alpha)-H(X/Y)$ plyne dosazením $a=q$; originál Kelly 1956 nedostupný]
- Definice růstu (čteno): $G=\lim_{N\to\infty}\frac1N\log\frac{V_N}{V_0}$, **logaritmus o základu 2**.
- Soukromý drát (binární kanál) s pravděpodobností chyby $p$ a správného přenosu $q=1-p$, sázka podílem $\ell$ kapitálu na
  každé kolo (čteno): $G=q\log(1+\ell)+p\log(1-\ell)$; maximum při $1+\ell=2q$, $1-\ell=2p$, tj. $\ell^*=q-p$ a
  $$G_{\max}=1+p\log p+q\log q=R$$
  kde $R$ je Shannonova rychlost přenosu kanálu. („1“ je $\log_2 2$.)
- Obecně pro férové kurzy $\alpha_s=1/p(s)$ (čteno): $G=\sum_{r,s}p(s,r)\log\frac{a(s/r)}{p(s)}$, maximum při
  $a(s/r)=q(s/r)$ (sázej podíl rovný **podmíněné pravděpodobnosti**) a $G_{\max}=H(X)-H(X/Y)=R$.
- Nefér kurzy (bez rozpětí): $G_{\max}=H(\alpha)-H(X/Y)$, $H(\alpha)=\sum_s p(s)\log\alpha_s$.
- Bez vnitřní informace: $G=\sum_s p(s)\log[b+\alpha_s a(s)]$, $b$ = podíl ponechaný v hotovosti.

**Význam:** optimální dlouhodobá míra růstu = množství informace, kterou sázející má o výsledku. Žádná informace ⇒ $G\le0$
při férových kurzech. Pro nás: **růst kapitálu je shora omezen informací** (společné téma s kap. 03: obchodník bez informační
výhody při férových kurzech nic neroste).

### 3.2 Binární sázka (Thorp)
**Zdroj čten:** Thorp, "The Kelly criterion in blackjack, sports betting and the stock market" (kapitola
v Handbook of Asset and Liability Management / Zenios–Ziemba 2006; kopie gwern.net/doc/statistics/decision/2006-thorp.pdf;
sumarizace WebFetch, OCR zdroje je místy znehodnocená, takže vzorce byly rekonstruovány z okolního textu).
- Vyvážená sázka: $f^*=p-q$. Při výhře $b$ na jednotku vsazeného: $f^*=\dfrac{bp-q}{b}$. Obecně výhra $b$, prohra $a$:
  $f^*=\dfrac{m}{ab}$, $m=bp-aq$.
- Pro $f$ nad $f^*$ klesá růst; nad $2f^*$ (přibližně $f_c$) je růst záporný a bankrot je skoro jistý. Příklad mince
  $p=0{,}53$: $f_c=0{,}11973$ [OPRAVENO cyklus 4: bylo 0,11973 (z výtahu Thorpa); kořen $0{,}53\ln(1+f)+0{,}47\ln(1-f)=0$ je 0,119712; rozdíl v 5. desetinném místě, originál nedostupný], tj. sázet více než ~12 % znamená, že kapitál jde k nule.

### 3.3 Spojitý případ: $f^*=\mu/\sigma^2$
**Čteno (Thorp, sekce 7):** investiční model s bezrizikovou sazbou $r$, střední výnos $m$ (v textu; zde $\mu$), volatilita
$s$ ($\sigma$):
$$f^*=\frac{\mu-r}{\sigma^2},\qquad g(f)=r+f(\mu-r)-\frac{\sigma^2f^2}{2},\qquad g(f^*)=\frac{(\mu-r)^2}{2\sigma^2}+r.$$
**Odvození pro $r=0$ [MOJE ODVOZENÍ, standardní Itô]:** $dV/V=f\mu\,dt+f\sigma\,dW$ ⇒ $d\ln V=(f\mu-\tfrac12f^2\sigma^2)dt+f\sigma\,dW$,
tedy logaritmus bohatství je Brownův pohyb s driftem $g(f)=f\mu-\tfrac12f^2\sigma^2$ (maximum $f^*=\mu/\sigma^2$, $g^*=\mu^2/2\sigma^2$).
Součástí je opravdová náročnost: **růst je kvadratický, nikoli lineární** v páce.

**Ověření čteného příkladu** (S&P 500, $\mu=0{,}11$, $\sigma=0{,}15$, $r=0{,}06$): $f^*=0{,}05/0{,}0225=2{,}22$ ✓,
$g=0{,}06+2{,}22\cdot0{,}05-0{,}0225\cdot2{,}22^2/2=0{,}1155$ ✓ (Thorp: 0,115). Optimální páka 2,22× je pro historická data
kolem akciového indexu — a přesně toto číslo je důvodem, proč se Kelly nepoužívá celé.

### 3.4 Frakční Kelly
**Čteno (Thorp), pro $r=0$, podíl $c$ plného Kelly ($f=cf^*$):**
- růst: $g(cf^*)/g(f^*)=c(2-c)$; půl Kelly ($c=\tfrac12$) dává $\tfrac34$ růstu (ověřeno: $\tfrac12\cdot\tfrac32$ ✓);
- šance, že bohatství někdy klesne na zlomek $x$ původního: $P=x^{\,2/c-1}$; plné Kelly dává $x$ (šance poklesu na ½ je ½),
  půl Kelly $x^3$ (šance poklesu na ½ je ⅛);
- šance zdvojnásobení před zpoloviněním: plné Kelly $2/3$, půl Kelly $8/9$ (čteno); obecně podle čteného vzorce
  „dosáhnout $yV_0$ před $xV_0$“ při plném Kelly $=(1-x)/(1-x/y)$;
- doporučení: $\tfrac12 f^*\le f<f^*$ chrání před $g\le0$ za cenu nejvýše 25 % růstu (čteno, Thorp).

**Ekvivalence s užitkem (čteno, Berkeley kopie „Good and bad properties of the Kelly criterion“):** frakční Kelly = směs
Kelly portfolia a hotovosti; pro užitek $\delta w^\delta$, $\delta<0$ s $\alpha=1/(1-\delta)\in(0,1)$ vyjde stejné portfolio jako
podíl $\alpha$ Kelly a $1-\alpha$ hotovosti (přesně pro lognormální, přibližně jinak). Půl Kelly ⇔ $\delta=-1$, čtvrt Kelly ⇔ $\delta=-3$.

**Tabulka z Berkeley zdroje (blackjack, $p=0{,}51$; podíl Kelly : P[zdvojnásobení před zpoloviněním] : relativní růst):**
0,1 : 0,999 [cyklus 4: spojitý vzorec dává 1,000, rozdíl zaokrouhlení nebo diskrétní sázky] : 0,19 | 0,5 : 0,89 : 0,75 | 1,0 : 0,67 : 1,00 | 1,5 : 0,56 : 0,75 | 2,0 : 0,50 : 0,00.
**Kontrola proti vzorcům [MOJE ODVOZENÍ, numericky]** (cyklus 4: nezávislá shoda s arXiv:1603.06183, rov. (6): $\mathrm{Prob}(W_{\min}<\alpha)<\alpha^{\lambda}$ a pro log-Brownův pohyb s $E[W^{-\lambda}]=1$ je $\lambda=2m/s^2=2/c-1$, tedy totéž $x^{2/c-1}$; přepočet P(zdvojnásobení před zpoloviněním): c=0,5: 0,8889, c=1: 0,6667, c=1,5: 0,5575 ✔): relativní růst $c(2-c)$ dává 0,19, 0,75, 1,00, 0,75, 0 ✓; P zdvojnásobení
před zpoloviněním ze sekce 4, vzorec (4.1) s $k=2/c-1$ dává 0,89 (c=0,5), 0,67 (c=1), 0,56 (c=1,5), 0,50 (c=2) ✓.
Tj. tabulka je **spojitá aproximace**, nikoli výpočet diskrétních sázek.

### 3.5 Chyba v odhadu $\mu$ (nejdůležitější praktický bod)
**Čteno (Thorp, sekce 7.3, obrázek 5):** $m_e$ odhad driftu, $m_t$ pravda, růst v jednotkách $m_e^2/2s^2$.
- Půl Kelly (podle odhadu): $g=0{,}25$ při $m_t=0{,}5m_e$; $g=0{,}75$ při $m_t=m_e$; $g=1{,}25$ při $m_t=1{,}5m_e$.
- Přehnaná sázka 1,5× podle odhadu při $m_t=0{,}5m_e$: $g=-0{,}75$ („budeme zruinováni“).
- Závěr autora: „je rozumné předpokládat $m_t<m_e$“ a volit $f$ pod odhadem, aby $g\ge0$.
**Čteno (Berkeley):** extrémní citlivost výpočtů $E\log$ na chyby středních hodnot; chyby středu mají vliv zhruba 20:2:1 vůči
chybám kovariancí a rozptylů (poměr z citovaného zdroje, **nepřečtena původní studie**).
**Spojení s Bayesem (sekce 1.3) [MOJE ODVOZENÍ]:** protože $g(f)=f\mu-\tfrac12f^2\sigma^2$ je lineární v $\mu$, optimální
$f$ při znalém $\sigma$ a nejistém $\mu$ je $f^*=E[\mu\mid\text{data}]/\sigma^2$, tj. **dosadit posteriorní, tedy smrštěný, střed,
ne výběrový průměr**. V příkladu 1.3 by to znamenalo $f$ odpovídající 4–16 %, ne 40 %. (Při neznámém $\sigma$ nebo
neurčitém modelu to neplatí; viz otevřené otázky.)

### 3.6 Dobré a špatné vlastnosti (čteno, Berkeley kopie)
Dobré: asymptoticky maximalizuje růst a medián $\log X$; nejkratší očekávaná doba dosažení pevného cíle $A$ (pro velké $A$);
nikdy nezruinuje při spojitém dělení; konkurenční optimalita $E(X/X^*)\le1$ (soupeř poráží Kelly s faktorem $t$ nejvýše
s pravděpodobností $1/t$).
Špatné: velká krátkodobá riziko; sázky mohou být velkým zlomkem bohatství (příklad 64 % na koně, ten konkrétní případ je zdrojem uváděn); pro férovou
minci s výhrou = prohrou vychází $W_{2n}=W_0(1-f^2)^n$ (nulový medián růstu); nevážený průměr výnosů konverguje k polovině
aritmetického výnosu.

---

## 4. Propojení s prop účtem: Kelly vs. absorbující bariéra
**Problém:** Kelly maximalizuje dlouhodobý růst logaritmu bohatství. Prop účet má jiné cíle: dosáhnout $+a$ (cíl zisku) dřív,
než dosáhne $-b$ (limit celkové ztráty). Jak spolu souvisí $f$ a pravděpodobnost projití? (Navazuje na v7 zásada 4.)

**Model [MOJE ODVOZENÍ, standardní vzorec pro Brownův pohyb s driftem; stejný aparát jako Thorp použil pro P(zdvojnásobení před zpoloviněním)].**
Poměrný výnos účtu $V_t/V_0$ s konstantním podílem $f$ (kontinuální přebalancování, bez poplatků, bez skoků):
$X_t=\ln(V_t/V_0)=mt+sW_t$, $m=g(f)=f\mu-\tfrac12f^2\sigma^2$, $s=f\sigma$. Cíl: $X$ dosáhne $a=\ln(1+A)$ před $-b=\ln(1-B)$.
Škálovací funkce $S(x)=e^{-2mx/s^2}$ dává
$$P_{\text{pass}}=\frac{1-e^{kb}}{e^{-ka}-e^{kb}},\qquad k=\frac{2m}{s^2}=\frac{2}{c}-1,\quad c=\frac{f}{f^*}.\tag{4.1}$$
(Poslední rovnost: $2m/s^2=(2\mu/\sigma^2)/f-1=2f^*/f-1$.) **Kontrola proti čtenému Thorpovi:** pro $c=1$ ($k=1$) dává
$(1-x)/(1-x/y)$ s $x=e^{-b}$, $y=e^{a}$ ✓; pro $c=\tfrac12$ ($k=3$) dává $8/9$ pro $x=\tfrac12,y=2$ ✓.
Očekávaná doba (optionální zastavení / Waldova identita): $E[T]=\big(a P_{\text{pass}}-b(1-P_{\text{pass}})\big)/m$.

**ILUSTRACE (volené parametry, ODHAD; nejde o data ani o žádnou strategii):** $\mu=30\,\%$/rok, $\sigma=60\,\%$/rok
($f^*=\mu/\sigma^2=0{,}83$); cíl $+10\,\%$, ztráta $-10\,\%$ ($a=\ln1{,}1$, $b=-\ln0{,}9$). Výpočet mimo zdroje:
| $c=f/f^*$ | $f$ | růst $g$ (%/rok) | $P_{\text{pass}}$ | $E[T]$ (obchodní dny, 252/rok) |
|---|---|---|---|---|
| 0,1 | 0,083 | 2,4 | 0,885 | 765 |
| 0,25 | 0,208 | 5,5 | 0,691 | 154 |
| 0,5 | 0,417 | 9,4 | 0,599 | 40 |
| 1,0 | 0,833 | 12,5 | 0,550 | 10 |
| 1,5 | 1,25 | 9,4 | 0,533 | 4,5 |
| 2,0 | 1,67 | 0 | 0,525 | – |

**Co z toho plyne (všechno za předpokladů modelu):**
1. **Šance projití klesá s $f$ monotónně**, ne s maximem v Kelly. Kelly maximalizuje růst; při absorpční bariéře a bez
   termínu je nejlepší šance projít pro malé $f$, za cenu času (765 dní při $c=0{,}1$). Kelly tedy **není optimum pro
   „přežít a projít“** — je spíš **horní mezí smysluplné velikosti**: nad $f^*$ je růst nižší při vyšším riziku.
2. **Bez výhody ($\mu=0$) je $P_{\text{pass}}=b'/(a'+b')$ v aritmetice**: bohatství je martingal, takže $P\cdot1{,}1+(1-P)\cdot0{,}9=1$,
   $P=0{,}5$ **nezávisle na $f$** (ověřeno ze vzorce (4.1) s $k=-1$). Velikost pozice mění jen dobu, ne šanci. Reálná
   šance je pod 50 % kvůli poplatkům/swapům, skokům přes bariéru a **dalším pravidlům** (denní limit, časový limit, min. dny
   obchodování). Simulovaný hráč bez výhody u Topstep projde ~28 % (v7 zásada 5, zdroj TikTok, ověřit) — **nižší než 50 %
   právě kvůli těmto pravidlům**; model zde je vědomě bez nich.
3. **Chybný odhad $\mu$:** je-li skutečný $\mu$ poloviční oproti odhadu a sázím plné Kelly podle odhadu, jsem na $c=2$ proti
   pravdě (řádek $c=2$: růst 0, $P=0{,}525$). Vliv chyby na *šanci projít* je tedy mírný, na *růst a čas* velký; opačně
   (podcenění $\mu$) jen zpomalí.
4. **Reálná omezující podmínka není Kelly, ale denní limit a skoky.** V ilustraci je denní směrodatná odchylka $f\sigma/\sqrt{252}
   \approx 3{,}1\,\%$ při $c=1$; denní limit ztráty 5 % je jen ~1,6 $\sigma$ daleko, takže plné Kelly by ho porušovalo často.
   (Konkrétní limity FTMO: viz `config/ftmo.yaml`, který v tomto repu není; z paměti jsou pravidla 2-Step cíl 10 % /
   5 % denní / 10 % celková ztráta **[Z PAMĚTI – ověřit na oficiálních stránkách FTMO; cyklus 4: NEOVĚŘITELNÉ, mimo rozsah (není arXiv)]**.) Proto velikost pozice má dle v7 zásady 7
   přežít nejhorší historický hodinový pohyb; to je úloha pro kap. 05 a 09, ne pro tuto kapitolu.
5. **Cíl prop účtu není $E\log$.** Pro uživatele je výplata asymetrická (ztráta je omezena poplatkem, zisk se dělí), takže
   funkce užitku je nelineární a není logaritmem; její tvar jsme nečetli. Říká to jen to, že „Kelly je správné“ nelze přenést
   na prop účet bez úvahy; **ODHAD**, bez zdroje.

**Omezení modelu:** spojité přebalancování a spojitá cesta (skutečný účet přeskakuje bariéru), konstantní $\mu,\sigma$,
žádné poplatky, funding, swapy ani časový limit; (4.1) platí pro log-Brownův pohyb. Tabulka je ilustrace, ne předpověď.

---

## 5. Optimální zastavení

### 5.1 Obecný rámec a zpětná indukce
**Čteno (Ferguson, Optimal Stopping and Applications, kap. 2 „Finite Horizon Problems“, UCLA):** výplata $y_j$ při zastavení
v čase $j$, horizont $T$. Hodnota $V_j^{(T)}$ (nejlepší očekávaný zisk, jsme-li v čase $j$ a nezastavili) splňuje
$$V_T^{(T)}=y_T,\qquad V_j^{(T)}=\max\Big\{y_j,\ E\big[V_{j+1}^{(T)}\mid X_1,\dots,X_j\big]\Big\},\ \ j=T-1,\dots,0.$$
Zastav, pokud $V_j=y_j$, jinak pokračuj. (Sumarizace uvádí, že zdrojový text je místy znehodnocený; rekurze je v souladu
s obecně známou Bellmanovou rovnicí.)

### 5.2 Problém sekretářky
**Čteno (Ferguson):** $n$ uchazečů v náhodném pořadí; pozorujeme jen **relativní pořadí** $X_j$ mezi prvními $j$
(rovnoměrné na $\{1,\dots,j\}$); platí jen vybrat nejlepšího ze všech, $y_j=j/n$ pokud je $j$ „kandidát“ (nejlepší dosud),
jinak 0 (pro cíl „vyhrát“). Optimální je **prahové pravidlo $N_r$**: prvních $r-1$ odmítnout, pak přijmout prvního kandidáta.
$$P_r=\frac{r-1}{n}\sum_{k=r}^{n}\frac1{k-1},\qquad r_1=\min\Big\{r\ge1:\sum_{k=r+1}^{n}\frac1{k-1}\le1\Big\}.$$
Pro $r=1$ je $P_1=1/n$ (přijmi prvního). Hodnoty: $n=1..8$: $r_1=1,1,2,2,3,3,3,4$; $P_{r_1}=1{,}0;\,0{,}5;\,0{,}5;\,0{,}458;\,0{,}433;\,0{,}428;\,0{,}414;\,0{,}410$.
**Kontrola [MOJE, numericky]:** shodné pro $n\le8$; pro $n=100$ vychází $r_1=38$, $P=0{,}371$; $n=20$: $r_1=8$, $P=0{,}384$.
**Asymptotika (čteno):** $\sum1/(k-1)\approx\log(n/r)$ ⇒ $r_1/n\to e^{-1}$ a vítězná šance $\to e^{-1}\approx0{,}368$.
**Odvození (čteno, skica):** $W_j$ optimální šance bez prvních $j$ je nerostoucí; zastavit u kandidáta má smysl, když $j/n\ge W_j$,
a po splnění to platí i později ⇒ práh.

**Předpoklady a proč tržní použití je omezené:** (i) **náhodné pořadí** a pozorování jen relativního pořadí, (ii) **bez návratu**,
(iii) známé $n$, (iv) výplata jen za *nejlepšího*, (v) žádná cena čekání. Obchodování má cenu času (funding u perpetuálu,
oportunitní náklad) a hodnoty, ne pořadí. Pravidlo $1/e$ je proto **ilustrace struktury „nejdřív vzorkuj, pak vyber“**, ne
návod. Varianty s hodnotovým (ne pořadovým) cílem vedou k jiným prahům (Ferguson kap. 1: hledání domu; v čteném výtahu
čísla nejsou).

### 5.3 Americká opce jako optimální zastavení
**[Z PAMĚTI – ověřit]** (v čteném zdroji to není): cena americké opce je
$\sup_{\tau\le T}E^{Q}[e^{-r\tau}g(S_\tau)]$ přes časy zastavení $\tau$; v diskrétním čase $U_t=\max\{g(S_t),\,e^{-r\Delta}E^Q[U_{t+1}\mid\mathcal F_t]\}$,
kde $U$ je **Snellova obálka** — formálně stejná rekurze jako v 5.1 s $y_j=g(S_j)$. Je to nejmenší nadmartingal dominující výplatu. [cyklus 4: NEOVĚŘITELNÉ proti zdroji; shoda rekurze s 5.1 je ale zřejmá, Bellmanův princip s diskontem]
Kdy zastavit: když okamžitá výplata ≥ hodnota pokračování (hranice optimálního cvičení).

**Spojení s naším projektem:** rozhodnutí „držet, nebo zavřít“ u pozice s fundingem je struktura optimálního zastavení,
ale vyžaduje model dynamiky ceny a nákladů; z čtených zdrojů žádný konkrétní práh nevyplývá.

---

## 6. Aukční teorie

### 6.1 Soukromé hodnoty, druhá cena (Vickrey) a první cena
**Čteno (Milgrom, Econ 136 přednáškové slidy, Stanford 2005; sumarizace, 0–100 000 a 100 000–120 000 znaků):**
- **Aukce druhé ceny (Vickrey):** vítěz platí druhou nejvyšší nabídku; **nabídnout vlastní hodnotu je dominantní strategie.**
- **První cena** (nezávislé soukromé hodnoty): rovnovážná nabídka z podmínky prvního řádu a obálkového teorému; slidy
  uvedený uzavřený vzorec $(n-1)/n\cdot v$ **neobsahují**.
- Očekávaný příjem prodejce při jedné položce = očekávaná druhá nejvyšší hodnota; pro $M$ položek $M$násobek $(M+1)$. nejvyšší.
- **Věta o příjmové ekvivalenci (čteno):** pro symetrický, nezávislý, atomless model soukromých hodnot, jedna položka na
  účastníka, riziko-neutrální kvazi-lineární výplaty a spojitě diferencovatelné, neklesající hodnotové funkce: jakýkoli mechanismus,
  který vždy alokuje efektivně a dává nejnižšímu typu nulovou platbu, přináší stejný očekávaný příjem. Zahrnuje anglickou,
  holandskou, první a druhou cenu.

**Příklad [MOJE ODVOZENÍ]:** $n$ účastníků, hodnoty $U[0,1]$. První cena: $b(v)=\frac{n-1}{n}v$ (nabídka = očekávaná nejvyšší
cizí hodnota za podmínky, že moje je nejvyšší). Druhá cena: příjem = $E[\text{2. nejvyšší}]=\frac{n-1}{n+1}$. První cena:
$\frac{n-1}{n}E[\max]=\frac{n-1}{n}\cdot\frac{n}{n+1}=\frac{n-1}{n+1}$ ✓ (příjmová ekvivalence ověřena v příkladu). Tržní analogie: slabá,
hodí se na **likvidační aukce, aukce tokenů, uzavírací aukce** a na vznik ceny v kontinuální aukci jen volně — v tomto textu bez
čteného odkazu.

### 6.2 Společná hodnota a prokletí vítěze
**Čteno (Milgrom slidy 235–263):** položka má jedinou hodnotu $V$; každý $j$ pozoruje nestranný odhad $X_j$; vítěz je ten
s nejvyšším odhadem, což je **selekční zkreslení**:
$$E[\max(X_1,\dots,X_N)\mid V]\ \ge\ \max\{E[X_1\mid V],\dots,E[X_N\mid V]\}.$$
Příklad „drainage tract“ (první cena, dva účastníci; soused vidí signál $t_1$, nesoused žádný): rovnovážná nabídka informovaného
$\beta(s)=\frac1s\int_0^sv(r)\,dr=E[v(t_1)\mid t_1<s]$; **nabízet je třeba $E[V\mid\text{vyhrál jsem}]$, nikoli $E[V\mid\text{můj signál}]$.**
Věta: hra má „v podstatě jedinou“ Nashovu rovnováhu. Dále: prodejcův příjem $E[v(t_1)]-\pi$, $\pi=\int_0^\infty F(z)(1-F(z))dz$;
zveřejnění signálu zvyšuje příjem prodejce na úkor informovaného.

**Číslo [MOJE ODVOZENÍ]:** $X_j=V+\varepsilon_j$, $\varepsilon_j\sim U(-1,1)$ nezávislé. Střední hodnota maxima šumu $E[\max\varepsilon]=\frac{N-1}{N+1}$
($N=2$: 0,33; $N=10$: 0,82; $N\to\infty$: 1): kdo nabídne podle svého odhadu, v průměru přeplatí o $\frac{N-1}{N+1}$ šířky
šumu. Je to stejný mechanismus jako přeceňování nejlepší strategie z mnoha vyzkoušených (kap. 09).

---

## 7. Kyle a Glosten–Milgrom jako hry
Podrobné odvození viz **kap. 03** (nepřepisuji; zde jen herní rámec). Souhrn výsledků z kap. 03: Kyle (jedna aukce)
$\lambda=\sigma_v/(2\sigma_u)$, $\beta=\sigma_u/\sigma_v$, $\beta\lambda=\tfrac12$, ceny odhalí polovinu informace, $\Sigma_1=\tfrac12\Sigma_0$;
Glosten–Milgrom: $A=E[V\mid\text{nákup}]$, $B=E[V\mid\text{prodej}]$, spread $A-B=\gamma(V_H-V_L)$ pro $\pi=\tfrac12$.

**Herní čtení [moje interpretace nad výsledky kap. 03, ne čtená rovnice]:**
- **Kyle jako hra se signalizací.** Typ hráče: informovaný zná $v$ (soukromá informace), strategie $x(v)=\beta(v-p_0)$. Druhá strana (MM,
  v rovnováze několik soutěžících) volí cenovou funkci $p(y)=E[v\mid y]$ jako **nejlepší odpověď** na pozorovaný tok. Rovnováha
  je **Bayesova–Nashova (perfektní bayesovská)**: strategie informovaného je nejlepší odpověď na $\lambda$ a $\lambda$ je
  konzistentní s $\beta$ (z kap. 03: podmínky 1 a 2). Šumoví obchodníci nejsou hráči, ale **zakrývají signál**: čím více šumu,
  tím víc si informovaný může dovolit obchodovat ($\beta\propto\sigma_u$) a rovnováha je **částečně poolingová**
  (nejde o plně separující, protože $y=x+u$ nevyvede $v$ jednoznačně).
- **Glosten–Milgrom jako „nabídka v aukci se společnou hodnotou“.** MM kotuje ask jako $E[V\mid\text{nákup mě zasáhl}]$:
  **právě zásah protistranou je informace**, jako vítězství v aukci ve 6.2. Spread $A-B>0$ je **prokletí vítěze**, které MM
  nepřenáší na sebe, ale na ostatní. Soutěž (nulový očekávaný zisk) přenáší hodnotu do ceny. Z této analogie plyne kvalitativní závěr z kap. 03
  (kolaps trhu při velké asymetrii: ask nemá řešení při $\gamma=0{,}3$ v jejich příkladu) — **zde nezávisle neověřeno**.
- **Sekvenční aktualizace** v GM je přesně bayesovská aktualizace ze sekce 1 s obrazem „nákup = signál“: $\frac{\pi_+}{1-\pi_+}=\frac{\pi}{1-\pi}\cdot\frac{1+\gamma}{1-\gamma}$ (kap. 03, moje odvození tamtéž).

**Co hry neříkají:** nic o empirických hodnotách $\lambda$ a $\gamma$ na krypto perpetuálech; to je otevřená otázka kap. 03.

---

## Nesrovnalosti a chyby ve zdrojích
1. **Základ logaritmu a značení.** Kelly (1956) používá $\log_2$ a $p$ je pravděpodobnost **chyby** (správně je $q$); Thorp i obecná literatura
   dává $p$ výhru a $q$ prohru, a přirozený log. Při přenosu vzorců $G_{\max}=1+p\log p+q\log q$ do jiného značení se snadno
   prohodí $p$ a $q$; v bitech vs. nátech je rozdíl faktor $\ln 2$.
2. **Příkladové konstanty.** Berkeley uvádí v blackjackové tabulce „$p=0{,}51$“, ale hodnoty jsou přesně vzorce spojitého
   modelu (ověřeno výše), nikoli diskrétní sázky; v textu Thorpa je tentýž výsledek (P zdvojnásobení před zpoloviněním 2/3 a 8/9)
   dán vzorcem $(1-x)/(1-x/y)$. **Žádný rozpor v číslech**, jen odlišná interpretace (přesná vs. aproximace).
3. **$f_c$ vs. $2f^*$.** Thorp tvrdí „často $2f^*\approx f_c$“ (kritický zlomek, nad kterým je ruina skoro jistá): jen přibližně
   (pro minci $p=0{,}53$: $2f^*=0{,}12$ vs. $f_c=0{,}11971$ (vlastní výpočet; výtah uváděl 0,11973) — shodné na 2 platná místa). Rovnost platí přesně jen ve spojité aproximaci.
4. **Sekretářka: konvence $r$.** V Fergusonově sumarizaci se zapisuje „$(r-1)/(r-1)=1$ pro $r=1$“; správně $P_1=1/n$ (dosazení
   do vzorce dává $0\cdot\frac1{0}$). Kvůli indexaci „odmítnout $r-1$“ vs. „odmítnout $r$“ se u různých autorů liší $r_1$ o 1;
   moje numerická kontrola souhlasí s čtenou tabulkou ($n=3$: $r_1=2$).
5. **Rce vs. OCR.** Thorp (gwern) je OCR; vzorce a čísla ($f^*=m/ab$, příklad „po 8,32 letech 84 %“) jsou ze sumarizace; **„8,32 let/84 %“
   nejde bez kontextu ověřit a nepoužíváno.**
6. **Termín „Kelly“ vs. „growth-optimal“.** Berkeley uvádí jako „dobrou“ vlastnost „nikdy neriskuje ruinu“; platí jen při spojitém dělení
   a bez skoků — v diskrétním světě s limitem pozice a skoky (jako prop účet) je to **zavádějící**; sekce 4 to uvádí výslovně.
7. **Uzavřený vzorec první ceny.** Milgromovy slidy ho dle sumarizace nemají; $(n-1)/n\cdot v$ je moje odvození (ověřeno revenue equivalence).
8. **Limity metody.** Všechny zdroje čteny jen jako sumarizace WebFetch; **doslovný text tedy nebyl čten**. Chyby sumarizace
   nelze vyloučit (u Thorpa přímo oznámeno „OCR garbled“).

## Syntéza
1. Bayesovská aktualizace je sekvenční násobení věrohodností; pro nás znamená hlavně **smrštění** výsledků k priorům
   (40 % → 4–16 % v ilustraci). Plochý prior je silné tvrzení.
2. Kelly (1956): optimální růst = informace, kterou sázející má; bez ní žádný růst při férových kurzech.
3. $f^*=\mu/\sigma^2$, růst $g=f\mu-\tfrac12f^2\sigma^2$ a $c(2-c)$ pro frakci; nad $2f^*$ je růst záporný; šance
   propadu na $x$ je $x^{2/c-1}$.
4. Největší praktický problém Kelly je **chyba v $\mu$**; správná reakce je dosadit **posteriorní** střed a držet se pod
   plným Kelly (půl Kelly = 75 % růstu, ⅛ šance propadu na půlku).
5. **Prop účet není Kelly problém**: šance dosáhnout cíle před bariérou klesá s $f$; bez výhody je 50 % (v aritmetickém
   modelu) nezávisle na $f$; Kelly je horní mez, ne optimum.
6. Optimální zastavení = zpětná indukce; sekretářka dává $1/e$, ale její předpoklady v tržní praxi platí zřídka.
7. Prokletí vítěze (selekční zkreslení u maxima) je společný mechanismus: aukce, výběr nejlepší strategie, GM spread.
8. Kyle a GM jsou hry s neúplnou informací; spread je cena za adverse selection, která je formálně prokletí vítěze market makera.

## Implikace pro náš projekt
(BTC/ETH perp, denní horizont, prop účet, malé objemy; jen poznámka, nic testovat.)
- Velikost pozice **nikdy** z výběrového průměru: počítat s posteriorním (smrštěným) $\mu$ a s ním $f^*$; reálně pracovat
  s frakcí Kelly, a to s ohledem na limity prop firmy (denní limit je pevnější než Kelly).
- Pro prop účet porovnávat varianty velikosti podle $P_{\text{pass}}$ a $E[T]$, ne podle růstu; navíc vždy simulovat i hráče
  bez výhody (v7 zásada 5). Vzorec (4.1) je kontrola správnosti simulace, ne náhrada.
- Při výběru nejlepší z mnoha variant počítat s prokletím vítěze (viz kap. 09 a sekce 6.2).
- Malé objemy (~1e-6 denního objemu): z aukční/herní části nic nevyplývá pro vlastní dopad na cenu; vstup „kdo je protistrana“
  (adverse selection) viz kap. 03.

## Prostudované zdroje
| Zdroj | URL | Hloubka čtení |
|---|---|---|
| Kelly J.L. (1956), A New Interpretation of Information Rate, Bell Syst. Tech. J. 35(4) | https://homepage.sns.it/marmi/esameIUE/kelly.pdf | sumarizace WebFetch, vybrané vzorce (G, kanál, férové/nefér kurzy); nečteno doslova |
| Thorp E.O. (2006), The Kelly criterion in blackjack, sports betting and the stock market (kopie gwern.net) | https://www.Gwern.net/doc/statistics/decision/2006-thorp.pdf | sumarizace WebFetch, sekce 2, 3, 7 (OCR garbled); strana oxy.edu jen abstrakt |
| „Good and bad properties of the Kelly criterion“ (Berkeley kopie; autorství **[Z PAMĚTI – ověřit; cyklus 4: NEOVĚŘITELNÉ, stat.berkeley.edu zablokováno]**, pravděpodobně MacLean–Thorp–Ziemba) | https://www.stat.berkeley.edu/~aldous/157/Papers/Good_Bad_Kelly.pdf | sumarizace WebFetch, celý dokument v přehledu; tabulky okamžitě ověřeny vzorcem |
| Ferguson T.S., Optimal Stopping and Applications, kap. 2 „Finite Horizon Problems“ (UCLA) | https://www.math.ucla.edu/~tom/Stopping/sr2.pdf | sumarizace WebFetch, sekce o sekretářce a zpětné indukci; kap. 1 jen úvod (sr1.pdf) |
| Milgrom P., Econ 136 Lecture Notes (Stanford, 2005) | https://web.stanford.edu/~milgrom/Econ136/Econ%20136%20Lecture%20Notes%202005.pdf | sumarizace WebFetch, celé (0–120 000 znaků dvěma voláními); slidy |
| Murphy K., Conjugate Bayesian analysis of the Gaussian distribution | https://www.cs.ubc.ca/~murphyk/Papers/bayesGauss.pdf | sumarizace WebFetch, rce 19–36 |
| Kap. 03 (vnitřní), Kyle, Glosten–Milgrom | `knihovna/kvant/03-asymetricka-informace.md` | sekce 1, 3, nesrovnalosti (jen čtení) |
| MIT OCW 14.12 / Stanford aukce | – | **nečteno** (nahrazeno Milgromovými slidy) |
| Busseti, Ryu, Boyd (2016), Risk-Constrained Kelly Gambling, arXiv:1603.06183 (cyklus 4) | https://arxiv.org/pdf/1603.06183 | §3–4 přečteny pdftotext (doslovně): drawdown bound rov. (6), $\lambda=\log\beta/\log\alpha$ |

**Hloubka čtení po cyklu 4:** beze změny u původních řádků (sumarizace); stažení Kelly 1956, Thorp 2006, Berkeley, Ferguson, Milgrom, Murphy selhalo na síťové politice (HTTP 403).

## Otevřené otázky → další cyklus
1. **Kelly s parametrickou nejistotou a neznámým $\sigma$:** Baker & McHale (2013), Optimal betting under parameter uncertainty (Decision Analysis) **[Z PAMĚTI – ověřit]**.
2. **Kelly s omezením drawdownu / cílem do termínu:** Browne (1999) „Reaching goals by a deadline“ (Adv. Appl. Prob.), Grossman & Zhou (1993) (Math. Finance), Cvitanić & Karatzas (1995) **[Z PAMĚTI – ověřit]**;
   zejména časově omezený cíl (naše pravidlo časového limitu), který v sekci 4 chybí.
3. **Přesný tvar výplaty prop účtu** (poplatek, dělení zisku) a optimální velikost sázky při této výplatě — nutné z oficiálních stránek FTMO.
4. **Diskrétní model bariéry se skoky** (gap/slippage přes limit) místo Brownova pohybu.
5. **Common-value aukce a GM:** Milgrom & Weber (1982) „A theory of auctions and competitive bidding“ (Econometrica), Wilson (1977) **[Z PAMĚTI – ověřit]**; formální důkaz analogie ask = nabídka v aukci.
6. **Optimální zastavení s funding costs** (perp): Longstaff & Schwartz (2001) „Valuing American options by simulation“ (RFS) **[Z PAMĚTI – ověřit]** jako metoda pro numerickou hranici zastavení.
7. **Empirie:** velikost „prokletí vítěze“ u výběru strategií (Harvey–Liu a kol., viz kap. 09).

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/Velikost pozice|Velikost pozice]] · [[Mapa/Pojmy/Gamma a dealeři|Gamma a dealeři]] · [[Mapa/Pojmy/Propad účtu|Propad účtu]]
- **Vedlejší kapitoly:** [[knihovna/kvant/09-statistika-preuceni|09 Statistika backtestů a přeučení]] · [[knihovna/kvant/11-stochasticky-pocet|11 Stochastický počet a statistický aparát]] · [[knihovna/kvant/README|Kvantová znalostní báze („mozek“ – mikrostruktura, HFT,…]]
- **Zmiňuje:** [[knihovna/v7-poznatky-zscored|v7 Poznatky ze série TikTok @zscored (17. 12. 2026)]] · [[knihovna/kvant/03-asymetricka-informace|03 Asymetrická informace a adverse selection]]
- **Zmiňuje ji:** [[knihovna/kvant/README|Kvantová znalostní báze („mozek“ – mikrostruktura, HFT,…]]
<!-- /souvisi -->
