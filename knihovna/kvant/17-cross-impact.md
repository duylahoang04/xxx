---
kapitola: 17
tema: Cross-impact a portfoliová mikrostruktura (multivariátní propagátor, bezarbitrážní podmínky, kalibrace, multi-asset exekuce)
cyklus: 4
datum: 2026-12-17
navazuje_na: 02 (propagátor, paměť toku), 05 (optimální exekuce)
---

# 17 Cross-impact a portfoliová mikrostruktura

Konvence: číslo „rce (n)“ je číslo rovnice v daném zdroji, přepsané z doslovného textu PDF stažených z arXivu
a převedených `pdftotext`. Co jsem nečetl doslova, nese značku **[Z PAMĚTI – ověřit]**. Vlastní odvození
(moje, ne ze zdroje) je výslovně označeno „odvození“.

## 0. Jaký problém řešíme
Kapitola 02 popisuje cenu jednoho instrumentu jako $X_t=\sum_{t'}G_{t-t'}\varepsilon_{t'}+W_t$. Reálný trader ale
obchoduje koš. Otázky:
1. Posune obchod v aktivu $j$ cenu aktiva $i\neq j$ (cross-impact)? Kolik z korelace výnosů je zprostředkováno
   obchodováním, a ne jen společnou informací?
2. Jaké podmínky musí matice cross-impactu splňovat, aby model nedovoloval „výdělek z kolečka“ (round-trip) na
   vlastním dopadu (bezarbitrážnost)?
3. Jak matici odhadnout z dat, když má $N^2$ prvků a data jsou šumová?
4. Jak se změní optimální exekuce (kap. 05), když jsou aktiva propojená?

Důležité rozlišení: cross-impact (vliv *toku* aktiva $j$ na *cenu* $i$) není totéž co kovariance výnosů
(společná informace) ani co lead-lag (předvídatelnost). Zdroje níže se právě snaží oddělit, kolik z kovariance
je „mechanický“ dopad toku.

---

## 1. Multivariátní lineární propagátor (Benzaquen, Mastromatteo, Eisler, Bouchaud 2017)
**Problém:** popsat sektorovou strukturu a dynamiku kovariance výnosů pomocí obchodů; odhadnout matici $G^{ij}_\tau$.

**Data (str. 3):** $N=275$ amerických akcií, 5minutové biny obchodů a kvotací, leden–prosinec 2012, bez první hodiny a
posledních 30 min seance; out-of-sample ekvivalentní data z 2013. Výnos $x^i_t=X^i_t-X^i_{t-1}$, $X=\log p$;
imbalance $\varepsilon^i_t=n^{i,\text{buy}}_t-n^{i,\text{sell}}_t$ (počty tržních příkazů, ne objemy). Obě řady
normalizované na jednotkový rozptyl přes celé období (tím je model „extenzivní“).

**Definice (rce (1)–(5), str. 4–7):**
- kovariance výnosů $\Sigma^{ij}_\tau=E[(X^i_{t+\tau}-X^i_t)(X^j_{t+\tau}-X^j_t)]$ (1), spektrální rozklad
  $\Sigma_\tau=\sum_a O^{ia}\Lambda^a O^{ja}$ (2),
- zpožděná kovariance znamének $c^{ij}_\tau=E[\varepsilon^j_{t+\tau}\varepsilon^i_t]$ (3),
- kovariance kumulovaných znamének $C^{ij}_\tau$ (4),
- odezva $R^{ij}_\tau=E[(X^i_{t+\tau}-X^i_t)\,\varepsilon^j_t]$ (5): průměrná změna ceny $i$ po imbalanci v $j$.

**Model (rce (6)–(8), str. 7–8):**
$$X^i_t=X^i_0+\sum_j\sum_{t'=1}^{t}G^{ij}_{t-t'}\,\varepsilon^j_{t'}+W^i_t,\qquad
E[w^i_t w^j_{t'}]=\sigma_W^{ij}\delta_{t-t'}.$$
$w^i_t=W^i_t-W^i_{t-1}$ jsou i.i.d. idiosynkratické šoky s kovariancí $\sigma_W$ (zahrnují zprávy a jiné
kanály bez obchodů). Poznámka pod čarou (str. 8): model je konzistentní vůči „rozdělení“ instrumentu na dva
plně korelované (součet toků), pokud se vhodně přepočtou jednotky – autoři to označují za nutný požadavek na
každý rozumný cross-impact model (předchůdce fragmentační invariance, sekce 5).

**Odvozený vztah odezvy a kovariance (rce (11)–(13), str. 10):** model dává
$$R^{ij}_\tau=\sum_k\Big[\sum_{\tau'=0}^{\tau-1}G^{ik}_{\tau'}c^{kj}_{\tau'-\tau}+\sum_{\tau'=\tau}^{\infty}\big(G^{ik}_{\tau'}-G^{ik}_{\tau'-\tau}\big)c^{kj}_{\tau'-\tau}\Big]\ (11),\qquad
\Sigma_\tau=\Sigma_{G,\tau}+\Sigma_{W,\tau}\ (12).$$
Explicitní trojitý součet pro $\Sigma_{G,\tau}$ (rce (13)) jsem v PDF viděl, ale `pdftotext` ho rozbil; zde ho
neopisuji. Podmínka difuzivity z jednorozměrného případu: $\beta=(1-\gamma)/2$ (str. 10; viz kap. 02), tj. při
$\gamma\approx0{,}5$ vychází $\beta\approx0{,}25$.

**Empirická čísla (str. 4–12; N=275, 5 min):**
- diagonální prvky $\Sigma$ jsou v průměru ~5× větší než mimodiagonální; největší vlastní číslo $\Lambda^1\approx62$
  = $\approx23\,\%$ celkové variance (tržní mód); další módy odpovídají sektorům, zbytek je v Marčenko–Pasturově pásu.
- Znaménka: $c_\tau^{ij}\sim\tau^{-\gamma}$, $\gamma\sim0{,}5$ (str. 5); diagonální členy $C$ jsou ~30× větší než
  mimodiagonální, kovariance znamének má jen slabou sektorovou strukturu.
- Neparametrický odhad $G$: diagonála ~50× větší než mimo diagonálu; obě mocninné,
  $G_\tau=G^{ij}(1+\tau/\tau_0)^{-\beta}$ (9), s $\beta^{\text{diag}}=0{,}14$, $\beta^{\text{off}}=0{,}09$,
  $\tau_0^{\text{diag}}=0{,}30$, $\tau_0^{\text{off}}=0{,}32$.
- Podíl kovariance vysvětlený dopadem $\Sigma_G/\Sigma$ (obr. 5, str. 10–11): ≈25–35 % diagonální variance, ale
  ≈60–90 % mimodiagonální části, roste s lagem. Závěr autorů: „cross-korelace jsou do značné míry zprostředkované
  obchody“. Pozn. pod čarou: u [8, 30] bylo uváděno 60–70 % pro diagonálu; autoři rozdíl přičítají 5min binům.
- SVD $G^{ij}=\sum_a U^{ia}S^aV^{ja}$ (10): $G$ má sektorovou strukturu silnější než $C$; vlastní vektory $\Sigma$ se
  překrývají s $\Sigma_G$ výrazně více než s $C$ (obr. 7).

**Tři parametrizace a out-of-sample (sekce 5, str. 15–17).** Plně neparametrická: $N^2(T+1)$ parametrů.
Faktorizovaná: $G^{ij}_\tau=G^{ij}\varphi_\tau$, $2N^2+T$ parametrů. Homogenní:
$G^{ij}=\delta^{ij}G^{\text{diag}}+(1-\delta^{ij})G^{\text{off}}$ (14), $\sigma_W$ analogicky (15), $4+T$ parametrů;
odhad $G^{\text{diag}}=0{,}29$, $G^{\text{off}}=0{,}0046$ (str. 15, v jednotkách normalizovaných dat).
Kalibrace minimalizací gaussovské záporné log-věrohodnosti
$-\ln L=\tfrac T2\ln\det\sigma_W+\tfrac12\sum_{i,j,t}w^i_tw^j_t(\sigma_W^{-1})^{ij}$ (16); skóre
$R^{\text{diag}}=N^{-1}\sum_i\hat\sigma_W^{ii}/\sigma_0^{ii}$ (17), $R^{\text{off}}=\sum_{i\neq j}|\hat\sigma^{ij}_W|/\sum_{i\neq j}|\sigma_0^{ij}|$ (18),
$R^{\ln L}$ (19). Menší je lepší (podíl nevysvětleného). Tabulka 1 (str. 17):

| Model | in-sample 2012: $R^{\text{diag}}$ / $R^{\text{off}}$ / $R^{\ln L}$ | out-of-sample 2013 |
|---|---|---|
| neparametrický | 0,437 / 0,185 / 0,466 | 2,08 / 1,312 / 1,187 |
| faktorizovaný | 0,748 / 0,374 / 0,744 | 0,79 / 0,454 / 0,762 |
| homogenní | 0,819 / 0,484 / 0,841 | 0,786 / 0,628 / 0,81 |

Interpretace (autoři): plný model se přeučuje (out-of-sample horší než nulový model, hodnoty > 1); oba nízkodimenzionální
modely generalizují; faktorizovaný má konzistentně lepší $R^{\text{off}}$, tj. směrová struktura $G$ je statisticky
významná.

**Omezení (str. 2, 7):** jde o agregovaný tok, ne meta-order (propagátor je u meta-orderů nepřesný);
záporné lagy odezvy ukazují, že výnos předpovídá znaménko (zanedbáno, nepřesné u large-tick akcií a na vysoké
frekvenci); model je lineární; 5min biny zakrývají mikrostrukturu.

### 1.1 Vztah k Eppsovu efektu a kovariancím
Poměr kovariance a variance při malém $\tau$ určuje Eppsův efekt (pokles korelace při jemném vzorkování). Autoři
(str. 4) uvádějí, že při 5min rozlišení je tento poměr v $\tau$ „téměř plochý“ a signaturní graf ukazuje jen mírný
pokles variance; tedy Eppsův efekt na této škále v datech nepozorují a vysvětlují to tím, že časová škála
statistické arbitráže je dnes pod 5 minutami. Tohle je jediné, co o Eppsovi tento zdroj tvrdí; samotný efekt
(Epps 1979; asynchronní obchodování snižuje měřenou korelaci na krátkých škálách) uvádím jen
**[Z PAMĚTI – ověřit]**. Z rovnice (12) plyne strukturální vztah: kovariance výnosů se rozkládá na část z dopadu
toku (která závisí na $c$ a $G$) a nezávislý zbytek $\sigma_W$; zpožděné efekty $G$ proto mohou na krátkých
škálách vyrábět „falešné“ změny korelace s $\tau$, i bez asynchronicity dat (moje poznámka k rovnici, nepotvrzeno
zdrojem).

---

## 2. Bezarbitrážní podmínky (Schneider & Lillo 2016/2017)
**Problém:** jaká omezení musí splňovat vliv $f^{ij}$ a jádro $G^{ij}$, aby model s cross-impactem nedovoloval
cenovou manipulaci (round-trip se zápornými průměrnými náklady)?

**Rozšíření Gatheralova rámce (rce (2)–(7), str. 4–6):**
$$S^i_t=S^i_0+\sum_j\int_0^tf^{ij}(\dot x^j_s)\,G^{ij}(t-s)\,ds+\int_0^t\sigma^idZ^i_s,\qquad
C(\Pi)=\sum_{i,j}\int_0^T\dot x^i_t\,dt\int_0^tf^{ij}(\dot x^j_s)G^{ij}(t-s)\,ds .$$
Round-trip: $\int_0^T\dot x_t\,dt=0$ pro každé aktivum (4); princip no-dynamic-arbitrage: $C(\Pi)\ge0$ pro každý
round-trip (5). Předpoklady (sekce 3): $G$ nerostoucí, omezené, zprava spojité v 0, $G^{ij}(0)=1$.
Zanedbány jsou spready a poplatky (str. 5).

**Výsledky (sekce 3, str. 7–11):**
1. Lemma 3.2: $f^{ij}$ musí být lichá, $f^{ij}(v)=-f^{ij}(-v)$ (10); Cor. 3.3: $f^{ij}(0)=0$.
2. Lemma 3.5: nelineární $f$ s omezeným nerostoucím $G$ dovoluje manipulaci, tedy $f^{ij}(v)=\eta^{ij}v$ (lineární);
   Cor. 3.7: nelineární trvalý self- i cross-impact je nekonzistentní.
3. Lemma 3.9: $\eta^{ij}=\eta^{ji}$ (17), symetrie. Důkaz idejí je Příklad 3.8: trojfázová strategie (15)
   s rychlostmi $v^a,0,-v^a$ a $-v^b,v^b,0$ na třetinách $[0,T]$ dává pro trvalý lineární dopad náklad
   $$C(\Pi)=\frac{T^2}{18}\,v^av^b\,(\eta^{ba}-\eta^{ab})\qquad(16).$$
   Odvození (moje, kontrola rce (14)): self-členy se u round-tripu vyruší, zůstane
   $\eta^{ab}\!\int v^a x^b\,dt+\eta^{ba}\!\int v^b x^a\,dt$; pozice $x^b$ klesne na $-v^bT/3$ a vrátí se do 0, $x^a$ vzroste na
   $v^aT/3$, drží a klesne do 0, po dosazení vychází $-\tfrac1{18}$ a $+\tfrac1{18}$ násobky $v^av^bT^2$, což souhlasí s (16).
   Pro $\eta^{ba}<\eta^{ab}$ je náklad záporný, pro opačnou nerovnost se zamění aktiva.
4. Pozitivní semidefinitnost: Příklad 3.4 (vstup/výstup stejnou rychlostí, opačné směry) dává pro symetrický lineární
   případ $v_a^2\eta^{aa}+v_b^2\eta^{bb}-2v_av_b\eta^{\text{cross}}\ge0$ (18), tj.
   $$\eta^{\text{cross}}\le\sqrt{\eta^{aa}\eta^{bb}}\qquad(19),$$
   což je podmínka semidefinitnosti symetrické matice $2\times2$ (shoduje se s Prop. 3.7(b) u Alfonsi–Klöck–Schied 2016).
   Obecně (str. 9, citace Alfonsi et al., Prop. 2.6): bezarbitrážnost je ekvivalentní tomu, že součin po prvcích
   „síla dopadu × jádro“ je maticově-hodnotová pozitivně definitní funkce.
5. Symetrie a linearita jsou nutné, ale ne postačující: Příklad 3.10 (exponenciální jádra $e^{-\rho^{ij}(t-s)}$,
   symetrické $\eta$): náklad (22) $\approx\tfrac{T^3}{6}\big[\tfrac23\eta^{aa}v_a^2\rho^{aa}+\tfrac4{27}\eta^{bb}v_b^2\rho^{bb}-\tfrac5{27}\eta^{\text{cross}}v_av_b(\rho^{ab}+\rho^{ba})\big]$
   může být záporný, když je $\rho^{ab}$ nebo $\rho^{ba}$ dost velké. Postačující podmínky z Alfonsi et al. (Prop. 3.7):
   $\eta^{ab}=\eta^{ba}$, $\min(\rho^{ab},\rho^{ba})\ge\tfrac12(\rho^{aa}+\rho^{bb})$ a
   $\tfrac14(\eta^{ab}\rho^{ab}+\eta^{ba}\rho^{ba})^2\le\eta^{aa}\rho^{aa}\eta^{bb}\rho^{bb}$ (citováno jako výsledek
   jiných autorů, nepřečteno u zdroje). Pozn.: Alfonsi et al. mají příklad asymetrického jádra pro $\tau>0$ bez
   arbitráže; výsledek o symetrii se tedy týká jader s $G^{ij}(0)>0$.

**Empirie (sekce 4, str. 12–22):** 33 italských státních dluhopisů na platformě MOT (z 60 ISIN, ≥5 000 obchodů),
prosinec 2014–únor 2015 a duben–říjen 2015, 194 obchodních dnů, 10:00–17:00, odhad v obchodním čase. Test
symetrie $\Delta H^{ij}_w=H^{ij}_w(1)-H^{ji}_w(1)$ týdně (41 týdnů) pro 528 párů, Studentův t-test (tab. 1):
podíl signifikantně asymetrických párů při 1 % / 5 % / 10 %: 8,0 / 16,3 / 24,4 % (týdně, regrese na události), při
regresi na hodnotu 3,0 / 12,1 / 21,8 %. To je víc než by dávala nulová hypotéza, takže asymetrie je reálná.
Ekonomicky však neprofitabilní: pro 6 párů (1,1 %) s odmítnutou symetrií na 5 % ve ≥5 z 6 variant vychází
poměr zisku z cross-impactu ke slippage ($C^{\text{cross}}\simeq v^av^b\frac{T^2}{18}\Delta\eta$ (34) proti
$C^{\text{slip}}\simeq(v^aB^a+v^bB^b)\frac T3$ (33)) pro $T=3$ jednotky obchodního času asi $1\cdot10^{-4}$, pro $T=100$
asi $0{,}005$ (str. 22); zisk roste s $T^2$, náklady s $T$, ale s dopadem dozníváním strategie nevyjde.
Autoři upozorňují: spread byl v teorii zanedbán, a právě on asymetrii „vykompenzuje“.

---

## 3. Multi-asset optimální exekuce: EigenLiquidity Model (Mastromatteo, Benzaquen, Eisler, Bouchaud 2017)
**Problém:** praktický recept na kalibraci a optimalizaci exekuce koše bez arbitráže a s odolností proti šumu.

**Jednorozměrný základ (rce (1)–(2), str. 1–2):** $q(t)=\sigma v(t)$ (rychlost v „rizikových“ jednotkách),
$C=\iint_0^T q(t)G(t-t')q(t')\,dt\,dt'$, $G(\tau)=g\varphi(\tau)$, $\varphi(\tau)=(1+\tau/\tau_0)^{-\alpha}$ pro $\tau\ge0$, jinak 0.
Optimum je symetrický „bucket“ profil (rychle–pomalu–rychle); optimální politika je asi o 30 % levnější než plochých
2 h uprostřed dne a asi o 7 % levnější než lineární profil (str. 2, obr. 1; parametry $\alpha=0{,}2$, $\tau_0=90$ s).

**Vícerozměrně (rce (3)–(6)):** riziko koše $R^2=Q^\top\rho Q$ (3), $\rho_{ij}=\Sigma_{ij}/\sqrt{\Sigma_{ii}\Sigma_{jj}}$ (4),
náklad $C=\iint q^\top(t)G(t-t')q(t')$ (5); po zahození antisymetrické části $G^-$ (empiricky malé, a velká $G^-$ by
podle Schneidera–Lillo dovolila manipulaci)
$$C=\tfrac12\iint_0^T q^\top(t)\,G^+q(t')\,\varphi(|t-t'|)\,dt\,dt'\qquad(6).$$
Bezarbitrážnost $\Leftrightarrow$ $G^+$ je pozitivně semidefinitní (str. 3): „nákup koše vždy cenu koše zvedne,
bez ohledu na složení“.

**Model (rce (7)–(12), str. 3–4):** $\rho=O\Lambda O^\top$ (7), předpoklad stejné vlastní báze pro $G$:
$$G=O\Lambda gO^\top=\rho^{1/2}g(\rho^{1/2})^\top,\quad g=\mathrm{diag}(g^a)\qquad(8).$$
Fragmentační invariance (9): náklad se nezmění při $q^i\to q^i+\delta q$, $q^j\to q^j-\delta q$, když $\rho_{ij}=1$;
(8) ji splňuje díky faktoru $\Lambda$ (relativní mód má nulové riziko, $\Lambda_{\text{rel}}=0$). Projekce
$\tilde q=(\rho^{1/2})^\top q$ (10), náklad
$$C=\tfrac12\sum_a g^a\,\|\tilde q^a\|^2\qquad(11),\quad \|\tilde q^a\|^2=\iint\tilde q^a(t)\varphi(|t-t'|)\tilde q^a(t')$$
(12 označuje projekční portfolia $\pi^a$, sloupce $\rho^{-1/2}$; ta jsou nekorelovaná, jednotkového rizika
a $(\pi^a)^\top G\pi^b=\delta^{ab}g^a$). Z (11): problém je konvexní s jediným řešením (pokud $g^a\ge0$, což (8) nezaručuje
a musí se ověřit na datech); při koncové podmínce $Q=\int q\,dt$ je optimální **synchronní** exekuce
$q(t)=Q\psi^*(t)$, tj. všechna aktiva se obchodují se stejným časovým profilem (asynchronní plán = optimální +
round-trip v některých módech, a konvexita říká, že round-trip náklad jen zvyšuje).

**Příklad se dvěma akciemi (Box 1):** $G=\begin{pmatrix}G^{\text{diag}}&G^{\text{off}}\\G^{\text{off}}&G^{\text{diag}}\end{pmatrix}$,
$Q=(Q,\pm Q)$. Vlastní hodnoty $G^{\text{abs}}=G^{\text{diag}}+G^{\text{off}}$, $G^{\text{rel}}=G^{\text{diag}}-G^{\text{off}}$ a
$C=\tfrac{|Q|^2}4\big[G^{\text{abs}}\|\psi^{(1)}\pm\psi^{(2)}\|^2+G^{\text{rel}}\|\psi^{(1)}\mp\psi^{(2)}\|^2\big]$ (B1.3); směrový nákup stojí
úměrně $G^{\text{abs}}$, neutrální (long-short) $G^{\text{rel}}<G^{\text{abs}}$. Pro $\rho=\begin{pmatrix}1&\rho\\\rho&1\end{pmatrix}$
je $\Lambda^{\text{abs/rel}}=1\pm\rho$ a náklad na jednotku rizika roste s korelací. Lákavé „obchodovat jen levný
relativní mód“ není optimální, protože long-short pozici je třeba později zavřít (konvexita).

**Empirie (sekce Applications, str. 4–5; 150 akcií USA, 2012):** $\alpha\approx0{,}15$, $\tau_0\approx90$ s
(převzato z Benzaquen et al.). Likvidita na mód $(g^a)^{-1}$: ≈30 M USD rizika na nejlikvidnějším (tržním) módu,
menší rizikové módy až ~30× méně likvidní; průměr mimodiagonálních prvků $\bar G\approx0{,}4\cdot10^{-4}$ násobku
denní volatility na 1 USD rizika; $g^a\propto(\Lambda^a)^{-1/2}$ (obr. 3), a to je konzistentní s fragmentační invariancí.
Všechna $g^a$ vyšla striktně kladná (ověřeno, obr. 3). Ignorování cross-impactu podhodnocuje cenu obchodování
vysokorizikových módů (trh) a nadhodnocuje cenu nízkorizikových. Numerický experiment: cílové objemy $\varphi=1,5,10\,\%$ denní
likvidity každé z 150 akcií, znaménka z Bernoulliho losování s biasem $\beta\in[-1,1]$ (v textu se symbol $\beta$ používá i pro exponent v sekci 1;
zde jde o jiný parametr): náklad při pevném objemu je vyšší pro směrové koše; náklad na jednotku rizika
$E[C]/\sqrt{E[R^2]}$ je přibližně nezávislý na $\beta$ (str. 6).

**Omezení:** dopad je empiricky sublineární v objemu (autoři to uvádějí), propagátor je
kalibrovaný na agregovaném toku, ne meta-orderech; šum ve spektru malých módů vyžaduje čištění
(odkaz na Bun et al. 2016); riziková averze není modelována (risk-neutral trader), spread zanedbán;
$G^-$ nastaveno na 0 bez testu citlivosti.

---

## 4. Axiomatický přístup a výběr modelu (Tomas, Mastromatteo, Benzaquen)
**Problém:** které statické modely $\Lambda(\Sigma,\Omega,R)$ jsou současně dobře fitující a bezarbitrážní?

**Rámec (Assumption 1–2, rce (1)–(2), str. 3):** statické jednoobdobí
$$\Delta p_t=\Lambda_t q_t+\eta_t,\qquad \Lambda=\Lambda(\Sigma,\Omega,R),$$
$\Sigma=\mathrm{Cov}(\Delta p)$, $\Omega=\mathrm{Cov}(q)$, $R=E[(\Delta p-E\Delta p)(q-Eq)^\top]$. Remark 1: zanedbání
paměti toku je přijatelné pro krátké biny; poměr zanedbaného členu k $G(0)$ je asi 20 % (akcie, 5 min) až ~30 % (dluhopisy,
1 min) (odkazy na jiné studie). Náklad (3): $E[C(\xi)]=\xi^\top\Lambda\xi$.

**Axiomy (str. 4–8):** 1 permutační, 2 direct, 3 cash (měnová), 4 split (diagonální změna jednotek $D$), 5 rotační invariance;
6 pozitivní semidefinitnost (brání statické arbitráži), 7 symetrie (brání dynamické, srov. sekce 2); autoři: axiomy 6 a 7
dohromady stačí na absenci statistické arbitráže; 8–10 slabá / polosilná / silná fragmentační invariance; 11–13 stabilita
(slabá cross-, silná cross-, self-stability; poslední je nežádoucí); 14 konzistence predikované kovariance
$\Sigma=\Lambda\Omega\Lambda^\top$. Prop. 2.1–2.2: pro spojité modely se split a rotační invariancí jsou fragmentace
a cross-stabilita (za mírné regularity) ekvivalentní.

**Kandidáti (Def. 1–8, rce (7)–(12)):** direct $\mathrm{diag}(\sigma)^{1/2}\mathrm{diag}(\omega)^{-1/2}$ (7);
whitening $\Sigma^{1/2}\Omega^{-1/2}$ (8); eigenliquidity $\Lambda^{\text{el}}=\sum_a\frac{\sqrt{\lambda^a}}{(s^{a\top}\Omega s^a)^{1/2}}s^as^{a\top}$ (9)
($s^a,\lambda^a$ vlastní vektory a čísla $\Sigma$); **Kyle**
$$\Lambda^{\text{kyle}}=(\Omega^{-1/2})^\top\sqrt{(\Omega^{1/2})^\top\Sigma\,\Omega^{1/2}}\;\Omega^{-1/2}\qquad(10);$$
response-based: r-direct, ml $R\Omega^{-1}$ (maximálně věrohodný odhad), r-el (11), r-kyle (12). Hvězdička (Def. 9)
přeškáluje vstupy volatilitou, čímž vymění rotační invarianci za split invarianci.

**Klíčové výsledky:** Prop. 3.1: jediný model, který je symetrický, PSD a konzistentní s kovariancí (axiomy 6, 7, 14), je
Kyle (do násobku). Prop. 3.2: return-based model se split+rotační invariancí má tvar
$L^{-\top}UF(\mu)U^\top L^{-1}$ ($\Omega=LL^\top$) a s direct+cash invariancí je Kyle. Tab. 1 (str. 11–12): Kyle splňuje
všechny žádoucí axiomy (self-stability záměrně porušuje); ml porušuje arbitrážní, fragmentační i stabilitní axiomy
(splňuje symetrie PI, DI, CI, SI, RI); r-el není PSD (porušuje axiom 6), ale je symetrický; el je v tabulce
bezarbitrážní.

**Empirie (str. 12–16, 31):** minutové biny; tři trhy: ropné futures CRUDE0/CRUDE1 + kalendářní spread
(test fragmentace), futures E-mini S&P500 a 10Y US Treasury (CME), a 393 akcií z S&P500 (2016–2017).
Skóre $R^2(M)=1-\sum(\Delta p-\widehat{\Delta p})^\top M(\cdot)/\sum\Delta p^\top M\Delta p$.
Idiosynkratické skóre $R^2(I_\sigma)$ na ropě (tab. 4): direct 0,01, el 0,18, **kyle 0,35**, r-direct 0,27 (in- i out-of-sample
stejně); na „Bonds and indices“ direct −0,11, el 0,19, kyle 0,38, r-direct 0,23 (hodnoty ml pro tyto trhy
v mém výřezu odříznuty, nečetl jsem je). Závěr (str. 15–16): nejlépe fitují ml, kyle a r-el;
jen Kyle splňuje všechny axiomy a drží na všech trzích; na akciích pořadí ml > kyle > r-direct > r-el (sek. 4.4); out-of-sample skóre
Kyle a ml roste i nad 400 aktiv; ml se přeučuje rychle s délkou binu, r-el a Kyle jsou robustní do ~10 minut
(kde přestává platit statická aproximace).

**Omezení:** statický, bez paměti toku; jednoobdobí; ověřeno na 1minutových binech; cross-impact
je zde prediktor ceny z toku v téže minutě (ne kauzální efekt); autorům chybí axiomatický rámec pro autokorelaci toku.

---

## 5. Cross-response mezi akciemi (Wang, Schäfer, Guhr 2016)
Čten jen abstrakt a úvod arXiv:1603.01586 (v2). Tvrdí: existují nenulové cenové cross-odezvy mezi různými akciemi;
rozlišují „aktivní“ a „pasivní“ průměrnou cross-odezvu (průměr přes páry se stejnou akcií jako zdrojem,
resp. cílem); pasivní má kratší periodu a větší volatilitu, aktivní delší; znaménkové cross-korelace
jsou u jednotlivých párů krátkopaměťové, ale po zprůměrování přes páry má znaménko dlouhou paměť.
Čísla a metody jsem nečetl; použito jen jako kontext (cituje je i Mastromatteo et al.).

---

## Nesrovnalosti a chyby ve zdrojích
1. **Exponent propagátoru (Benzaquen et al.):** text k rce (13) říká, že pro $\gamma\approx0{,}5$ je $\beta\approx0{,}25$
   ($\beta=(1-\gamma)/2$), ale vlastní fit (9) dává $\beta^{\text{diag}}=0{,}14$, $\beta^{\text{off}}=0{,}09$; Mastromatteo et al. pak
   uvádějí $\alpha\approx0{,}15$. Exponent zhruba 1,8× (diag.) až 2,8× (mimo diag.) nižší než teorie znamená, že samotný fit není konzistentní
   s diffuzivitou ceny (autoři to nekomentují); možná rozdíl 5min binů a transakčního času.
2. **Číslování obrázku (Benzaquen):** str. 7 říká „Figure 1(b)“ pro odezvu, správně 1(c); překlep.
3. **Podíl vysvětleného:** Benzaquen uvádí 25–35 % diagonální variance (5 min) a pozn. pod čarou rozdíl vůči 60–70 % v jiných
   studiích; Tab. 1 pak mluví o „~20 % variance, >50 % kovariance“ pro faktorizovaný model (R-skóre), čísla se liší
   podle metrik (lag 1 vs. průměr); neporovnávat bez metriky.
4. **Manipulace a velikost asymetrie:** Mastromatteo et al. píší, že Schneider–Lillo ukázali manipulaci, když je $G^-$ „velká“. Samotný
   Schneider–Lillo (rce (16)) ale dává manipulaci pro **jakoukoli** nenulovou asymetrii $\eta^{ba}\neq\eta^{ab}$ (v limitě rychlého obchodování);
   velikost rozhoduje o profitabilitě po spreadu, ne o existenci arbitráže. Formulace v ELM je zjednodušující.
5. **Tomas et al.:** (a) sek. 4.3 říká, že nejlepší jsou r-el, kyle, ml, kdežto sek. 4.4 a závěr řadí na akciích r-el
   až za r-direct (ml > kyle > r-direct > r-el); vysvětleno self-stabilitou, ale text si mírně protiřečí.
   (b) Závěr tvrdí, že „jen Kyle“ je bezarbitrážní a dobře se chová, avšak Tab. 1 uvádí totéž i pro r-kyle (jen nebyl
   v obr. 1–2 testován). (c) Poznámka pod čarou 2 říká, že model z [16] je ve skutečnosti r-el⋆, ne el.
   (d) Obr. 2 odkazuje na „??“ (rozbitý křížový odkaz).
6. **Jednotky:** Benzaquen normalizuje $x,\varepsilon$ na jednotkový rozptyl a pracuje s *počtem* obchodů, Mastromatteo
   s *dolary rizika*, Tomas s objemem; hodnoty $G$ (0,29 vs. $0{,}4\cdot10^{-4}$) nejsou srovnatelné.

## Syntéza
1. Cross-impact je měřitelný: v 5min datech akcií dopad toku vysvětluje většinu mimodiagonální kovariance výnosů
   (≈60–90 %), ale jen čtvrtinu až třetinu vlastní variance (Benzaquen et al., 2012, 275 akcií).
2. Bezarbitrážní model musí mít symetrickou a PSD matici dopadu; asymetrie dovoluje round-trip se ziskem $\propto T^2$,
   ale po spreadu je v datech (italské bondy MOT) neprofitabilní (Schneider–Lillo).
3. Bez regularizace se plná matice $N^2$ přeučuje (OOS horší než nulový model); funguje faktorizace a hlavně
   strukturní omezení na vlastní bázi korelací (ELM, $g^a\propto(\Lambda^a)^{-1/2}$) nebo Kyle odhad.
4. Likvidita je „na mód“, ne „na aktivum“: tržní mód je nejlikvidnější v dolarech rizika, drobné módy mnohem méně;
   ignorování cross-impactu podhodnocuje cenu směrových košů.
5. Optimální exekuce v lineárním modelu s $G^+\succeq0$ je synchronní: všechna aktiva se stejným bucket profilem;
   asynchronnost = round-trip navíc.
6. Jediný model splňující všechny axiomy Tomase et al. je Kyle $\Lambda^{\text{kyle}}$; v minutových datech tří trhů je
   srovnatelný s ml, přitom bezarbitrážní.
7. Všechny tři větve mají společná omezení: lineární dopad, agregovaný tok, statika či jádro bez meta-orderů; kvantitativní
   přenos na krypto perpetuály není pokrytý žádným ze čtených zdrojů.

## Implikace pro náš projekt (BTC/ETH perp, denní horizont, ~1e-6 denního objemu; jen poznámka)
- Při tak malém objemu je vlastní dopad (a tedy i cross-impact) řádově pod spreadem a poplatky; kapitola je
  relevantní hlavně jako interpretační rámec, ne jako zdroj nákladu. Žádný zdroj nemá data z krypta (ODHAD přenositelnosti).
- BTC a ETH jsou silně korelované (blízké fragmentační limitě $\rho\to1$); to znamená, že „long BTC / short ETH“
  stojí v modelu ELM $G^{\text{rel}}$ (levnější než směrová pozice), ale z hlediska prop firmy je to i tak dvojitá expozice.
- Pro risk management se hodí závěr 4: tržní mód je nejlikvidnější, relativní mód nejméně; backtest by měl
  počítat cenu long-short pozic zvlášť, ne jen součtem self-impactů.
- Na denním horizontu kovariance výnosů nezávisí na Eppsově efektu (zdroj 1: poměr kovariance/variance plochý už od 5 min).

## Prostudované zdroje
| Zdroj | URL | Hloubka čtení |
|---|---|---|
| Benzaquen, Mastromatteo, Eisler, Bouchaud: Dissecting cross-impact on stock markets: an empirical analysis, J. Stat. Mech. 2017 (023406) | https://arxiv.org/abs/1609.02395 | abstrakt, sekce 1–5, závěr, tab. 1; přepis rce (13) a diagramů v sek. 4.3 ztracen v extrakci; příloha A (odhad) nečtena |
| Schneider, Lillo: Cross-impact and no-dynamic-arbitrage, Quantitative Finance 2019 (arXiv v2 2017) | https://arxiv.org/abs/1612.07742 | abstrakt, sekce 2–3 doslova, sekce 4.1 a 4.5, závěr; příloha A (důkazy), B (power-law jádra) nečtena |
| Mastromatteo, Benzaquen, Eisler, Bouchaud: Trading lightly: cross-impact and optimal portfolio execution, Risk 2017 (arXiv v3) | https://arxiv.org/abs/1702.03838 | celý hlavní text doslova (4 strany + Box 1–2 po částech); číslování (10)–(12) v extrakci poškozeno |
| Tomas, Mastromatteo, Benzaquen: How to build a cross-impact model from first principles, Quantitative Finance 2022 (arXiv v3) | https://arxiv.org/abs/2004.01624 | sekce 1–3, 4.1–4.5, závěr, části tab. 4 a přílohy B; důkazy v příloze A nečteny |
| Wang, Schäfer, Guhr: Average cross-responses in correlated financial markets, EPJ B 2016 | https://arxiv.org/abs/1603.01586 | jen abstrakt a začátek úvodu |

ID všech pěti ověřena stažením z arxiv.org/pdf (názvy a autoři odpovídají hlavičkám PDF).

## Otevřené otázky → další cyklus
1. Kalibrace cross-impactu na kryptu: žádná z prací nemá krypto-data; hledat, zda existuje studie multivariátního
   dopadu pro BTC/ETH futures (např. práce na cross-impactu mezi perpetuály; konkrétní autoři neznám,
   **[Z PAMĚTI – ověřit]** jestli existuje).
2. Chybějící důkazy: Alfonsi, Klöck, Schied (2016), *Multivariate transient price impact and matrix-valued positive
   definite functions* (Math. Oper. Res.), ekvivalence bezarbitrážnosti a pozitivní definitnosti; zde pouze citováno.
3. Cross-impact s více kanály (tržní, limitní, zrušení) a v transakčním čase: Tóth, Eisler, Bouchaud a spol.;
   zdroje o „zobecněném propagátoru“ nečteny.
4. Test, jak se cross-impact mění na denním horizontu: Tomas et al. varují, že statický model selhává nad ~10 min; chybí studie pro denní data.
5. Eppsův efekt a asynchronnost: Epps (1979) a Hayashi–Yoshida (2005) odhad kovariance; zde jen **[Z PAMĚTI – ověřit]**.

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/Strojové učení|Strojové učení]] · [[Mapa/Pojmy/Korelace|Korelace]] · [[Mapa/Pojmy/Gamma a dealeři|Gamma a dealeři]]
- **Vedlejší kapitoly:** [[knihovna/kvant/16-rough-volatility|16 Rough volatility a mikrostrukturní základy volatility]] · [[knihovna/kvant/18-signaly-naklady|18 Signály, náklady a rychlost obchodování]] · [[knihovna/kvant/README|Kvantová znalostní báze („mozek“ – mikrostruktura, HFT,…]]
- **Zmiňuje ji:** [[knihovna/kvant/README|Kvantová znalostní báze („mozek“ – mikrostruktura, HFT,…]]
<!-- /souvisi -->
