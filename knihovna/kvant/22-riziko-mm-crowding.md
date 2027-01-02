---
kapitola: 22
tema: Riziko a kapitál market makera, crowding a likviditní spirály (Brunnermeier–Pedersen, quant quake 2007, flash crash 2010, intermediary asset pricing)
cyklus: 4
datum: 2026-12-17
navazuje_na: 04 optimální market making; 15 krypto likvidace (jen odkaz, souběžná kapitola)
---

# 22 Riziko a kapitál market makera, crowding, likviditní spirály

**Pozn. k poctivosti (důležité).** V tomto cyklu fungoval jen přímý přístup k arXiv. Servery NBER, Princeton, MIT (alo.mit.edu), CFTC, NYU archiv, LSE a NY Fed proxy odmítla (HTTP 403 / host nenalezen), takže **původní PDF Brunnermeier–Pedersen (2009), Khandani–Lo (2011), Kirilenko a kol. (2017), He–Krishnamurthy (2013), Comerton-Forde a kol. (2010) a Cont–Wagalath jsem nečetl**. Cont–Wagalath jsem na arXiv nenašel (žádný nález při 3 dotazech). Vše z těchto prací je v textu značeno **[Z PAMĚTI – ověřit]**; u Kirilenka mám navíc sekundární popis v Golub a kol. (četl jsem doslova, označeno „sekundárně“).
Doslovně jsem četl čtyři arXiv práce: Volpati a kol. 2020 (crowding), Bucci a kol. 2018 (co-impact), Golub–Keane–Poon 2012 (mini flash crashes), Warmuz–Chaudhary–Pinna 2022 (toxické likvidační spirály). Rovnice z těchto čtyř jsou přepsány z `pdftotext -layout` a mají číslo rovnice / sekci. Kapitola je proto nevyvážená: empirika a měření crowdingu je pevná, teorie finanční ekonomie z paměti.

## 0. Jaký problém řešíme
Kapitola 04 počítala optimální kotace market makera (MM) při dané averzi k riziku $\gamma$ a zásobě $q$. Tady se ptáme na to, co ta teorie bere jako dané:
1. **Odkud se bere „averze k riziku“ MM**: z kapitálu a financování (margin, haircut, rizikové limity). Když kapitál klesne, MM kotuje širší, menší nebo vůbec (funding liquidity ↔ market liquidity).
2. **Proč se likvidita zhroutí všem najednou**: pokud mnoho účastníků drží podobné pozice (crowding) a mají podobná omezení, ztráta jednoho vyvolá nucené prodeje, které způsobí ztráty ostatním (spirála).
3. **Jak crowding změřit**, když každý nákup je zároveň něčí prodej.
4. **Co o mechanice krátkodobých propadů říkají události**: quant quake 2007, flash crash 2010, mini flash crashes, a (jako krypto analogie) likvidační spirála v DeFi.

Pro náš projekt (denní horizont, malé objemy) je tohle hlavně kapitola o **tvaru levého ocasu a o tom, kdy jsou předpoklady o exekuci a nákladech z kap. 04/05 nepoužitelné**.

---

## 1. Brunnermeier & Pedersen (2009), „Market Liquidity and Funding Liquidity“, Review of Financial Studies 22(6), 2201–2238
Hloubka čtení: **NEČTENO** (NBER w12939 a autorská PDF nedostupné přes proxy). Vše níže **[Z PAMĚTI – ověřit]**; vyjma citace názvu a čísel stránek časopisu, které jsem viděl v seznamu literatury Volpati a kol. [ref. 6: „22(6):2201–2238“; ve Volpati je uveden rok 2008, což je rok online publikace – viz Nesrovnalosti].

### 1.1 Struktura modelu [Z PAMĚTI – ověřit]
- Tři typy účastníků: zákazníci (nelikvidní poptávka), **„speculators“ / dealeři** (poskytují likviditu, financují se u financujících), financující (poskytují úvěr proti kolaterálu).
- **Funding liquidity** = jak snadno lze získat financování; operacionalizováno jako **margin** (haircut) $m_t^{\pm}$ na dlouhou/krátkou pozici: z $x$ kusů aktiva v ceně $p$ musí dealer financovat $m\,|x|\,p$ vlastním kapitálem. Podmínka kapitálu (pro dealera s kapitálem $w$), tvar **[Z PAMĚTI – ověřit]**:
$$\sum_j \big(x_j^{+} m_j^{+} + x_j^{-} m_j^{-}\big) \le w .$$
- Margin je **nastaven na úrovni Value-at-Risk** financujícího (marže roste s podmíněnou volatilitou a s „informační“ citlivostí aktiva). Z toho plynou hlavní mechanismy.

### 1.2 Dvě spirály [Z PAMĚTI – ověřit]
- **Loss spiral:** pokles ceny → ztráta dealera → pokles $w$ → nutnost snížit pozici (při pevné marži) → další prodej → další pokles ceny. Zesiluje se, když jsou dealeři **dlouzí stejná aktiva** (crowding), tj. $x$ je velké a korelované napříč dealery.
- **Margin spiral:** vyšší nejistota/volatilita → vyšší marže $m$ → méně pozice udržitelné z $w$ → prodej → vyšší volatilita.
- Důsledky, které autoři uvádějí [Z PAMĚTI – ověřit]: likvidita se může **náhle vypařit** (nelinearita), je **společná napříč aktivy** (commonality), souvisí s volatilitou, „flight to quality“, a **market liquidity** má vazbu na **kapitálové omezení** dealerů (propojení s kap. 04: přes $\gamma$).

### 1.3 Stručný stylizovaný model spirály (moje vlastní ilustrace, ne ze zdroje)
Dealer drží aktivum na maximální páku $L=1/m$: hodnota pozice $V=LW$ ($W$ kapitál). Cena klesne o zlomek $r_0$. Nový kapitál $W'=W(1-Lr_0)$, přípustná pozice $L W'$, ale držená pozice má hodnotu $LW(1-r_0)$. Nutný prodej v hodnotě $LW\,r_0(L-1)$, tj. zlomek pozice
$$ s=\frac{r_0\,(L-1)}{1-r_0}. $$
Při lineárním dopadu $\Delta r=\kappa s$ ($\kappa$ = citlivost ceny na prodej zlomku pozice; ODHAD, neměřeno) a malém $r_0$ je zpětná vazba $g=\kappa(L-1)$ a celkový pokles
$$ r_\infty \approx \frac{r_0}{1-g}\quad (g<1),\qquad g\ge 1 \Rightarrow \text{spirála diverguje}. $$
Čtení: spirála je stabilní jen pokud $\kappa(L-1)<1$. Vyšší páka $L$, vyšší crowding (větší $\kappa$, protože prodávají všichni stejně) a vyšší marže-rizikovost (marže $m$ roste → $L$ klesá, ale jen skokem po ztrátě, a vynucuje prodej v okamžiku, kdy je likvidita nejhorší). Tohle není výsledek žádné studie, jen ukázka mechaniky; parametry nejsou odhadnuty.

### 1.4 Omezení [Z PAMĚTI – ověřit]
Model je jednoperiodový/několikaperiodový stylizovaný; marže jsou endogenní jen tvarem VaR; empirické ověření v samotné práci chybí (autoři odkazují na dřívější epizody, např. 1998 LTCM, 2007–08).

---

## 2. Khandani & Lo (2011), „What happened to the quants in August 2007? Evidence from factors and transactions data“, Journal of Financial Markets 14(1), 1–46
Hloubka čtení: **NEČTENO** (MIT/SSRN nedostupné). Citace časopisu ověřena z ref. [20] ve Volpati a kol. Obsah **[Z PAMĚTI – ověřit]**.

### 2.1 Co se stalo [Z PAMĚTI – ověřit]
Týden 6.–10. srpna 2007: market-neutral akciové („statistical arbitrage“, kontrariánské) fondy zaznamenaly velké ztráty a pak částečný návrat v posledních dnech týdne, zatímco index byl téměř netknutý. Velmi dobře to odpovídá tomu, co Volpati a kol. píšou (doslovně): *Quant Crunch of 2007 „chiefly affected a certain style of relative value investing, while it left the market index itself, and therefore long-only investors, largely unscathed“* (Volpati, Úvod, s. 1).

### 2.2 „Unwind hypothesis“ [Z PAMĚTI – ověřit]
Jeden nebo několik velkých multistrategických fondů nuceně zlikvidovalo kontrariánské pozice (kvůli ztrátám jinde / marginu), cena se pohnula proti všem podobným fondům, ty snížily páku, a tak dále. Autoři simulují jednoduchou kontrariánskou strategii (Lo–MacKinlay typ) a ukazují, že její výnos prudce klesl a poté se obnovil, což je v souladu s dočasným tlakem likvidace a s následnou tvorbou likvidity (reverzí). Rozbor je přes „faktory a transakční data“ (název práce).
**Čísla (velikost ztrát, páka) nepoužívám**, protože je neumím ověřit.

### 2.3 Vazba na BP
Quant quake je lidskými slovy loss spiral (sekce 1.2) při crowdingu v jednom stylu: ztráta jednoho aktéra → nucený prodej → ztráta všech s podobnou pozicí. Žádný kapitál MM není potřeba; stačí pákový fond jako „dealer likvidity“ pro ostatní.

---

## 3. Měření crowdingu: Volpati, Benzaquen, Eisler, Mastromatteo, Tóth, Bouchaud (2020), „Zooming In on Equity Factor Crowding“, arXiv:2001.04185v1
Hloubka čtení: **celé PDF doslova** (pdftotext), sekce II–V, Obr. 1–5, závěr.

### 3.1 Problém
„Crowding“ je paradoxní: každý nákup je proti prodeji stejné velikosti (Úvod, s. 1). Autoři proto měří **korelaci mezi (a) pozorovanou nerovnováhou toku příkazů a (b) toku, který by vyvolal hypotetický investor sledující faktor** (např. momentum).

### 3.2 Definice (doslovně z textu)
- Signál $s_{i,t}$ (ideální držba akcie $i$ na zavření dne $t$), skutečná držba je **exponenciální klouzavý průměr** se zpomalením $D$ (rovnice (1)):
$$\pi_{i,t}=A\sum_{t'\le t} s_{i,t'}\exp\!\Big(-\frac{t-t'}{D}\Big),$$
$A$ = celková velikost rizika, $D$ = časová škála zpomalení „zvolená jako kompromis mezi výkonností a transakčními náklady“ (kvadratický model nákladů, odkaz na Gârleanu–Pedersen 2013). Očekávaný tok (2): $\Delta\pi_{i,t}=\pi_{i,t}-\pi_{i,t-1}$.
- Nerovnováha obchodů (3): $I^{trade}_{i,t}=\sum_{n\in t}\epsilon_{i,n}/\sum_{n\in t}|\epsilon_{i,n}|$, $\epsilon_{i,n}$ = znaménko $n$-tého obchodu (kladné nad midem; obchody na midu vyřazeny); objemová verze (4) s vahami $v_{i,n}$; nerovnováha knihy (7): $I^{book}_{i,t}=(V^{bid}_{i,t}-V^{ask}_{i,t})/(V^{bid}_{i,t}+V^{ask}_{i,t})$ z průměru snímků každých 5 s; (5), (6) jsou průměry $V^{bid}$, $V^{ask}$. Všechny nerovnováhy leží v $[-1,1]$.
- Metaorder verze (8): totéž jen pro metaordery z databáze Ancerno.

### 3.3 Data
- Faktory Fama–French + momentum na složkách Russell 3000, leden 1995 – prosinec 2018.
- Anonymní tržní data CFM: ~1 600 amerických akcií, leden 2011 – květen 2018.
- Ancerno: ~10 000 exekučních záznamů denně, ~10 % denního objemu, 1999–2014.

### 3.4 Výsledky (čísla z textu)
- Korelace nerovnováhy s budoucími výnosy pro kladné zpoždění ≈ 0; současná korelace $\approx 0{,}2$ (Obr. 2). Autokorelace toku s mocninným úbytkem $\text{Lag}^{-\gamma}$, $\gamma\approx 0{,}8$ (celý trh) a $\gamma\approx 0{,}5$ (metaordery).
- Momentum: maximum korelace $|\text{corr}|\gtrsim 1\,\%$ pro $D$ kolem 3–4 měsíců, **záporná** pro $I^{trade}$ a **kladná** pro $I^{book}$ (Obr. 3, s. 4). Autoři to čtou tak, že momentum investoři vykonávají pasivními limitními příkazy (citují, že 80 % objemu velkého faktorového manažera jde limitními příkazy). Metaordery: kladná korelace s $D$ 4–6 měsíců.
- Korelace denních výnosů se signálem momentum ≈ 0,2 % vs korelace nerovnováhy se signálem 1,2 % (s. 5); korelace zpomalené pozice $\pi_t$ s výnosem (= průměrný zisk strategie) ≈ 0,1 %. Při kvadratickém modelu nákladů jsou náklady = polovina okamžitého dopadu. **Moje kontrola aritmetiky:** $0{,}1\,\% - \tfrac12\cdot 0{,}2\,\% = 0$, což odpovídá tvrzení autorů „co-impact has driven profits to zero“ pro tuto implementaci momenta. Autoři zdůrazňují, že jiné implementace momenta jsou „distinctively less crowded“.
- Časový trend: maximální korelace nerovnováhy se signálem momentum má od roku 2012 vzestupný drift (Obr. 4); u metaorderů 1999–2014 je stabilní.
- Abstrakt: přeuspořádání momentum portfolia vysvětluje **1–2 % order flow**.
- HML a SMB: signál slabší a posunutý k větším $D$; u metaorderů sotva významný a s opačným znaménkem (Obr. 5).

### 3.5 Omezení (od autorů)
- Korelace jsou malé (~1 %), významnost přes blokové přeuspořádání po 6 měsících (200 vzorků).
- Poznámka pod čarou 1: jednoduchý lineární model dopadu vysvětlí poměr korelací, ale očekával by se **odmocninový** dopad, takže „není jasné, jak to sladit“. Poctivě otevřená nesrovnalost.
- Data Ancerno jsou proprietární; nelze znovu ověřit.

---

## 4. Co-impact: Bucci, Mastromatteo, Eisler, Lillo, Bouchaud, Lehalle (2018), arXiv:1804.09565v2
Hloubka čtení: sekce 1–6 + závěr doslova, přílohy jen kontrola číslování rovnic.

### 4.1 Problém
Jak se sčítají dopady více současných metaorderů (crowding v exekuci), když je dopad nelineární?

### 4.2 Data a model
- Ancerno leden 2007 – červen 2010, 880 obchodních dní, po filtrech (Russell 3000; konec před 16:01; trvání > 2 min; míra participace < 30 %) **~7,7 mil. metaorderů**, ~5 % tržního objemu.
- Dopad metaorderu (1): $I(\phi)=\mathbb E[s_{close}-s_{open}\mid\phi]$; zákon odmocniny (2): $I(\phi)=Y\times\phi^{\bullet\delta}$, $x^{\bullet\delta}=\text{sign}(x)|x|^\delta$, $Y$ řádu 1, $\delta\in(0{,}4;0{,}7)$, $\phi$ = podepsaný zlomek objemu.
- Agregace (5): $I(\boldsymbol\varphi_N)=Y\Big(\sum_{i=1}^N\phi_i^{\bullet\alpha}\Big)^{\bullet\delta/\alpha}$. $\alpha=\delta$: dopady se sčítají, $\alpha=1$: platí jen čistý tok. **Fit maximalizuje $r^2$ blízko $\alpha=1$, $\delta=0{,}5$** (Obr. 4), tedy (6): $I(\boldsymbol\varphi_N)\approx Y\,\Phi^{\bullet 1/2}$, $\Phi=\sum_i\phi_i$ („trh reaguje jen na čistý tok, ne na jeho rozdělení mezi investory“).
- Dva souběžné metaordery stejného znaménka, rovnice (3): $I(\phi+\phi_m)=Y\sqrt{\phi+\phi_m}$. Pro $\phi\to0$ → $Y\sqrt{\phi_m}$ (nenulový průsečík), pro $\phi\ll\phi_m$ lineární, pro $\phi\gg\phi_m$ odmocnina.
- Korelace znamének: společný skrytý faktor (14): $P(\epsilon_i=\pm1\mid\tilde\epsilon)=\tfrac12(1\pm\gamma\tilde\epsilon)$ ⇒ (15) $C_\epsilon(N)=P(\epsilon_i=\epsilon_j)-P(\epsilon_i=-\epsilon_j)=\gamma^2$ (ověřeno: $\mathbb E[\epsilon_i\epsilon_j]=\gamma^2\mathbb E[\tilde\epsilon^2]=\gamma^2$). Empirická korelace (11), realizovaná (16).
- Pro Gaussovské výsledky: $\phi\to\phi[1+(N-1)C_\phi(N)]$ (12), tj. $(N-1)C_\phi$ = efektivní počet dalších korelovaných metaorderů; ale dopad pak mizí lineárně pro $\phi\to0$, což data nepotvrzují. Model se znaménkovou korelací (13) dává $I_N(0)>0$ rostoucí s $C$ (simulace, bez uzavřeného vzorce; autoři to přiznávají).
- Herfindahl $\zeta=\sum\phi_i^2/(\sum|\phi_i|)^2$ (10) klesá s $N$ jako $\sim1/N$ (Obr. 7).
- Plateau $C\approx0{,}025$ pro velké $N$ (s. 12; hodnotu plateau jsem četl jen v úryvku, přesný $N$ viz text).

### 4.3 Význam pro riziko
Průsečík $I_0$ je „průměrný dopad všech ostatních“, tedy **míra crowdingu v exekuci**. Při pozitivní korelaci znamének (stejný signál) platí malý investor dopad davu. Je to jiná veličina než koncentrace pozic (sekce 3), ale stejný zdroj: korelované signály.

---

## 5. Mini flash crashes: Golub, Keane, Poon (2012), arXiv:1211.6667v1
Hloubka čtení: abstrakt, definice, Tab. 1–2, sekce 5–6, závěr doslova; metodickou přílohu jsem nečetl. Také obsahuje **sekundární** popis flash crashe 6. 5. 2010 (viz 6).

### 5.1 Definice (Nanex, přijato autory)
Pokles ceny akcie je „crash candidate“, pokud (i) klesne alespoň 10krát po sobě než vzroste, (ii) změny proběhnou do 1,5 s, (iii) pokles překročí 0,8 % (obdobně růst).

### 5.2 Data a výsledky (z tabulek)
- Měsíce září–listopad 2008 a květen 2010, časová značka 25 ms, SIP data: **5 140 crashů** (2 760 nahoru, 2 380 dolů), 27,75 % všech hlášených crashů 2006–2011.
- Tab. 1: průměrná změna ceny 2,45 %, průměrná doba 413 ms, průměrně 18,94 obchodů; ISO obchody tvoří v crashi 86,98 % obchodů; **ISO-iniciované crashe 3 488 (67,85 %)**, auto-routing 238 (4,64 %), neklasifikováno 1 414 (27,51 %).
- Spready: v 60 s před crashem NBBO spread a spread burzy stabilní (0,24 % a 0,46 %), v následujících 60 s 0,58 % a 1,32 % (+141,60 % a +188,05 %); zvýšený počet locked/crossed kvót a pokles kvotovaného objemu (Sekce 5.2–5.3, závěr).
- **Fleeting liquidity:** crash, při kterém nejlepší zobrazené kvóty nebyly zasaženy (zrušeny rychleji, než je SIP rozeslal): 1 953 z 5 140 = 37,99 % (Tab. 2). Logit: koeficienty u doby, objemu a počtu obchodů záporné a významné (1 % / 1 % / 5 %), přesnost klasifikace jen 54,80 %.

### 5.3 Čtení
Závěr autorů: příčinou jsou **regulace (Reg NMS chrání jen top of book) a fragmentace + agresivní ISO**, ne ztráta kapitálu MM. To je jiný mechanismus než BP (sekce 1): krátká epizoda bez kapitálové spirály, ale se stejným výsledkem (spread se po události rozšíří a zůstane široký ≥ 60 s).

---

## 6. Flash crash 6. 5. 2010 – Kirilenko, Kyle, Samadi, Tuzun (2017), „The Flash Crash: High-Frequency Trading in an Electronic Market“, Journal of Finance 72(3), 967–998
Hloubka čtení: **NEČTENO** (SSRN/CFTC nedostupné). Níže (a) sekundární popis z Golub a kol. (četl jsem doslova), (b) **[Z PAMĚTI – ověřit]**.

**(a) Sekundárně (Golub a kol., s. 2 a s. 4):** SEC zpráva: crash zažehl prodejní algoritmus velkého podílového fondu, objem $4{,}1$ mld. USD v E-mini S&P 500; HFT crash nespustili, ale vytvořili objem „hot potato“. Kirilenko a kol. (2011) použili audit-trail data E-mini a dospěli k závěru, že HFT crash nespustili, ale jejich reakce („hot potato“) zhoršila volatilitu. Nanex tvrdí něco jiného (quote stuffing, zpožděné datové toky; prodejní algoritmus „nebral likviditu“). DJIA klesl téměř o 9 % od otevření, o ~900 bodů za méně než 5 min a většinu ztráty vrátil do 15 min (Golub, s. 2; to jsou citace sekundární).

**(b) [Z PAMĚTI – ověřit]:** Kirilenko a kol. klasifikují účastníky z jednotlivých účtů (HFT, intermediáři, fundamentální kupující/prodávající, opportunistic atd.); HFT-intermediáři drží velmi malé zásoby (řádově jednotky tisíc kontraktů) a **zásobu průběžně snižují**; v kritických minutách se kontrakty rychle předávají mezi HFT. Kontrast: v krizi se **inventářové limity** MM uplatní prodejem (zahazování zásoby), což **likviditu poptávce neposkytne, ale odebere**. To je přesně chování, které model kap. 04 s tvrdým limitem zásoby $|q|\le Q$ (Guéant–Lehalle–Fernandez-Tapia) předpovídá pro okraj stavového prostoru: kotace jednostranné.

---

## 7. Kapitálová omezení dealerů – intermediary asset pricing
### 7.1 He & Krishnamurthy (2013), „Intermediary Asset Pricing“, American Economic Review 103(2), 732–770
Hloubka čtení: **NEČTENO**. **[Z PAMĚTI – ověřit]** Ekonomika s domácnostmi a **specialisty (intermediáři)**, jen oni mohou investovat do rizikového aktiva; kapitálové omezení: specialista musí vložit alespoň zlomek $\ge$ (kapitál / investice). Cena rizika $\lambda_t$ je **klesající ve vlastním kapitálu intermediářů** (poměr kapitálu $\ne$ bohatství domácností). Při vysokém kapitálu je omezení neaktivní (standardní ceny); při poklesu pod práh jsou rizikové prémie vysoké a volatilita endogenní (nelinearita, „crisis regime“). Kalibrace s „hedge fund“ kapitálem (ne přesná). Spojení s MM: pokud je dealer marginálním oceňovatelem, jeho kapitál je stavová proměnná pro rizikovou prémii a spread.

### 7.2 Comerton-Forde, Hendershott, Jones, Moulton, Seasholes (2010), „Time Variation in Liquidity: The Role of Market-Maker Inventories and Revenues“, Journal of Finance 65(1), 295–331
Hloubka čtení: **NEČTENO**. **[Z PAMĚTI – ověřit]** NYSE specialisté 1994–2005: spready se rozšiřují, když jsou **pozice** specialistů velké (v absolutní hodnotě) a po jejich **ztrátách** (nižší tržby); efekt je větší u firem s malými tržbami. Hlavní interpretace: finanční omezení MM, ne jen informační riziko. Přímá empirická paralela k BP (sekce 1.2).

### 7.3 Cont & Wagalath – „Fire sales forensics: measuring endogenous risk“ (Mathematical Finance 2016)
Hloubka čtení: **NEČTENO**, na arXiv nenalezeno. **[Z PAMĚTI – ověřit]** Model, kde nucené prodeje (fire sales) zvyšují korelace aktiv přes dopad a **endogenní riziko** lze měřit z velikosti pozic / dopadu. Nemohu uvést rovnice.

---

## 8. Krypto analogie: Warmuz, Chaudhary, Pinna (2022), „Toxic Liquidation Spirals“, arXiv:2212.07306v2
Hloubka čtení: **celé PDF doslova** (sekce 1–5, Obr. 1–4). Podrobnosti o krypto likvidacích jsou v kap. 15; tady jen matematický princip spirály.

### 8.1 Mechanika
Likvidátor splatí $\Delta B$ z dluhu $B$ a získá kolaterál $\Delta C$:
$$\Delta B<c\,B\ \ (1),\qquad \Delta C=(1+i)\Delta B\ \ (2),$$
$c$ = closing factor, $i$ = likvidační pobídka. Následující LTV (3):
$$LTV_{fin}=\frac{B-\Delta B}{C-\Delta C}=\frac{LTV_{init}-\Delta B/C}{1-(1+i)\,\Delta B/C}.$$

### 8.2 Podmínka toxicity (4) a moje kontrola odvození
Likvidace je „toxická“, když $LTV_{fin}>LTV_{init}$. Autoři dostanou (4): $LTV_{init}>\dfrac1{1+i}=LTV_{UC}$ („undercollateralization frontier“). **Ověřil jsem sám:** s $L=LTV_{init}$, $x=\Delta B/C>0$ a kladným jmenovatelem je $L-x>L-L(1+i)x \iff L(1+i)>1$. Pro AAVE $i=4{,}5\,\%$ je $LTV_{UC}=1/1{,}045\approx0{,}9569$ (5), likvidační práh 89 %. Mezi 89 % a 95,69 % likvidace pomáhá, nad 95,69 % každá další likvidace zhoršuje stav i při konstantní ceně a pozice je ještě krytá ($LTV_{UC}<1$).
Mitigace: (6) $i<1/LTV-1$; (7) $i(LTV,i_0)=\max\big(\min(i_0,\tfrac1{LTV}-1-\varepsilon),0\big)$; (8) dynamický closing factor $c=\min\big(c_0\tfrac{1-LTV}{1-LTV_{liq}}+\tfrac{LTV-LTV_{liq}}{1-LTV_{liq}},1\big)$ (ověřeno: $c(LTV_{liq})=c_0$, $c(1)=1$).

### 8.3 Empirie a simulace
Případ AAVE v2 22. 11. 2022: půjčeno 92 mil. CRV (~38 mil. USD) proti 90 mil. USDC; **reálný bad debt 1,78 mil. USD**; po překročení $LTV_{UC}$ LTV „vystřelil“ nezávisle na ceně CRV/USDC (Obr. 1). Simulace 20 000 cest z historických cen CRV/USDC: očekávaný bad debt za 24 h při zastavení likvidací ~500 tis. USD, při dynamických pobídkách ~250 tis. USD; pravděpodobnost bad debt ~85 % při současné logice vs ~19 % u mitigací, ale „tail mean“ 820 tis. USD vs 1,4 mil. USD (Obr. 4). **Simulátor sám je podle autorů optimistický v zadlužené oblasti.**

### 8.4 Čtení
Je to **mechanická spirála z designu protokolu** (pobídka > krytí), nikoli ze ztráty kapitálu jako u BP. Ale je to stejný tvar zpětné vazby (sekce 1.3: zisk smyčky $g\ge1$): nucený prodej zhoršuje položku, která vyvolala nucený prodej.

---

## Nesrovnalosti a chyby ve zdrojích
1. **Golub a kol. (2012): 71,49 % vs 72,49 %.** Text sekce 4 říká „identified 71.49 % of the Mini Flash Crashes“, ale Tab. 1 dává 3 488 + 238 = 3 726 z 5 140 = **72,49 %** (a „unclassified“ 27,51 %). Překlep v textu. Také Nov 2008 auto-routing 11/672 = 1,64 % (tabulka 1,63 %), drobné zaokrouhlení.
2. **Golub: seznam „4 měsíce“.** Sekce 3 mluví o „four most volatile months during 2006–2011“, ale uváděné měsíce jsou září, říjen, listopad 2008 a květen 2010; to jsou 4 měsíce, ale „nejvolatilnější“ je tvrzení bez uvedeného kritéria (autoři zmiňují jen, že měli „most crashes“).
3. **Volpati a kol.: „1–2 % order flow“ (abstrakt) vs korelace ~1,2 % (tělo).** Abstrakt mluví o podílu toku, tělo (s. 5) o korelaci nerovnováhy se signálem; není to totéž a přepočet na podíl toku jsem v textu nenašel. Autoři sami v pozn. 1 přiznávají, že lineární dopad vysvětluje poměr korelací, zatímco se očekává odmocnina.
4. **Rok BP:** Volpati cituje BP jako „RFS 22(6):2201–2238, **2008**“, zatímco kapitola/časopis udává číslo 2009. Obě data kolují (online 2008, tisk 2009). U Khandani–Lo podobně: ve Volpati rok 2011 (J. Financial Markets 14(1)), v mnoha pracích 2010/2011.
5. **Warmuz a kol.:** abstrakt „close to $40M“ vs úvod „$38 million“; reálný bad debt 1,78 mil. vs „tail mean“ 820 tis. pro toxické spirály (autoři vysvětlují optimismem simulátoru, ale číslo není přímo porovnatelné se skutečností).
6. **Bucci a kol.:** v (15) $C_\epsilon(N)=\gamma^2$ je v pořádku (ověřeno), ale plateau $C\approx0{,}025$ a související $N$ jsem přečetl jen v úryvku.

## Syntéza (7 bodů)
1. **Averze k riziku MM je endogenní** (BP, He–Krishnamurthy, Comerton-Forde [všechna z paměti]): kapitál dealera je stavová proměnná likvidity. Kap. 04 má $\gamma$ jako konstantu; realita ne.
2. **Spirála je podmíněna zesílením smyčky** $g=\kappa(L-1)\ge1$ (moje stylizovaná ilustrace sekce 1.3); crowding zvyšuje $\kappa$ (všichni prodávají stejné aktivum), marže rostou s volatilitou a znemožňují držet pozici právě v krizi.
3. **Crowding měřit lze**, ale slabě: korelace toku se signálem je jen ~1 % (Volpati) a na denním horizontu je výnos strategie ~0,1 %; efekt je malý, významný a rostoucí od 2012 u momenta. Proto je těžké crowding použít jako rizikový signál.
4. **Co-impact** (Bucci): při korelovaných signálech nese i malý hráč dopad davu (nenulový průsečík $I_0$), i když jeho vlastní objem je zanedbatelný.
5. **Rychlé propady nemusí být kapitálové:** Golub (2012): 67,85 % mini flash crashů ISO-iniciované, 37,99 % s fleeting liquidity; po události se spread zdvojnásobí a zůstává široký ≥ 60 s.
6. **Spirála může být i mechanická z designu** (Warmuz): pobídka $i$ a hranice $LTV_{UC}=1/(1+i)$; platí i v kryptu (kap. 15).
7. **Co z paměti neumím potvrdit:** velikost ztrát quant quake, přesná čísla flash crashe z audit-trailu a rovnice BP; do jejich ověření je nepoužívat.

## Implikace pro náš projekt (jen poznámka, nic netestováno)
- Denní horizont BTC/ETH perp přes prop firmu, ~$10^{-6}$ denního objemu: **náš vlastní dopad je zanedbatelný** (Bucci, $\phi$ extrémně malé; dominuje průsečík $I_0$, tedy dopad ostatních), takže riziko není naše exekuce, ale **to, že trh gapuje přes naše stopy v okamžiku spirály**.
- Likvidační spirály a funding spiral se v kryptu odehrávají na perpech (kap. 15); u prop firmy je pohyb přes hranici denní ztráty **ukončením účtu**, takže ocas rozděluje rozhodnutí (nerekonstruovat z tohoto textu).
- Stavová informace o „kapitálu MM“ (spready, hloubka, financování/basis) může být rizikovým filtrem; zda funguje, nebylo testováno.

## Prostudované zdroje
| Zdroj | URL | Hloubka čtení |
|---|---|---|
| Volpati, Benzaquen, Eisler, Mastromatteo, Tóth, Bouchaud (2020), Zooming In on Equity Factor Crowding, arXiv:2001.04185 | https://arxiv.org/abs/2001.04185 | celé PDF doslova (pdftotext) |
| Bucci, Mastromatteo, Eisler, Lillo, Bouchaud, Lehalle (2018), Co-impact: Crowding Effects in Institutional Trading Activity, arXiv:1804.09565 | https://arxiv.org/abs/1804.09565 | sekce 1–6 doslova, přílohy jen číslování |
| Golub, Keane, Poon (2012), High Frequency Trading and Mini Flash Crashes, arXiv:1211.6667 | https://arxiv.org/abs/1211.6667 | abstrakt, definice, Tab. 1–2, sekce 5–6, závěr doslova |
| Warmuz, Chaudhary, Pinna (2022), Toxic Liquidation Spirals, arXiv:2212.07306 | https://arxiv.org/abs/2212.07306 | celé PDF doslova |
| Brunnermeier & Pedersen (2009), RFS 22(6) | NBER w12939 (blokováno proxy) | NEČTENO, [Z PAMĚTI – ověřit] |
| Khandani & Lo (2011), J. Financial Markets 14(1) | MIT/SSRN (blokováno) | NEČTENO, [Z PAMĚTI – ověřit] |
| Kirilenko, Kyle, Samadi, Tuzun (2017), J. Finance 72(3) | SSRN/CFTC (blokováno) | NEČTENO; sekundárně přes Golub |
| He & Krishnamurthy (2013), AER 103(2) | NBER (blokováno) | NEČTENO, [Z PAMĚTI – ověřit] |
| Comerton-Forde a kol. (2010), J. Finance 65(1) | (blokováno) | NEČTENO, [Z PAMĚTI – ověřit] |
| Cont & Wagalath (2016), Math. Finance | nenalezeno na arXiv | NEČTENO, [Z PAMĚTI – ověřit] |

## Otevřené otázky → další cyklus
1. Přečíst **doslova** BP (2009): přesná funding podmínka, Prop. o marži a spirále, a odvodit vztah $\gamma_{MM}(W)$ pro kap. 04. Potřeba povolit hosty nber.org / princeton.edu v síti relace.
2. Khandani & Lo (2011): ověřit velikosti ztrát a týdenní chronologii; porovnat s Volpati (crowding jako měřitelná veličina) a Lo–MacKinlay kontrarián.
3. Kirilenko a kol. (2017): ověřit tabulky zásob HFT a „hot potato“ objem (čísla).
4. Cont & Wagalath, „Fire sales forensics“ (SSRN) a Cont–Wagalath „Running for the exit“ (Math. Finance 2013): formulace endogenního rizika a korelace z fire sales; ověřit dostupnost.
5. Empirika crowdingu v kryptu: existuje analog Volpati metriky (tok vs signál) pro perpy? Studie podobné Bucci a kol. s daty burz, ne s Ancerno.
6. Měření „kapitálu MM“ v kryptu (funding rate, basis, hloubka knihy) a vazba na kap. 15.

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/Gamma a dealeři|Gamma a dealeři]] · [[Mapa/Pojmy/Korelace|Korelace]] · [[Mapa/Pojmy/Funding a perpetuals|Funding a perpetuals]]
- **Vedlejší kapitoly:** [[knihovna/kvant/21-trzni-design|21 Regulatorní a tržní design: tick, poplatky, batch aukce]] · [[knihovna/kvant/README|Kvantová znalostní báze („mozek“ – mikrostruktura, HFT,…]]
- **Zmiňuje ji:** [[knihovna/kvant/README|Kvantová znalostní báze („mozek“ – mikrostruktura, HFT,…]]
<!-- /souvisi -->
