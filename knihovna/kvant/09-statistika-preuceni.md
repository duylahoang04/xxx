---
kapitola: 09
tema: Statistika backtestů, výběrové zkreslení a přeučení (PSR, DSR, MinBTL, PBO, vícenásobné testování, purged CV)
cyklus: 2
datum: 2026-12-17
overeno: cyklus 4 (2026-12-17)
navazuje_na: v7-poznatky-zscored.md (zásada 14); 01-lob-tvorba-ceny.md (jen jako vzor stylu)
dalsi: –
---

# 09 Statistika backtestů a přeučení

Poznámka k poctivosti: PDF se při stažení nástrojem WebFetch ztrácejí matematické symboly. Rovnice jsem proto
bral (a) z kódu v přílohách studií (ten se extrahuje doslova), (b) z textového popisu rovnic a (c) ověřil číselnými
příklady ze studií (přepočet je v sekci 7). Co zůstalo jen z paměti, je značeno **[Z PAMĚTI – ověřit]**.

> **Ověření cyklus 4.** Cyklus 4 (2026-12-17): síťová politika relace povolila jen arXiv; originály (NBER, UMD, FCA, CFTC, davidhbailey.com, Duke, Berkeley, gwern, UCLA, Stanford, UBC) vrátily HTTP 403 / nelze přeložit, WebFetch také. Žádný z originálů tedy nebyl doslovně přečten. Ověřeno bylo jen (a) vlastním odvozením a numerikou (stdlib Python, Monte Carlo), (b) přepočtem čísel studií jejich vzorci, (c) vnitřní konzistencí (např. Bonferroni t = 3,78 odpovídá M ≈ 319 ≈ 316 faktorů HLZ). Doslovné srovnání s originály nebylo možné.

## 0. Jaký problém řešíme
Z jednoho backtestu vidíme jediné číslo: Sharpe poměr vybrané strategie. Skutečnost, kterou chceme znát, je Sharpe
**budoucí**. Mezi nimi stojí čtyři zkreslení:
1. **Chyba odhadu** – Sharpe z konečného vzorku je šumný a jeho rozptyl závisí na šikmosti a špičatosti (sekce 1).
2. **Výběrové zkreslení (selection bias)** – vybereme maximum z $N$ pokusů; maximum šumu roste s $N$ (sekce 2, 3).
3. **Přeučení (backtest overfitting)** – nejlepší strategie in-sample (IS) bývá mimo vzorek (OOS) průměrná nebo horší (sekce 4).
4. **Vícenásobné testování** – laťka významnosti musí růst s počtem testů (sekce 5).
Navíc: jak ověřovat model tak, aby se informace nepřelévala mezi trénovací a testovací částí (sekce 6).
Kapitola jen sbírá nástroje a vzorce. **Nic netestujeme.**

---

## 1. Probabilistic Sharpe Ratio a minimální délka záznamu (Bailey & López de Prado 2012)
**Problém:** odhad $\widehat{SR}$ z $n$ pozorování není přesné číslo; chceme pravděpodobnost, že skutečné $SR > SR^*$,
při reálném (nenormálním) rozdělení výnosů.

**Definice (nannualizované, tj. v periodě pozorování):**
- $\widehat{SR}=\hat\mu/\hat\sigma$ – Sharpe vzorku, **ne** roční. Přepočet $SR_{roč}=SR\cdot\sqrt{q}$, $q$ = počet period za rok
  (BBLZ 2014 rov. 2.2: $SR=(\mu/\sigma)\sqrt q$).
- $n$ – počet pozorování; $SR^*$ – referenční (prahový) Sharpe, často 0.
- $\hat\gamma_3$ – šikmost, $\hat\gamma_4$ – **kurtóza, surová** (pro normál = 3, ne excess). Důkaz: kód používá $(\gamma_4-1)/4$
  a text mluví o „kurtóze blízké 3“ jako o normálu.

**Přesné vzorce** (z kódu přílohy A.3/A.4.5 studie, `set_PSR`, `get_SR`, `set_TRL`; čteno doslova):
$$PSR(SR^*)=\Phi\!\left[\frac{(\widehat{SR}-SR^*)\sqrt{n-1}}{\sqrt{1-\hat\gamma_3\widehat{SR}+\frac{\hat\gamma_4-1}{4}\widehat{SR}^2}}\right]$$
$$\hat\sigma_{\widehat{SR}}=\sqrt{\frac{1-\hat\gamma_3\widehat{SR}+\frac{\hat\gamma_4-1}{4}\widehat{SR}^2}{n-1}}$$
$$\widehat{minTRL}=1+\Big(1-\hat\gamma_3\widehat{SR}+\tfrac{\hat\gamma_4-1}{4}\widehat{SR}^2\Big)\left(\frac{\Phi^{-1}(1-\alpha)}{\widehat{SR}-SR^*}\right)^2$$
(kód: `1+(1-skew*sr+(kurt-1)/4*sr**2)*(norm.ppf(prob)/(sr-sr_ref))**2`; $\alpha=1-prob$, tj. $z$ pro konfidenci 95 % je 1,645.)

**Odvození (náznak):** pro iid normální výnosy $\mathrm{Var}(\widehat{SR})\approx(1+\tfrac12 SR^2)/n$ (Lo 2002) [OVĚŘENO cyklus 4: odvozením, dosazení $\gamma_3=0,\gamma_4=3$ do Mertensova členu dává $1+\tfrac12SR^2$; Monte Carlo (n=400, $X=1{,}5-\mathrm{Exp}(1)$, SR 0,5, šikmost −2, kurtóza 9): simulovaný rozptyl 0,00642 vs. vzorec $(1-\gamma_3SR+\tfrac{\gamma_4-1}{4}SR^2)/n=0{,}00625$, normální vzorec by dal 0,00281; Lo 2002 jako zdroj nedostupný];
Mertens (2002) a Opdyke (2007) (citováno studií) zobecnily na nenormální stacionární ergodické výnosy: člen
$1-\gamma_3SR+\frac{\gamma_4-1}{4}SR^2$. Pro normál ($\gamma_3=0,\gamma_4=3$) dá $1+\tfrac12SR^2$. Souhlasí. Na tom stojí PSR.
Asymptotická normalita $\widehat{SR}$ + dosazení do $\Phi$.

**Předpoklady:** stacionarita a ergodicita (ne nutně iid); CLT (studie: n > 30; momenty z delších řad); $\widehat{SR}$, $\gamma_3$, $\gamma_4$
jsou **odhady** (v našem malém vzorku šumné, zvlášť $\gamma_4$ s těžkými chvosty).

**Čísla ze studie:** hedge fond (Fig. 6): roční SR 1,585, šikmost −2,448, kurtóza 10,164 → při normalitě PSR přesvědčivé,
se skutečnými momenty neprojde 95 %. Fig. 8 [OVĚŘENO cyklus 4: přepočet vzorcem $minTRL$, $z=1{,}645$, 252 dnů/rok: 688,2 dne = 2,731 roku; měsíčně 38,88 měsíce = 3,240 roku; poměr 1,187; originální obrázek nedostupný]: denní iid normál, SR 2 vs. benchmark 1 → 2,73 roku pro 95 %; měsíční data
3,24 roku (+18,7 %); s momenty podobnými HFR 4,99 roku.

**Reálná omezení:** PSR řeší jen chybu odhadu **jedné** strategie. Nic neříká o tom, že byla vybrána z mnoha → sekce 2.

---

## 2. Očekávané maximum Sharpe přes N pokusů (BBLZ 2014; Bailey & López de Prado 2014)
**Problém:** když zkusím $N$ strategií s nulovou skutečnou edge, jak vysoký bude nejlepší Sharpe jen náhodou?

**Předpoklady (BBLZ 2014, Prop. 2.1):** pokusy jsou **nezávislé**, $SR_n\sim N(0,1)$ (standardizováno), $N\gg1$. Výnosy iid normální (rov. 2.1).
Autoři sami říkají, že nezávislost je „spíše konzervativní“ (viz sekce 8).

**Vzorec (doslova z kódu Snippet 1 DSR studie, ověřeno shodou s Prop. 2.1):**
$$E[\max_N]\approx(1-\gamma)\,\Phi^{-1}\!\Big(1-\frac1N\Big)+\gamma\,\Phi^{-1}\!\Big(1-\frac1{Ne}\Big),\qquad \gamma\approx0{,}5772156649$$
- $\gamma$ – Eulerova–Mascheroniho konstanta; $e$ – Eulerovo číslo; $\Phi^{-1}$ – inverzní normální CDF.
- Horní mez (BBLZ): $\sqrt{2\ln N}$. (Extrakce nejasná; číselně ověřeno níže: skutečně horní mez.)
- Pro pokusy se skutečnou (neštandardizovanou) směrodatnou odchylkou $\sqrt{V}$ Sharpe napříč pokusy:
  $SR_0=\sqrt{V[\{\widehat{SR}_n\}]}\;E[\max_N]$ (kód: `mu+sigma*maxZ`).
- Pokud je Sharpe roční a data mají $y$ let: $E[\max_N]\approx y^{-1/2}[\dots]$ (BBLZ rov. 3.1).

**Odvození (idea):** maximum $N$ iid normálních je asymptoticky Gumbelovo; $\Phi^{-1}(1-1/N)$ a $\Phi^{-1}(1-1/(Ne))$ jsou dva kvantily;
vážený průměr $(1-\gamma)/\gamma$ je očekávání Gumbelova rozdělení (střední hodnota Gumbelovy veličiny obsahuje $\gamma$). Přesné odvození
v příloze studie jsem nečetl. [OVĚŘENO cyklus 4: vlastním odvozením z Gumbelovy asymptotiky, $E=\mu_N+\gamma\beta_N$ s $\mu_N=\Phi^{-1}(1-1/N)$, $\beta_N=\Phi^{-1}(1-1/(Ne))-\mu_N$, což je přesně uvedený vzorec; Monte Carlo (3000 opakování): N=10 1,539 vs. vzorec 1,575; N=45 2,210 vs. 2,236; N=1000 3,238 vs. 3,255, tj. vzorec nadhodnocuje o ~1–2 %; příloha studie nedostupná]

**Čísla ze studie:** $N=10$ → očekávaný IS Sharpe 1,57 při OOS nule; 5 let dat → max. 45 nezávislých konfigurací pro $E[\max]=1$; 2 roky → 7;
7 binárních parametrů ($N=128$) → $E[\max]>2{,}6$. Všechna čísla jsem přepočetl a **souhlasí** (sekce 7).

---

## 3. Minimum Backtest Length (BBLZ 2014, Theorem 3.1)
**Vzorec:**
$$MinBTL\approx\left[\frac{(1-\gamma)\Phi^{-1}(1-\tfrac1N)+\gamma\Phi^{-1}(1-\tfrac1{Ne})}{E[\max_N]}\right]^2<\frac{2\ln N}{E[\max_N]^2}$$
- $MinBTL$ v **letech**; $E[\max_N]$ zde je **cílová laťka** ročního Sharpe, které se chceme vyhnout jako náhodě (v čitateli je pouze
  $E[\max]$ pro standardizované SR, ve jmenovateli zadaná laťka). Tj. $MinBTL = (\text{standardizované } E[\max_N]/\text{laťka})^2$.
- Studie to nazývá **nutná, nikoli postačující** podmínka (platí pro iid normál, nezávislé pokusy, nulová edge).
- **Poznámka k zadání:** „$\approx 2\ln N/E[\max]^2$“ je jen **horní mez** (znaménko $<$), ne rovnost. Přesný je první výraz.

**Důsledek (čtení):** $MinBTL$ roste jako $\ln N$ (horní mez) – počet pokusů lze zvyšovat exponenciálně za lineární cenu v délce dat. Naopak laťka
při pevné délce $y$ roste jako $\sqrt{2\ln N / y}$.

**Důležité (zlom pro nás):** BBLZ dokazují, že při omezení typu „globální podmínka“ nebo při sériové závislosti je vztah mezi IS a OOS Sharpe
**záporný** (Prop. 6.1, 6.3): „čím víc optimalizujeme IS, tím horší OOS“. Bez kompenzačních efektů je OOS jen nulová střední hodnota procesu.

**Příklad 8.1 (studie):** náhodná procházka 1 000 denních cen (~4 roky), mřížka sezónního pravidla 8 800 prvků → optimum má roční IS Sharpe 1,27 [cyklus 4: PSR-stat 2,83 neodpovídá mému přepočtu ($1{,}27\cdot\sqrt{4}=2{,}54$; z 999 denních pozorování a 252 dnů/rok 2,53); jde o jinou konvenci nebo chybu výtahu; NEOVĚŘITELNÉ],
PSR-stat 2,83 (tj. „<1 % šance, že skutečné SR < 0“) – a přitom data jsou čistý šum. Poučení: **PSR bez deflace je klamné**.

---

## 4. Deflated Sharpe Ratio (Bailey & López de Prado 2014)
**Problém:** opravit PSR o výběr z $N$ pokusů **a** nenormalitu současně.

**Konstrukce:** DSR je PSR, kde prahová hodnota $SR^*$ je nahrazena $SR_0=E[\max_N]$ (viz sekce 2) – popis potvrzen abstraktem a Wikipedií;
přesný zápis: **[Z PAMĚTI – ověřit; cyklus 4: NEOVĚŘITELNÉ proti originálu (davidhbailey.com zablokováno); vzorec je konzistentní s ověřeným PSR a $E[\max_N]$]**
$$DSR=\Phi\!\left[\frac{(\widehat{SR}-SR_0)\sqrt{T-1}}{\sqrt{1-\hat\gamma_3\widehat{SR}+\frac{\hat\gamma_4-1}{4}\widehat{SR}^2}}\right],\quad SR_0=\sqrt{V[\{\widehat{SR}_n\}]}\Big[(1-\gamma)\Phi^{-1}(1-\tfrac1N)+\gamma\Phi^{-1}(1-\tfrac1{Ne})\Big]$$
$\widehat{SR}$, $SR_0$ nannualizované (v periodě), $V$ = **průřezový rozptyl** odhadů Sharpe napříč pokusy (ne rozptyl jednoho odhadu).
(Poznámka: pokud pokusy nemají skutečný SR a jsou nezávislé, $V\approx 1/(T-1)$; v tom případě $SR_0\sqrt{T-1}=E[\max]$.)

**Čísla ze studie:** roční $\widehat{SR}=2{,}5$, 5 let denních dat ($T=1250$), po mnoha pokusech → investor zamítá při 95 %; jen ~90 % šance, že skutečné
SR > 0. Kdyby autor zkusil jen $N=46$, DSR by bylo 0,9505; při normálních výnosech by práh překonal až při $N=88$. Tuto tabulku nelze přepočítat
(chybí $V$, šikmost, kurtóza strategie).

**Co DSR neřeší:** (a) správnost samotného backtestu (poplatky, časování dat); (b) počet $N$ musí být **poctivě spočten** (skryté pokusy snižují $SR_0$ → DSR
je nadhodnoceno); (c) $\widehat{SR}$ s jinou frekvencí než ostatní pokusy.

---

## 5. Vícenásobné testování: Bonferroni, Holm, BHY, haircut (Harvey, Liu, Zhu 2016; Harvey & Liu 2015)
**Problém:** laťka $t=1{,}96$ platí pro **jeden** předem daný test. Při $M$ testech jich $\approx5\,\%M$ projde náhodou.

**Definice:** $p_{(1)}\le\dots\le p_{(M)}$ seřazené p-hodnoty; FWER (chyba aspoň jednoho falešného objevu) vs. FDR (podíl falešných mezi objevy).
| Metoda | Upravená p-hodnota | Řídí | Předpoklad závislosti |
|---|---|---|---|
| Bonferroni | $p^{adj}_{(i)}=\min[M\,p_{(i)},1]$ | FWER | žádný (konzervativní při kladné korelaci) |
| Holm | $p^{adj}_{(i)}=\max_{j\le i}\min[(M-j+1)p_{(j)},1]$ | FWER | žádný; vždy aspoň tak silný jako Bonferroni |
| BHY (Benjamini–Hochberg–Yekutieli) | $p^{adj}_{(i)}=\min[p^{adj}_{(i+1)},\ M\,c(M)\,p_{(i)}/i]$, $c(M)=\sum_{j=1}^M 1/j$ | FDR | libovolná závislost (proto faktor $c(M)\approx\ln M+\gamma$) |
(zdroj: Harvey & Liu 2015 – rekonstrukce z prózy a ověření na jejich příkladu šesti p-hodnot; Harvey–Liu–Zhu sekce 4.4.)

**Haircut Sharpe (Harvey & Liu 2015):**
1. $t=SR_{roč}\sqrt{T/12}$ (T v měsících) ⇔ $SR_{měs}=t/\sqrt T$; $p_S=\Pr(|r|>|t|)$, $r\sim t_{T-1}$.
2. Vícenásobné p: pro iid testy $p_M=1-(1-p_S)^N$ (ověřeno: $N=10$, $p_S=0{,}05$ → 0,401).
3. $HSR$ je takové SR, jehož jednotlivé p je $p_M$; $haircut=(SR-HSR)/SR$.
Příklad: SR 0,75 ročně, 240 měsíců, $N=200$ → [OPRAVENO cyklus 4: bylo $p_S\approx0{,}0008$, $p_M\approx0{,}15$, HSR ≈ 0,32, haircut ≈ 60 %; to odpovídá normální aproximaci (0,00079; 0,146; 0,325; 57 %), ne $t_{T-1}$ uvedenému výše. Můj přepočet pro $t_{239}$: $p_S=0{,}00093$, $p_M=0{,}169$, HSR ≈ 0,31, haircut ≈ 59 %. Originální hodnoty příkladu nedostupné.]
Pravidlo „50 % haircut“ je jen hrubé: je příliš mírné pro SR < 0,4 (haircut > 50 %) a příliš přísné pro SR > 1 (≤ 25 %).

**Čísla z HLZ 2016:** 316 faktorů; doporučená laťka **$t>3{,}0$** (p = 0,27 %); Bonferroni laťka roste z 1,96 na 3,78 (2012) a 4,00 (2032);
BHY se ustálí na 3,39 po r. 2010; model s korelací ($\rho\approx0{,}20$) dává ~3,9 pro FWER 5 % a ~3,0 pro FDR 1 %; „haircut“ na 113 společných faktorů
dává pro Holm 3,29 vs. 3,64 při 316. Pozor: čteno jen prvních 100 000 z 120 000 znaků (chybí závěr, přílohy, Tab. 6).

**Reálná omezení:** HLZ pracují s **publikovanými** faktory, tj. neznají skryté pokusy; počet $M$ je neznámý a jejich odhad je model-závislý.
Harvey & Liu předpokládají normalitu t-statistik a (pro $p_M$) nezávislé testy.

---

## 6. Purged k-fold, embargo a Combinatorial Purged CV (López de Prado)
**Problém:** když štítek (label) pozorování $t$ používá informaci z $[t,t+h]$ a vzorky se překrývají, běžná k-fold CV **protéká** informace
z testu do tréninku → optimistický OOS.

**Mechanika (Wikipedia + citace; originál AFML kap. 7 jsem nečetl, je placený – nepoužito):**
- **Purging:** z tréninku se odstraní každé pozorování, jehož časové okno tvorby štítku zasahuje do okna štítků testovací sady (před i po testu).
- **Embargo:** navíc se vyřadí malé procento $h$ pozorování bezprostředně **po** každé testovací sadě (příklad: 5 % z 1 000 → 50 pozorování).
  Řeší sériovou korelaci, kterou purging nezachytí. Doporučená velikost: jen „malé procento“ – přesnou heuristiku nemám. **[Z PAMĚTI – ověřit; cyklus 4: NEOVĚŘITELNÉ, AFML je placená kniha]**
- **CPCV:** $N$ sekvenčních skupin, všechny kombinace $k$ testovacích skupin: počet rozdělení $\binom Nk$ (příklad $N=6,k=2$ → 15; ověřeno).
  Počet **cest backtestu** $\varphi=\frac kN\binom Nk$ (příklad 5; [OVĚŘENO cyklus 4: odvozením, každá skupina je v testu v $\binom{N-1}{k-1}$ kombinacích, takže cest je $\binom{N-1}{k-1}=\frac kN\binom Nk=5$ pro $N=6,k=2$; originál AFML nedostupný]).
  Výsledek není jediné číslo, ale **rozdělení** OOS Sharpe → lze počítat PSR/DSR na rozdělení.

**Pozor:** CPCV řeší únik informací, **ne** výběr z $N$ strategií. Pro výběr slouží DSR/PBO.

---

## 7. Probability of Backtest Overfitting – CSCV (Bailey, Borwein, López de Prado, Zhu 2017)
**Problém:** jak často je IS-optimální konfigurace OOS pod mediánem všech konfigurací?

**Postup CSCV (čteno ze studie):**
1. Matice $M$ ($T\times N$): sloupec = konfigurace, řádek = čas (výnosy).
2. Rozdělit řádky na sudý počet $S$ stejných bloků (doporučeno $S=16$).
3. Všechny kombinace $S/2$ bloků: $\binom{S}{S/2}$ rozdělení (pro $S=16$ je to **12 870**; fetch uvedl 12 780 – viz Nesrovnalosti; [OVĚŘENO cyklus 4: $\binom{16}{8}=12\,870$ výpočtem, 12 780 je tedy chyba výtahu nebo překlep studie]).
4. V každé kombinaci: IS = vybrané bloky, OOS = zbytek; $n^*$ = IS-nejlepší konfigurace; $\bar\omega_c$ = OOS pořadí $n^*$ děleno $(N+1)$.
5. Logit $\lambda_c=\ln\frac{\bar\omega_c}{1-\bar\omega_c}$; $\lambda_c>0$ = IS a OOS konzistentní.
6. $PBO=\Pr(\lambda<0)$ = podíl kombinací s logitem pod nulou (IS-vítěz je OOS pod mediánem).
Dále: degradace (regrese OOS Sharpe na IS Sharpe, typicky záporná směrnice), pravděpodobnost ztráty OOS a stochastická dominance (1. a 2. řád).
Podmínka: $T$ aspoň dvojnásobek počtu pozorování použitých k výběru. „Obvyklý práh“: zamítnout modely s PBO > 0,05.

**Čísla:** momentová strategie: 100 % IS Sharpe kladných, ~78 % OOS záporných, PBO 74 %. Náhodná procházka se sezónním pravidlem (8 800 konfigurací):
PBO 55 %, ~53 % OOS Sharpe záporných. Se zasazeným efektem: nejlepší SR ~1,54, PBO 13 %.

**Omezení (autoři):** symetrické dělení je špatné při silné autokorelaci; všechny bloky vážené stejně; **je třeba nahlásit všechny pokusy** (skryté sráží PBO dolů);
nehlídá chyby backtestu (poplatky, časování); zachycuje jen strukturální zlomy uvnitř dat; vysoké PBO může být i mnoho podobně dobrých strategií; CSCV **nesmí být
cílová funkce** výběru („hrubé zneužití“).

---

## 8. Korelované pokusy: efektivní počet pokusů
**Problém:** $N$ v sekcích 2–4 má znamenat **nezávislé** pokusy. Varianty strategie (jiný parametr, jiný trh téže idey) jsou silně korelované →
formální počet $M$ nadhodnocuje; ale skrytý počet bývá i vyšší.

- **DSR studie:** použít průměrnou korelaci $\hat\rho$ mezi pokusy a odvodit implikovaný počet nezávislých $\hat N$ **interpolací mezi extrémy**
  ($\rho=1\Rightarrow\hat N=1$, $\rho=0\Rightarrow\hat N=M$). Tvar: $\hat N=\hat\rho+(1-\hat\rho)M$ **[Z PAMĚTI – ověřit; cyklus 4: NEOVĚŘITELNÉ, shoduje se jen s uvedenými krajními případy $\rho=1,0$]**. Autoři varují: při $M\gg T$ je odhad $\hat\rho$ sám přeučený;
  jako alternativu zmiňují informačně-teoretické metody.
- **Shlukování (Wikipedia o DSR, odkazuje López de Prado & Lewis 2019):** $\hat N$ = počet shluků v matici vzdáleností odvozené z korelací (ONC;
  hierarchické shlukování je konzervativní spodní mez). Vzorec stránka neuvádí; původní studii jsem nečetl.
- **BBLZ 2014:** předpoklad nezávislosti označují za „quite conservative“ – tj. nezávislost dává **vyšší** $E[\max]$ než korelace, takže
  konzervativní je to ve smyslu bezpečnosti (přísnější laťka).
- **HLZ 2016:** korelace $\rho\approx0{,}20$ mezi faktory; BHY je robustní vůči libovolné závislosti za cenu faktoru $c(M)$; Bonferroni/Holm jsou při
  kladné korelaci konzervativní.
- **Závěr:** $N_{eff}$ je **nejistý a z dat odhadovaný** → nikdy ne jedno číslo; vždy rozsah (spodní a horní mez) a citlivost.

---

## 9. Ověření vzorců přepočtem (moje výpočty, stdlib Python, skript v scratchpadu)
| Tvrzení studie | Můj přepočet |
|---|---|
| $N=10$: očekávaný IS SR 1,57 | $E[\max_{10}]=1{,}575$ ✔ |
| 5 let, $N=45$: $E[\max]=1$ | $2{,}236/\sqrt5=1{,}000$ ✔ |
| 2 roky, $N=7$: $E[\max]=1$ | $0{,}98$ ✔ (zaokrouhleno) |
| $MinBTL<2\ln N/E^2$ | $N=45$: přesně 5,00 let vs. mez 7,61 ✔ |
| $\binom{6}{2}=15$, 5 cest | ✔ |

---

## Nesrovnalosti a chyby ve zdrojích
- **BBLZ 2014:** poloha rovnice poločasu: v textu (rov. 6.5) $\tau=-\ln2/\ln\varphi$, v příloze (rov. 10.8) chybí minus (text správně pro $\varphi\in(0,1)$).
  Špatná čísla vět („Proposition 1“ vs. 2.1; „Theorem 1“ vs. 3.1); kód odkazován na Sekci 9 vs. 10.5; citace „Harvey et al. [9]“ vs. položka „Harvey and Liu“;
  výpočetní údaje v sekci 4 (např. „242 supercomputer-years“ pro $N=2^{100}$) jsou při extrakci nečitelné a nespolehlivé.
- **Bailey & López de Prado 2014 (DSR):** v textu odkaz „Exhibit 2.1“, ale jde o Exhibit 3.1; „about double the Exhibit 2.1 error“ míří na jiný exhibit; Eq. (1) v textu s „≈“.
  Drobné překlepy (American Statistical „Society“, „Watabane“, „Share Ratio“).
- **BBLZ 2017 (PBO):** u reálné strategie (Fig. 3) PBO uvedeno jednou jako 0,04 %, jinde jako 4 %; nejlepší Sharpe náhodné procházky 1,27 vs. 1,3.
  Počet kombinací pro $S=16$: skutečně $\binom{16}{8}=12\,870$; v mém výtahu 12 780 (buď překlep ve studii, nebo chyba extrakce – **neověřeno, v originále zkontrolovat**).
- **Harvey & Liu 2015:** vztah SR–t: ve výtahu chybí odmocnina; Exhibit 1 uvádí jmenovatel „/2“ místo $\sqrt{12}$ logiky; hurdle BHY 0,616 % vs. 0,621 % při „stejných“ vstupech (pravděpodobně nezveřejněné $\rho$);
  popisek Exhibit 1 říká „Bonferroni“, hlavní text preferuje BHY.
- **Mezi autory:** laťka $t>3$ (HLZ) vs. BHY-práh 3,39 vs. Bonferroni 3,78+ (rok 2012): „3,0“ je zaokrouhlené doporučení k FDR 1 %, ne FWER 5 % (to je ~3,9).
  $2\ln N/E^2$ je u BBLZ jen horní mez (<), ne rovnost.
- Wikipedia (Purged CV a DSR) nese označení sporného obsahu / střetu zájmu → použito jen jako sekundární, vzorce neodvozovány z ní.

## Syntéza
1. Sharpe je **odhad s chybou**; chybu určuje $\sqrt{(1-\gamma_3SR+\tfrac{\gamma_4-1}{4}SR^2)/(n-1)}$. Nenormalita (záporná šikmost, tlusté chvosty) ji zvětšuje.
2. Náhodné maximum z $N$ pokusů roste jako $\sqrt{2\ln N}$ (horní mez) – i při nulové edge je „krásný“ Sharpe záruka výběru, ne důkaz.
3. Co škáluje s délkou dat: laťka klesá jako $1/\sqrt y$; vyšší $N$ se musí bránit delšími daty, nikoli lepším optimalizátorem.
4. **Optimalizace IS může OOS aktivně zhoršit** (záporný vztah IS–OOS při sériové závislosti nebo globálním omezení) – ne jen „nepomáhá“.
5. Rozumný práh: $t>3$ (HLZ), po zohlednění počtu pokusů vyšší; Holm/Bonferroni = FWER, BHY = FDR – vybrat podle toho, co je dražší (falešný objev vs. ztráta objevu).
6. $N_{eff}$ je nejistý; poctivé je reportovat rozsah a hlavně **nikdy nepodhodnotit $N$** (skryté pokusy jsou hlavní zdroj chyby).
7. Purged CV / CPCV chrání před únikem informace; DSR/PBO před výběrem. Jsou to různé problémy – potřebujeme obojí.
8. Všechny metody **předpokládají správný backtest** (poplatky, časování) – selhání tam žádný test nezachrání.

## Implikace pro náš projekt (jen výpočet ze vzorce, žádný backtest)
Počet pokusů: zásada 14 v `v7-poznatky-zscored.md` uvádí 9 208 kombinací + Shen + S5 (32) + Hull + S6 (8+1); `v6-kombinace.md`: 9 208 jen z 1min Binance dat.
Beru $N=9\,250$ jako spodní odhad (zadání) a pro porovnání 16 806 (všechny povolené kombinace v `kombinace.csv`).

**Laťka vzorcem (roční SR, kterou by nejlepší z $N$ nulových strategií překonala jen náhodou), $E[\max_N]/\sqrt y$:**
| $N$ | $E[\max_N]$ (std.) | $y=2$ | $y=5$ | $y=8$ |
|---|---|---|---|---|
| 45 | 2,24 | 1,58 | 1,00 | 0,79 |
| 100 | 2,53 | 1,79 | 1,13 | 0,89 |
| 1 000 | 3,26 | 2,30 | 1,46 | 1,15 |
| 9 250 | 3,84 | 2,72 | 1,72 | 1,36 |
| 16 806 | 3,99 | 2,82 | 1,78 | 1,41 |
- **MinBTL** pro cílový roční Sharpe 1,0: $N=9\,250$ → ~14,8 roku dat (horní mez $2\ln N$ = 18,3); $N=1\,000$ → 10,6; $N=45$ → 5,0.
- **Bonferroni** při $\alpha=5\,\%$ dvoustranně: $t>4{,}55$ pro $N=9\,250$ (4,06 pro 1 000; 3,48 pro 100). Pro $SR_{roč}=1$ by to znamenalo $\ge20$ let dat ($t=SR\sqrt y$).
  (Pozor: BHY a Holm jsou mírnější, tady počítáno nejpřísnější.)
- **Denní SR $SR_0$ pro DSR** za předpokladu $V=1/(n-1)$ (nulová edge, nezávislé): $n=1\,825$ dnů (5 let), $N=9\,250$ → $SR_0=0{,}090$ denně ≈ **1,72 ročně** ($\times\sqrt{365}$; krypto obchoduje 365 dní).
- Příklad PSR (jen ilustrace vzorce, **ODHAD** momentů, ne naměřených): roční SR 1,0, $n=1\,825$, šikmost −0,5, kurtóza 8 → PSR(0) = 0,986; $minTRL$ (95 %) ≈ 1 019 dnů. To je proti nule; **proti laťce 1,72 by projít nemohlo**.

**Čtení:** 9 250 kombinací z jednoho zdroje dat nejsou nezávislé pokusy (varianty téže idey na týchž minutách) → $N_{eff}$ je nižší. Pro rozsah
$N_{eff}\in[100,\,9\,250]$ vychází laťka při 5 letech dat **~1,1 až ~1,7 roční SR**, při 8 letech ~0,9 až ~1,4. Spodní mez je ale **ODHAD**: skutečný $N_{eff}$ jsme neměřili,
a navíc se mají přičíst i ruční pokusy mimo mřížku. Praktické pravidlo vyplývající jen z vzorce: jakákoli další strategie s ročním Sharpe kolem 1 po nákladech
**nepřekračuje laťku** při celkovém počtu pokusů projektu; počítadlo ($N$) a odhad $N_{eff}$ je nutné vést ve `docs/POSTUP.md` a každé DSR vždy s oběma mezemi.
Zároveň: horní odhad $E[\max]$ předpokládá iid normál a nulovou edge; reálné krypto výnosy mají tlusté chvosty → laťka v praxi o něco vyšší **[ODHAD, nepočítáno]**.

## Prostudované zdroje
| Zdroj | URL | Hloubka čtení |
|---|---|---|
| Bailey & López de Prado 2012, „The Sharpe Ratio Efficient Frontier“, J. of Risk 15(2) | https://www.davidhbailey.com/dhbpapers/sharpe-frontier.pdf | Výtah přes WebFetch: kód příloh A.3, A.4.5 (PSR, σ_SR, minTRL), příklady Fig. 6–11; rovnice v textu nečitelné |
| Bailey & López de Prado 2014, „The Deflated Sharpe Ratio“, JPM 40(5) | https://www.davidhbailey.com/dhbpapers/deflated-sharpe.pdf (+ abstrakt https://papers.ssrn.com/abstract=2460551) | Výtah: kód Snippet 1, příklady, popis korelovaných pokusů; samotné rov. DSR/V[SR] nečitelné (z paměti) |
| Bailey, Borwein, López de Prado, Zhu 2014, „Pseudo-Mathematics and Financial Charlatanism“, Notices AMS 61(5) | https://carmamaths.org/jon/backtest.pdf | Výtah: sekce 2, 3, 5, 6, 8 a příloha (E[max], MinBTL, věty, příklady); nesrovnalosti |
| Bailey, Borwein, López de Prado, Zhu 2017, „The Probability of Backtest Overfitting“, J. Comp. Finance 20(4) | https://escholarship.org/content/qt4w1110bb/qt4w1110bb.pdf | Výtah celé studie (CSCV, PBO, příklady, omezení); vzorce slovy |
| Harvey, Liu, Zhu 2016, „…and the Cross-Section of Expected Returns“, RFS (NBER w20592) | https://www.nber.org/system/files/working_papers/w20592/w20592.pdf | Prvních 100 000 ze 120 000 znaků (výtah), vynecháno: závěr, přílohy |
| Harvey & Liu 2015, „Backtesting“, JPM 42(1) | https://people.duke.edu/~charvey/Research/Published_Papers/P120_Backtesting.PDF | Výtah celé studie; rovnice rekonstruované a ověřené na příkladech |
| López de Prado – purged k-fold, CPCV, embargo (AFML 2018 kap. 7; cyklus 4: hloubka beze změny, originály zablokovány; ověřeny odvozením jen $\binom Nk$ a $\varphi$) | https://en.wikipedia.org/wiki/Purged_cross-validation | Jen sekundární zdroj (Wikipedie, sporný obsah); originál nečten |
| Wikipedia: Deflated Sharpe ratio (jen k efektivnímu N) | https://en.wikipedia.org/wiki/Deflated_Sharpe_ratio | Jen sekundární; vzorce nečitelné |

## Otevřené otázky → další cyklus
0. **Cyklus 4:** HLZ Bonferroni t = 3,78 ↔ $M=0{,}05/(2(1-\Phi(3{,}78)))\approx319$ (shoda s 316 faktory); $t=3{,}0$ ↔ $p=0{,}27\%$ ✔; $c(316)=6{,}3345$ vs. $\ln316+\gamma=6{,}3330$ ✔; PSR příklad (SR 1, n=1825, šikmost −0,5, kurtóza 8) → PSR 0,9862, minTRL 1019,1 dne ✔; tabulka laťek a MinBTL v implikacích přepočtena (14,76 roku pro N=9250; Bonferroni t 4,548) ✔.
1. **Přesné odvození $E[\max_N]$ a DSR:** Bailey & López de Prado 2014 (příloha A) + López de Prado & Bailey 2018 „The False Strategy Theorem“ (Amer. Math. Monthly) – ověřit vzorec pro $SR_0$ a $V$.
2. **Efektivní počet pokusů:** López de Prado & Lewis 2019 „Detection of False Investment Strategies Using Unsupervised Learning Methods“ (Quant. Finance) – ONC, přesný postup a výpočet $\hat N$.
3. **Hierarchie testů / správný práh:** López de Prado 2022 „Type I and Type II Errors of the Sharpe Ratio under Multiple Testing“ (JPM) – síla testu (chyba 2. druhu), ne jen laťka.
4. **Purged/CPCV z primárního zdroje:** López de Prado 2018 „The 10 Reasons Most Machine Learning Funds Fail“ (JPM) a Joubert a kol. 2024 „Enhanced Backtesting for Practitioners“ (JPM) – velikost embarga, vzorec cest.
5. **Sharpe pod autokorelací a tlustými chvosty u krypta:** Lo 2002 „The Statistics of Sharpe Ratios“ (FAJ 58(4)) – ověřit $(1+\tfrac12SR^2)/n$ a opravu na autokorelaci pro denní BTC.
6. **Empirická replikace:** Hou, Xue, Zhang 2020 „Replicating Anomalies“ (RFS) – kolik anomálií přežije laťku.

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/Gamma a dealeři|Gamma a dealeři]] · [[Mapa/Pojmy/Deflated Sharpe|Deflated Sharpe]] · [[Mapa/Pojmy/Přeučení|Přeučení]]
- **Vedlejší kapitoly:** [[knihovna/kvant/08-latence-hft|08 Fragmentace trhu, latence a HFT závody]] · [[knihovna/kvant/10-rozhodovani-hry|10 Rozhodování, pravděpodobnost a teorie her]] · [[knihovna/kvant/README|Kvantová znalostní báze („mozek“ – mikrostruktura, HFT,…]]
- **Zmiňuje:** [[knihovna/v7-poznatky-zscored|v7 Poznatky ze série TikTok @zscored (17. 12. 2026)]] · [[knihovna/kvant/01-lob-tvorba-ceny|01 Anatomie LOB a mechanismy tvorby ceny]] · [[knihovna/v6-kombinace|Kombinace nástrojů: katalog a plán testu (16. 12. 2026)]] · [[docs/POSTUP|Postup: co jsme udělali a jak jsme k tomu došli]]
- **Zmiňuje ji:** [[knihovna/kvant/19-ml-lob-validace|19 Strojové učení na limitní knize: co z publikovaných čísel platí]] · [[knihovna/kvant/README|Kvantová znalostní báze („mozek“ – mikrostruktura, HFT,…]]
<!-- /souvisi -->
