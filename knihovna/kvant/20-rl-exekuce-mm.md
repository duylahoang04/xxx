---
kapitola: 20
tema: Reinforcement learning pro exekuci a market making (formulace MDP, benchmarky, simulátory, přeučení, reward hacking, poctivé vyhodnocení)
cyklus: 4
datum: 2026-12-17
navazuje_na: 04 market making (AS, GLF), 05 optimální exekuce (AC), 09 statistika přeučení
---

# 20 RL pro exekuci a market making: kritický pohled

Pozn. k poctivosti: arXiv zdroje (Spooner a kol., Ning–Lin–Jaimungal, Hambly–Xu–Yang, ABIDES-Gym) jsem četl **doslova z PDF**
(`curl` + `pdftotext`, výřezy přes `grep`/`sed`). Nevmyvaka–Feng–Kearns (2006) a Gašperov a kol. (2021) se mi nepodařilo stáhnout
(hostitel blokován proxy); u nich mám jen **výtah z webového vyhledávání** a vše nad něj značím **[Z PAMĚTI – ověřit]**.
Odvození označená „moje“ jsou vlastní algebra z doslovně přepsaných vzorců, nikoli tvrzení autorů.

## 0. Jaký problém řešíme
Kap. 04 (Avellaneda–Stoikov, AS) a 05 (Almgren–Chriss, AC) dávají uzavřené řešení za silných předpokladů o dynamice
(Brownův mid, exponenciální intenzita plnění, lineární dopad). Reinforcement learning (RL) slibuje strategii „bez modelu“.
Otázky kapitoly:
1. Jak přesně se exekuce a market making zapíše jako MDP (stav, akce, odměna, inventářová penalizace) a co z formulace plyne?
2. Proti čemu se RL poctivě porovnává (AC, AS) a co znamená, když se porovnává jen proti TWAP či pevnému spreadu?
3. Co simulátor (replay historie vs. multiagentní simulace) systematicky zkresluje: dopad obchodu, reakce ostatních, fronta, poplatky?
4. Kde vzniká přeučení a reward hacking a jak vypadá vyhodnocení, kterému lze věřit?

---

## 1. Obecná formulace MDP (Hambly–Xu–Yang 2023, sekce 2 a 4.2/4.5)
Hloubka čtení: sekce Optimal Execution a Market Making + úvod do MDP/non-stationary RL, doslova (PDF, v4, 28. 2. 2023).

MDP je $(\mathcal S,\mathcal A,P,r,\gamma)$: agent v čase $t$ vidí stav $s_t$, zvolí akci $a_t$, dostane odměnu $r(s_t,a_t)$ a stav
přejde dle jádra $P(\cdot|s_t,a_t)$; cílem je politika maximalizující $E\sum_t\gamma^{t}r_t$. Výslovně autoři (kap. 2.5.5) uvádějí,
že finanční data jsou **nestacionární** (časově proměnná jádra $P_{k,t}$ i odměny $r_{k,t}$), zatímco většina RL teorie
(např. konvergence Q-learningu, Thm. 2.2 v přehledu) předpokládá stacionaritu. To je první strukturální trhlina mezi
teorií RL a finančním použitím.

Typické volby podle přehledu (shrnutí literatury, ne vlastní experiment autorů):
- **Exekuce:** stav = čas, zbývající zásoba, (mid)cena/spread, minulé výnosy; akce = množství tržním příkazem a/nebo cenová hladina limitního příkazu;
  odměna = peněžní příjem, implementation shortfall, PnL, Sharpe; benchmarky = AC, TWAP, VWAP, Submit-and-Leave.
- **Market making:** stav = bid/ask, zásoba, nerovnováha knihy, volatilita; akce = spread (kotace); odměna = PnL s inventářovou cenou.
- Přehled uvádí (z cizích prací, nečteno zdrojově) např. zlepšení implementation shortfallu AC o „až 10,3 %“ při kombinaci AC+Q-learning
  (ref. [113] v přehledu) a „20–30 % vyšší terminální bohatství při ~60 % inventářového rizika“ u MM s adverzním protivníkem (ref. [89]).
  **Tato čísla jsou z druhé ruky** (přehledový text), nečetl jsem původní studie ani jejich protokol testování.

### 1.1 Analytický rámec, proti kterému se RL měří (doslovné přepsání z Hambly–Xu–Yang)
AC: $S_t=S_{t-1}+\sigma\xi_t-g(u_t)$, $q_t=q_{t-1}-u_t$, provedená cena $\tilde S_t=S_{t-1}-h(u_t)$, náklad
$C=q_0S_0-\sum_t u_t\tilde S_t$ s
$$E[C]=\sum_{t=1}^T\big[q_tg(u_t)+u_th(u_t)\big],\qquad \mathrm{Var}(C)=\sigma^2\sum_{t=1}^Tq_t^2,\qquad \min_{\{u_t\}}E[C]+\lambda\mathrm{Var}(C).$$
Pro $g(u)=\gamma u$, $h(u)=\eta u$ přepisují řešení (přehled, rov. 4.1 a text nad ním)
$u_j=\frac{2\sinh(\kappa/2)}{\sinh(\kappa T)}\cosh\!\big(\kappa(T-t_{j-1/2})\big)q_0$, $q_j=\frac{\sinh\kappa(T-t_j)}{\sinh\kappa T}q_0$,
$\kappa=\cosh^{-1}(\tilde\kappa^2/2+1)$, $\tilde\kappa^2=\frac{\lambda\sigma^2}{\eta(1-\gamma/(2\eta))}$. Shoduje se s kap. 05 (tam $\tilde\eta=\eta-\tfrac12\gamma\tau$,
tj. zde implicitně $\tau=1$; v přehledu proměnná $\tau$ chybí, viz Nesrovnalosti). Přehled sám konstatuje, že AC je **předem naplánovaná** trajektorie
nereagující na tržní podmínky, a že špatná specifikace dynamiky a dopadu vede ke ztrátám; to je jeho motivace pro RL.

AS (přehled, rov. 4.5–4.10): $dS_t=\sigma dW_t$, $\lambda^{a,b}(\delta)=Ae^{-k\delta}$, CARA užitek, HJB (4.10). Přehled správně dodává, že uzavřená řešení existují
jen pro málo užitkových funkcí (CARA, CRRA, kvadratická) a vyžadují „plnou analytickou specifikaci“ trhu.

**Důsledek pro hodnocení (moje):** AC a AS jsou řešení **konkrétního MDP** s dokonale známou dynamikou. Optimální politika AS
závisí na stavu jen přes $(q,t)$ (kap. 04: $r=s-q\gamma\sigma^2(T-t)$, spread $\gamma\sigma^2(T-t)+\frac2\gamma\ln(1+\gamma/k)$);
optimální politika AC je deterministická funkce $(t,q)$. Má-li RL přidat hodnotu, musí **svět obsahovat strukturu navíc**
(nerovnováhu knihy, předvídatelnost ceny, nestacionaritu), kterou analytický model ignoruje. Když ji svět nemá, nejlepší, co RL
může dosáhnout, je AS/AC politika a vše „nad“ ní je šum nebo chyba simulátoru.

---

## 2. Exekuce jako MDP: Ning, Lin, Jaimungal (arXiv 1812.06600v?, publ. Quantitative Finance 2021 [Z PAMĚTI – ověřit])
Hloubka čtení: abstrakt, sekce 2–7 (model, odměna, trénink, výsledky, Tab. 1) a závěr doslova; přílohy nečteny.

### 2.1 Formulace (doslova)
- Prodat $q_0$ kusů v $[0,T]$, $q_T=0$; rozhodnutí v $N$ periodách $T_0<\dots<T_{N-1}$; obchoduje se **každou sekundu** rovnoměrně
  uvnitř periody, $\Delta t=1$ s. V experimentech $q_0=20$ lotů (1 lot = 100 akcií), $T=1$ hodina, $N=5$ period.
- **Stav:** vždy čas $t$ a zbývající zásoba $q_t$; dále „transformovaná cena“ $\tilde P$ (mid minus mid na začátku hodiny, afinně do $[-1,1]$)
  a kvadratická variace předchozí periody $QV_{T_k}=\sum_i(p_{t_{k-1,i}}-p_{t_{k-1,i-1}})^2$ (rov. 6.1). Varianty příznaků: TI, TIP, TIPQV.
- **Akce:** $x_t\in[0,q_t]$ celé číslo (nebo násobek), jen **tržní příkazy**, prodej. Autoři výslovně uvádějí, že omezení na tržní příkazy je suboptimální.
- **Odměna za sekundu** (rov. 3.1): $\check R_{k,i}=q_{t_{k,i}}\big(p_{t_{k,i+1}}-p_{t_{k,i}}\big)-a\big(\tfrac{x_{T_k}}{M_k}\big)^2$,
  kde $M_k$ je počet sekund periody; $a$ je kvadratická pokuta za velikost provedení (náhrada za dopad a „procházení knihou“).
  Součet přes všechny sekundy (rov. 3.4) se přes sumaci po částech ($q_T=0$) redukuje na
  $$\sum_{k,i}\check R_{k,i}=-q_0p_0+\sum_{k,i}\Big\{p_{t_{k,i+1}}\tfrac{x_{T_k}}{M_k}-a\big(\tfrac{x_{T_k}}{M_k}\big)^2\Big\},$$
  tj. „tržba minus pokuta“ (autoři: „the total reward is the amount sold at each time period less a penalty“).
- **Učení:** Double DQN s experience replay, dvě sítě (hlavní/cílová), $\gamma=0{,}99$, $a=0{,}01$, aktualizace cílové sítě po $\rho=15$ iteracích,
  paměť $N=10\,000$; ztráta (rov. 4.1) $L(\theta;\vartheta_T)=\sum_j\big(r_{(j)}+\gamma\max_{x'}Q(s^{s,x}_{(j)},x'|\vartheta_T)-Q(s_{(j)},x_{(j)}|\theta)\big)^2$;
  Double DQN odděluje výběr akce (hlavní síť) od ohodnocení (cílová síť) (rov. 4.2). Do $T+\Delta T$ se přidá jedna sekunda,
  aby se zbytek likvidoval; autoři přiznávají, že omezení „prodat vše“ není striktně vynuceno.
- **Data:** 2. 1. 2017–30. 3. 2018, plná kniha, mid na konci každé sekundy, deváti titulům (AAPL, AMZN, FB, GOOG, INTC, MSFT, NTAP, SMH, VOD),
  hodiny 11–12, 12–13, 13–14 zvlášť. Nejvolatilnější části dne vyloučeny.
- **Benchmark:** TWAP; metrika $\Delta P\&L_b=\frac{P\&L^{model}_b-P\&L^{TWAP}_b}{P\&L^{TWAP}_b}\cdot10^4$ (bp), kde (rov. 7.1)
  $P\&L_b=\sum_{k,i}\big(x_{t_{k,i}}p_{t_{k,i}}-a(x_{T_k}/M_k)^2\big)$ a $p$ je **mid**.

### 2.2 Výsledky (Tab. 1, Δ P&L vůči TWAP v bp; medián / průměr / směr. odch. / GLR / P(Δ>0))
| titul | TIP | TIPQV |
|---|---|---|
| AAPL | 2,92 / 2,85 / 6,1 / 1,0 / 77,4 % | 2,68 / 2,68 / 5,3 / 1,2 / 76,2 % |
| AMZN | 0,06 / −0,28 / 11,3 / 0,9 / 50,1 % | −0,02 / −0,15 / 11,7 / 1,0 / 49,9 % |
| FB | 2,61 / 2,52 / 7,6 / 1,2 / 68,1 % | 2,29 / 2,26 / 8,3 / 1,1 / 64,3 % |
| GOOG | −0,59 / 0,21 / 7,4 / 1,3 / 45,7 % | −0,40 / 0,05 / 11,2 / 1,1 / 47,2 % |
| INTC | 11,63 / 11,08 / 5,6 / 2,5 / 95,8 % | 11,96 / 11,40 / 4,0 / 3,6 / 97,8 % |
| MSFT | 5,97 / 5,93 / 3,0 / 3,1 / 97,4 % | 5,89 / 5,95 / 3,8 / 2,8 / 94,8 % |
| NTAP | 10,13 / 9,62 / 5,0 / 1,8 / 96,4 % | 10,05 / 9,64 / 5,0 / 2,1 / 96,2 % |
| SMH | 3,80 / 2,67 / 6,7 / 1,0 / 73,5 % | 4,90 / 4,86 / 3,9 / 2,1 / 91,8 % |
| VOD | 14,68 / 13,99 / 5,2 / 4,1 / 97,8 % | 15,72 / 15,43 / 3,1 / 18,6 / 99,2 % |

Závěr autorů: lepší než TWAP u 7 z 9 titulů; AMZN a GOOG bez zlepšení.

### 2.3 Kritické čtení (moje)
**(a) Pod martingalem je zlepšení proti TWAP možné jen z předvídatelnosti ceny.** Identita (3.4) dává
$\sum_t p_{t+1}x_t=q_0p_0+\sum_tq_t(p_{t+1}-p_t)$. Je-li $p$ martingal a $q_t$ adaptovaná, je střední hodnota druhého členu nulová
pro **každou** přípustnou politiku. Očekávaná tržba je tedy $q_0p_0$ bez ohledu na politiku a jediný rozdíl dělá pokuta
$a\sum x^2$, kterou při pevném $\sum x=q_0$ minimalizuje rovnoměrný prodej (Jensen), tedy **TWAP je optimum**. To odpovídá tvrzení v textu
(„TWAP je optimální, je-li cena martingal“). Důsledek: kladné $\Delta P\&L$ musí pocházet z toho, že cena v datech **není** martingal
(mean-reverze v rámci hodiny, struktura mid ceny), nebo z in-sample učení. Samotný příznak „cena − cena na začátku hodiny“ a výsledek
„vyšší cena → prodávat víc“ (Obr. 4, sekce 7.3.2) znamená sázku na návrat k průměru. To není „optimální exekuce“ v smyslu AC,
ale **alfa strategie** zabalená do exekuce.
**(b) Mid-price PnL neobsahuje spread ani procházení knihou.** P&L (7.1) používá mid; náklady jsou jen člen $a(x/M)^2$.
Hodnota $a=0{,}01$ je volba (sekce 5.2: „vybraná podle likvidity a odhadovaných nákladů“, bez kalibrace v textu, který jsem četl).
Jednotky $x$ (loty vs. akcie) text výslovně nespecifikuje; pro ilustraci (ODHAD, cena 100 USD, 2000 akcií, tj. tržba 200 000 USD, 1 bp = 20 USD):
při jednotkách „akcie“ a rovnoměrném prodeji ($0{,}556$ ks/s) vychází pokuta za hodinu $\approx11$ USD (~0,6 bp); při jednotkách „loty“ ~$10^{-3}$ USD
(nulová). Zlepšení 10–15 bp u INTC/VOD/NTAP je řádově srovnatelné s hodnotou, kterou parametr $a$ určuje, nebo ji převyšuje; kalibrace $a$ proti reálnému dopadu (kap. 05, Almgren a kol. 2005) tu chybí.
**(c) Benchmark TWAP je slabý.** TWAP je AC pro $\lambda=0$ (kap. 05). Riziko-averzní AC ($\lambda>0$) předprodává (rov. $q_j\propto\sinh\kappa(T-t_j)$).
Srovnání s AC (naladěným) autoři neprovedli; podle přehledu to udělaly jiné práce [113, 111].
**(d) Vyhodnocení.** V textu, který jsem četl, nenacházím popis **rozdělení na trénovací a testovací data** ani
počet dní; pre-trénink prý používá „náhodné intervaly z celého datasetu“ (sekce 5.3) a hyperparametry „nelze ladit křížovou validací“ (sekce 5.2).
Neumím tedy říct, zda Tab. 1 je out-of-sample. Tabulka také uvádí 9 titulů × 2 sady příznaků (18 pokusů) bez korekce na více testování (kap. 09).
**(e) Dopad vlastních obchodů.** Autoři v 2.2 předpokládají, že akce **neovlivní** cenu při trénování, a že se to při online učení naučí. To znamená, že
simulátor je přehrání historie; viz sekce 4.

---

## 3. Market making jako MDP: Spooner, Fearnley, Savani, Koukorinis (arXiv 1804.04216, AAMAS 2018 [Z PAMĚTI – ověřit])
Hloubka čtení: abstrakt, sekce 3–6 (simulátor, agent, odměna, stav, výsledky, Tab. 6) doslova; Tab. 2/5/7 jen výřezy.

### 3.1 Formulace (doslova)
- **Data/simulátor:** rekonstrukce knihy z historie, 10 titulů ze 4 sektorů, leden–srpen 2010, sleduje se prvních 5 cenových hladin.
  „Simulované příkazy agenta **nemohou ovlivnit trh**“; autoři argumentují, že jsou malé vůči obratu. Zrušení příkazů: protože se ví jen agregovaný objem,
  předpokládá se, že zrušení jsou **rovnoměrně rozložena ve frontě** (pravděpodobnost, že zrušený příkaz byl před agentem, je úměrná objemu před agentem).
  Budoucí práce (bod 5 závěru): zkoumat **poplatky, rebaty a latenci**; v simulátoru tedy nejsou.
- **Akce:** 10 diskrétních akcí (Tab. 1): dvojice kotací (ask $\theta^a$, bid $\theta^b$) v násobcích spreadu (např. 1–5, plus „asymetrické“ varianty), plus akce 9 =
  tržní příkaz likvidující zásobu ($-\alpha\cdot\mathrm{Inv}$). Pevná velikost příkazu; limity zásoby $\pm10\,000$ (Tab. 2).
- **Stav:** agent-state (zásoba, aktivní vzdálenosti kotací) a market-state (spread, změna midu, nerovnováha knihy/fronty, signed volume, volatilita, RSI);
  aproximace lineární kombinací tile-codings, algoritmus SARSA s eligibility traces; příznaky a váhy kombinace ladil **genetický algoritmus**.
- **Odměna.** S $\psi^a=\mathrm{Matched}^a\cdot(p^a-m)$, $\psi^b=\mathrm{Matched}^b\cdot(m-p^b)$ a zásobou $\mathrm{Inv}$ platí
  - (3) $\Psi(t_i)=\psi^a+\psi^b+\mathrm{Inv}(t_i)\Delta m(t_i)$, (4) $r_i=\Psi$ (nedampovaný PnL),
  - (5) symetricky dampovaný: $r_i=\Psi-\eta\,\mathrm{Inv}\,\Delta m$,
  - (6) asymetricky dampovaný: $r_i=\Psi-\max[0,\eta\,\mathrm{Inv}\,\Delta m]$.
  Autoři: „přirozená“ odměna PnL vede k nestabilitě učení a k špatnému out-of-sample výkonu; dampování má potlačit trend-following a posílit zisk ze spreadu.
- **Vyhodnocení:** chronologické rozdělení train/test, zvláštní validační sady pro hyperparametry a pro srovnání agentů; metrika „normalizovaný denní PnL“
  = zisk / průměrný spread (v jednotkách $10^4$), a průměrná absolutní pozice MAP.

### 3.2 Moje odvození: co dampování doopravdy dělá
Označme $Z=\mathrm{Inv}\,\Delta m$ ($\mathrm{Inv}$ je známo před $\Delta m$).
- Symetricky: $r=\psi+(1-\eta)Z$. Je-li $\Delta m$ martingalová diference, $E[Z|\mathcal F]=0$, takže **střední hodnota odměny se nezmění**; mění se jen rozptyl,
  $(1-\eta)^2\mathrm{Inv}^2\sigma_m^2$. Pro $\eta=1$ agent o riziku zásoby **vůbec nevidí**. Symetrické dampování tedy rizikovou averzi neřeší, spíš ji maže. To odpovídá nálezu autorů, že
  symetrické dampování „zhoršilo chyby základního agenta“.
- Asymetricky: $r=\psi+Z-\max(0,\eta Z)$. Pro $\Delta m\sim N(0,\sigma_m^2)$ nezávislé na $\mathrm{Inv}$ je $E[\max(0,\eta Z)]=\eta|\mathrm{Inv}|\sigma_m/\sqrt{2\pi}$, tj. **očekávaná odměna je
  PnL minus lineární penalizace $|{\rm Inv}|$**, $E[r]=E[\psi]-\frac{\eta\sigma_m}{\sqrt{2\pi}}|\mathrm{Inv}|$. (Platí jen pro gaussovské a nezávislé přírůstky; pro těžké chvosty a závislost na zásobě ne.)
  Tvar penalizace je tedy **lineární v $|q|$**, kdežto AS/CARA dává v kap. 04 **kvadratickou** ($\tfrac12\gamma\sigma^2q^2$ v aproximaci střední–rozptyl [moje, ne doslovně z kap. 04]).
  Přehled (Hambly) u příbuzné práce zmiňuje „absolutní inventářovou penalizaci s interpretací Value at Risk“, shoduje se kvalitativně.
- Důsledek: **odměna už není PnL**. Politika naučená na $r$ optimalizuje jiný cíl, než kterým se vyhodnocuje (PnL). Zlepšení out-of-sample
  PnL v Tab. 5 je empirický nález, ne záruka; optimální $\eta$ („okolo 0,1“, „od 0,05 se mění politika“) je hyperparametr ladící na validaci (a závisí na titulu: „přesná hodnota $\eta$ se mezi tituly liší“).
  Tato úprava **není** potenciálová (shaping bez změny optimální politiky platí jen pro potenciálové členy, Ng–Harada–Russell 1999 [Z PAMĚTI – ověřit]), takže optimální politiku skutečně mění.

### 3.3 Výsledky (Tab. 6; normalizovaný denní PnL v $10^4$ spreadů ± směr. odch.; MAP v kusech)
| titul | MMMW (Abernethy–Kale) | pevný $\theta^{a,b}=5$ | konsolidovaný agent |
|---|---|---|---|
| CRDI.MI | −1,44 ± 22,78 / 7814 | −0,14 ± 1,63 / 205 | 0,15 ± 0,59 / 1 |
| GASI.MI | −1,86 ± 9,22 / 5743 | 0,01 ± 1,36 / 352 | 0,00 ± 1,01 / 33 |
| GSK.L | −3,36 ± 13,75 / 8181 | 0,95 ± 2,86 / 1342 | 7,32 ± 7,23 / 57 |
| HSBA.L | 1,66 ± 22,48 / 7330 | 2,80 ± 10,30 / 2678 | 15,43 ± 13,01 / 104 |
| ING.AS | −6,53 ± 41,85 / 7997 | 3,44 ± 23,24 / 2508 | −3,21 ± 29,05 / 10 |
| LGEN.L | −0,03 ± 11,42 / 5386 | 0,84 ± 2,45 / 986 | 4,52 ± 8,29 / 229 |
| LSE.L | −2,54 ± 4,50 / 4684 | 0,20 ± 0,63 / 382 | 1,83 ± 3,32 / 72 |
| NOK1V.HE | −0,97 ± 8,20 / 5991 | −0,52 ± 4,16 / 274 | −5,28 ± 33,42 / 31 |
| SAN.MC | −2,53 ± 26,51 / 8865 | 1,52 ± 11,64 / 3021 | 5,67 ± 13,41 / 4 |
| VOD.L | 1,80 ± 22,83 / 7283 | 1,26 ± 4,60 / 1906 | 5,02 ± 6,35 / 46 |

(MAP ve formátu průměr ± odchylka je u každého sloupce zkrácen na průměr; v PDF je navíc ± MAD. Opraveno po kontrolním čtení: SAN.MC MMMW MAP 8865.)
Čtení: konsolidovaný agent je lepší než pevný spread u 7–8 z 10 titulů (kladný průměr), ale **ING.AS a NOK1V.HE jsou záporné** a GASI.MI nula;
směrodatné odchylky často převyšují průměr. V Obr. 5 (HSBA.L) vychází osa testu na přibližně 40 dní (ODHAD z osy grafu), pak je standardní chyba průměru
$\approx13{,}01/\sqrt{40}\approx2{,}1$, tedy HSBA t$\approx$7 a CRDI ($0{,}59/\sqrt{40}\approx0{,}09$) t$\approx$1,6; to je hrubý ODHAD bez korekce na autokorelaci a na 10 titulů × stovky ladicích konfigurací (kap. 09).
MMMW u autorů dopadl hůř než v původní práci Abernethy–Kale; Spooner a kol. to připisují méně realistické simulaci původní práce, což je ale hypotéza, ne test.

---

## 4. Simulátory a jejich bias

### 4.1 Replay historie (Nevmyvaka 2006; Spooner 2018; Ning 2018)
Společné rysy a zkreslení:
1. **Žádný vlastní dopad.** Spooner: „příkazy agenta nemohou ovlivnit trh“; Ning (2.2): trénink bez vlivu akcí na cenu. U MM tím mizí
   **adverzní selekce způsobená vlastní kotací** (ostatní reagují na vaši kotaci) a **permanentní dopad**; u exekuce mizí AC-člen $\gamma$ (kap. 05, Almgren a kol. 2005,
   dopad se škáluje přibližně odmocninou, kap. 05 sekce 2 a 6) a placeno je jen kvadratickou pokutou.
2. **Fronta a fill.** Rovnoměrné rozdělení zrušení (Spooner) je modelový předpoklad; skutečná pravděpodobnost plnění závisí na pozici ve frontě (kap. 07) a na informovanosti toku.
   Zkreslení typicky **nadhodnocuje plnění „dobrých“ příkazů** (u zlých/informovaných příkazů se plní častěji, než simulátor ukáže), tj. přeceňuje spread capture (ODHAD směru, neměřeno v mých zdrojích).
3. **Náklady a latence.** Spooner: poplatky, rebaty a latence nejsou v simulátoru (bod 5 budoucí práce). Ning: spread a procházení knihy nahrazeny parametrem $a$.
4. **Nestacionarita.** Jeden režim v trénovacím období; Spooner trénují na období leden–srpen 2010, tedy rok po krizi 2008–09 a **před** flash crashem 6. 5. 2010 v rozsahu dat (data zahrnují květen 2010; zda ji autoři vyřadili, jsem nenašel).
5. **Argument „malé objemy“.** Spooner a Ning ho používají k ospravedlnění ignorování dopadu. Pro náš projekt platí podobně (~$10^{-6}$ denního objemu), ale kritická je pak otázka, **jestli RL vůbec potřebujeme**: pokud je dopad nulový, jediné, co RL zbývá, je předvídání ceny/toku (viz 2.3a).

### 4.2 Multiagentní simulace: ABIDES-Gym (Amrouni, Moulin, Vann, Vyetrenko, Balch, Veloso; ICAIF 2021; arXiv 2110.14771v1)
Hloubka čtení: abstrakt, sekce 1–4.2, 5.2, 6, závěr doslova; sekce 5.1 (Daily Investor) jen text kolem odměny.

- Princip: obalení diskrétně-událostní multiagentní simulace ABIDES do rozhraní OpenAI Gym; „experimentální agent“ je jeden z agentů, ostatní („value“, „momentum“, …)
  jsou pravidlová pozadí. Přechod stavu $s_t\to s_{t+1}$ vzniká **simulací všech agentů**, takže akce agenta ovlivní trh. Autoři to uvádějí jako důvod proti replayi:
  „replay předpokládá, že obchody experimentálního agenta neovlivní budoucí ceny; to by znamenalo, že RL je zbytečné, protože akce nemají vliv na prostředí.“
- **Exekuční prostředí:** výchozí `parentOrderSize`=20000, okno 4 h, `childOrderSize`=50, agent se budí každých 10 s od 9:35, akce např. „DO NOTHING“, tržní/limitní příkaz;
  odměna za krok $\mathrm{reward}_t=\mathrm{PNL}_t/\mathrm{parentOrderSize}$, $\mathrm{PNL}_t=\sum_{o\in O_t}\mathrm{num_{side}}\,(\mathrm{entryPrice}-\mathrm{fillPrice}_o)\,\mathrm{quantity}_o$
  (**doslovně: $\mathrm{num_{side}}=1$ pro nákup, jinak $0$**), koncová pokuta $|\mathrm{penalty}\times(\mathrm{parentOrderSize}-\sum\mathrm{quantity})|$ s `penalty`=100 za neprovedený kus.
- **Daily Investor:** odměna = změna „mark-to-market“ $\mathrm{cash}_t+\mathrm{holdings}_t\cdot\mathrm{lastTransaction}_t$, akce BUY/HOLD/SELL tržním příkazem fixní velikosti (100).
- Experiment: DQN se učí tak, že průměrná odměna se blíží nule (= nízké náklady). Autoři: „pozitivní špičky jsou vysvětleny vzácným **nerealistickým chováním syntetického trhu**.“ Žádné vyhodnocení proti AC/TWAP/VWAP v tomto článku nebylo.

Kritické čtení (moje):
- Simulátor mění otázku z „je moje kopie historie věrná“ na „je **model reakce** pozadí věrný“. Dopad v ABIDES je to, co plyne z pravidel pozadí agentů, a **ne** z kalibrace
  na empirický zákon dopadu (odmocninový dopad, kap. 05/02). Nikde v přečtených částech nevidím, že by dopad a poplatky v prostředí byly kalibrovány na reálná čísla (související práce
  Vyetrenko a kol. 2019 „Get Real“ o realismu simulace je citována; nečteno).
- Tvrzení „replay → RL zbytečné“ je **příliš silné**: i bez dopadu je exekuce sekvenční rozhodování se zásobou a termínem, a Ning ukazuje, že politika závislá na stavu je dobře definovaná.
  Po mých úvahách (2.3a) je ale pravda, že bez dopadu a při martingalu RL nemá co přidat.
- Pokud ABIDES-Gym obsahuje agenty s pravidly (momentum, value), RL **objeví a vykoriní zákonitosti těchto pravidel**; to je přeučení na simulátor v čisté podobě (sekce 5).
- Přepis $\mathrm{num_{side}}=0$ pro prodej by dal nulovou odměnu při prodeji; buď jde o překlep v článku (správně $\pm1$), nebo o chybu v popisu (viz Nesrovnalosti).

---

## 5. Přeučení na simulátor, reward hacking, nestacionarita
1. **Přeučení na simulátor vs. přeučení na data.** U replaye přeučujeme na jednu historii (1 realizace trhu); u multiagentního simulátoru na vlastní pravidla pozadí a jeho náhodnost
   (semena v ABIDES-Gym: 1, 2, 3 jsou „počáteční semena prostředí“). Politika dobrá v simulátoru, který je jen „možný svět“, nemusí fungovat v reálném; to je tzv. sim-to-real gap
   (termín z RL literatury [Z PAMĚTI – ověřit]; v mých čtených zdrojích není definován).
2. **Rozsah ladění.** Spooner: genetický algoritmus hledal kombinaci příznaků, zpoždění a vah (sekce 5), hodnota $\eta$ se ladí, algoritmus (Q-learning/SARSA/double Q/eligibility traces)
   se mění; Ning: příznaky TIP/TIPQV, $a$, $\rho$, velikost paměti. Každá volba je „pokus“ ve smyslu kap. 09: **Deflated Sharpe/PBO** je nutné počítat s $N$=počet všech vyzkoušených konfigurací.
   Obě studie $N$ neuvádějí.
3. **Reward hacking (moje definice pro účel kapitoly):** agent maximalizuje zadanou odměnu způsobem, který se rozchází s cílem uživatele. Konkrétní příklady z četby:
   - Ning: odměna používá mid, takže agent „nemusí“ platit spread; učí se jen přesouvat prodej podle ceny (viz 2.3a–b). Pokuta $a$ kvadratická, takže rozkládá prodej, ale nevynucuje likvidaci
     (tvrdé omezení není vynuceno, jen „pro rozumné $a$“).
   - Spooner: odměna $\neq$ PnL (3.2). Hybridní odměna zvýhodňuje nízkou zásobu a sběr spreadu; agent s MAP 1–229 kusů je ale měřen na PnL,
     což je legitimní, protože cíl (nižší riziko) je vyjádřen v MAP, ne v PnL; přesto tím **laděný $\eta$ dostává informaci z validační sady**.
   - ABIDES-Gym: pokuta 100 za neprovedený kus je u ceny kolem desítek až stovek USD silně motivující k dokončení objednávky; agent se naučí „dokončit za každou cenu“ (ODHAD, nemám numerický test).
   - Obecně: pokud simulátor nemá dopad, **agent může zdánlivě „zdarma“ obchodovat velkou velikost** (Spooner: MMMW drží zásobu až ~8 000 kusů a výsledek je záporný).
4. **Nestacionarita** (Hambly kap. 2.5.5): politika naučená na období A je optimální v $P_A$; po změně režimu (spread, volatilita, struktura knihy) neplatí. Přehled uvádí
   nestacionární RL (s „regretem“ závislým na variaci prostředí), ale konkrétní finanční aplikace s garancí jsem v přečtených částech nenašel.
5. **Nevmyvaka–Feng–Kearns 2006** (výtah z webového vyhledávání: první velká empirická aplikace RL na optimalizovanou exekuci, 1,5 roku NASDAQ dat s milisekundovým rozlišením,
   rozdělení **12 měsíců trénink / 6 měsíců test**). Z paměti [Z PAMĚTI – ověřit]: stav = čas, zbývající zásoba + tržní proměnné; akce = cenová hladina limitního příkazu; srovnání proti
   „submit and leave“; deklarované zlepšení nákladů exekuce v desítkách procent. Hambly (4.2) shrnuje: „významné zlepšení proti Submit-and-Leave v obchodních nákladech“; číslo nepřebírám.
   Metodicky je to **nejčistší design** z přečtených (explicitní out-of-time test), ale stále replay bez vlastního dopadu a bez AC benchmarku.
6. **Přehled Gašperov a kol. (Mathematics 2021, 9(21), 2689)**: z vyhledávání vím, že jde o přehled RL pro optimální market making a že uvádí „lepší výkon, měřeno rizikově očištěným výnosem, než
   standardní strategie z analytických modelů“. Nečetl jsem; **arXiv ID neexistuje (nenalezeno)**, preprint s podobným názvem (Selser a kol., arXiv 2104.04036) je jiná práce. Nepoužívám.

---

## 6. Poctivé vyhodnocení RL exekuce / MM (checklist odvozený z kritiky výše)
1. **Test obnovy analytiky:** RL trénovat v syntetickém světě přesně podle AS (resp. AC); naučená politika musí konvergovat k $\delta^{a,b}(q,t)$ (resp. $x(t)$) z kap. 04/05.
   Pokud ne, algoritmus/ladění je vadné, ještě než se řeší reálná data. Autoři čtených prací tento test neuvádějí (nenašel jsem).
2. **Správný benchmark:** AC s kalibrovaným $\lambda$, $\eta$, $\gamma$ (ne TWAP), AS/GLF s kalibrovanými $A,k,\sigma,\gamma$ (ne „pevný spread 5“).
   Rozdíl RL − analytika je cenný, rozdíl RL − „hloupá“ strategie ne.
3. **Odměna = cíl vyhodnocení,** nebo explicitní důkaz, že úprava odměny nemění optimální politiku (potenciálové členy), nebo oddělená validace $\eta$ od testu.
4. **Plný nákladový model** v testu: spread, poplatky/rebaty, slippage, procházení knihou, latence, fronta (kap. 07, 08). Citlivostní analýza: zhoršit plnění a náklady o 25/50 % (ODHAD rozumného testu).
5. **Out-of-time + out-of-regime test** (jako Nevmyvaka 12/6 měsíců; Spooner chronologicky), uzamčený před laděním, **opakovaná semena** a interval spolehlivosti.
6. **Korekce na vícenásobné pokusy** (kap. 09): zahrnout počet příznaků, $\eta$, $a$, architektur, semen a časů zastavení; DSR/PBO.
7. **Stresové scénáře** (flash crash, změna spreadu, vypnutí dopadu / zapnutí odmocninového dopadu) a **kontrola mean-reverze**: u exekuce ověřit, zda zlepšení nepochází z jediného příznaku ceny (ablace jako TI vs. TIP v Ning).
8. **Měřit i to, co RL zhoršuje:** rozptyl (Ning: GLR, P(Δ>0)), MAP, ocasy.

---

## Nesrovnalosti a chyby ve zdrojích
- **Hambly–Xu–Yang, MM (rov. 4.7–4.10):** text definuje $\delta^b_t=S_t-S^b_t$ a **$\delta^a_t=S_t-S^a_t$**, ale cash rov. (4.8) $dX=(S+\delta^a)dN^a-(S-\delta^b)dN^b$ i AS vyžadují $\delta^a=S^a-S$. Znaménko u $\delta^a$ je překlep. V HJB (4.10) je místo $V$ použito $u(s,x,q,t)$.
- **Hambly–Xu–Yang, AC:** $\tilde\kappa^2=\lambda\sigma^2/(\eta(1-\gamma/(2\eta)))$ bez $\tau$ (implicitně $\tau=1$); číslo rovnice (4.1) je u $q_j$ a ne u $u_j$.
- **Hambly o Spooner a kol.:** píše, že odměna je „součet symetricky dampovaného PnL a inventářového nákladu“; Spooner v rov. (5)–(6) a v sekci o konsolidovaném agentovi používá **asymetricky** dampovaný PnL (symetrické dampování je v jejich testu horší).
- **Ning, rov. (3.1) vs. (7.1):** odměna používá cenu na konci sekundy $p_{t_{k,i+1}}$ (a zásobu $q$), metrika $P\&L$ cenu na začátku $p_{t_{k,i}}$ a $x_{t_{k,i}}$ místo $x_{T_k}/M_k$; podle sumace po částech se liší o posun o jednu sekundu (nepodstatné, ale odměna a metrika nejsou totéž).
  Také věta „adding quadratic variation generally improves“ je v Tab. 1 podpořena jen částečně: průměr je horší u AAPL (2,85→2,68), FB (2,52→2,26), GOOG (0,21→0,05) a stejný u MSFT/NTAP; zřetelné zlepšení je jen u SMH (2,67→4,86) a VOD (13,99→15,43), malé u INTC a AMZN.
  Věta v závěru obsahuje nedokončenou frázi („…to account for the hard constraints as well as the .“).
- **Ning, abstrakt vs. omezení:** tvrdí „stringent model assumptions“ u analytických metod, ale sám předpokládá nulový dopad akcí a mid-PnL; „volnost od modelu“ je tedy relativní.
- **ABIDES-Gym:** $\mathrm{num_{side}}=1$ pro nákup, jinak 0 (doslovně); u prodeje by měl být $-1$; jde o překlep nebo chybu.
  Tvrzení „replay → RL zbytečné“ je silnější než to, co plyne z Ning (viz 4.2).
- **Spooner:** autoři interpretují horší výkon MMMW oproti originální práci tím, že původní simulace byla méně realistická; nejde o test, jen o hypotézu.
- **Nevmyvaka/Gašperov:** nelze ověřit; nepoužívat čísla.

## Syntéza
1. RL exekuce a MM je **stejný MDP**, který řeší AC/AS; jediný rozdíl je, že dynamika se učí z dat. Přínos RL je tedy podmíněn strukturou, kterou analytický model nezachytí, a bez ní nejlepší výsledek je AS/AC.
2. U exekuce s nulovým dopadem a martingalem je očekávaná tržba stejná pro všechny adaptivní politiky (moje identita z (3.4)); zlepšení proti TWAP je důkazem předvídatelnosti nebo přeučení, ne „optimální exekuce“.
3. Odměna je největší páka: Spooner ukazuje, že PnL jako odměna dává nestabilní učení; asymetrické dampování je ve střední hodnotě lineární penalizace $|q|$ (moje odvození), tj. jiný tvar než kvadratický AS, a mění optimální politiku.
4. Replay simulátory (Spooner, Ning, Nevmyvaka) nemají vlastní dopad, poplatky/latenci a skutečnou frontu; multiagentní simulace (ABIDES-Gym) dopad mají, ale z nekalibrovaných pravidel agentů.
5. Benchmarky jsou slabé (TWAP, pevný spread, MMMW); chybí srovnání s kalibrovanými AC/AS a test obnovy analytiky v syntetickém světě.
6. Statistika: malý počet dní, zvolené metriky a mnoho ladicích voleb; bez korekce (kap. 09) jsou zisky pravděpodobně nadhodnocené. U Ning Tab. 1 jsem nenašel popis out-of-sample rozdělení.
7. Nestacionarita (Hambly 2.5.5) znamená, že politika má poločas platnosti; RL nenahrazuje monitorování režimu.
8. Přehledové články (Hambly) přebírají čísla z původních prací bez nezávislého ověření; čísla z přehledu nepoužívat jako evidenci.

## Implikace pro náš projekt (jen poznámka, nic netestováno)
- Projekt: BTC/ETH perp, denní horizont, objem ~$10^{-6}$ denního obratu, přes prop firmu. Vlastní dopad je zanedbatelný, takže argument RL „učí se dopad“ **neplatí**; i klasický výsledek „TWAP je optimum“ (2.3a) říká, že při zanedbatelném dopadu je exekuce prakticky triviální.
- Market making na perpech v naší velikosti by řešil kotace a fronty (kap. 07, 08); RL zde nabízí nejvíc, kde je struktura (nerovnováha knihy), ale replay bez fronty a latence ji přeceňuje.
- RL jako **nástroj pro alfa predikci** zabalený do exekuce je kandidát na přeučení; měřítko: musí obstát v testu 6 a 5 z checklistu.
- Doporučení pro další práci: nejdřív analytické benchmarky (AS/AC) s naměřenými parametry, RL až jako doplněk po prokázání struktury nad nimi.

## Prostudované zdroje
| zdroj | URL | hloubka čtení |
|---|---|---|
| Spooner, Fearnley, Savani, Koukorinis (2018), „Market Making via Reinforcement Learning“, AAMAS 2018 | https://arxiv.org/abs/1804.04216 | abstrakt, sekce 3–6, Tab. 6, závěr doslova (PDF přes pdftotext); Tab. 2/5/7 výřezy |
| Ning, Lin, Jaimungal (2018/2021), „Double Deep Q-Learning for Optimal Execution“ | https://arxiv.org/abs/1812.06600 | abstrakt, sekce 2–7, Tab. 1, závěr doslova; přílohy nečteny |
| Hambly, Xu, Yang (2023), „Recent Advances in Reinforcement Learning in Finance“, Math. Finance | https://arxiv.org/abs/2112.04553 | sekce 2 (MDP, nestacionarita), 4.2 Optimal Execution, 4.5 Market Making doslova; zbytek nečten |
| Amrouni, Moulin, Vann, Vyetrenko, Balch, Veloso (2021), „ABIDES-Gym“, ICAIF 2021 | https://arxiv.org/abs/2110.14771 | abstrakt, sekce 1–4.2, 5.2, 6, závěr doslova |
| Nevmyvaka, Feng, Kearns (2006), „Reinforcement learning for optimized trade execution“, ICML | https://www.cis.upenn.edu/~mkearns/papers/rlexec (nedostupné přes proxy) | **jen výtah z webového vyhledávání** (metadata, 12/6 měsíců, 1,5 roku NASDAQ); zbytek [Z PAMĚTI – ověřit] |
| Gašperov, Begušić, Posedel Šimović, Kostanjčar (2021), Mathematics 9(21), 2689 | https://www.mdpi.com/2227-7390/9/21/2689 | **jen výtah z vyhledávání** (anotace); nečteno; arXiv ID nenalezeno |

## Otevřené otázky → další cyklus
1. Přečíst **Nevmyvaka–Feng–Kearns 2006** doslova (autorská stránka Kearns, bude nutné povolit hostitele): přesná definice stavu, odměny, rozdělení trénink/test a velikost zlepšení.
2. **Hendricks & Wilcox (2014), „A reinforcement learning extension to the Almgren–Chriss framework“** (v Ning ref. [7]; v Hambly [113]?): jediná čtená cesta k poctivému srovnání RL vs AC; ověřit, zda ref. [113] je opravdu ona práce.
3. **Vyetrenko a kol. (2019), „Get Real: Realism Metrics for Robust Limit Order Book Market Simulations“** (ref. [23] v ABIDES-Gym): jak se měří, že simulátor dopad a stylizovaná fakta reprodukuje.
4. **Cartea, Jaimungal a kol. 2022–2023 o RL/přímém učení market makingu v syntetickém světě** (test obnovy AS): ověřit, zda existuje publikace, která RL v AS světě porovnává s analytickým řešením.
5. **Ng, Harada, Russell (1999), „Policy invariance under reward transformations“** ověřit potenciálové dampování (3.2).
6. **Kalibrace dopadu v exekučním RL:** studie, které kalibrují parametr $a$ (Ning) či penalizaci proti reálnému dopadu (Almgren a kol. 2005, kap. 05).
7. Přečíst Hambly kap. 5 o RL v nestacionárním prostředí, popř. zdroje o testu reality-gap u finančního RL (sim-to-real) s konkrétním kvantifikovaným příkladem.

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/AI agenti|AI agenti]] · [[Mapa/Pojmy/Gamma a dealeři|Gamma a dealeři]] · [[Mapa/Pojmy/Market making|Market making]]
- **Vedlejší kapitoly:** [[knihovna/kvant/19-ml-lob-validace|19 Strojové učení na limitní knize: co z publikovaných čísel platí]] · [[knihovna/kvant/21-trzni-design|21 Regulatorní a tržní design: tick, poplatky, batch aukce]] · [[knihovna/kvant/README|Kvantová znalostní báze („mozek“ – mikrostruktura, HFT,…]]
- **Zmiňuje ji:** [[knihovna/kvant/README|Kvantová znalostní báze („mozek“ – mikrostruktura, HFT,…]]
<!-- /souvisi -->
