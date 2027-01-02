---
kapitola: 21
tema: Regulatorní a tržní design (velikost ticku, implicitní spread, MiFID II, maker-taker vs. inverted poplatky, optimální tick pro burzu, krypto jako designová volba)
cyklus: 4
datum: 2026-12-17
navazuje_na: 07 (fronty, velký tick, uncertainty zones), 08 (latence; Budish–Cramton–Shim a FBA se zde neopakují), 04 (market making)
---

# 21 Regulatorní a tržní design: tick, poplatky, batch aukce

> **Poctivostní poznámka k metodě čtení.** Šest zdrojů z arXiv jsem četl **doslovně** (curl + `pdftotext`, rovnice a tabulky přepsané z textu, uvedena čísla rovnic/tabulek).
> Zdroje na SSRN / u vydavatelů (Battalio–Corwin–Jennings 2016, Comerton-Forde–Grégoire–Zhong 2019, Albuquerque–Song–Yao 2020,
> Foucault–Kadan–Kandel 2013, Chordia–Goyal–Jegadeesh, Budish–Cramton–Shim 2015) **se nepodařilo číst**: hostitelé (hec.ca, runi.ac.il, mendoza.nd.edu, sec.gov, ideas.repec.org, binance.com) jsou
> v tomto sandboxu zablokováni (HTTP 403 / DNS). Z nich mám jen metadata a krátké výtahy z webového vyhledávání (označeno **[VÝTAH Z VYHLEDÁVÁNÍ – ověřit]**)
> nebo paměť (**[Z PAMĚTI – ověřit]**). Žádné číslo z těchto článků nepovažuj za ověřené.

## 0. Jaký problém řešíme
V kap. 07 jsme viděli, že u **velkého ticku** (spread téměř vždy 1 tick) dynamiku ceny určují fronty a že tick tedy není „drobnost“, ale parametr trhu.
Burza či regulátor má tři páky, které přímo mění mikrostrukturu, i když se nezmění žádný účastník:
1. **velikost ticku** (hrubost cenové mřížky),
2. **poplatky** (kdo platí/dostává při pasivním a agresivním plnění),
3. **pravidla párování** (průběžný trh vs. dávkové aukce, rychlostní zpomalovače; viz kap. 08).

Otázky: (a) Jak změřit, zda je tick „příliš velký“? (b) Dá se předpovědět spread po změně ticku? (c) Co dělá rozdělení poplatku maker/taker při binding ticku?
(d) Existuje „optimální“ tick a podle koho?

---

## 1. Dayri–Rosenbaum: implicitní spread a optimální tick (arXiv 1207.6325v2; čteno doslova)

**Problém.** Pro velký tick je efektivní spread skoro konstantně 1 tick, takže spread přestává nést informaci o nákladech. Autoři hledají veličinu, která roli spreadu převezme.

**Model s uncertainty zónami (sekce 2.2).** Latentní efektivní cena $X_t$ je spojitý semimartingal (předpoklad H1)
$$X_t = X_0+\int_0^t a_u\,du+\int_0^t\sigma_{u-}\,dW_u ,$$
$\alpha$ = hodnota ticku, $0<\eta\le 1$ parametr. Poslední obchodní cena $P_t$ se **změní o tick teprve tehdy**, když $X$ překročí pásmo kolem půlticku (H2):
horní hranice $P_{t_0}+\alpha/2+\eta\alpha$, dolní $P_{t_0}-\alpha/2-\eta\alpha$; po průchodu následuje obchod za $P_{t_0}\pm\alpha$.
Šířka zóny, kde mohou nastat nákupy i prodeje u stejných kotací $[b,b+\alpha]$, je **$2\eta\alpha$** – tu autoři nazývají *implicitní spread* (sekce 2.2.3: bid zóna, buy/sell zóna, ask zóna).

**Odhad $\eta$ (sekce 2.3).** $\hat\eta = N^{(c)}/(2N^{(a)})$, $N^{(a)}$ = počet jednotickových alternací (skok opačným směrem než předchozí), $N^{(c)}$ = pokračování. Konzistentní pro $\alpha\to 0$.
Realizovaná variance obchodní ceny (rce 1): $\sum (P_{t_{i+1}}-P_{t_i})^2\to \sigma^2 t/(2\eta)$, tedy pro $\eta<1/2$ je vysokofrekvenční realizovaná variance **větší** než efektivní (klesající „signature plot“); pro $\eta=1/2$ je plochý.

**Náklad a zisk (sekce 4.1, doslova ověřeno).** Tržní příkaz nahoru proběhne za $P_t=X_t+\alpha/2-\eta\alpha$. Další pohyb ceny je dolů s pravděpodobností $\frac1{1+2\eta}$ (hranice $X_t-2\eta\alpha$), nahoru s $\frac{2\eta}{1+2\eta}$ (hranice $X_t+\alpha$). Očekávaný ex-post zisk tržního příkazu:
$$(X_t+\tfrac\alpha2-\eta\alpha)-\Big[\tfrac{1}{1+2\eta}(X_t-2\eta\alpha)+\tfrac{2\eta}{1+2\eta}(X_t+\alpha)\Big]=\tfrac\alpha2-\eta\alpha .$$
(Vlastní kontrola: závorka = $X_t$, protože $-2\eta\alpha+2\eta\alpha=0$; pravděpodobnosti odpovídají gambler's ruin pro martingal s hranicemi ve vzdálenostech $2\eta\alpha$ a $\alpha$.)
Při klasické efektivitě malého ticku je náklad tržního příkazu nulový; u velkého ticku je **kladný**: $\alpha/2-\eta\alpha$ platí takers a vydělávají makers (jako agregovaná skupina).

**Vazba na volatilitu na obchod (sekce 1.2, 3).** Z Madhavan–Richardson–Roomans: $S\sim 2\sigma_{tr}+2\phi$, kde $\sigma_{tr}$ je směrodatná odchylka efektivní ceny na obchod. Zisk makerů na obchod je $S/2-\sigma/\sqrt M$ ($M$ = počet obchodů/den; připisováno Wyart a kol., **citováno v textu, ne čteno**). Porovnáním s $\alpha/2-\eta\alpha$:
$$\eta\alpha\sim \sigma/\sqrt M .$$
Empirická regrese (rce 4): $\sigma=p_1\,\eta\alpha\sqrt M+p_2\,S\sqrt M+p_3$.

**Data (Tab. 1):** 11 futures (CBOT, CME, Eurex, NYMEX; úrokové, akciové, FX, energie), cca 7 měsíců 2009, seance zkrácené. Např. $\bar\eta$: SP 0,035; ESX 0,087; Bund 0,138; DAX 0,275; Bobl 1 0,268. Podíl času se spreadem přesně 1 tick ($\#S_=$): SP 99,6 %, Bund 98,1 %, **DAX 72,7 %, CL 75,7 %**.

**Tab. 2 (regrese, 95% IS):** $p_1$: BUS5 0,67 [0,55; 0,79], DJ 0,93 [0,71; 1,15], EURO 1,31 [1,11; 1,51], SP 1,67 [1,37; 1,96], Bobl 0,91 [0,84; 0,97], Bund 1,11 [1,01; 1,20], Dax 1,09 [1,01; 1,16], ESX 0,89 [0,78; 1,01], Schatz 0,80 [0,71; 0,90], CL 0,97 [0,89; 1,05]; $p_2\in[0,02;0,13]$; $R^2$ 0,73–0,97.

**Předpověď po změně ticku (sekce 5.1).** Předpoklady: $\sigma$ a denní objem $V$ se změnou ticku nemění; $p_1\approx p_{1,0}$, $p_2\approx p_{2,0}$; kumulativní latentní likvidita do vzdálenosti $x$ od midu je $f(x)=c\,x^{\beta}$, každý taker bere pevný podíl likvidity na vrcholu knihy ($f(\alpha/2)$), takže $M\propto\alpha^{-\beta}$ (z konstantního $V$). Z rce (4) s $S\approx\alpha$ a invariantní $\sigma$:
$$p_1\eta\alpha\sqrt M+p_2\alpha\sqrt M=p_{1,0}\eta_0\alpha_0\sqrt{M_0}+p_{2,0}\alpha_0\sqrt{M_0}.$$
S $\sqrt M\propto \alpha^{-\beta/2}$ (vlastní krok, odpovídá tvrzení v textu):
$$\eta\sim\frac{p_{1,0}\eta_0+p_{2,0}}{p_1}\Big(\frac{\alpha_0}{\alpha}\Big)^{1-\beta/2}-\frac{p_2}{p_1}\quad\text{(předchází rce 5)},$$
verze 1 (rce 5) je v textu zapsána v tvaru uvedeném v Nesrovnalostech č. 2.
Verze 2 (rce 6): $\eta\sim(\eta_0+0{,}1)(\alpha_0/\alpha)^{1-\beta/2}-0{,}1$; verze 3 (rce 7): $\eta\sim\eta_0(\alpha_0/\alpha)^{1-\beta/2}$. Typicky $\beta\in\{1,\tfrac12\}$.
**Důsledek:** menší tick $\Rightarrow$ větší $\eta$ (zóna se blíží ticku), dokud $\eta<1/2$ a spread zůstává 1 tick (maker má kladný zisk $S/2-\sigma/\sqrt M\ge0$).

**Optimální tick (sekce 5.2).** Definice: tick je optimální, když (i) ex-post průměrný náklad limitního i tržního příkazu je 0 a (ii) spread je stabilní, blízko 1 ticku. To je ekvivalentní **$\eta=1/2$ při spreadu 1 tick**. Řešení rce (5) pro $\eta=1/2$ (rce 8):
$$\alpha\sim\alpha_0\Big(\frac{\eta_0p_{1,0}+p_{2,0}}{p_{1,0}/2+p_{2,0}}\Big)^{\frac1{1-\beta/2}},\qquad \alpha\sim\alpha_0(2\eta_0)^{\frac1{1-\beta/2}}\ \text{(rce 10)}.$$
Kontrola výpočtem: Bund, $\beta=1$, $\eta_0=0{,}138$, $p_1=1{,}11$, $p_2=0{,}11$ dává $(0{,}2632/0{,}665)^2\cdot 10=1{,}57$ € (Tab. 3: 1,6); $\beta=1/2$: $0{,}3958^{4/3}\cdot10=2{,}86$ (Tab. 3: 2,9). Souhlasí.
Tab. 3 (optimální tick pro $\beta=1$ / $\beta=\tfrac12$): SP 0,3 / 0,9 $ (nyní 12,5 $), Bund 1,6 / 2,9 € (10 €), DAX 4,9 / 6,7 € (12,5 €), CL 3,1 / 4,6 $ (10 $).
**Validace:** Bobl, tick zdvojnásoben 15. 6. 2009 (5 € → 10 €); autoři ukazují predikované vs. denní $\eta$ jen **graficky** (Obr. 5, „very satisfying“), žádná chybová statistika.
**Omezení (autoři):** metoda neplatí pro malý tick; pro něj navrhují dvoukrokový postup (nejdřív tick zvětšit, aby aktivum bylo „large tick“); „optimální“ je diskutabilní (různí účastníci mají opačné zájmy).

---

## 2. Tokijský pilot: ex-ante předpověď změny ticku (Huang–Lehalle–Rosenbaum, arXiv 1507.07052; čteno sekce 2–4 a závěr)

**Kontext.** TSE snížila tick u akcií TOPIX 100: fáze 1 14. 1. 2014 (zhruba o 90 % u akcií nad ¥3000), fáze 2 22. 7. 2014 (sub-yenový tick pro ceny pod ¥5000). Data CFM: 3. 6. 2013 – 30. 12. 2014, 55 akcií, bez první a poslední hodiny seance. Tab. 1 v článku (tick podle cenového pásma): např. pásmo do ¥3 000: 1 → 1 → 0,5; pásmo do ¥10 000: 10 → 1 → 1 (fáze 0 → 1 → 2).

**Klasifikace.** Průměrný spread $S$ v tickách: $S\le 1{,}5$ velký tick, $S>1{,}6$ malý, mezi tím „nejasné“. U velkých ticků: „vyvážené“ $\eta\ge 0{,}4$, „výhodné pro makery“ $\eta<0{,}4$.
Interpretace $\eta$ = „vnímaná velikost ticku“; náklad tržního příkazu je $\alpha/2-\eta\alpha$ (z kap. 1).

**Předpovědní vzorec (rce 2)**, verze s $\beta=1$ ($p_1=1$, $p_2=0{,}1$):
$$\eta\sim(\eta_0+0{,}1)\Big(\frac{\alpha_0}{\alpha}\Big)^{1/2}-0{,}1,\qquad \alpha^*=\Big(\frac{\eta_0+0{,}1}{0{,}6}\Big)^2\alpha_0 .$$
(Souhlasí s rce 6 a 9 z D&R pro $\beta=1$: $\eta=1/2\Rightarrow (\eta_0+0{,}1)(\alpha_0/\alpha)^{1/2}=0{,}6$.)

**Výsledky.** Ve fázi 0 je 54 z 55 akcií velký tick, jen **5** je „vyvážených“ (Chubu Electric, Inpex, Kirin, Kubota, Sumitomo Electric) – autoři z toho usuzují, že snížení ticku bylo opodstatněné u 49 akcií. Test fáze 0 → 1 na 12 akcích: průměrná relativní chyba $|\eta_1^p-\eta_1|/\eta_1$ **< 18 %**; 9 predikcí „zůstane velký tick“ z nich 7 správně (nejasné počítáno jako správné), 2 predikce „stane se malý tick“ obě správně. Po snížení jsou 3 z 12 akcií „vyvážené velké ticky“ (Seven & I, Takeda, Tokio Marine). Fáze 1 → 2 na 48 akcích (Tab. 4) – **čísla jsem nečetl**, jen závěr autorů, že vzorec je „very accurate“.
**Omezení.** Pilot šel jen *dolů* (zmenšení ticku); vzorec je kalibrován na jednu rodinu (futures 2009) a testován na akciích 2014; kauzalita (vedlejší změny na trhu, např. zvýšení aktivity) nekontrolována; konfidenční intervaly jen z kvantilů denních $\eta$.

---

## 3. Glosten–Milgrom pro celou knihu a spread po změně ticku (Huang–Pulido–Rosenbaum–Saliba–Sfendourakis, arXiv 1902.10743v2; čteno sekce 2.1–2.4, 3, 4 začátek, 5.1)

**Model.** Efektivní cena $P(t)=P_0+Y(t)$, $Y$ složený Poissonův proces (intenzita $\lambda_i$, symetrické skoky $B$). Tři typy účastníků: informovaný obchodník (zná $B$ těsně před skokem, žere všechnu likviditu pod novou cenou), noise trader (intenzita $\lambda_u$, velikosti $Q^u$), konkurenční rizikově neutrální makers (zero-profit pro příkaz na konci fronty). $r=\lambda_i/(\lambda_i+\lambda_u)$. Kumulativní tvar knihy $L(x)$.

**Věta 2.1 (bez ticku).** Kniha je prázdná na $[-\mu,\mu]$, kde $\mu$ je řešení
$$\frac{1+r}{2r}=\mathbb E\Big[\max\Big(\frac B\mu,1\Big)\Big]\quad\text{(rce 1)},$$
spread je $2\mu$ a roste s $r$ (podíl informovaných).

**S tickem $\alpha$ (sekce 3).** $d(t)=\tilde P(t)-P(t)\in[0,\alpha)$ je vzdálenost nejbližší povolené ceny nad efektivní cenou; Prop. 3.1: $d$ je Markov, stacionární rozdělení **rovnoměrné** na $(0,\alpha)$. Věta 3.1: spread pro dané $d$
$$\varphi^d_\alpha=\alpha\Big(\Big\lceil\frac{\mu-d}{\alpha}\Big\rceil+\Big\lceil\frac{\mu+d}{\alpha}\Big\rceil\Big),$$
a po zprůměrování přes $d$ (Důsledek 3.1, rce 5)
$$\boxed{\bar\varphi_\alpha=2\mu+\alpha}.$$
Vlastní kontrola pro $\mu\le\alpha/4$ (velký tick): spread je $2\alpha$ pro $d<\mu$ nebo $d>\alpha-\mu$ (pravděpodobnost $2\mu/\alpha$) a jinak $\alpha$; střední hodnota $\alpha+2\mu$, v tickách $1+2\mu/\alpha\in[1;1{,}5]$ – souhlasí s autorovým tvrzením, že $\bar S<1{,}5$ ticku odpovídá $\mu\le\alpha/4$.
Interpretace: i když $\alpha<2\mu$, spread není $2\mu$; vždy je tu „tick processing cost“ $+\alpha$.

**Data a test MiFID II (sekce 4, 5.1).** 103 akcií NYSE + Euronext, 1. 10. 2022 – 30. 9. 2023, kniha 10:00–15:00 místního času, 120 dnů, $N=36\,000$ pozorování na akcii, ref. cena po 1 min. Odhad $\hat\mu=(\bar\varphi_\alpha-\alpha)/2$.
MiFID II (čl. 49): harmonizovaný tick podle cenového pásma a likvidity (počet obchodů/den), pásmo se aktualizuje každý rok 1. dubna; **cíl regulátoru: spread likvidních akcií 1,5–2 ticky** (cit. AMF, **nečteno**).
Predikce: období 1 → období 2 (11 akcií, které změnily pásmo). Tab. 4 doslova: model je lepší než „spread konstantní v nominální hodnotě“ u 9 z 11 akcií; text uvádí průměrné relativní chyby **14 % (model) vs. 39 % (konstanta)**.
**Vlastní přepočet Tab. 4:** pro všech 11 řádků platí přesně
$$\hat\varphi_2=\varphi_1-\alpha_1+\alpha_2$$
(např. ADP: $0{,}131-0{,}05+0{,}1=0{,}181$; Hermès: $0{,}674-0{,}5+0{,}2=0{,}374$; LHYFE: $0{,}047-0{,}001+0{,}01=0{,}056$). Model tedy říká jen: „vnitřní spread $2\mu$ zůstane stejný, mění se jen přičtený tick.“ Je to silné, ale **netriviální jen tehdy, když to funguje lépe než konstantní spread** – a testováno je na 11 akciích v jednom půlletí.
Poznámka k dalším výsledkům: Sekce 5.2 srovnává pravděpodobnost pohybu ceny podle imbalance s modelem (horizont 5 s; Obr. 4): pro velký tick sedí, pro (c),(d) „lukewarm“; sekce 5.3 oceňuje pozici ve frontě (nečteno do hloubky).

---

## 4. Maker–taker, inverted a vliv na spread / kvalitu exekuce

### 4.1 Účetní identita a neutralita rozdělení poplatku (vlastní odvození, kombinuje zdroje)
Notace z Yagi–Hoshino–Mizuta (arXiv 2010.08992, rce 1): burza dostává $R_{EX}=C_T-R_M$ ($C_T$ poplatek takera, $R_M$ rebate makera, $R_M<0$ = maker platí; $C_T<0$ = taker dostává).
Vlastní odvození (ODHAD: model hrubý): označ kotační poloviční spread $s=S_q/2$. Taker platí $s+C_T$, maker (před adverzním výběrem) dostává $s+R_M$; rozdíl je $R_{EX}$.
- **Malý tick** (spread se může volně přizpůsobit): zero-profit maker požaduje $s+R_M=\sigma/\sqrt M$ (Wyart/D&R relace), tj. $s=\sigma/\sqrt M-R_M$ a taker platí $\sigma/\sqrt M-R_M+C_T=\sigma/\sqrt M+R_{EX}$. **Rozdělení poplatku (jen při pevném $R_{EX}$) je neutrální**: rebate se promítne do užšího kotovaného spreadu.
- **Velký tick** ($S_q=\alpha$ pevné): $s=\alpha/2$ nelze snížit; taker platí $\alpha/2+C_T$, maker získává $\alpha/2-\eta\alpha+R_M$ z cenové části + $R_M$; rebate **nemůže** zúžit spread a jde jen do zisku makerů, tj. do hodnoty místa ve frontě. D&R relace $\eta\alpha\sim\sigma/\sqrt M$ je cenová a poplatkem se neposune (oba členy by se posunuly stejně); poplatek je jen další převod.
Z toho plyne **kvalitativní závěr (vlastní, k ověření)**: při binding ticku je maker-taker nejméně neutrální, protože rebate roste jen hodnota fronty. To je přesně situace, kterou podle metadat studují Comerton-Forde–Grégoire–Zhong (inverted venues jako „obejití“ suboptimálního ticku) **[VÝTAH Z VYHLEDÁVÁNÍ – ověřit]**.

### 4.2 Co jsem skutečně četl o maker-taker
**Yagi–Hoshino–Mizuta (ICAIF 2020), celé doslova:** agentní simulace (artificial market, $n=990$ normálních agentů, $P^f=10\,000$, $\Delta P=1$, tick = 1 jednotka ceny, $R_{EX}=0{,}100\,\%$ **fixní**, $\sim 10^6$ kroků). Se zvyšujícím se $R_M$ klesá volatilita, market impact a „neefektivita“ (odchylka od fundamentu), ale **celkové náklady tržního příkazu rostou** (bez maker-taker: 0,327 %, Obr. 5; s maker-taker „generally higher“). Závěr: maker-taker zlepšuje ceny pro makery, ale může odradit ostatní. **Slabé místo:** $R_{EX}=10$ bps je řádově výš než skutečné poplatky; jde o stylizovanou simulaci, žádná kalibrace na data, čísla v obrázcích nevyčtena.
**Baldacci–Possamaï–Rosenbaum (arXiv 1907.11053, čteno sekce 1, 2.1, 2.3, 4.4, 5):** burza jako principál platí makerům kontrakt $\xi^i$ (CARA), aby maximalizovala počet tržních příkazů $N_T^a+N_T^b$ (příjem $c$ za příkaz); makers hrají Nashovu rovnováhu. Intenzita příchodů (rce 2.1) závisí na všech spreadech. Hlavní výsledek: **více makerů nemusí zúžit průměrný spread**; pro dané parametry existuje „optimální“ konečný počet; při $N=2$ je spread větší než při $N=1$ a tok příkazů menší (numerika: $T=600$ s, $\sigma=0{,}3$ tick/$\sqrt s$, $A=1{,}5$, $k=0{,}3$, $c=0{,}5$ tick). Je to model kontraktu, ne přímý popis maker-taker poplatků na burze (spread není kontrahovatelná veličina).
**Battalio–Corwin–Jennings (J. Finance 2016)** – **jen metadata a výtah z vyhledávání**: routing zaměřený na rebate **nemaximalizuje** kvalitu plnění limitních příkazů (nižší fill rate, vyšší adverzní selekce) **[VÝTAH Z VYHLEDÁVÁNÍ – ověřit]**; 30 mils cap atd. **[Z PAMĚTI – ověřit]**.
**Foucault–Kadan–Kandel (J. Finance 68(1), 299–341, 2013):** bibliografický záznam ověřen v referencích Yagi a kol.; teorie (poplatek makera/takera, likviditní cykly) **nečtena**.

### 4.3 Inverted (taker-maker)
Teoreticky stejná algebra: $C_T<0$, $R_M<0$; při binding ticku to dává takerovi **sub-tickovou cenu** (síť = kotace $-|C_T|$), tedy slouží jako kompenzace příliš hrubého ticku. Empirika (Comerton-Forde a kol., JFE 134(1) 141–164, 2019): inverted venues zlepšují cenovou efektivitu a likviditu zvlášť při binding ticku **[VÝTAH Z VYHLEDÁVÁNÍ – ověřit]**; pracovní verze „Inverted Fee Venues and Market Quality“ 2017 nedostupná.

---

## 5. Optimální tick z pohledu burzy (Pulido–Rosenbaum–Sfendourakis, arXiv 2307.15599; čteno model a sekce 5.3)

**Model.** Efektivní cena Bachelier $dS_t=\sigma dW_t$; midprice $P$ žije na „inter-tick“ mřížce, mění se podle uncertainty zón ($P_t=P_{t-}+\delta/2$ když $S_t=P_{t-}+\delta(\tfrac12+\eta)$, symetricky dolů); $\delta$ = tick, $\eta$ = relativní velikost zóny. Jediný market maker zná $S$ a kotuje na best bid/ask (půltick od midu) s kontrolou objemu; $Y=S-P\in(-\delta(\tfrac12+\eta),\delta(\tfrac12+\eta))$. Imbalance je v rovnováze optimální reakce na $Y$.
**Aplikace – platforma maximalizuje očekávaný obchodovaný objem** (sekce 5.3): hodnota $W(0,0,y)$ řešena z PDE (6) s okrajovými podmínkami (7) implicitně-explicitním schématem; $\eta=\eta_0\sqrt{\delta_0/\delta}$ s $\eta_0=0{,}2$, $\delta_0=0{,}1$ (**rovnice přepsána z `pdftotext -raw`**; odkaz na D&R „rce 5“, což odpovídá $\beta=1$ ve verzích rce 5–7). Intenzity $\Lambda=A e^{(\cdot)\wedge0}$, $A=1{,}5$, $B=200$, $T=240$, $\bar q=100$.
**Výsledek:** optimální tick pro $\sigma=0{,}005$; $0{,}0075$; $0{,}01$; $0{,}015$ je $0{,}0032$; $0{,}0044$; $0{,}0064$; $0{,}015$. Mechanismus: malý tick = maker má malý zisk na obchod a nechce obchodovat; velký tick = kotace daleko od efektivní ceny, méně tržních příkazů. S rostoucí volatilitou (vyšší riziko inventáře) vychází větší optimální tick.
**Omezení.** Jediný maker, žádný adverzní výběr mimo uncertainty zónu, stylizovaná parametrizace; cíl „objem“ není blahobyt investorů. Zdroje se liší v tom, *čí* optimum hledají: D&R/Huang a kol. optimalizují nákladovou rovnováhu ($\eta=1/2$), tento článek objem burzy – obecně různé tick.
(Souvisí: Baldacci–Bergault–Derchu–Rosenbaum, „On bid and ask side-specific tick sizes“, arXiv 2005.14126, SIAM J. Fin. Math. 14(4) 1215–1248 – **nečteno**, jen abstrakt z vyhledávání.)

---

## 6. SEC Tick Size Pilot 2016–2018 (jen sekundárně)
**Nečteno doslova** – primární studie (Albuquerque–Song–Yao JFE 138(3) 700–724, 2020; zprávy SEC/DERA) jsem nezískal.
- Fakta z výtahů vyhledávání **[VÝTAH Z VYHLEDÁVÁNÍ – ověřit]**: pilot spuštěn 3. 10. 2016, dva roky, tick 1 → 5 centů pro cca 1 200 náhodně vybraných akcií; vyšší efektivní spread při větším tlaku binding ticku; vyšší hloubka u nejlepších kotací; ceny akcií s malým spreadem klesly o cca 1,75–3,2 % (verze 2019), „ztráta tržní kapitalizace“ je uváděna jako 2,6 mld. $ (AEA 2019), 6,3 mld. $ (SSRN abstrakt) nebo ~7 mld. $ (CEPR).
- Struktura skupin (kotace jen 5c; kotace + obchod 5c; + trade-at pravidlo; kontrola) **[Z PAMĚTI – ověřit]**.
- Nesrovnalost: tři různé údaje o ztrátě kapitalizace (viz Nesrovnalosti č. 6).
Pro nás je podstatný **kvalitativní** poznatek: při umělém *zvětšení* ticku pilot nezlepšil kvalitu obchodování pro malé emitenty (pokud se výtahy potvrdí), zatímco D&R/Tokio ukazují, že při *příliš velkém* ticku platí takers vyšší implicitní náklad $\alpha/2-\eta\alpha$.

## 7. Dávkové aukce, speed bumps, MiFID II (jen odkaz)
- **FBA (Budish–Cramton–Shim 2015, QJE 130(4))** a latenční závody: viz kap. 08 (zde nic neopakuji). Kapitola 08 čte jen sekce 4–6 a VII.A–B; vztah FBA × tick jsem nezkoumal (hypotéza **[Z PAMĚTI – ověřit]**: v diskrétní aukci se cenová konkurence nahrazuje cenovou, takže tick „kousne“ jinak).
- **IEX speed bump:** z paměti zpoždění cca 350 µs a Dpeg order **[Z PAMĚTI – ověřit]**; kap. 08 uvádí Budish–Lee–Shim (2022) jako nepotvrzený zdroj.
- **MiFID II tick** – viz oddíl 3 (cíl 1,5–2 ticky u likvidních akcií, tabulka cenových pásem × likvidita; konkrétní tabulku RTS 11 jsem nečetl **[Z PAMĚTI – ověřit]**).

## 8. Krypto: tick a poplatkové stupně jako designové volby
**Nedostupné:** web Binance/Bybit byl zablokován (DNS), proto **žádná čísla z oficiálních tabulek**. Z paměti, vše **[Z PAMĚTI – ověřit z oficiálních stránek s datem]**: perpetuály BTCUSDT mají tick 0,1 USDT (při ceně ~$10^5$ to je cca $10^{-6}$ relativně, tedy velký-tick režim s frontami v řádu tisíců kontraktů), poplatky mají regular tier ~0,02 % maker / 0,05 % taker, VIP stupně podle 30denního objemu a držení BNB; některé stupně mají maker rebate. Poplatek je typicky **desítky až jednotky bps na obchod**, tj. řádově větší než tick (0,01 bps při ceně 100 000 USDT, **ODHAD z paměti**), takže u krypta **neplatí scénář „tick dominuje nad poplatkem“** z oddílu 4: spread bývá 1 tick, ale poplatek je neméně důležitý než cenová hrubost.
Teoretická poznámka (vlastní): při daných $\alpha$ a $\sigma/\sqrt M$ bychom podle D&R měli $\eta\to$ blízko $1/2$ jen když zlomek ticku odpovídá implicitnímu spreadu; u BTC perp je $\alpha/p\approx 10^{-6}$ a $\sigma/\sqrt M$ (denní volatilita 2–3 %, $M\sim 10^6$ obchodů) řádu $10^{-5}$ až $10^{-4}$ v relativní míře **ODHAD**; z toho by plynulo $\eta>1/2$ (malý tick), tj. D&R vzorce nelze přímo použít (autoři sami: „metoda neplatí pro malý tick“). Je to hypotéza ke kontrole v dalším cyklu.

---

## Nesrovnalosti a chyby ve zdrojích
1. **D&R, tvrzení „$p_1$ je systematicky blízko 1“** (sekce 5.1) vs. Tab. 2: 95% intervaly **vylučují 1** u BUS5 (0,67), EURO (1,31), SP (1,67), Bobl (0,91), Bund (1,11), Dax (1,09), Schatz (0,80); zahrnují 1 jen u DJ, ESX, CL – 7 z 10. Zjednodušené vzorce (rce 6, 7) proto nejsou statisticky podložené pro SP/EURO.
2. **D&R rce 5 (verze 1)** je v textu zapsána jako $\eta\sim\eta_0+\frac{p_{2,0}}{p_{1,0}}(\alpha_0/\alpha)^{1-\beta/2}-\frac{p_{2,0}}{p_{1,0}}$ (`pdftotext`). Z odvození vychází $\eta=\frac{p_{1,0}\eta_0+p_{2,0}}{p_1}(\alpha_0/\alpha)^{1-\beta/2}-\frac{p_2}{p_1}$; při $p_1=p_{1,0}$, $p_2=p_{2,0}$ se $(\eta_0+p_{2,0}/p_{1,0})$ **násobí** mocninou, nepřičítá. Rce 6 a 7 jsou správně (násobení závorky). Pravděpodobně chyba sazby (chybějící závorka), ověřit v časopisecké verzi.
3. **Pulido–Rosenbaum–Sfendourakis, sekce 5.3:** omezení „uvažujeme jen $\eta<1/2$“ se $\eta=\eta_0\sqrt{\delta_0/\delta}$, $\eta_0=0{,}2$, $\delta_0=0{,}1$ dává $\eta<1/2\iff\delta>0{,}016$. Přitom uvedené optimální ticky $0{,}0032$; $0{,}0044$; $0{,}0064$ jsou **pod 0,016** (např. $\eta(0{,}0032)=0{,}2\sqrt{0{,}1/0{,}0032}\approx1{,}12$). Buď je závislost jiná (např. $\eta\propto\sqrt{\delta/\delta_0}$, což je opačný směr než D&R), nebo omezení nebylo dodrženo. Nahlášeno, neopravováno.
4. **Huang a kol. (1902.10743), sekce 5.1.2:** text uvádí „10 stocks changed … on April 1st, **2024**“, ale data jsou 2022–2023 a Tab. 4 má 11 akcií; „9 out of 11“ sedí. **Průměrné chyby v textu (14 % vs. 39 %) neodpovídají Tab. 4:** průměr sloupců je **12,7 %** (model) a **38,1 %** (konstanta). Dále z hodnot spreadů vychází mírně jiné relativní chyby než v tabulce (např. MICHELIN: z 0,014/0,014 plyne 0 %, tabulka 1,66 %; OCI 3,57 % vs. 1,40 %), patrně zaokrouhlení spreadů na 3 desetinná místa.
5. **Huang–Lehalle–Rosenbaum (1507.07052):** „9 predikcí velkého ticku z toho 7 správně + 2 predikce malého ticku obě správně“ dává 11 akcií, výběr je 12 (jedna chybí nebo je „nejasná“).
6. **Albuquerque–Song–Yao, ztráta tržní kapitalizace:** 2,6 mld. $ (AEA 2019) vs. 6,3 mld. $ (SSRN) vs. ~7 mld. $ (CEPR) – **[VÝTAH Z VYHLEDÁVÁNÍ – ověřit]**, verze se liší.
7. **D&R vs. Huang a kol.:** D&R předpovídají $\eta$ i implicitní spread závislý na ticku ($\propto$ změně $M$), HPRSS předpovídají **konstantní vnitřní spread $2\mu$ + tick**. Obě teorie dávají pro velký tick jiné mechanismy; ani jedna neuvádí vztah $2\eta\alpha$ ↔ $2\mu$. Neřešeno.

## Syntéza
1. **Tick není neutrální:** u velkého ticku platí taker kladný náklad $\alpha/2-\eta\alpha$ (D&R, ověřeno odvozením), maker ho dostává; mezi nimi je „daň z hrubosti“.
2. **$\eta$ je měřitelné** z alternací/pokračování cen ($\hat\eta=N^c/2N^a$), a $\eta\alpha\approx\sigma/\sqrt M$ (regrese na 10 futures, ale $p_1\ne1$ u většiny).
3. **Predikce po změně ticku funguje v řádu desítek %:** Tokio (chyba $\eta$ < 18 %, 12 akcií) a MiFID II (model 12,7 % vs. konstanta 38,1 % spreadu, 11 akcií, přepočet z Tab. 4); malé vzorky, jedno období.
4. **Spread po změně ticku:** $\hat\varphi_2=\varphi_1-\alpha_1+\alpha_2$ (HPRSS); u velkého ticku $\bar S\approx1+2\mu/\alpha$ ticku.
5. **Maker-taker:** pro $S_q$ bez omezení je rozdělení poplatku neutrální; při binding ticku rebate nezúží spread a roste jen hodnota fronty (vlastní, nepotvrzeno čtením SSRN zdrojů).
6. **Optimální tick závisí na cíli:** nulový náklad (D&R, $\eta=1/2$) vs. maximální objem burzy (Pulido a kol.: optimum roste s volatilitou).
7. **Pilot SEC (výtah):** zvětšení ticku nezlepšilo kvalitu; metodicky nutno číst primární studie.
8. **Krypto:** poplatky jsou většinou důležitější než tick; konkrétní hodnoty nutno ověřit z oficiálních stránek.

## Implikace pro náš projekt (BTC/ETH perp, denní horizont, malé objemy)
Při objemu $\sim10^{-6}$ denního objemu a denním horizontu je nákladem především **poplatek takera/makera** (bps), ne tick; model velkého ticku slouží hlavně k pochopení front a spreadu. Poplatkový stupeň (VIP/BNB) a typ příkazu (maker vs. taker) je tedy pro backtest vstupem, který musí být z oficiálního tarifu s datem. Nic netestujeme.

## Prostudované zdroje
| Zdroj | URL | Hloubka čtení |
|---|---|---|
| Dayri, Rosenbaum: *Large tick assets: implicit spread and optimal tick size* (arXiv 2012; Market Microstructure and Liquidity 2015) | https://arxiv.org/abs/1207.6325 | doslova: sekce 1.2, 2.2–2.3, 3 (Tab. 1–2), 4.1, 5 (rce 5–10, Tab. 3), závěr |
| Huang, Lehalle, Rosenbaum: *How to predict the consequences of a tick value change? Evidence from the TSE pilot program* (2015) | https://arxiv.org/abs/1507.07052 | doslova: sekce 2–3 (Tab. 1, 3), závěr; Tab. 2 a 4 jen částečně |
| Huang, Pulido, Rosenbaum, Saliba, Sfendourakis: *From Glosten–Milgrom to the whole limit order book and applications to financial regulation* (arXiv v2, 2025) | https://arxiv.org/abs/1902.10743 | doslova: sekce 2.1–2.4, 3, 4 začátek, 5.1 (Tab. 4); zbytek nečten |
| Pulido, Rosenbaum, Sfendourakis: *Understanding the worst-kept secret of HFT* (2024) | https://arxiv.org/abs/2307.15599 | model + sekce 5.3 (obr. 8), Úvod; důkazy nečteny |
| Baldacci, Possamaï, Rosenbaum: *Optimal make take fees in a multi market maker environment* (2021) | https://arxiv.org/abs/1907.11053 | sekce 1, 2.1, 2.3, 4.4, 5.1–5.3 doslova; důkazy nečteny |
| Yagi, Hoshino, Mizuta: *Impact of maker-taker fees … agent-based simulation* (ICAIF 2020) | https://arxiv.org/abs/2010.08992 | celé doslova (8 s.) |
| Battalio, Corwin, Jennings 2016 (J. Finance); Comerton-Forde, Grégoire, Zhong 2019 (JFE 134(1)); Albuquerque, Song, Yao 2020 (JFE 138(3)); Foucault, Kadan, Kandel 2013 (JF 68(1)); Budish, Cramton, Shim 2015 (QJE) | SSRN / vydavatel | **nečteno**: jen metadata a výtahy z vyhledávání (hostitelé zablokováni) |

## Otevřené otázky → další cyklus
1. Číst primárně Albuquerque–Song–Yao (JFE 2020), Chordia–Goyal–Jegadeesh a zprávu SEC DERA o Tick Size Pilot – kvantifikace spreadu, hloubky a trade-at efektu (až se odblokují hostitelé).
2. Comerton-Forde–Grégoire–Zhong a Battalio–Corwin–Jennings: doslovné rovnice i čísla; ověřit oddíl 4.1 vlastní odvození.
3. Ověřit, jaká je skutečná $\eta$ pro BTCUSDT/ETHUSDT perp (data Binance), tj. zda D&R režim vůbec platí; srovnání s HPRSS vzorcem $2\mu+\alpha$.
4. Sjednocení D&R a HPRSS: vztah $2\eta\alpha$ k $2\mu$ (Rosenbaum a kol.).
5. Oficiální poplatkové tabulky Binance/Bybit s datem a kvantifikace vlivu maker rebate na hodnotu fronty.

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/DAX|DAX]] · [[Mapa/Pojmy/AI agenti|AI agenti]] · [[Mapa/Pojmy/Market making|Market making]]
- **Vedlejší kapitoly:** [[knihovna/kvant/20-rl-exekuce-mm|20 RL pro exekuci a market making: kritický pohled]] · [[knihovna/kvant/22-riziko-mm-crowding|22 Riziko a kapitál market makera, crowding, likviditní spirály]] · [[knihovna/kvant/README|Kvantová znalostní báze („mozek“ – mikrostruktura, HFT,…]]
- **Zmiňuje ji:** [[knihovna/kvant/README|Kvantová znalostní báze („mozek“ – mikrostruktura, HFT,…]]
<!-- /souvisi -->
