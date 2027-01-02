---
kapitola: 14
tema: Ověřovací cyklus – klíčové rovnice a čísla kapitol 02–13 proti originálům
cyklus: 4
datum: 2026-12-17
navazuje_na: 02–13
---
# 14 Ověření kapitol 02–13 proti originálním zdrojům

## 0. Co a jak se ověřovalo
Kapitoly 02–13 vznikly z výtahů (WebFetch), ne z doslovného textu. V cyklu 4 se originální PDF z arXiv.org stahovala přímo (`curl` + `pdftotext -layout`) a rovnice a čísla se porovnávala doslova. Matematické identity se navíc přepočítaly (sympy, Monte Carlo); takové ověření je v tabulkách označeno jako „odvození“, ne jako shoda s originálem.
Opravy jsou zapsané přímo v kapitolách (značky `[OVĚŘENO cyklus 4: …]` a `[OPRAVENO cyklus 4: bylo …]`, ve front matter `overeno: cyklus 4`).

**Hlavní omezení:** síť této relace pouští jen arXiv. Zdroje mimo arXiv (NBER, SSRN, univerzitní a autorské stránky, Nasdaq, LMAX, Jane Street, MIT OCW, hastie.su.domains…) vrátily HTTP 403, takže to, co na arXiv není, zůstává **NEOVĚŘITELNÉ** a značky [Z PAMĚTI – ověřit] u nich zůstávají s důvodem.

## 1. Souhrn podle kapitol
| Kap. | Ověřeno OK | Opraveno | Neověřitelné | Nejdůležitější nález |
|---|---|---|---|---|
| 02–04 | ~75 | 7 | ~15 | Kap. 03: spread prvního obchodu u PIN měl špatný jmenovatel; správně je $s=(V_H-V_L)\cdot\mathrm{PIN}$, tedy přímo úměrný PIN. Rov. 1.2–1.3 patří Çetinovi 2018 (arXiv 1809.03885), ne 2307.09392. Kap. 02: autoři přechodu lineární → odmocninový dopad = Bucci, Benzaquen, Lillo, Bouchaud, PRL 2019 (1811.05230). |
| 05–07 | ~55 | 6 | ~15 | Kap. 07: Cont–de Larrard rov. (3) měla chybu z výtahu ($\sqrt{r^{a+b}}$ a $I_n(2\sqrt{\lambda(\theta+\mu)}\,u)$). Kap. 06: podmínka Jaisson–Rosenbaum je $\gamma<1$, ne $\gamma<2$; Bacry–Mastromatteo–Muzy rov. (64) má překlep přímo v paperu ($(V/E)^{1/2}$ místo $(E/V)^{1/2}$). Kap. 05: z originálu šel ověřit jen Bacry; Almgren–Chriss, Obizhaeva–Wang a Gatheral nejsou na arXiv. |
| 08–10 | jen odvozením | 4 | většina empirie | Žádný hlavní zdroj nebyl dostupný. Přepočtem opraveno: Thorpovo $f_c$ (0,119712), příklad Harvey–Liu (haircut 59 % pro t-rozdělení, 57 % normálně), $\binom{16}{8}=12\,870$ (ne 12 780), PSR statistika 2,83 vs. přepočet 2,53 (označeno). Kelly ověřen i proti Busseti–Ryu–Boyd (arXiv 1603.06183). |
| 11–13 | ~20 | 6 | ~38 | Kap. 11: Zhang–Mykland–Aït-Sahalia šumová chyba má normalizaci $K/\sqrt n$ a parametr $\eta^2$; diskretizační konstanta „8/3“ nepotvrzena (Monte Carlo dává 4/3, označeno). Kap. 13: význam $\sigma$ v SVI, chybějící $e^{-k}$ u $\partial^2C/\partial K^2$ (Gatheral–Jacquier), VRP S&P 500 −0,09 až +0,002. Kap. 12: 25 čísel latencí bez primárního zdroje. |

## 2. Co z toho plyne
1. Výtahy přes WebFetch dělaly chyby hlavně v **odmocninách, exponentech a jmenovatelích** (Cont–de Larrard, PIN, ZMA, $\gamma<1$). Text závěrů byl většinou správně, rovnice ne vždy. Od cyklu 4 se proto čte jen doslovný text PDF.
2. Několik „nesrovnalostí mezi autory“ z cyklu 2–3 byly ve skutečnosti chyby výtahu (Filimonov–Sornette, $p_n$ u Cont–de Larrard, záporné $G$ v BFL). Ty jsou opraveny jako nesrovnalost zrušená.
3. Skutečné překlepy v originálech zůstávají zapsané (BMM rov. 64, GLF „2ξ“, Bacry $\gamma_{(tr)}$ 0,64/0,68, BFL rov. 6.10).
4. **Dokončit ověření jde jen se širším přístupem k síti.** Stačilo by povolit hlavně: `nber.org`, `ssrn.com`/`papers.ssrn.com`, `hastie.su.domains`, `ocw.mit.edu`, `math.nyu.edu`/`cims.nyu.edu`, `ora.ox.ac.uk`, `pages.nes.ru`, `nasdaqtrader.com`, `lmax-exchange.github.io`, `dev.realworldocaml.org`, `blog.janestreet.com`.

## 3. Detailní tabulky (položka | v kapitole | v originálu | verdikt)

### Kapitoly 02-04
#### Ověření kapitol 02–04 proti originálům (cyklus 4, 2026-12-17)

Stažená PDF (arXiv, `pdftotext -layout`): cond-mat/0307332, cond-mat/0311053, 1602.02735, 1604.07556, 0809.0822, physics/0603084, 1809.03885, 2307.09392, 1105.3115v5. Hosty mimo arXiv (NYU, Oxford ORA, Stern, au.dk, MDPI, UvA, Duke, Princeton, edegan, bauer.uh.edu, SciSpace) vrátily HTTP 403 -> NEOVĚŘITELNÉ. Vlastní kontroly: sympy/numerika (chk03.py, chk04.py).

## Kapitola 02 – Propagátor a paměť
| položka | v kapitole | v originále (str./rov.) | verdikt |
|---|---|---|---|
| BGPW model $p_n=\sum G_0\varepsilon\ln V+\sum\eta$ | rov. 12 | BGPW rov. 12 totožná | OK |
| odezva $R(\ell)$ s $C_1$ | rov. 14, 17 | rov. 14, 17 | OK |
| $G_0=\Gamma_0\ell_0^\beta/(\ell_0+\ell)^\beta$, $2H=2-2\beta-\gamma$, $\beta_c=(1-\gamma)/2$ | rov. 22–23 | rov. 22–23 | OK |
| FT $\gamma\approx1/5$, $\beta_c\approx2/5$; Total $\gamma\approx2/3$ | text | text sekce 2 | OK |
| Obr. 9: $\gamma=0{,}24$, $C_0=0{,}20$, $\beta=0{,}42$, $\beta_c=0{,}38$, $\ell_0=20$, $\Gamma_0=2{,}8\cdot10^{-3}$ | ano | ano | OK |
| $\nu=0{,}01$ EUR = polovina spreadu | ano | doslova | OK |
| $G_0(t)$, $G_\infty=\kappa/(\Omega+\kappa)$ | rov. 28 | rov. 28 | OK |
| LF: $\alpha\approx0{,}6$ (0,36–0,77), H 0,695/0,716/0,768, R/S 0,696, objem 0,732 | ano | sekce C, D | OK |
| LF: Lo test 89/97/96 %; ACF $\alpha=0{,}39$; 75 %; 48/61 %; ≈20 %; $\beta\approx0{,}3$; surrogát H=0,66; Tab. II ≈0,5 | ano | ano | OK |
| LF: tvar rov. 9 $E(r\mid V)=\mathrm{sign}(V)\lvert V\rvert^\beta/\lambda$ | ano | rovnice v PDF textově poškozená | NEOVĚŘITELNÉ (jen slovně λ = likvidita) |
| Taranto I: TIM rov. 1–2, $R\leftrightarrow S$ rov. 3, rov. 5, HDIM rov. 6, rov. 10 | ano | totožné | OK |
| Taranto I: 63 dní, 50 akcií, 9:30–15:30, AAPL 9,14 tick, MSFT 1,00, $P(C)$=0,69/0,08, $C_{NC,C}(1)\approx0{,}95$ | ano | ano | OK |
| Taranto I: $D_{LF},D_{HF}$ TIM1/TIM2/HDIM2 | ano | Obr. 1, 8, 9 text | OK |
| Taranto II: MTD rov. 1–3, $\beta=2{,}38/2{,}21$, 11 par., ~500 par., EPE 1,928/1,199/1,181, trénink 10 dní | ano | ano | OK |
| Wyart: rov. 3, 5, 10, 32, 34, 36, 38 | ano | ano | OK |
| BFL rov. 6.8, 6.10 ($\theta(1-\rho^2)$) a $\alpha=\gamma+1$ (rov. 4.4), $\psi\approx0{,}3$ | ano | doslova | OK (potvrzuje N1: nesrovnalost je v samotných BFL) |
| N4 bod 3 (G záporná pro malý tick) | "chyba extrakce?" | je to $\tilde G=\Delta G$, ne $G$ | OPRAVENO (vyřešeno) |
| Otevřená otázka 3: Bucci, Mastromatteo, Eisler, Lillo, Bouchaud, Quant. Finance | špatné | Bucci, Benzaquen, Lillo, Bouchaud, PRL 122, 108302 (2019), arXiv 1811.05230 | OPRAVENO |
| Otevřené otázky 1, 2, 4 (Tóth+ 2015; Donier+ 2015; Eisler+ 2012) | [Z PAMĚTI] | existence potvrzena (ref. v Taranto II; arXiv 1412.0141; arXiv 0904.0900) | OK (obsah nečten) |
| Roll 1984 (vzorec, empirie 0,298 % / 1,74 %, 63,5 %) | ano | PDF nedostupné (403); vzorec ověřen vlastním odvozením | NEOVĚŘITELNÉ (empirická čísla) |

Nesrovnalosti/překlepy ve studiích: (1) BFL rov. 6.10 míchá midpoint $m$ a cenu obchodu (notační nedůslednost). (2) Taranto II text říká „$q_{i,j}$: $X_{t-g}=j\to X_t=i$“, ale rov. 4 normalizuje řádky $\sum_j q_{i,j}=1$ (opačné pořadí indexů); rov. 1 používá $q^g_{i_g,i}$. (3) BGPW $\beta=0{,}42$ vs. $\beta_c=0{,}38$ (není chyba). (4) Taranto I: HDIM „vždy lepší“ vs. [18] horší (už v kapitole N4).

## Kapitola 03 – Asymetrická informace
| položka | v kapitole | v originále | verdikt |
|---|---|---|---|
| Kyle 1 aukce: $\lambda=\sigma_v/(2\sigma_u)$, $\beta=\sigma_u/\sigma_v$, $\Sigma_1=\Sigma_0/2$, zisk $\tfrac12\sigma_u\sigma_v$, ztráta šumu $\lambda\sigma_u^2$ | ano | Çetin 1809.03885 rov. 1.1–1.3 + sympy | OK |
| odkaz „rov. 1.2 a 1.3“ přisouzen arXiv 2307.09392 | špatně | patří Çetin 2018 (1809.03885); Çetin–Larsen mají jen (3.7) | OPRAVENO |
| Diskrétní Kyle: $\lambda_n,\Sigma_n,\alpha_{n-1},\beta_n$, $\lambda_n\alpha_n<1$, $\alpha_N=0$ | ano | Çetin–Larsen rov. 2.4, Věta 2.1 | OK |
| $\lambda_n=\beta_n\Sigma_n/\sigma_u^2$ (Kyle 3.18) | ano | Çetin–Larsen důkaz B.1 + numerika N=2 | OK |
| Stabilita: stabilní N=1,2; nestabilní N≥3 (Věty 4.1, 5.5) | ano | abstrakt, Tab. 1; numerika $\hat\beta_3=1{,}36512$ souhlasí | OK |
| Spojitý čas (λ, Σ_t, θ*, most, zisk $\Sigma_0/\lambda$) | Khedher | zdroj 403; vlastní výpočet konzistentní | NEOVĚŘITELNÉ (zdroj), algebra OK |
| Faktor 2 (spojitý vs. 1 aukce) | ano | sympy: 1 vs. 0,5 při T=1 | OK |
| Kyle 1985 Econometrica 53, 1315–1335 | [Z PAMĚTI] | bibliografie Çetin: 53, 1315–1335 | OK (číslo sešitu 6 neověřeno) |
| Holden–Subrahmanyam 1992 (více insiderů) | [Z PAMĚTI] | JF 47, 247–270; Çetin: „multiplicity of insiders“ | OK |
| GM: $A=7$, $B=5$, spread $\gamma(V_H-V_L)$ | vlastní příklad | numerika | OK (čísla z GM článku NEOVĚŘITELNÉ, 403) |
| PIN: věrohodnost, PIN $=\alpha\mu/(\alpha\mu+2\varepsilon)$ | [Z PAMĚTI] | zdroje 403; konzistentní se stromem | NEOVĚŘITELNÉ |
| Spread prvního obchodu: jmenovatel $\mu+2\varepsilon$, „není PIN“ | chybné | správně $\alpha\mu+2\varepsilon$; spread $=(V_H-V_L)\cdot$PIN | OPRAVENO (chyba v mém odvození, sympy) |
| VPIN, ELO empirie (0,2251; 0,400; 51,84 %; 78,57 %; 0,996) | ano | PDF Stern 403 | NEOVĚŘITELNÉ |
| Andersen–Bondarenko čísla (0,53; 26 dnů; 4,3 %; 49 dnů; R² …) | ano | PDF au.dk 403 | NEOVĚŘITELNÉ |
| Mavropoulos+ 2026 čísla (320 dní, 6 693 051, 23,7 %) | ano | MDPI 403 | NEOVĚŘITELNÉ |
| Autoři 1809.03885 a 2307.09392 „neověřeni“ | ano | Çetin; Çetin & Larsen | OPRAVENO (doplněno) |

Nesrovnalosti: (1) kapitola přiřadila rovnice 1.2/1.3 špatnému článku. (2) V Çetin 2018 je značení $\sigma$ (rozptyl V) a $\sigma_\nu$ (šum) jiné než Kyle ($\Sigma_0,\sigma_u$). (3) Duplicitní překlep „arXiv 2307.09392 arXiv 2307.09392“ v kapitole odstraněn.

## Kapitola 04 – Market making
| položka | v kapitole | v originále | verdikt |
|---|---|---|---|
| AS rezervační ceny $r^a,r^b,r$ | ano | sympy (přesně) | OK (odvozeno; AS PDF 403) |
| AS spread $\gamma\sigma^2(T-t)+\tfrac2\gamma\ln(1+\gamma/k)$, spready 1,49/1,35/3,02 | ano | numerika 1,4908/1,3489/3,0217 | OK |
| AS tab. 1–3 (zisky, sm. odch.), rov. 7/8, sekce 3.3, ω-podmínka | extrakce | PDF NYU 403 | NEOVĚŘITELNÉ |
| GLF: $\alpha=\tfrac k2\gamma\sigma^2$, $\eta$, ODE, $u=-e^{-\gamma(x+qs)}v_q^{-\gamma/k}$ | ano | Prop. 1–2 doslova | OK |
| GLF Věta 1 kvótace + spread | ano | Thm 1 | OK |
| GLF Věta 2, Prop. 3, aproximace $(2q+1)/2\sqrt{\cdots}$ | ano | doslova | OK |
| Číselný příklad 3,28 tick; 0,068 tick | ano | numerika 3,279; 0,0679; parametry z GLF Obr. 1 | OK |
| GLF drift $\mp\mu/(\gamma\sigma^2)$, $\beta=k\mu$ | ano | Prop. 4, sekce 5.1 | OK |
| GLF $\xi$: $\pm\xi/2$, spread $+\xi$, $\eta e^{-k\xi/2}$ | ano | Prop. 5 | OK |
| GLF backtest: FT 15. 3. 2012, ATS 1105, P&L ≈ 1400 | ano | sekce 7, Obr. 11 | OK |
| GLF naivní P&L „−600 až 800 EUR“ | chybně | osa Obr. 12 je −600 až 200 | OPRAVENO (přesná hodnota nečitelná) |
| GLF: optimalita AS nedokázána | extrakce | závěr doslova | OK |
| Ho & Stoll 1981 JFE 9(1) 47–73 | [Z PAMĚTI] | GLF ref. [17] | OK (obsah nečten) |
| CJR: model, Prop. 6, Cor. 4, tab. 1, příloha A (β̂=3774 …), datování 2014/2018 | extrakce | ORA 403, na arXiv není | NEOVĚŘITELNÉ |
| Cartea–Wang | extrakce | ORA 403 | NEOVĚŘITELNÉ |
| Cont–Kukanov–Stoikov arXiv 1011.6402; Huang–Lehalle–Rosenbaum arXiv 1312.0563 | [Z PAMĚTI] | arXiv API: existují, názvy souhlasí | OK (JASA/obsah neověřen) |
| Moallemi–Yuan 2017 | [Z PAMĚTI] | nehledáno | NEOVĚŘITELNÉ |

Nesrovnalosti: (1) GLF sekce 6.6: text „přidat $2\xi$ ke každé kvótě“ vs. vzorce $+\xi/2$ (překlep autorů). (2) GLF Věta 1/2 platí s výjimkou hranic $q=\pm Q$ (jednostranné kvótace). (3) GLF Fig. 8 parametry se v různých obrázcích mění (σ 0,3/0,4/0,6/1,0) – kapitola používá hodnoty Obr. 1–3 (σ=0,3, A=0,9, k=0,3, γ=0,01, T=600 s) a ty souhlasí.

### Kapitoly 05-07
#### Ověření kapitol 05–07 proti originálním PDF (cyklus 4, 2026-12-17)

Pozn.: PDF stažena z arXiv (1412.0217, 1502.04592, 1302.1405, 1201.3572, 1308.6756, 1310.2033, 1609.05177, 1312.0563, 1104.4596, 1207.6325, 1412.4503). Sandbox zablokoval hosty pages.nes.ru, cis.upenn.edu, smallake.kr, math/courant.nyu.edu, mfe.baruch.cuny.edu, infoscience.epfl.ch, sites.google.com, ideas.repec.org (nebyly stahovány piráty ani zkoušeny obcházením).

## Kapitola 05
| položka | v kapitole | v originále (str./rov.) | verdikt |
|---|---|---|---|
| Bacry: počet metapříkazů, rok, podíl broker | 398 812, 2010, ~5 % | Sec. 1, 2.3, Tab. 1 | OK |
| Bacry: exponent $R$ (log-log/L2/L1) | 0,54 / 0,45 / 0,40 | Tab. 2 R.1, str. 9 | OK |
| Bacry: duration koeficienty | −0,23/−0,35/−0,23 | Tab. 2 R.2 | OK |
| Bacry: zápis $\eta$ s $T$ | $\sqrt{R/T}^{0,25}$ | $\eta\simeq\sqrt R/T^{0.25}$, str. 9 | OPRAVENO |
| Bacry: transientní $\gamma_{tr}$ | 0,64; 0,80 (3–15 min) až 0,54 (90–300) | rce (7), Tab. 3 (v závorce u rce 7 překlep 0,68) | OK |
| Bacry: HIM $\lambda^\pm$ , $\phi=\alpha(\gamma+t)^b$, $b\approx-1,5$, $\|\phi\|_1\approx0,8456$, $C\in\{0,5;0,7;0,8;0,85\}$ | totéž | rce (11)–(14), Sec. 6 | OK (doplněno $\gamma=0,25$ fixní) |
| Bacry: $\eta_\infty=f(r)T(1-C)/(1+\|\phi\|_1)$ | totéž | rce (18) | OK |
| Bacry: rozpad ~0,6; do tuctu dnů k nule | nejasné / „tucet dnů“ | Závěr | OK (značka „nejasné“ odstraněna) |
| Zarinelli a kol. 2015 (Z PAMĚTI) | titul z paměti | Bacry ref. list: „In preparation“ | částečně OVĚŘENO (jen existence citace) |
| Donier–Bonart (arXiv 1412.4503) | autoři neověřeni | titulní strana PDF | OVĚŘENO (autoři, v3 2015); jen abstrakt čten |
| Almgren–Chriss: rce 1–19, příklad | z výtahu | originál nedostupný | NEOVĚŘITELNÉ (host blokován) |
| Almgren a kol. 2005: $\alpha,\beta,\delta,\gamma,\eta$ | z výtahu | nedostupné; vedlejší: Bacry str. 9 cituje „power of 0.6“ | NEOVĚŘITELNÉ (jen $\beta=0,6$ potvrzeno nepřímo) |
| Obizhaeva–Wang Prop. 1–3, Tab. 1 | z výtahu, poškozené | nedostupné | NEOVĚŘITELNÉ |
| Gatheral 2010 Cor. 4.2, Lemma 4.1/5.1, čísla | z výtahu | nedostupné; Bacry cituje QF 10(7):749–759 | NEOVĚŘITELNÉ |
| Bouchaud a kol. 2018 kniha (Z PAMĚTI) | z paměti | – | NEOVĚŘITELNÉ |

Nesrovnalosti/překlepy: Bacry: $\gamma_{(tr)}$ 0,64 vs. 0,68 (překlep). Bacry cituje AC jako 2000, J. Risk 3(2):5–39 (potvrzuje poznámku o datu). Ostatní nesrovnalosti AC/OW/Gatheral/Almgren nelze posoudit bez PDF.

## Kapitola 06
| položka | v kapitole | v originále (str./rov.) | verdikt |
|---|---|---|---|
| Log-likelihood (Z PAMĚTI) | $\sum\ln\lambda-\int\lambda$ | BMM rce (70) str. 40; FS15 rce (9) | OVĚŘENO |
| MLE $O(N)$ pro exp. jádro | tvrzeno | BMM App. C.1; FS15 u (9) | OVĚŘENO |
| $\Lambda=\mu/(1-n)$; $n$ = podíl endogenních | OK | BMM rce (21), str. 22; FS12 str. 12 ($n/(1-n)$ ÷ $1/(1-n)$) | OK |
| Jádra BMM, $\Lambda=\mu\gamma/(\gamma-\alpha)$ | OK | rce (9), (32), (63) | OK |
| Markov $d\lambda=-\beta\lambda dt+\alpha\beta dN$ | „bez $\mu$“ | BMM rce (8) skutečně bez $\mu$ (překlep, nekonzistentní s rce 2–3) | OK (upřesněno jako překlep paperu) |
| $\|\Phi\|\approx1-(V/E)^{1/2}$ | „podezřelé, chyba výtahu nebo paperu“ | BMM rce (64), str. 23 doslova $(V/E)^{1/2}$ | OVĚŘENO: překlep paperu; správně $(E/V)^{1/2}$ |
| $V/E\to(1-n)^{-2}$ (Z PAMĚTI) | z paměti | z BMM rce (23) pro $z=0$ a $\hat c(0)\simeq V/T$ | OVĚŘENO |
| BMM: JR nepokrývá chvost $<2$ | „$\gamma<2$“ | str. 18: exponent „strictly smaller than 2“ = $1+\gamma<2$ | OPRAVENO ($\gamma<1$) |
| BMM: Bund 75 dní 2009; Da Fonseca $\alpha\ge0,9$, $\beta\in[0,02;0,1]$ | OK | str. 20, 28 | OK |
| HBB: kernel, $n=\phi_0/\varepsilon$, $\varepsilon\approx0,15$, $\approx0,45$ (DFA), $H\approx0,63/0,95$, $m=5,M=15$, $w=1/R$, $h$, RTH 9:30–16:15, 2měs. okna | OK | rce (4), (14), (15), Fig. 1, 5; Sec. III | OK |
| HBB: crossover 5 min vs. 10–20 min vs. 1 den | OK | úvod, Sec. III.C | OK (nesrovnalost potvrzena) |
| FS12: data (24 309 652; 298 586 423; 2 431 967 666), chyby 1,4/0,6/3,5 %, okna 10/20/30 min krok 5 | OK | str. 6–10 | OK |
| FS12: $n$ po režimech 0,3→0,6→0,7→0,7–0,8; flash crash 0,72→0,95 | OK | str. 14–16 | OK |
| FS12: abstrakt vs. tělo (nesrovnalost č. 3) | „odporují si“ | abstrakt: exogenní podíl 70 %→<30 %, tj. v souladu | OPRAVENO (nesrovnalost neexistuje) |
| FS15: outliery 0,28 / 0,98 / 0,17 %; špatná specifikace ≥0,2 / <0,07; lokální maxima (0,0751 vs. 1,1054; S 2,09 vs. 2,85·10⁵); spojení 0,5+0,2→1, 40 % μ→0,9, 60 %→1 | OK | Sec. 4 | OK |
| FS15: 0,856 pro Poisson | bez podmínky | platí pro balíčky ≈6,8 událostí/s; stejné i pro $n=0,5$ | OK (doplněna podmínka) |
| JR: Věta 2.2 (CIR), Věta 3.1 (Heston), Prop. 2.3 ($T\sim(1-\|\varphi\|)^{-1/\alpha}$, heuristika), Ass. 3 | OK | rce v textu | OK |
| EFR: $H=\alpha-1/2$ (Z PAMĚTI) | z paměti | Ass. 3.1, Thm 3.1, text pod rce (8) | OVĚŘENO (+ pozn.: „α blízko 1/2“ nesedí s HBB 0,15) |
| EFR: preprint v1 | OK | titulní strana | OK |
| Mark–Sila–Weber 2022 (BitMEX, $n\approx0,8$) | z výtahu | host blokován | NEOVĚŘITELNÉ |
| Časopisy BMM/HBB/FS (Z PAMĚTI) | z paměti | arXiv PDF je neobsahuje | NEOVĚŘITELNÉ |

Nesrovnalosti: BMM rce (64) překlep; BMM rce (8) chybí $\mu$; EFR tvrdí $\alpha\approx1/2$, HBB krátké lagy 0,15; FS12 abstrakt jen nešťastně formulován.

## Kapitola 07
| položka | v kapitole | v originále (str./rov.) | verdikt |
|---|---|---|---|
| CdL Prop. 1 rce (3) | $r^{a+b}$, $r=(\mu+\theta)/\lambda$ | $\sqrt{r^{a+b}}$ | OPRAVENO |
| CdL rce (4) | $I_n(2\sqrt{\lambda(\theta+\mu)u})$ | $I_n(2\sqrt{\lambda(\theta+\mu)}\,u)$ | OPRAVENO |
| CdL chvost: index 2 / 1; $E\tau=\infty$ | OK | Prop. 1 | OK |
| CdL Prop. 2 rce (7) | OK | str. 11 | OK |
| CdL Prop. 3: Cov, $p_n$ (jmenovatel 2) | „jmenovatel zkomolený“ | originál má 2 | OPRAVENO (chyba výtahu) |
| CdL Věta 1, $D(f)$, rce (13) | OK | str. 14–15 | OK |
| CdL Věta 2 a rce (14) s $\pi\lambda$ | OK, překlep | str. 16–17 | OK (překlep paperu potvrzen) |
| CdL „$\lambda+\theta\le\mu$“ v Sec. 4 | překlep | str. 13 | OK |
| CdL Tab. 2–3 (98,82/98,80/98,71 %; 2204/2331, 317/325, 102/104; 26. 6. 2008) | OK | Tab. 2–3 | OK |
| HLR: generátor, $K=3$, prahy $4/9$ AES, $\theta=0,7$, $\theta^{reinit}=0,85$ | OK | Sec. 2, 2.3.2, 3.1, 4.1 | OK |
| HLR: Tab. 1–2 (159 250/129 400; 7 282/8 626; 1,43/1,99; ATS 637, AES 836/1068/1069) | OK | Tab. 1–2 | OK |
| HLR: 5 vs. 14 bps; $\eta$ 0,08 vs. 0,39 | OK | Sec. 3.1.2 | OK (doplněno $\theta=1,\theta^{reinit}=0$) |
| HLR: typy v textu (duplicitní $q$ v součtu, „Table 5.5“) | překlepy | str. 4, 5.5 | OK |
| DR: regrese rce (4), Tab. 2 ($p_1$ 0,67–1,67; $p_2$ 0,02–0,13; $R^2$ 0,73–0,97) | OK | Tab. 2 | OK |
| DR: Tab. 1 (72,7 až 99,6 %; 10 futures; 15. 5.–31. 12. 2009; QuantHouse) | OK | Tab. 1, str. 17 | OK |
| DR: $\hat\eta=N^{(c)}/(2N^{(a)})$ | bez podmínky | konzistentní jen pro $\alpha\to0$ | OK (doplněna podmínka) |
| DR: rce (7), (10), optimum $\eta=1/2$ | OK | Sec. 5 | OK |
| Robert–Rosenbaum 2011 (Z PAMĚTI) | z DR | nestažen | NEOVĚŘITELNÉ (jen shoda s DR) |
| Moallemi–Yuan 2017: Lemma 1, Věty 1–3, Tab. 3, čísla | z výtahu | host blokován | NEOVĚŘITELNÉ |
| Stoikov 2018 mikrocena | slidy + abstrakt | hosty nedostupné | NEOVĚŘITELNÉ |
| Časopisy HLR/CdL/DR (Z PAMĚTI) | z paměti | arXiv PDF je neobsahují | NEOVĚŘITELNÉ |
| Cont–Cucuringu–Zhang 2021; Kolm–Turiel–Westray 2021 (Z PAMĚTI) | z paměti | nehledáno | NEOVĚŘITELNÉ |

Nesrovnalosti/překlepy v originálech (potvrzené): CdL Sec. 4 „$\lambda+\theta\le\mu$“, (14) s $\pi\lambda$, označení tabulek 2.1/2.2; HLR duplicitní $q$ v součtu, „Table 5.5“. Nepotvrzené (zdroje nedostupné): všechny položky Moallemi–Yuan, Stoikov.

### Kapitoly 08-10
#### Ověření kapitol 08, 09, 10 (cyklus 4, 2026-12-17)

**Omezení:** síťová politika povolila jen arXiv. Originály (NBER, UMD, FCA, CFTC, davidhbailey.com, carmamaths, escholarship, Duke, Berkeley, gwern, UCLA, Stanford, UBC) vrátily HTTP 403, WebFetch nepřeložil hostitele. Žádný hlavní zdroj kapitol 08–10 není na arXiv. „OK“ proto znamená ověřeno vlastním odvozením, přepočtem nebo arXiv:1603.06183, ne doslovným srovnáním s originálem. Skripty: skripty/v.py, w.py. PDF: pdf/1603.06183.pdf, 1912.04012.pdf, 1710.01787.pdf.

## Kapitola 08
| položka | v kapitole | v originálu (str./rov.) | verdikt |
|---|---|---|---|
| Součet podmínek: $\lambda_{inv}s/2=Nc_{speed}$ | rov. 6.3 | vlastní odvození (algebra) | OK (odvození) |
| Rozdíl: $\lambda_{inv}s/2=L(s)$, jediné $s^*$ | rov. 6.4 | vlastní odvození | OK (odvození) |
| Tvar podmínek nulového zisku LP a snipera 6.1–6.2 | rekonstrukce | nedostupné | NEOVĚŘITELNÉ |
| ES–SPY korelace 0,0073 / 0,0923 / 0,4622; 97 ms → 7 ms; 0,08 b.; 891/den | Tab. 3, Fig. | nedostupné | NEOVĚŘITELNÉ |
| 312 tis. USD/den ≈ 75 mil./rok | sekce 1 | nedostupné; poměr = 240 dnů | NEOVĚŘITELNÉ (poznámka přidána) |
| Aquilina: 0,42/0,53 bp, 22 % objemu | sekce 3 | $0{,}419/0{,}534=0{,}785$, tj. 21,5 % | OK konzistence, ne originál |
| Aquilina: 17 % spreadu | $0{,}53/3{,}1$ | výpočet 17,1 % | OK |
| Aquilina QJE ročník/strany | [Z PAMĚTI] | nedostupné | NEOVĚŘITELNÉ, značka ponechána |
| Menkveld: 0,88 € = 1,55 − 0,68 | sekce 4 | 0,87 | OK konzistence |
| Baron: 85 = 18 + 39 + 28; Sharpe 4,30 | sekce 5 | součet souhlasí | OK konzistence / NEOVĚŘITELNÉ čísla |
| FBA: 100 ms / 100 µs = 1000× | sekce 2.4 | výpočet | OK |

Nesrovnalosti mezi autory a překlepy (z kapitoly, beze změny): číslování a notace BCS (NBER 6.1–6.4 vs. UMD 3, 5–7); top-3 55 % vs. 54 %; Menkveld 80 % vs. 78 %; Baron 3 vs. 4 autoři. Nově: 75 mil./312 tis. = 240 dnů.

## Kapitola 09
| položka | v kapitole | v originálu (str./rov.) | verdikt |
|---|---|---|---|
| Rozptyl SR: $(1-\gamma_3SR+\frac{\gamma_4-1}{4}SR^2)/n$; normál $1+\frac12SR^2$ | sekce 1 | MC: 0,00642 vs. 0,00625; normální 0,00281 | OK (odvození + simulace) |
| $E[\max_N]$ vzorec (Gumbel, $\gamma$) | sekce 2 | odvození; MC N=10: 1,539 vs. 1,575 | OK (nadhodnocuje o 1–2 %) |
| N=10 → 1,57; N=45, 5 let → 1,00; N=7, 2 roky → 0,98; N=128 → 2,62 | sekce 2 | přepočet | OK |
| MinBTL: N=45 → 5,00 let, mez 7,61; N=9250 → 14,76 | sekce 3 | přepočet | OK |
| minTRL Fig. 8: 2,73 a 3,24 roku, +18,7 % | sekce 1 | přepočet 688,2 dne; 38,88 měsíce | OK |
| PSR příklad: 0,9862; minTRL 1019 dní | implikace | přepočet | OK |
| Bonferroni t: 4,55 (N=9250), 4,06, 3,48 | implikace | přepočet | OK |
| HLZ: Bonf. 3,78 ↔ M ≈ 319; t=3 ↔ p=0,27 %; $c(316)=6{,}3345$ | sekce 5 | přepočet | OK konzistence |
| Harvey–Liu příklad ($p_S$, $p_M$, HSR, haircut) | 0,0008; 0,15; 0,32; 60 % | $t_{239}$: 0,00093; 0,169; 0,31; 59 %; normál: 0,00079; 0,146; 0,325; 57 % | OPRAVENO (poznámka) |
| $p_M=1-(1-p_S)^N$, N=10 → 0,401 | sekce 5 | přepočet 0,4013 | OK |
| CPCV: $\binom62=15$, cest = $\binom{N-1}{k-1}=5$ | sekce 6 | odvození | OK (odvození) |
| PBO: $\binom{16}{8}=12\,870$ | sekce 7 | výpočet; 12 780 je chyba | OK |
| Příklad 8.1: PSR-stat 2,83 při SR 1,27 | sekce 3 | můj přepočet 2,53–2,54 | NEOVĚŘITELNÉ (nesoulad poznamenán) |
| DSR přesný zápis, $\hat N=\hat\rho+(1-\hat\rho)M$, embargo | [Z PAMĚTI] | nedostupné | NEOVĚŘITELNÉ, značky ponechány |

Nesrovnalosti (z kapitoly, beze změny): znaménko v rov. 6.5/10.8 BBLZ; číslování vět a exhibitů; PBO 0,04 % vs. 4 %; 1,27 vs. 1,3; H&L 0,616 vs. 0,621 %. Nově: PSR-stat 2,83 vs. 2,53; H–L příklad míchá $t$ a normál.

## Kapitola 10
| položka | v kapitole | v originálu (str./rov.) | verdikt |
|---|---|---|---|
| Beta–binomický posterior, Beta(15,7): 0,682 / 0,961; Beta(24,16): 0,600 / 0,900 | sekce 1.2 | numerická integrace | OK (odvození) |
| Normal–normal: w 0,10 / 0,41, střed 4 % / 16 %, sd 0,19 / 0,38 | sekce 1.3 | přepočet | OK |
| Kelly 1956: $\ell^*=q-p$, $G_{\max}=1+p\log p+q\log q$, $H(\alpha)-H(X/Y)$ | sekce 3.1 | odvození, num. 0,531004 | OK (odvození) |
| $f^*=(bp-q)/b$, $m/(ab)$ | sekce 3.2 | odvození | OK |
| $f_c$ pro $p=0{,}53$ | 0,11973 | kořen 0,119712 | OPRAVENO |
| $f^*=\mu/\sigma^2$, $g=0{,}1155$ (S&P) | sekce 3.3 | přepočet 0,11556 | OK |
| $c(2-c)$; $x^{2/c-1}$; 2/3 a 8/9 | sekce 3.4 | odvození; arXiv:1603.06183 rov. (6), $\lambda=2/c-1$ | OK |
| Berkeley tabulka P: 0,89 / 0,67 / 0,56 / 0,50 | sekce 3.4 | přepočet 0,889 / 0,667 / 0,558 / 0,5 | OK |
| Berkeley řádek c=0,1: 0,999 | sekce 3.4 | vzorec 1,000 | OK (zaokrouhlení) |
| Thorp 3.5: 0,25 / 0,75 / 1,25 / −0,75 | sekce 3.5 | odvození | OK |
| Prop účet (4.1) a tabulka $P_{pass}$, $E[T]$ | sekce 4 | přepočet 0,884, 0,691, 0,599, 0,550, 0,533, 0,525; 765, 154, 40, 10, 4,5 dne | OK |
| $P=1/2$ pro $\mu=0$ | sekce 4 | $k=-1$ → 0,5 | OK |
| Sekretářka: $r_1=1,1,2,2,3,3,3,4$; $P_{r_1}$; n=100: 38 / 0,371; n=20: 8 / 0,384 | sekce 5.2 | přepočet | OK |
| Aukce: $(n-1)/(n+1)$, $E[\max\varepsilon]=(N-1)/(N+1)$ | sekce 6 | odvození, MC 0,820 | OK |
| GM: spread $\gamma(V_H-V_L)$, odds $(1+\gamma)/(1-\gamma)$ | sekce 7 | odvození | OK |
| Kalman, FTMO, Snellova obálka, autorství Berkeley | [Z PAMĚTI] | nedostupné | NEOVĚŘITELNÉ, značky ponechány |

Nesrovnalosti (z kapitoly, beze změny): základ log a $p$/$q$ u Kellyho; $f_c$ vs. $2f^*$; indexace sekretářky; Milgromovy slidy bez vzorce první ceny. Nově: Thorpova $f_c=0{,}11973$ (z výtahu) vs. 0,119712.

### Kapitoly 11-13
#### Ověření kapitol 11–13 (cyklus 4, 2026-12-17)

Rozsah: z relace šel stáhnout jen arXiv (ostatní hosty proxy odmítla: MIT OCW, Imperial, NBER, CMU, hastie.su.domains, LMAX, LWN, Chips and Cheese, Cloudflare, RWO, Jane Street, Nasdaq, Redhat, univerzita Évry). Plné PDF přečtena cíleně (pdftotext + grep): arXiv 1204.0646, 0708.0998, 2109.02776, 2112.06807, 1410.3394, cond-mat/0504317. Skripty: `/tmp/claude-0/-home-user/d4d0946e-b814-5998-9b6c-6043bd68d4a6/scratchpad/overeni/skripty/chk1113.py`, `chk13.py`, `chk3.py`.

## Kapitola 11

| položka | v kapitole | v originálu (str./rov.) | verdikt |
|---|---|---|---|
| Definice BM, Lévy–Ciesielski, Donsker | [Z PAMĚTI] | zdroj nedostupný | NEOVĚŘITELNÉ |
| Itôův integrál, levý konec | $\int W\,dW=\tfrac12(W_T^2-T)$ | vlastní odvození (pravý konec $+T$) | OK |
| Definice martingalu | [Z PAMĚTI] | nedostupné | NEOVĚŘITELNÉ |
| Optional stopping + bariéra $\frac{1-e^{2\mu a/\sigma^2}}{e^{-2\mu b/\sigma^2}-e^{2\mu a/\sigma^2}}$ | vzorec, limita $a/(a+b)$ | odvození + MC (0,375 vs 0,388, SE ≈ 0,008), limita numericky 0,33333 | OK pro omezený případ |
| Feynman–Kac PDR | $u_t+\mu u_x+\tfrac12\sigma^2u_{xx}-ru=0$ | vlastní odvození Itô; BS PDE rezidua 0 | OK |
| GBM: $E S_t$, medián, drift $\mu-\sigma^2/2$ | viz kap. | MC 2 mil. cest: 1,2224 vs 1,2214; medián 0,7485 vs 0,7483 | OK |
| GARCH(1,1) stacionarita, poločas | $\omega/(1-\alpha-\beta)$ | vlastní odvození | OK |
| Heston, Feller $2\kappa\theta\ge\xi^2$ | [Z PAMĚTI] | scale funkce $v^{-2\kappa\theta/\xi^2}e^{2\kappa v/\xi^2}$ (sympy) | OK (Feller); Heston SDE NEOVĚŘITELNÉ |
| Optimismus $2d\sigma^2/N$, $C_p$ | [Z PAMĚTI] | odvození + simulace 0,296 vs 0,300 | OK; AIC NEOVĚŘITELNÉ |
| Ridge, SVD tvar, MAP čtení | [Z PAMĚTI] | derivací, numericky | OK |
| Lasso soft-thresholding | [ODVOZENO] | beze změny | OK |
| ESL 1 SE pravidlo, výběr uvnitř CV | [Z PAMĚTI] | ESL nedostupný | NEOVĚŘITELNÉ |
| Bergmeir–Hyndman–Koo, MIT, Jacquier, CMU výtahy | [ZDROJ] | nedostupné | NEOVĚŘITELNÉ (neměněno) |
| GJR: $H\approx0{,}1$, abstrakt | abstrakt | arXiv 1410.3394, abstrakt str. 1 | OK |
| ZMA: $E[Y,Y]=[X,X]+2n\eta^2$, Var $=4nE\varepsilon^4$, odhad $\eta^2$ | eq. 10–12 | odvození + simulace (5998 vs 6000; 36 990 vs 36 000) | OK; překlep $\eta$/$\eta^2$ vyřešen |
| ZMA šumová chyba $\sqrt{K/n}(\dots)\to2\sqrt{E\varepsilon^4}Z$ | $\sqrt{K/n}$ | správně $K/\sqrt n$ (Var avg ≈ $4nE\varepsilon^4/K^2$, sim 39,6 vs 40,0); u plného TSRV zbývá $8n\eta^4/K^2$ (sim 26,6 vs 26,7) | OPRAVENO |
| ZMA diskretizační rozptyl $\tfrac83\int\sigma^4$ | $\tfrac83$ | MC dává $\tfrac43\tfrac Kn\int\sigma^4$ (0,00645 vs 0,00667) | NEPOTVRZENO (ponecháno s varováním) |
| Broadie–Glasserman–Kou konstanta 0,5826 | [Z PAMĚTI] | $-\zeta(1/2)/\sqrt{2\pi}=0{,}58260$ | OK (konstanta), věta NEOVĚŘITELNÁ |

Nesrovnalosti a překlepy: ZMA výtah měl $\eta$ místo $\eta^2$ (potvrzeno jako překlep výtahu/studie); „rychlost $n^{1/6}$“ je rychlost $n^{-1/6}$ chyby; hodnota $\tfrac83$ patrně nesprávně převzatá z výtahu; MIT, Jacquier, CMU překlepy z výtahů nelze porovnat (originály nedostupné).

## Kapitola 12

Žádný z primárních zdrojů nebyl dostupný (nearXivové hosty). Ověřena jen aritmetika.

| položka | v kapitole | v originálu | verdikt |
|---|---|---|---|
| Světlo 1 stopa/ns, vlákno ≈ 5 ns/m | [Z PAMĚTI] | vlastní výpočet: 0,984 ft/ns, 4,9 ns/m (index lomu 1,468 z paměti) | OK (index lomu z paměti) |
| Little $L=\lambda W$, Amdahl | [Z PAMĚTI] | vlastní odvození | OK |
| ITCH 288 b / 10 Gb/s = 28,8 ns; 714 ns/paket; 107 ns×3 GHz=321 cyklů; 125/3,8 GHz = 32,9 ns; poměry 2,0 a 2,7 | aritmetika | výpočet | OK |
| Délky zpráv ITCH (36, 40, 31, …) | z výtahu | součty polí z paměti sedí; specifikace nedostupná | NEOVĚŘITELNÉ (jen konzistence) |
| Disruptor Tab. 2–4, Chips and Cheese, Cook, RWO, Minsky, Solarflare, Cloudflare | čísla | zdroje nedostupné | NEOVĚŘITELNÉ |
| Cook `std::pow` 478 195 ns, hot path 0,01 % | výtah | nedostupné | NEOVĚŘITELNÉ |
| TSO, acquire/release, ABA, L1 4–5 cyklů, OUCH, FIX, SBE, FPGA latence, NUMA, isolcpus | [Z PAMĚTI] | nedostupné | NEOVĚŘITELNÉ (25 značek zůstává) |
| Volné místo ring bufferu $N-(\text{head}-\text{tail})$ | [Z PAMĚTI] | identita | OK |

## Kapitola 13

| položka | v kapitole | v originálu (str./rov.) | verdikt |
|---|---|---|---|
| Řekové, vanna, volga, BS PDE | [Z PAMĚTI] | sympy derivace, shoda ≥12 míst, reziduum 0 | OK |
| Leland $\hat\sigma^2$ | [Z PAMĚTI] | heuristické odvození tvaru; originál nedostupný | OK (tvar); rigoróznost NEOVĚŘITELNÁ |
| Sticky strike/delta, $\Delta+\mathcal V\partial_S\sigma$ | [Z PAMĚTI] | řetízkové pravidlo | OK |
| $g(k)$ | zkomolená extrakce | G–J 1204.0646 rov. (2.1), str. 4: druhá mocnina celé závorky | OK |
| $p(k)=\partial^2C/\partial K^2$ | bez faktoru | G–J důkaz Lemma 2.2 totéž; numericky $\partial^2C/\partial K^2=e^{-k}g\ldots$ | OPRAVENO (poznámka) |
| Lemma 2.1, 2.2, 3.3, Rem. 3.1, 4.3, Ex. 3.1 parametry | viz kap. | G–J str. 3–9, 15–16, shodné | OK |
| Raw SVI rov. (3.1) a podmínky | viz kap. | G–J str. 5 | OK |
| Význam parametru $\sigma$ SVI | „zakřivení“ | G–J: $\sigma$ snižuje ATM zakřivení | OPRAVENO |
| SABR dynamika | extrakce | Obłój rov. (1), str. 1 | OK |
| SABR $\sigma_B$ rov. (2.17) | vzorec | Hagan nedostupný; $\nu\to0$ limit = Taylor $\sinh u/u$ (1/24, 1/1920), časový člen = Labordère 5.34 se $C=f^\beta$ (sympy 0) | OK strukturálně, doslovný tisk NEOVĚŘITELNÝ |
| Obłój korekce $I^0$, $\beta\to1$, příklad $\tau=15,\rho=-33\%,\beta=0{,}4,\nu=25\%$ | viz kap. | Obłój Tab. 1, str. 2–4 | OK |
| Dupire / $\sigma_{loc}^2=\partial_Tw/g$ | [Z PAMĚTI] | numericky 0,093283405 vs 0,093283405; const-vol $r,q$ dává 0,36 | OK |
| 2109.02776: počty obchodů, α5 −0,458/−0,426/−0,395, SPX −0,17, 3:2 | viz kap. | str. 8–9, tabulky | OK |
| VRP S&P 500 „−0,03 až +0,002“ | | Tab. 3: −0,09; −0,03; −0,04; +0,002 | OPRAVENO (−0,09 až +0,002) |
| 2112.06807: ε_rel 44,14 vs 25,86; ES5 −4,34 vs −1,13; 60 vzorků; období | viz kap. | Tab. 11, backtest tabulka, str. 22–25 | OK |
| „1M: nástroje nepomohly“ | | text závěru ano, Tab. 10 SVCJ-calm −2,20 → −1,01 | OPRAVENO (upřesněno) |

Nesrovnalosti mezi autory: Hagan (A.65) vs (2.17a) (Obłój, pozn. 4); Hagan–Woodward vs Hagan/Berestycki pro $\nu=0$; 2112.06807 si v závěru protiřečí s vlastní Tab. 10; G–J vynechává $e^{-k}$ u $\partial^2C/\partial K^2$. Autoři studií byli doplněni (Alexander–Deng–Feng–Wan; Matic–Packham–Härdle).

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/Gamma a dealeři|Gamma a dealeři]] · [[Mapa/Pojmy/Paper trading|Paper trading]] · [[Mapa/Pojmy/Velikost pozice|Velikost pozice]]
- **Vedlejší kapitoly:** [[knihovna/kvant/13-opce-vol-surface|13 Opce, volatilitní plocha, SABR/SVI a inventářové riziko opčního…]] · [[knihovna/kvant/15-krypto-mikrostruktura|15 Krypto mikrostruktura: perpetuals, likvidace, ADL a cenové…]] · [[knihovna/kvant/README|Kvantová znalostní báze („mozek“ – mikrostruktura, HFT,…]]
- **Zmiňuje ji:** [[knihovna/kvant/README|Kvantová znalostní báze („mozek“ – mikrostruktura, HFT,…]]
<!-- /souvisi -->
