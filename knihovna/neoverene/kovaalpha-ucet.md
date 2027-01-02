# TikTok @kovaalpha: rozbor celého účtu (N8, 20. 12. 2026)

Staženo 20. 12. 2026: 57 příspěvků (25. 11.–17. 12. 2026), z toho 54 obrázkových sérií (333 slidů, všechny přečteny)
a 3 krátká videa (3–15 s), která cloud stáhnout nemohl (server v19-webapp-prime.us.tiktok.com není povolen).
Rozbor dělali 4 pomocní agenti paralelně (každý ~14 příspěvků), zdroje ověřeny rychlým vyhledáním (OpenAlex, RePEc, web).
Plné texty SSRN/MDPI nebyly dostupné, proto část čísel zůstává D. Nic se netestovalo na datech.

## Celkový verdikt
- **Účet nevymýšlí, ale vybírá nejlepší čísla.** Kde šlo zdroj dohledat, čísla většinou sedí s abstraktem (známka B).
  Titulky „Day X of showing you the best trading strategies“ ale ukazují nejlepší výsledek v datech, na kterých se ladilo,
  často před náklady, z jednoho trhu nebo roku, s pákou 4–7×; omezení jsou až v popisu nebo na posledním slidu.
- Asi polovina příspěvků je vzdělávací (Kelly, expectancy, IC, CUSUM, GARCH, poločas reverze, ATR). Obsah je věcně správný, přepočítaná čísla sedí.
- Prodej kurzu jsme neviděli. Autor ukazuje vlastní EA jen v demo režimu a lifestyle (auta, vybrané ziskové obchody).

## Co je pro náš cíl (FTMO) nejzajímavější – zatím netestováno
1. **Noise-area intradenní momentum na US100/US500** (Zarattini, Aziz, Barbon 2024, „Beat the Market“, SPY): obchod jen když cena opustí
   „pásmo šumu“ kolem otevření, trailing stop, zavření do konce dne. Na FTMO indexech, bez rizika přes noc. Pozor: příbuzné S10 a S11 po nákladech selhaly a efekty na NQ po 2020 slábly.
2. **Krátkodobá reverze jen při vysokém VIX** (Nagel 2012, „Evaporating Liquidity“): varianta naší −2σ reverze, která po 2020 zmizela; filtr VIX je nový.
3. **Pokračování po prolomení předchozího high/low** (Osler 2002, NY Fed SR 150, kaskády stop-lossů): EURUSD/XAU/NQ v řádu hodin. Podobné S10.
4. **Křížová overnight reverze indexů**: Sharpe padá z 5,52 na 1,67 při realistické exekuci; zdroj („Liu et al. 2025“) nenalezen → D.
5. **Nástroje, ne strategie:** stationary bootstrap do Simulátoru prop firmy (Dichtl et al. 2026; lepší odhad rizika porušení limitů),
   CUSUM pro vypnutí strategie, velikost pozice podle volatility (GARCH), test „vlastní úroveň vs. náhodná úroveň“ jako nulová hypotéza.

**Pomůže to k projití challenge?** Možná body 1 a 5. Bod 1 je jediný nový kandidát na indexech FTMO; bod 5 zpřesní každý další test.
Test jen na výslovný pokyn Duye (předregistrace → soud → test → FTMO MC).

---

## @kovaalpha – skupina 1 (11. 11. – 23. 11. 2026, 13 příspěvků)

Pozn.: Čísla ze slidů jsem přepočítal ručně (vzorce níže sedí). Zdroje označené „(z literatury, nevyhledáno)“ jsou klasické práce, které znám; odkaz je DOI, ale v této relaci jsem je nevyhledával. Dva zdroje (Kritzman 2011, Nagel 2012) jsem ověřil vyhledáním.

### 7706931500528225568 (2026-11-11) – Motivační citát
- **Co tvrdí:** „Being ready is a myth. You start. You suck. You figure it out. You get better.“ Žádná čísla.
- **Zdroj:** žádný, motivační text.
- **Známka:** — (vzdělávací, nic k ověření). Obsah obecně neškodný.
- **Pro FTMO / pro nás:** nic k obchodování. ŽÁDNÁ.

### 7708025455344995616 (2026-11-14) – Diverzifikace mizí ve stresu (podíl největšího vlastního čísla)
- **Co tvrdí:** Portfolio vypadá diverzifikovaně, ale při růstu volatility se koncentruje. Měří se to klouzavou korelační maticí: největší vlastní číslo / součet všech vlastních čísel. Rostoucí podíl = jeden společný faktor vysvětluje víc. Varuje, že odhad je zašuměný a neříká, jaké riziko za tím stojí. Bez čísel.
- **Zdroj:** Kritzman, Li, Page, Rigobon (2011), „Principal Components as a Measure of Systemic Risk“, Journal of Portfolio Management (tzv. *absorption ratio*; v originále podíl první pětiny vlastních vektorů, ne jen jednoho). SSRN 1633027: https://papers.ssrn.com/sol3/papers.cfm?abstract_id=1633027. Podle shrnutí článku: většině velkých propadů US akcií předcházel skok tohoto poměru. Post je zjednodušená, ale správná verze.
- **Známka:** B (myšlenka sedí s originálem; post sám netvrdí výnos).
- **Pro FTMO / pro nás:** dá se testovat jako **filtr rizika** (snížit velikost pozic na ES/NQ/indexových CFD, když poměr skočí) – zatím netestováno. STŘEDNÍ.

### 7708769691413663009 (2026-11-16) – Kellyho kritérium
- **Co tvrdí:** f = (b·p − (1−p)) / b. Při 55 % výher a poměru 1:1 je plný Kelly 10 %. Předpokládá přesně známou výhodu; kvůli nejistotě se používá zlomkový Kelly.
- **Zdroj:** Kelly (1956), Bell System Technical Journal, https://doi.org/10.1002/j.1538-7305.1956.tb03809.x (z literatury, nevyhledáno). Přepočet: 0,55 − 0,45 = 0,10 ✔.
- **Známka:** — (vzdělávací, nic k ověření). Obsah správný.
- **Pro FTMO / pro nás:** už známe z dřívějších TikToků. Pro FTMO je plný Kelly 10 % na obchod nepoužitelný (denní limit 3 %); platí jen zlomkový Kelly. NÍZKÁ.

### 7709132893573893408 (2026-11-17) – Je to alfa, nebo skrytý faktor?
- **Co tvrdí:** Strategie může vydělávat jen proto, že je skrytě vystavená trhu, momentu, carry apod. Řešení: regrese výnosů strategie na faktory; průsečík (intercept) = nevysvětlená část, koeficienty = citlivosti. Kladný intercept ještě není alfa (statistická nejistota, měnící se expozice, chybějící faktory, náklady). Bez čísel.
- **Zdroj:** Fama & French (1993), JFE, https://doi.org/10.1016/0304-405X(93)90023-5; Carhart (1997), Journal of Finance (z literatury, nevyhledáno). Obecná metodika, správně popsaná.
- **Známka:** — (vzdělávací, nic k ověření). Obsah správný.
- **Pro FTMO / pro nás:** užitečná kontrola pro naše backtesty (např. zda strategie na NQ není jen „long beta“). Na obrazovce v pozadí jsou autorovy poznámky („predictable by VIX… intraday realised vol fade“, „disappeared in the US…“, „1998–2020 … >60 %“) – nečitelné celé, nelze ověřit. NÍZKÁ–STŘEDNÍ (jako nástroj).

### 7709434973710732577 (2026-11-18) – Matematika výhody (10 slidů)
- **Co tvrdí:** Očekávání μ = p·b − (1−p) − c; při p = 55 %, b = 1, náklady 0,02R → **+0,08R na obchod**. Bod zvratu p_BE = (1+c)/(1+b) → **51 %** při b = 1. Po 20 obchodech S₂₀ = 2K − 20,4, K ~ Bin(20; 0,55), průměr **1,6R**, ale velká šance skončit v minusu. Směrodatná chyba klesá s √n; Kelly 10 %; dvě nekorelované strategie (ρ = 0, w = ½) → riziko **0,707σ**; „rozpad alfy“ 0,20·e^(−0,35t) − 0,04, bod zvratu ln(5)/0,35 ≈ **4,60** (výslovně hypotetický model).
- **Zdroj:** učebnicová pravděpodobnost; nic empirického. Přepočítal jsem: 0,08R ✔, 51 % ✔, 1,6R ✔, P(K ≤ 10) ≈ 41 % (ODHAD z binomického rozdělení, post číslo neuvádí) ✔, g(0,10) ≈ 0,0050 ✔, 0,707 ✔, 4,60 ✔.
- **Známka:** — (vzdělávací, nic k ověření). Matematika je správná a poctivě označená jako ilustrace.
- **Pro FTMO / pro nás:** dobré připomenutí, že 20 obchodů nic nedokazuje; už známe (expectancy, Kelly). NÍZKÁ.

### 7709461582073335073 (2026-11-18) – Nejlepší strategie nemusí dostat nejvíc peněz
- **Co tvrdí:** Strategie A vydělává víc, ale víc kolísá; B méně, ale stabilněji. Kombinace je hladší než každá zvlášť; „efektivní hranice“. Žádná čísla.
- **Zdroj:** Markowitz (1952), „Portfolio Selection“, Journal of Finance, https://doi.org/10.1111/j.1540-6261.1952.tb01525.x (z literatury, nevyhledáno).
- **Známka:** — (vzdělávací, nic k ověření). Správně, jen tvrzení „hladší než každá zvlášť“ platí jen při nízké korelaci a vhodných vahách, ne vždy.
- **Pro FTMO / pro nás:** relevantní až budeme mít ≥2 strategie s kladným čistým očekáváním (zatím nemáme). NÍZKÁ.

### 7709541222364351776 (2026-11-18) – Poločas návratu k průměru
- **Co tvrdí:** Poločas = ln(0,5) / ln(φ) v modelu AR(1). Při φ = 0,90 → **6,58 period**, na 5min grafu ≈ **33 min** (100 → 50 bodů za ~33 min, 25 za ~66, 12,5 za ~99). Příklady: φ = 0,80 → 15,5 min, φ = 0,95 → 67,6 min. Použití: délka držení, take-profit, časový výstup.
- **Zdroj:** standardní AR(1)/Ornstein–Uhlenbeck; v tradingu populárně Chan, *Algorithmic Trading* (2013), kap. 2 (z literatury, nevyhledáno). Přepočet: 6,579 × 5 = 32,9 ✔; 15,5 ✔; 67,6 ✔.
- **Známka:** — (vzdělávací, nic k ověření). Vzorec správný. Chybí varování: φ odhadnuté z cen bývá zkreslené a často nestabilní; „rovnováha“ není známá.
- **Pro FTMO / pro nás:** užitečný nástroj pro nastavení časového výstupu u mean-reversion nápadů (naše −2σ reverze na NQ fungovala jen do 2019). Samo o sobě není strategie. NÍZKÁ–STŘEDNÍ.

### 7709589293735365921 (2026-11-18) – Likvidita mizí, když roste volatilita
- **Co tvrdí:** Hloubka knihy objednávek vypadá v klidu velká, ale tvůrci trhu při vyšším riziku ruší příkazy. Měří se spread, hloubka a cenový dopad napříč režimy volatility; obchodování „levné v klidu“ je v šoku dražší. Bez čísel. (V pozadí PDF o extrémních hodnotách na mezinárodních akciových trzích – nesouvisí.)
- **Zdroj:** Nagel (2012), „Evaporating Liquidity“, Review of Financial Studies 25(7), 2005–2039, https://ideas.repec.org/a/oup/rfinst/v25y2012i7p2005-2039.html (NBER WP 17653, zdarma: https://www.nber.org/papers/w17653) – ověřeno. Abstrakt: výnos z poskytování likvidity (krátkodobé reverzní strategie) je silně předvídatelný indexem VIX a v krizích roste. Post jen obecně, bez rozporu.
- **Známka:** B (tvrzení odpovídá literatuře).
- **Pro FTMO / pro nás:** důležité pro backtesty – náklady/slippage modelovat podle režimu volatility, ne konstantně. Z Nagela plyne testovatelný nápad: krátkodobá reverze na indexech **jen při vysokém VIX**. STŘEDNÍ.

### 7710259693423299873 (2026-11-20) – Markowitzova optimalizace
- **Co tvrdí:** Maximalizace wᵀμ − λ·wᵀΣw; vyšší λ → nižší riziko. Největší problém je chyba odhadu (výnosů a korelací) → extrémní a nestabilní portfolia; proto omezení, regularizace a „shrinkage“ kovariance. Bez čísel.
- **Zdroj:** Markowitz (1952); Michaud (1989), „The Markowitz Optimization Enigma“, Financial Analysts Journal; Ledoit & Wolf (2004), „Honey, I Shrunk the Sample Covariance Matrix“, JPM (z literatury, nevyhledáno).
- **Známka:** — (vzdělávací, nic k ověření). Obsah správný.
- **Pro FTMO / pro nás:** pro pár strategií na FTMO zbytečně složité; stačí rovné riziko. NÍZKÁ.

### 7710550031417298209 (2026-11-21) – „Lifestyle“ algotradera
- **Co tvrdí:** Pomalé ráno, posilovna, oběd, systém obchoduje sám na pozadí. V pozadí screenshot dvou obchodů **NAS100 buy 9,2 (+178,94)** a **NAS100 buy 14,2 (+705,74)**, 18. 11. 2026.
- **Zdroj:** žádný. Dva vybrané ziskové obchody nic nedokazují (bez historie, ztrát, velikosti účtu).
- **Známka:** D (výsledky neověřitelné; ukázka vybraných výher).
- **Pro FTMO / pro nás:** žádná informace. Ukazuje jen, že autor obchoduje NAS100 (což je FTMO instrument). ŽÁDNÁ.

### 7710601128089521440 (2026-11-21) – Fotka z letadla
- **Co tvrdí:** bez textu, bez popisu.
- **Zdroj:** —
- **Známka:** — (nic k ověření).
- **Pro FTMO / pro nás:** ŽÁDNÁ.

### 7710968215089712416 (2026-11-22) – Asymetrie ztráty a návratu
- **Co tvrdí:** Ztráta 50 % vyžaduje +100 % k návratu (1 000 → 500 → +50 % = 750 USD). Graf: ztráta 10/20/30/40/50/60/70/80 % → potřeba **11,1/25/42,9/66,7/100/150/233,3/400 %**. „Strategie musí přežít své ztráty.“
- **Zdroj:** prostá aritmetika: potřebný zisk = L/(1−L). Všechna čísla ✔.
- **Známka:** — (vzdělávací, nic k ověření). Správně.
- **Pro FTMO / pro nás:** na FTMO je max. ztráta 10 % → návrat +11,1 %; podstatnější je, že po ztrátě 10 % účet končí. Nic nového. NÍZKÁ.

### 7711319329937181985 (2026-11-23) – Normalizace pohybu přes ATR
- **Co tvrdí:** Pohyb 10 USD při ATR 5 USD = **2 ATR**; při ATR 20 USD = **0,5 ATR**. ATR dává společné měřítko mezi trhy, ale samo nepřináší předpovědní sílu.
- **Zdroj:** Wilder (1978), *New Concepts in Technical Trading Systems* (z literatury, nevyhledáno). Čísla ✔.
- **Známka:** — (vzdělávací, nic k ověření). Správně, i s poctivým varováním.
- **Pro FTMO / pro nás:** užitečné pro velikost pozice a stop-loss napříč ES/NQ/FX/zlatem; to už v praxi používáme. NÍZKÁ.

## Shrnutí skupiny

**Nejslibnější testovatelné nápady pro FTMO:**
1. **Krátkodobá reverze na indexech jen při vysokém VIX** (z Nagel 2012, k postu 7709589293735365921). Naše −2σ reverze na NQ přestala fungovat po roce 2020. Nagel ale ukazuje, že výnos reverze silně závisí na VIX. Podmínit ji režimem volatility je nová, levně testovatelná varianta. Je nutné počítat s vyššími náklady ve stresu. Nebezpečí: jde o „chytání padajícího nože“ při denním limitu 3 %.
2. **Absorption ratio jako filtr rizika** (Kritzman a kol. 2011, k postu 7708025455344995616). Z korelační matice sektorových ETF / indexů se počítá, kdy snížit velikost pozic na ES/NQ. Nejde o zdroj zisku, ale může chránit před porušením 3% / 10% limitu. Data zdarma (denní ceny).
3. **Poločas reverze jako časový výstup** (post 7709541222364351776). Je to jen pomocný nástroj k bodu 1, ne samostatná strategie.

**Varovné signály o účtu:**
- Většina postů je **obecné vzdělávání** (Kelly, expectancy, Markowitz, ATR). Matematika je správná a často poctivě označená jako hypotetická, ale neobsahuje **žádnou konkrétní strategii s doloženým výsledkem po nákladech**.
- Post 7710550031417298209 je **lifestyle marketing** („no alarm, gym, lunch“) se dvěma vybranými ziskovými obchody NAS100. To je cherry-picking bez celkové historie.
- Prodej kurzu jsem v této skupině přímo neviděl, jen výzvy „Follow Kova Alpha“. Mezi posty jsou nesouvisející fotky (letadlo, kavárna), tedy budování dosahu.
- Žádný post neuvádí zdroj (studii) – zdroje jsem dohledal sám.

## Skupina 2 – @kovaalpha (25. 11. – 3. 12. 2026), 14 příspěvků

### 7712019063110733095 (2026-11-25) – Information Coefficient (IC)
- **Co tvrdí:** IC = průřezová Spearmanova korelace mezi pořadím signálu a následnými výnosy. IC +0,05 = slabý kladný vztah, **ne** 5% zisk. Počítat IC pro každé datum zvlášť, pak sledovat průměr, stabilitu a nejistotu. Malé, ale stálé IC je cennější než občasné extrémy; rozhoduje, jestli přežije stavbu portfolia a náklady. (Druhý obrázek je jen meme „High risk = high pay“.)
- **Zdroj:** Studii neuvádí. Standardní pojem z Grinold & Kahn, *Active Portfolio Management* (1999, 2. vyd.), „fundamental law“ IR ≈ IC·√breadth. Popis odpovídá.
- **Známka:** — (vzdělávací, nic k ověření); obsah správný.
- **Pro FTMO / pro nás:** IC je pro průřez mnoha aktiv (akcie); my máme pár indexů/FX, takže užitek malý. **NÍZKÁ**.

### 7712142810928909607 (2026-11-25) – CUSUM: poznat, že strategie ztrácí edge
- **Co tvrdí:** Příklad: průměr na obchod klesne ze 100 $ na 30 $ – pořád zisk, ale je to náhoda, nebo změna? Kvanti sledují průměrný výnos obchodu, náklady na exekuci a chování signálu. CUSUM sčítá malé odchylky od normálu a může varovat dřív, než přijde velký propad. Náhoda ale dává i falešné poplachy.
- **Zdroj:** Studii neuvádí. Metoda: Page, E. S. (1954), „Continuous Inspection Schemes“, *Biometrika* 41 – https://doi.org/10.1093/biomet/41.1-2.100. Popis je správný; tvrzení „dřív než velký propad“ je jen možnost, žádné číslo.
- **Známka:** — (vzdělávací, nic k ověření); obsah správný.
- **Pro FTMO / pro nás:** Užitečné jako **monitor papírového sledování** (vypnout strategii dřív, než narazí na 10% max. ztrátu). Nástroj pro řízení rizika, ne strategie. **STŘEDNÍ**.

### 7712783660612734247 (2026-11-27) – Neutralizace faktorů
- **Co tvrdí:** Signál může „vyhrávat“ jen proto, že vybírá akcie s vysokou betou, malé firmy nebo určitý sektor. Regrese signálu na velikost, betu a sektor, reziduum = očištěný signál. Když reziduum predikuje i na nových datech, nese informaci navíc. Neutralizace ale může odstranit i užitečnou informaci, a proto se testují obě verze.
- **Zdroj:** Studii neuvádí. Běžná praxe (Grinold & Kahn; faktorové modely Fama-French 1993, https://doi.org/10.1016/0304-405X(93)90023-5). Správně.
- **Známka:** — (vzdělávací, nic k ověření); obsah správný.
- **Pro FTMO / pro nás:** Pro nás jen princip: ověřit, že „edge“ na NQ není jen beta trhu (long v býčím trhu). Strategie to není. **NÍZKÁ**.

### 7712821186991754529 (2026-11-27) – Stop podle volatility
- **Co tvrdí:** Stop, který byl včera dobrý, může být dnes moc těsný: stejná vzdálenost, jiná volatilita. Kontroluj obojí.
- **Zdroj:** Neuvádí. Obecná rada (stop v násobcích ATR).
- **Známka:** — (vzdělávací, nic k ověření); správně, ale bez čísel.
- **Pro FTMO / pro nás:** Velikost pozice podle volatility je rozumná kvůli dennímu limitu 3 %. Nic nového. **NÍZKÁ**.

### 7712855173848141095 (2026-11-27) – Kelly a chyba v odhadu win rate
- **Co tvrdí:** f = (bp − (1−p))/b. Při p = 40 % a b = 2 je Kelly 10 %, při p = 35 % jen 2,5 %. Chyba 5 p. b. tedy sníží optimální sázku o 75 %. Odtud plyne frakční Kelly a konzervativní odhad edge.
- **Zdroj:** Kelly (1956), *Bell System Technical Journal* – https://doi.org/10.1002/j.1538-7305.1956.tb03809.x. **Přepočítal jsem:** (0,8−0,6)/2 = 0,10; (0,7−0,65)/2 = 0,025; pokles 75 %. Sedí.
- **Známka:** — (vzdělávací, nic k ověření); matematika správná. Kelly už známe z dřívějších TikToků.
- **Pro FTMO / pro nás:** Dobrý argument pro malé riziko na obchod (≪ Kelly) kvůli limitům 3 %/10 %. **NÍZKÁ** (už známe).

### 7713188547951430951 (2026-11-28) – Kaskády stop-lossů (Osler)
- **Co tvrdí:** Prolomení včerejšího minima spustí stop-market příkazy longů. Prodej tlačí cenu do dalšího shluku stopů a pokles se sám živí. Výzkum na měnách našel nezvykle rychlé pohyby u úrovní, kde se stopy shlukují. Rychlá svíčka ale nedokazuje, že ji způsobily stopy (příčinou mohou být zprávy nebo tenká likvidita).
- **Zdroj:** Na slidu ukazuje originál: C. L. Osler, „Stop-Loss Orders and Price Cascades in Currency Markets“, NY Fed Staff Report 150 (2002) – https://www.newyorkfed.org/research/staff_reports/sr150; časopisecká verze 2005 (EconPapers https://econpapers.repec.org/RePEc:fip:fednsr:150). Abstrakt: trendy se zrychlují u úrovní se shluky stopů, reakce na stopy je silnější než na take-profit a výsledky jsou významné **hodiny, ne dny**. Post to podává věrně.
- **Známka:** **B** (originál potvrzuje tvrzení, bez přehánění).
- **Pro FTMO / pro nás:** Testovatelné na FX/zlatě/NQ: pokračování po prolomení předchozího high/low v řádu hodin. Pozor: jsou to data 1996–98 z jednoho dealera a nás už pálil ORB s gapem na NQ (S10, hrubý edge, čistá nula). **STŘEDNÍ**.

### 7713301496724573473 (2026-11-28) – Nákupy insiderů (SEC Form 4)
- **Co tvrdí:** Nákupy insiderů jsou zdarma na EDGAR (Form 4, kód „P“ = nákup). Sleduj, když nakupuje víc insiderů najednou. Nákupy ale mohou být soukromé a nejsou automaticky býčí.
- **Zdroj:** Studii neuvádí. Akademicky: Cohen, Malloy & Pomorski (2012), „Decoding Inside Information“, *J. of Finance* 67(3) – https://econpapers.repec.org/RePEc:bla:jfinan:v:67:y:2012:i:3:p:1009-1043. Studie zjistila, že predikuje jen „oportunistický“ obchod (cca 82 bp/měsíc abnormálně, value-weight), „rutinní“ obchody nic. Rada „čti poznámky pod čarou“ se s tím shoduje.
- **Známka:** — (vzdělávací, nic k ověření); popis Form 4 je správný.
- **Pro FTMO / pro nás:** Jde o jednotlivé akcie, držené týdny až měsíce. Na FTMO jsou jen CFD velkých US akcií s pákou 1:1 a u velkých firem je efekt slabší. **NÍZKÁ**.

### 7713537100376853793 (2026-11-29) – Diverzifikace dvou strategií
- **Co tvrdí:** Dvě strategie, každá s 20% roční volatilitou, kapitál 50/50. Při ρ = +1 vychází 20 %, při ρ = 0 vychází 14,1 % (14,14 %), při ρ = −1 teoreticky 0 %. Před přidáním setupu zkontroluj korelaci s ostatními obchody.
- **Zdroj:** Markowitz (1952), *J. of Finance* – https://doi.org/10.2307/2975974. **Přepočet:** √(0,25·0,04·2) = 14,14 %. Sedí.
- **Známka:** — (vzdělávací, nic k ověření); správně. Chybí výhrada, že v krizi korelace rostou.
- **Pro FTMO / pro nás:** Pro portfolio manažera užitečné (kombinace slabě korelovaných strategií snižuje riziko denní 3% ztráty). **STŘEDNÍ**.

### 7713588068309126439 (2026-11-29) – COT report (CFTC)
- **Co tvrdí:** CFTC zdarma publikuje Commitments of Traders: pozice kategorií obchodníků ve zlatě, ropě a měnách. Čistá pozice = long − short a srovnání s minulými reporty. Extrémní pozice mohou znamenat přeplněný obchod a riziko otočky. Report je ale zpožděný a část pozic tvoří hedging, takže jde o kontext, ne o signál.
- **Zdroj:** Studii neuvádí. Akademicky: Wang (2001), *J. of Futures Markets* 21(10) – https://econpapers.repec.org/RePEc:wly:jfutmk:v:21:y:2001:i:10:p:929-952. Podle ní pozice velkých spekulantů předpovídají **pokračování** a pozice hedgerů **otočku** (zemědělské futures). Novější práce (Lehecka 2013, https://ageconsearch.umn.edu/record/285802) našly „velmi málo důkazů“ predikce. Post mluví o otočce u extrémů obecně, což je zjednodušení, ale opatrné.
- **Známka:** **C** (zdroje existují, ale výsledky jsou smíšené a směr efektu záleží na kategorii obchodníků).
- **Pro FTMO / pro nás:** Testovatelné zdarma (týdenní COT data, zlato/ropa/FX/ES/NQ, swing horizont). Literatura je ale slabá. **STŘEDNÍ**.

### 7713636675439676711 (2026-11-29) – Breakout vs. úspěšný breakout
- **Co tvrdí:** Příklad se zlatem nad včerejším high. Breakout ≠ přijetí ceny nad úrovní. Udržení + retest = možné pokračování (long). Návrat do range = možný failed breakout (short, stop nad odmítnutým high). Ověř prostor k cíli; edge se musí otestovat na mnoha obchodech.
- **Zdroj:** Neuvádí, obecná price-action rada. Žádná čísla.
- **Známka:** — (vzdělávací, nic k ověření); logicky v pořádku, ale nijak neprokázané.
- **Pro FTMO / pro nás:** Dalo by se mechanicky definovat a testovat (prev-day high/low na XAU/NQ), překrývá se ale s S10 a s Osler výše. **NÍZKÁ–STŘEDNÍ**.

### 7713908542066920743 (2026-11-30) – Expectancy vs. win rate
- **Co tvrdí:** 9 obchodů × 20 $ = 180 $, 1 ztráta 200 $, výsledek −20 $. Expectancy = WR·průměrná výhra − LR·průměrná ztráta, minus náklady.
- **Zdroj:** Obecná matematika (střední hodnota). **Přepočet:** 180 − 200 = −20. Sedí. Na pozadí je dokument autora s modelem „bez edge“: P(TP před SL) = b/(a+b), např. 0,1R → 90,9 %, 1R → 50 %, 3R → 25 %. To je správný vzorec z úlohy o ruinování hráče (martingal bez driftu a nákladů).
- **Známka:** — (vzdělávací, nic k ověření); správně. Expectancy už známe.
- **Pro FTMO / pro nás:** Nic nového. **NÍZKÁ**.

### 7713957893225106721 (2026-11-30) – Posun stopu na break-even
- **Co tvrdí:** Posun SL na vstup po ~1R může z vítězných obchodů dělat nuly. Na historických obchodech porovnat 3 pravidla: původní stop / BE po +1R / BE po změně struktury. Měřit čistou expectancy, drawdown, celkový výnos a kolikrát tě pravidlo vyhodí před cílem. Rozhoduje výsledek mimo vzorek.
- **Zdroj:** Neuvádí, obecná metodika. Žádná čísla.
- **Známka:** — (vzdělávací, nic k ověření); metodika správná (včetně out-of-sample).
- **Pro FTMO / pro nás:** Levný test řízení obchodu na jakékoli naší budoucí strategii (BE pravidlo mění rozdělení výsledků a tím i šanci projít challenge). **STŘEDNÍ** (jako doplněk, ne strategie).

### 7714015055339195681 (2026-11-30) – Úrovně S/R vs. náhodné čáry (vlastní test)
- **Co tvrdí:** Svoje úrovně srovnej s náhodnými úrovněmi stejně daleko od ceny, se stejnými pravidly. „V našem raném historickém testu“ vybrané session levels překonaly náhodné o **0,239 ATR za 60 minut**, přes **91 seancí**, p = **0,015**. Prediktivní hodnota ale ≠ zisk, hlavně po nákladech.
- **Zdroj:** Vlastní test autora, nezveřejněný: neuvádí trh, období, definici úrovní ani počet zkoušených variant. Na jiném slidu (7713588…) je vidět MT5 demo log „SessionLevelEA NAS100 M1, DRY RUN“ s úrovněmi pd_vwap / ib_high a rizikem 1 %. Jde nejspíš o tentýž projekt. Metoda (náhodné úrovně jako nulová hypotéza) je rozumná, podobně jako MCPT.
- **Známka:** **D** (neověřitelné; 91 seancí je málo a p = 0,015 bez korekce na více testů nic neznamená).
- **Pro FTMO / pro nás:** Nápad testu „úroveň vs. náhodná úroveň“ je dobrý a levný, šel by udělat na NQ/ES (předchozí RTH high/low, VWAP). Pozor na podobnost s S10/S11, kde edge po nákladech zmizel. **STŘEDNÍ**.

### 7715026098391616801 (2026-12-03) – GARCH: velký pohyb nahoru i dolů = stejná předpověď volatility
- **Co tvrdí:** +4 % i −4 % den dá stejnou předpověď volatility na zítra **1,803 %**; 0 % pohyb 0,922 %, 2 % pohyb 1,204 % (předchozí vol 1 %). Vzorec h = ω + α·r² + β·h. Volatilita se shlukuje. GARCH odhaduje velikost pohybu, ne směr.
- **Zdroj:** Bollerslev (1986), *J. of Econometrics* 31 – https://doi.org/10.1016/0304-4076(86)90063-1. **Přepočet:** z grafu vychází α = 0,15 a ω + β·0,0001 = 0,000085. 2% pohyb pak dává √0,000145 = 1,204 %. Čísla jsou vnitřně konzistentní (ODHAD parametrů, autor je neuvádí). Výhrada: u akciových indexů je známý **pákový efekt** (pokles zvedá volatilitu víc), který symetrický GARCH nevidí (GJR-GARCH, Glosten-Jagannathan-Runkle 1993, https://doi.org/10.1111/j.1540-6261.1993.tb05128.x). „Přesně totéž“ tedy platí jen pro tento model.
- **Známka:** — (vzdělávací); správně pro základní GARCH(1,1), pro indexy zjednodušené.
- **Pro FTMO / pro nás:** Užitečné pro dimenzování pozice podle předpovědi volatility (ochrana denního limitu 3 %). Na NQ raději GJR. **STŘEDNÍ**.

## Shrnutí skupiny

**Nejslibnější testovatelné nápady pro FTMO:**
1. **Kaskády stopů u předchozího high/low (Osler 2002/2005, známka B):** jediné tvrzení s ověřeným originálem. Test: po prolomení předchozího denního high/low na EURUSD/XAUUSD/NQ, pokračuje cena v řádu 1–4 hodin víc než po náhodném pohybu stejné velikosti? Data originálu jsou stará (1996–98) a podobný S10 (ORB+gap NQ) po nákladech nevyšel, takže očekávání nízké.
2. **„Úroveň vs. náhodná úroveň“ jako nulová hypotéza (z 7714015…):** levný a poctivý test (obdoba MCPT) pro jakékoli price-action úrovně (prev RTH high/low, VWAP, IB high). Autorovo vlastní číslo (0,239 ATR, p = 0,015, 91 seancí) je neověřitelné; jen převzít metodu.
3. **Řízení rizika, ne signály:** CUSUM pro vypnutí strategie při papírovém sledování, sizing podle GARCH/GJR volatility a test BE pravidla. Tyto věci zlepšují šanci projít challenge u jakékoli strategie, kterou už máme.

COT positioning (C) je zdarma testovatelný na swing horizontu, ale literatura je smíšená. Insider nákupy se pro FTMO nehodí.

**Varovné signály účtu:**
- Většina postů je obecná vzdělávačka bez čísel. Matematika je ale všude správná (Kelly, √0,02, expectancy, GARCH čísla jsem přepočítal) a autor sám opakovaně zdůrazňuje náklady, out-of-sample a falešné poplachy, což je spíš dobré znamení.
- Image „luxusní auta / posilovna“ jako marketing. V této skupině jsem **neviděl prodej kurzu ani odkaz** na placený produkt, jen „Follow Kova Alpha“.
- Jediné vlastní výsledky (0,239 ATR, p = 0,015) jsou bez metodiky, bez trhu a bez korekce na mnohonásobné testování. Na screenshotu běží EA jen v **DRY RUN na demo účtu**, takže žádný doložený reálný track record.
- Na několika screenshotech jsou vidět osobní údaje autora (jméno, e-mail v Office liště). Do výstupu je nepřebírám.

## @kovaalpha – skupina 3 (13 příspěvků, 3.–9. 12. 2026)

Poznámka k ověřování: stránky mdpi.com, preprints.org a SSRN (403) nešly v této relaci otevřít. Zdroje jsem proto ověřoval přes výsledky vyhledávání (abstrakty, RePEc, univerzitní repozitáře) a přes výřezy z článků, které jsou přímo na slidech. Kde čísla nešla ověřit, píšu to.

### 7715080132888677671 (2026-12-03) – Obchodování proti nočním skokům (gapům)
- **Co tvrdí:** Jen „neobvykle velké“ noční skoky se vybírají statistickým testem skoků (vzorec RV−BPV, Barndorff-Nielsen–Shephard). Při gapu nahoru se jde short, při gapu dolů long, tržní riziko se zajistí a pozice se zavře asi po 2 hodinách. Backtest 1998–2015 vykazuje po nákladech 51,47 % ročně a Sharpe 2,38 (Table 4, sloupec JDS). Maximální propad byl 68 %.
- **Zdroj:** Post studii nejmenuje. Jde o Stübinger & Schneider (2019), *Statistical Arbitrage with Mean-Reverting Overnight Price Gaps on High-Frequency Data of the S&P 500*, JRFM 12(2):51, https://doi.org/10.3390/jrfm12020051 ([RePEc](https://econpapers.repec.org/RePEc:gam:jjrfmx:v:12:y:2019:i:2:p:51-:d:218983)). Čísla 51,47 % a 2,38 v abstraktu sedí. Propad 68 % jsem neověřil.
- **Známka:** B
- **Pro FTMO / pro nás:** Strategie běží na jednotlivých akciích S&P 500 se zajištěním a dá extrémní propad 68 %. Na FTMO (akciové CFD 1:1) prakticky nejde. Obrácený směr gapu na NQ jsme už zkoušeli v S10 a po nákladech to vyšlo na nulu. **NÍZKÁ**

### 7715122690465549601 (2026-12-03) – Intradenní momentum: posledních 30 minut
- **Co tvrdí:** Signál je výnos od včerejšího close do 10:00 (30 min po otevření). V 15:30 se vstoupí ve směru signálu a v 16:00 se zavře. Výsledek je 6,67 % ročně a Sharpe 1,08. Efekt je silnější ve dnech s vysokým objemem nebo volatilitou.
- **Zdroj:** Post studii nejmenuje. Jde o Gao, Han, Li & Zhou (2018), *Market Intraday Momentum*, JFE 129(2):394–414, https://doi.org/10.1016/j.jfineco.2018.05.009 ([RePEc](https://econpapers.repec.org/RePEc:eee:jfinec:v:129:y:2018:i:2:p:394-414)), data SPY 1993–2013. Mechanika sedí. Čísla 6,67 % a 1,08 jsem ve výsledcích hledání nenašel, takže jsou neověřená.
- **Známka:** B (mechanika ověřená, čísla neověřená)
- **Pro FTMO / pro nás:** Stejná rodina jako náš S11 (Baltussen, poslední půlhodina na NQ). Tam byl hrubý zisk 0,4 bp proti nákladům 2 bp, takže **už zamítnuto**. **NÍZKÁ**

### 7715401400804461857 (2026-12-04) – Hypotéza: směr zvlášť, riziko zvlášť (NQ/ES)
- **Co tvrdí:** Místo predikce samotného směru se mají odhadovat P(TP dřív než SL), P(SL dřív než TP), P(vypršení času) a MAE na horizontech 5/15/30/60 min. Směr dají noise bands a VWAP, režim vzdálenost (předchozí close − SMA50)/ATR14 a realizovaná volatilita. Validace walk-forward s poplatky, spreadem, slippage a latencí. Autor sám říká, že to netestoval.
- **Zdroj:** Žádný, jde o vlastní hypotézu autora. Číselné tvrzení tu není.
- **Známka:** — (hypotéza, nic k ověření). Metodicky je to rozumné, cesta ceny (co se trefí dřív, TP nebo SL) opravdu rozhoduje.
- **Pro FTMO / pro nás:** Rámec (TP před SL, MAE) se hodí pro denní limit 3 % na NQ/ES a dá se použít jako filtr k jiné strategii. Sám o sobě edge nemá. **STŘEDNÍ**

### 7715481815535865121 (2026-12-04) – Diverzifikace dvou setupů, mean-variance
- **Co tvrdí:** Dva setupy po 20 % volatility s korelací −0,5 dají při rozložení 50/50 kombinovanou volatilitu 10 %. Vzorec: max wᵀμ − λwᵀΣw. Upozornění: chyby v odhadech dělají alokaci nestabilní.
- **Zdroj:** Obecná teorie portfolia (Markowitz 1952). Studie neuvedena.
- **Známka:** — (vzdělávací, nic k ověření). Výpočet sedí: 0,25·0,04 + 0,25·0,04 + 2·0,25·(−0,5)·0,04 = 0,01, takže σ = 10 %. Korelace −0,5 mezi dvěma ziskovými setupy je ale v praxi vzácná (ilustrace).
- **Pro FTMO / pro nás:** Princip platí, víc nekorelovaných strategií snižuje riziko porušení denního i celkového limitu. Nejdřív ale potřebujeme aspoň jednu strategii s kladným výsledkem po nákladech. **STŘEDNÍ**

### 7715773705305034023 (2026-12-05) – Stationary bootstrap místo obyčejného Monte Carla
- **Co tvrdí:** Stejný win rate i zisk (7 obchodů, 4W/3L, +1R) může skončit propadem 1R, nebo 3R, podle pořadí obchodů. Obyčejný bootstrap rozbíjí série ztrát. Nasdaq 100 (měsíčně, 2000–2025, 1 000 simulací), medián max propadu: standardní bootstrap 57,12 %, stationary bootstrap 78,48 %, skutečnost 81,07 %.
- **Zdroj:** Dichtl, Drobetz, Otto & Puhan (2026), *Don't draw the downs apart – How to best simulate asset price drawdowns*, J. of Empirical Finance, https://doi.org/10.1016/j.jempfin.2026.101738 ([Mannheim](https://madoc.bib.uni-mannheim.de/72376/)). Abstrakt potvrzuje závěr: Efronův i.i.d. bootstrap propad podhodnocuje a stationary bootstrap (Politis & Romano 1994) je nejpřesnější. Konkrétní čísla z Exhibit 9 jsem neověřil.
- **Známka:** B (závěr ověřený, čísla neověřená)
- **Pro FTMO / pro nás:** Přímo použitelné pro náš „Simulátor prop firmy“: pravděpodobnost porušení limitů 10 %/3 % počítat i stationary bootstrapem, jinak riziko podhodnotíme. **VYSOKÁ** (metodika, ne strategie)

### 7715848479028890919 (2026-12-05) – CME FedWatch před FOMC
- **Co tvrdí:** FedWatch počítá z cen futures na Fed Funds pravděpodobnosti rozhodnutí o sazbách. Snímek k 30. 11. 2026 pro zasedání 9. 12. 2026 ukazuje 95,4 % pro 400–425 bp a 4,6 % pro 425–450 bp (aktuálně 375–400). Záložka Compare ukazuje posun očekávání za den, týden a měsíc.
- **Zdroj:** CME Group, https://www.cmegroup.com/markets/interest-rates/cme-fedwatch-tool.html. Jde o oficiální nástroj, popis odpovídá. Hodnoty ze snímku jsem neověřoval.
- **Známka:** — (vzdělávací, obsah je správně)
- **Pro FTMO / pro nás:** Užitečné jako rizikový filtr: kolem FOMC snížit velikost pozice nebo neobchodovat. Signál to není. **NÍZKÁ–STŘEDNÍ**

### 7716173949335375143 (2026-12-06) – Poměr QQQE/QQQ (šíře růstu Nasdaqu)
- **Co tvrdí:** QQQE (equal-weight Nasdaq-100) proti QQQ (vážené kapitalizací). Klesající poměr při rostoucím Nasdaqu znamená, že růst táhne pár velkých firem. V popisu autor sám říká: „diagnostika, ne vstupní signál“.
- **Zdroj:** Žádná studie, jde o obecnou znalost. Popis ETF je věcně správně.
- **Známka:** — (vzdělávací, nic k ověření). Prediktivní síla pro výnosy NQ není doložená.
- **Pro FTMO / pro nás:** Jen jako kontext. Testovat by šlo, ale bez opory ve studii. **NÍZKÁ**

### 7716246443635313959 (2026-12-06) – „Den 1“: noise-area momentum na QQQ (Ladder #1)
- **Co tvrdí:** 60 % ročně, Sharpe 3,34, max propad 13 %, optimalizovaný 10letý backtest na QQQ. Pravidla: pásmo šumu = průměrný absolutní pohyb od open za 4 dny × 1,28. Nad horní hranou long, pod dolní short. První signál 10:12, interval 23 min, výstup 15:30, cílová volatilita 6,4 %, SL −0,8 %, TP1 +5,1 % (zavřít 50 %), pak SL +0,32 %, TP2 +7,36 %. Páka max 4× long a 3,33× short.
- **Zdroj:** Maróy (2025), SSRN 5095349, https://papers.ssrn.com/sol3/papers.cfm?abstract_id=5095349 (stránka vrací 403). Staví na Zarattini, Aziz & Barbon (2024), *Beat the Market: An Effective Intraday Momentum Strategy for SPY*. Autorův [příspěvek na fóru](https://forums.bearbulltraders.com/topic/4002-improvements-to-intraday-momentum-strategies-using-parameter-optimization-and-different-exit-strategies/) mluví o SPY a uvádí „Sharpe přes 3, přes 50 % ročně“. QQQ ani přesné hodnoty 60 %/3,34 jsem neověřil.
- **Známka:** C. Zdroj existuje, ale jde o **optimalizaci parametrů v datech** (23 min, 1,28×, 10:12, +7,36 %) s pákou 4×. Velké riziko přeučení a není jasné, jestli byl test mimo vzorek.
- **Pro FTMO / pro nás:** Pásmo šumu na US100/NQ jsme ještě netestovali. S10 (ORB + gap) a S11 (poslední půlhodina) jsou příbuzné, ale jiné. Testovat se má **původní Zarattini (2024) bez optimalizace**, s náklady FTMO a OOS. Páka 4× je na FTMO u indexů dostupná, ale denní limit 3 % je tvrdý. **VYSOKÁ**

### 7716531367789546785 (2026-12-07) – „Den 2“: neuronová síť na body obratu + RSI + „Double Check“
- **Co tvrdí:** RA-PLR označí důležité body obratu (delta 0,001/0,010/0,020/0,040 dá 25/19/15/4 bodů, s penalizací za příliš blízké body). Následuje síť Batch-MCRNN (CNN + LSTM + attention). Nákup: model + RSI(14) < 40 + „dnešní výnos > 0,9 × včerejší“, výstup při RSI > 60. Rozdělení dat: trénink 2014–2019, validace 2020, test 2021. Filtr zlepšil win rate ze 74,7 na 80,9 %, roční výnos z 52,6 na 62,3 % a max propad z 19,8 na 16,4 %. Long-only, 100 akcií CSI 300, poplatek 0,2 %, bez slippage.
- **Zdroj:** Yu Lin & Ben Liu (2023), Entropy 25(11):1500, https://doi.org/10.3390/e25111500. Článek existuje a metoda (RA-PLR, Batch-MCRNN) sedí. Čísla ani CSI 300 jsem neověřil (mdpi.com nebyl dostupný).
- **Známka:** C–D. Zdroj existuje, čísla neověřená. Test pokrývá jen 243 dní (rok 2021) a 100 „vybraných“ akcií, což je slabý důkaz.
- **Pro FTMO / pro nás:** Čínské akcie na FTMO nejsou, model je složitý a test krátký. Filtr „Double Check“ (zpomalující pokles) by šel levně zkusit jako filtr k jiné strategii, ale bez opory to je jen nápad. **NÍZKÁ**

### 7716592805447044391 (2026-12-07) – „Den 2.1“: pairs trading na minutových datech (jump-diffusion)
- **Co tvrdí:** 60,61 % ročně, Sharpe 5,30, max propad 15,08 %. Páry ropných akcií S&P 500 se vybírají podle 40 dní (nočních skoků a rychlosti návratu), top 10 párů. Vstupní pásma ±2σ (1 955 minutových pozorování), výstup na průměru nebo po 5 dnech. Bez modelování skoků 50,45 % a Sharpe 2,71. Poplatky 0,05 % na akcii a transakci. V popisu: 2010–2012 −2,36 % ročně, 2013–2015 +5,07 %, rané výsledky zčásti z bid-ask bounce.
- **Zdroj:** Stübinger & Endres (2018), *Pairs trading with a mean-reverting jump-diffusion model on high-frequency data*, Quantitative Finance, https://doi.org/10.1080/14697688.2017.1417624. Výřez Table 6 na slidu ukazuje JDM 0,6061 a Sharpe 5,30 po nákladech, OUM 0,5045, období 3/1998–12/2015. Odpovídá to.
- **Známka:** B. Titulní čísla ale skrývají, že **efekt po roce 2010 zmizel** (to přiznává jen popis, ne slidy).
- **Pro FTMO / pro nás:** Akciové páry na minutách přes CFD s 1:1 a spready FTMO nedávají smysl a edge je mrtvý od 2010. **ŽÁDNÁ–NÍZKÁ**

### 7716878653841231143 (2026-12-08) – „Den 3“: turn-of-the-candle v bitcoinu
- **Co tvrdí:** Kladné výnosy BTC se soustředí do minut 0, 15, 30 a 45 (0,58 bp/min). Strategie drží BTC jen 1. minutu každé 15min svíčky (96 obchodů denně). Bitfinex 2021: z 25 000 USD se stalo 101 492,50 USD (+305,97 % netto), max propad 16,43 %, roční výnos 214,10 %, Sharpe 4,96. OOS leden–srpen 2022 je stále významný, ale menší. Závisí na nulových poplatcích Bitfinexu (podle autora zrušeny v 12/2025).
- **Zdroj:** Shanaev, Vasenin & Stepanov (2023), *Turn-of-the-candle effect in bitcoin returns*, Heliyon 9:e14236, https://doi.org/10.1016/j.heliyon.2023.e14236 (abstrakt a tabulky jsou na slidech, sedí). Tvrzení o Bitfinexu 12/2025 jsem neověřil.
- **Známka:** B
- **Pro FTMO / pro nás:** 96 jednominutových obchodů denně přes BTC CFD se spreadem FTMO je nereálné, edge je zlomek bp. BTC intradenní vzory nám už dřív selhaly (9 208 kombinací, Shen 2022). **ŽÁDNÁ**

### 7717010739914968353 (2026-12-08) – „Shock & Path Geometry“
- **Co tvrdí:** Měřit rychlost, zrychlení, efektivitu cesty, slábnutí momenta a volatilitu pohybu do supportu. Zpomalující výprodej může znamenat vyčerpání, zrychlující pokračování. Backtestovat P(TP dřív než SL), obrat nebo pokračování a MAE. Žádná čísla.
- **Zdroj:** Žádný. Je to vlastní název autora pro známé věci, např. Kaufmanův efficiency ratio nebo momentum indikátory.
- **Známka:** — (vzdělávací a marketingový, nic k ověření). Tvrzení „může“ nejsou doložená.
- **Pro FTMO / pro nás:** Bez dat a pravidel to není testovatelná strategie. **NÍZKÁ**

### 7717283547886751015 (2026-12-09) – „Den 4“: funding-rate arbitráž XRP (Drift vs Binance)
- **Co tvrdí:** Short XRP na Driftu, long na Binance futures, páka 7× na obou stranách, přesun kolaterálu při úbytku marže. Za 6 měsíců +115,90 %, max propad 1,92 % (buy & hold XRP −12,84 %). Nejlepší ze 60 kombinací (ETH 56,82 %, BTC 43,12 %, SOL 27,52 %, BNB 17,23 %).
- **Zdroj:** Werapun et al. (2026), *Exploring risk and return profiles of funding rate arbitrage on CEX and DEX*, pravděpodobně Mathematics 14(2):346, https://www.mdpi.com/2227-7390/14/2/346. Vyhledávání k přesnému názvu vrátí tento článek, ale autory a čísla (Table 3) jsem kvůli nedostupnosti mdpi.com neověřil.
- **Známka:** C. Zdroj nejspíš existuje, čísla neověřená. Titulek ukazuje **nejlepší z 60 kombinací** za pouhých 6 měsíců, s pákou 7× a rizikem DEX a likvidace. To je cherry-picking.
- **Pro FTMO / pro nás:** Na FTMO nejsou perpetuals ani funding. Nepřenositelné. **ŽÁDNÁ**

## Shrnutí skupiny

**Nejslibnější testovatelné nápady pro FTMO:**
1. **Noise-area intradenní momentum na US100/NQ (případně US500/ES)** podle původního Zarattini, Aziz & Barbon (2024), ne Maróyovy optimalizované verze. Je to intradenní (bez rizika přes noc a víkend), na indexech dostupných na FTMO, má jasná pravidla a v této podobě jsme to netestovali. Riziko: příbuzné testy S10/S11 po nákladech selhaly a NQ efekty po roce 2020 slábly (turn of month, −2σ). Nutný je OOS test po roce 2020 s náklady FTMO.
2. **Stationary bootstrap v Simulátoru prop firmy** (Dichtl et al. 2026). Nejde o strategii, ale o lepší odhad pravděpodobnosti porušení limitů 10 %/3 %. Levné, a když to vynecháme, riziko podhodnotíme.
3. **Rámec „TP dřív než SL / MAE podle režimu volatility“** (hypotéza autora) jako filtr velikosti pozice nebo vstupu k bodu 1, kvůli dennímu limitu 3 %.

**Varovné signály účtu:**
- Série „Day X of showing you the best trading strategies“ staví do titulků **nejlepší in-sample čísla** (60 %, Sharpe 3,34; 305 %; 115,9 % = nejlepší z 60 kombinací; Sharpe 5,30). Omezení (rozpad edge po 2010, propad 68 %, 1 rok testu, optimalizace, páka 4–7×) jsou jen v popisu nebo na posledním slidu.
- Zdroje ale většinou uvádí a jsou dohledatelné (Heliyon, QF, JRFM, J. Emp. Fin.). Čísla, která šlo ověřit, sedí. Účet tedy nevymýšlí, spíš vybírá to nejlepší (cherry-picking).
- Prodej kurzů jsem v této skupině neviděl, jen „Follow Kova Alpha“. Vlastní backtest autor nikde neukazuje (u hypotézy otevřeně píše, že netestoval).
- Většina strategií je na trzích, které na FTMO nejsou (akcie CSI 300, akciové páry, funding na krypto perpetuals) nebo jsou nereálné kvůli nákladům (BTC 1min).

## Skupina 4 – @kovaalpha, příspěvky 9.–20. 12. 2026

### 7717387921006808359 (2026-12-09) – Váhy podle inverzní volatility
- **Co tvrdí:** Strategie A má volatilitu 10 %, strategie B 20 %. Spočítá se 1/0,10 = 10 a 1/0,20 = 5. Po normalizaci dostane A 66,7 % kapitálu a B 33,3 %.
- Obě pak mají „váženou volatilitu“ asi 6,67 %. U více strategií rozhodují i korelace.
- **Zdroj:** Autor píše „my own work“. Jde o standardní učebnicovou metodu (naivní risk parity), žádnou studii neuvádí.
- **Známka:** — (vzdělávací, nic k ověření). Výpočet sedí. Správně upozorňuje, že bez korelací to není skutečná risk parity.
- **Pro FTMO / pro nás:** Hodí se, až budeme kombinovat víc strategií. Sama o sobě to ale strategie není. Relevance NÍZKÁ.

### 7717589728240946471 (2026-12-10) – Straddle na QQQ ukazuje očekávaný pohyb při CPI
- **Co tvrdí:** QQQ za 500 $, straddle za 7 $, takže trh čeká pohyb 1,4 %. CPI vychází ve 14:30 SEČ.
- Konsenzus: headline −0,1 % m/m a 3,7 % r/r, jádro +0,2 % m/m a 2,9 % r/r. Straddle podle něj „není předpověď“.
- **Zdroj:** Žádný. Pravidlo „cena straddlu / cena podkladu ≈ očekávaný pohyb“ je běžná aproximace z praxe. Čísla konsenzu jsem neověřoval.
- **Známka:** — (vzdělávací, nic k ověření). Aproximace je v pořádku, výsledek ale autor nezveřejnil.
- **Pro FTMO / pro nás:** Může posloužit jako filtr rizika kolem zpráv, třeba nedržet NQ přes CPI, když je očekávaný pohyb velký vůči dennímu limitu 3 %. Relevance NÍZKÁ.

### 7717718999773056295 (2026-12-10) – „Directional Change“ na GBP/NZD
- **Co tvrdí:** 78 % ziskových obchodů, výnos 29,8 %, Sharpe 4,62, max. propad 1,7 %, 1 892 obchodů na GBP/NZD v roce 2017.
- Trend je definovaný prahem 0,1 %. Nákup přijde během „overshootu“, prodej po odrazu o 0,1 % ode dna. Rozhodovací strom určuje velikost pozice. Model se každý měsíc přeučuje na 12 měsících dat a zastaví se, když propad překročí ten z tréninku.
- **Zdroj:** Studii neuvádí. Pravděpodobně jde o skupinu Adegboye, Kampouridis a Otero z Essexu („Algorithmic trading with directional changes“, AI Review 2023, https://link.springer.com/article/10.1007/s10462-022-10307-0). Čísla 4,62 ani 78 % jsem v nalezených abstraktech nenašel.
- **Známka:** D. Jde o jeden pár a jeden rok. Při pohybech 0,1 % a 1 892 obchodech by náklady (spread na GBP/NZD) zisk pravděpodobně snědly. ODHAD, netestováno.
- **Pro FTMO / pro nás:** FX na FTMO obchodovat lze, ale je to vysokofrekvenční strategie na drahém páru. Podobá se našim neúspěšným intradenním kombinacím. Relevance NÍZKÁ.

### 7718028545175358759 (2026-12-11) – Kronos, AI model trénovaný na svíčkách
- **Co tvrdí:** Model je natrénovaný na 12 mld. svíček ze 45 burz. Ze 90 dní předpovídá 10 dní dopředu a akcie řadí podle průměrné předpovězené ceny.
- Na CSI 300 drží 50 akcií, denně vymění nejvýše 5, minimální držení je 5 dní, náklady 0,15 %.
- Roční nadvýnos: Kronos Large 21,93 %, Base 19,11 %, Moment 16,55 % (Shi et al. 2025, tabulka 10). Model Base má 102,3 mil. parametrů a je zdarma.
- **Zdroj:** Shi, Fu, Chen, Zhao, Xu, Zhang, Li (2025), arXiv:2508.02739 (https://arxiv.org/abs/2508.02739). Abstrakt potvrzuje 12 mld. záznamů a 45 burz. Hodnoty z tabulky 10 v abstraktu nejsou, takže jsem je neověřil.
- **Známka:** C. Zdroj existuje a popis sedí. Backtest ale dělali sami autoři modelu, jen na čínských akciích a jen long, výsledek je nadvýnos vůči indexu.
- **Pro FTMO / pro nás:** Křížový výběr akcií z CSI 300 na FTMO nepřeneseme. Mohli bychom zkusit Kronos jako předpověď volatility nebo směru na NQ/ES, ale to by byl nový projekt. Relevance NÍZKÁ až STŘEDNÍ.

### 7718395452261027105 (2026-12-12) – Vzor ze tří gapů (2× částečný gap dolů, pak gap nahoru)
- **Co tvrdí:** Vstup na otevření třetího dne, výstup na jeho zavření. „Částečný gap dolů“ znamená otevření pod včerejším zavřením, ale nad včerejším minimem.
- Ziskové dny: Nasdaq 100 66 %, S&P 500 64 %, Russell 2000 67 %. Samotný „pozitivní plný gap“ dává 60 %.
- U Nasdaqu: zisk +1,60 % proti ztrátě −1,02 %, průměr 0,71 %, medián akcie 60 % a 0,21 %, vše před náklady.
- **Zdroj:** Aiche, Cohen, Griskin (2024), *Computational Economics* 63(2), 877–891, DOI 10.1007/s10614-023-10363-w (https://ideas.repec.org/a/kap/compec/v63y2024i2d10.1007_s10614-023-10363-w.html). Abstrakt potvrzuje 10 let denních dat a tři indexy a říká, že po pozitivních gapech cena dál roste. Čísla z tabulek 1 a 3 jsem neviděl.
- **Známka:** C. Zdroj sedí, ale výsledky jsou bez nákladů a průměr (0,71 %) je výrazně vyšší než medián (0,21 %), takže ho táhne pár akcií.
- **Pro FTMO / pro nás:** Jde o jednotlivé akcie a na FTMO jsou jen velké US akcie jako CFD s pákou 1:1. Varianta na indexu NQ je příbuzná našemu neúspěšnému S10 (gapy). Relevance NÍZKÁ až STŘEDNÍ, levný rychlý test na NQ/ES denních datech.

### 7718745662539435303 (2026-12-13) – Entropie toku obchodů předpovídá velikost pohybu
- **Co tvrdí:** 38,5 mil. obchodů SPY za 36 dní, Markovův model s 15 stavy, entropie měřená každou sekundu.
- V nejnižších 5 % entropie je průměrný absolutní pohyb za 5 minut 15,3 bp, jinak 5,29 bp, tedy 2,89× víc. Směr signál nepředpovídá.
- **Zdroj:** Mainak Singha (2025), arXiv:2512.15720 (https://arxiv.org/abs/2512.15720). Abstrakt potvrzuje 38,5 mil. obchodů, 36 dní, 15 stavů, faktor 2,89 (t = 12,41) a směrovou přesnost 45 % (náhoda). Čísla v bp v abstraktu nejsou.
- **Známka:** B (faktor 2,89 sedí). Jde ale o preprint bez recenze a jen 36 dní dat.
- **Pro FTMO / pro nás:** Potřebuje tickové data SPY a na FTMO samo o sobě nevydělá. Nanejvýš jako filtr volatility. Relevance NÍZKÁ.

### 7718865395691621671 (2026-12-13) – Párové obchodování s testy reziduí (Tchaj-wan)
- **Co tvrdí:** Intradenní páry z tchajwanských akcií, tick data 2015–2018. Kointegrace a rovnováha se odhadují z prvních 150 minut seance, vstup při odchylce 1,5σ, výstup při návratu nebo na konci dne.
- Filtr Jarque-Bera a portmanteau v roce 2016 zvýšil úspěšnost z 85,78 % na 91,52 % a snížil počet obchodů z 36 666 na 3 514.
- **Zdroj:** „Ti et al. (2024), Computational Economics, tabulka 4“. Našel jsem pravděpodobnou shodu: „Improving Cointegration-Based Pairs Trading Strategy with Asymptotic Analyses and Convergence Rate Filters“, *Comp. Econ.* 64(5) 2024 (https://ideas.repec.org/a/kap/compec/v64y2024i5d10.1007_s10614-023-10539-4.html). Data 2015–2018 i intradenní charakter sedí, testy JB a portmanteau a čísla jsem neověřil.
- **Známka:** D. Úspěšnost bez velikosti zisku a nákladů toho moc neříká, a jde o jediný rok.
- **Pro FTMO / pro nás:** Tchajwanské akcie na FTMO nejsou. Myšlenku „vyřadit páry se špatnými rezidui“ si můžeme vzít jen jako kontrolu kvality. Relevance ŽÁDNÁ až NÍZKÁ.

### 7719191993137548583 (2026-12-14) – Volatilita ze skoků vs. spojitá volatilita
- **Co tvrdí:** Realizovaná variance (RV) se dá rozdělit na spojitou část a skoky. Skoková variace = max(RV − BV, 0), kde BV je bipower variation. Podíl skoků = skoková variace / RV.
- Volatilita ze skoků je méně trvalá a jejich oddělení zlepšuje předpovědi na nových datech. Příklad: trh s 10 % a trh s 80 % podílem skoků.
- **Zdroj:** Studii neuvádí. Jde o známou literaturu: Barndorff-Nielsen a Shephard (2004, bipower variation) a Andersen, Bollerslev, Diebold (2007, model HAR-RV-CJ, kde skoky skutečně mají malou předpovědní sílu).
- **Známka:** — (vzdělávací). Obsah je správný a odpovídá literatuře.
- **Pro FTMO / pro nás:** Užitečné pro předpověď volatility a velikost pozic na NQ/ES, třeba pro řízení denního limitu 3 %. Relevance STŘEDNÍ jako nástroj, ne jako zdroj výnosu.

### 7719867019264298279 (2026-12-16) – Křížová reverze overnight gapů indexových futures
- **Co tvrdí:** Každé ráno se porovnají overnight výnosy indexových futures (Nasdaq, S&P 500, Dow, S&P 400, Russell). Relativní poražené se koupí, relativní vítězové shortují, vše se zavře na konci seance.
- Sharpe 5,52 za 15 let při obchodu přesně na open/close. Při obchodu za VWAP jen 1,67.
- Denní výnos 0,097 % při nízké a 0,377 % při vysoké disperzi („Liu et al. 2025, tabulka A.4“).
- **Zdroj:** Dvěma vyhledáváními jsem práci „Liu et al. 2025“ nenašel. Podobný jev pro mezinárodní futures popisuje Della Corte et al. (2015), ten jsem ale neověřoval.
- **Známka:** D. Pád Sharpe z 5,52 na 1,67 při realistické ceně ukazuje, že většina výnosu je v nerealizovatelné exekuci. U Sharpe 1,67 nevíme, jestli je po nákladech.
- **Pro FTMO / pro nás:** Na FTMO jsou indexové CFD (US100, US500, US30, US2000) i futures ES/NQ, takže to obchodovat lze, a je to tržně neutrální. Je to nejzajímavější kandidát skupiny. Přesto je třeba testovat za realistickou cenu (5–15 min po otevření) s náklady. Souvisí s naším S10 (gapy), ale je to jiná, relativní logika. Relevance STŘEDNÍ až VYSOKÁ.

### 7719992550815173927 (2026-12-16) – Kde leží stop-lossy na FX (kulatá čísla)
- **Co tvrdí:** Výzkumnice NY Fed měla k dispozici 9 667 klientských příkazů velké FX banky. Na cenách končících 00 bylo téměř 9× víc příkazů.
- Na 1,1000 se take-profity prodejů plní téměř 4× častěji než stop-lossy nákupů. Stop-lossy nákupů leží 14,4 % těsně nad 00 a 7,4 % těsně pod 00.
- Z toho vyvozuje, že se cena na kulatém čísle odráží, a když ho prorazí, zrychlí.
- **Zdroj:** Carol Osler: NY Fed Staff Report 125 (2001), *Journal of Finance* 2003 („Currency Orders and Exchange Rate Dynamics“) a SR 150 („Stop-Loss Orders and Price Cascades“) (https://www.newyorkfed.org/medialibrary/media/research/staff_reports/sr150.pdf). Data jsou „almost 9,700“ příkazů z let 1999–2000. Shlukování TP na kulatých číslech a SL těsně za nimi sedí. Konkrétní procenta jsem neověřil.
- **Známka:** B. Kvalitní a citovaná práce. Data jsou ale z let 1999–2000 a Osler sama píše, že kauzalitu nelze dokázat.
- **Pro FTMO / pro nás:** EURUSD na FTMO je. Pravidlo „první dotek kulatého čísla = odraz“ by šlo otestovat na 5min datech zdarma. Pozor na staré údaje a na spread. Relevance STŘEDNÍ.

### 7720249890361707815 (2026-12-17) – Drift před rozhodnutím Fedu (pre-FOMC)
- **Co tvrdí:** 80 % ročních zisků S&P 500 přišlo za 8 dní, a to v 24 hodinách před FOMC (1994–2011).
- Přes 131 zasedání průměrně +0,49 % v okně, jindy méně než 0,01 %. Sharpe 1,14 při 8 obchodech ročně.
- Postup: koupit SPY ve 14:00 den předem a prodat ve 13:45 v den rozhodnutí.
- **Zdroj:** Lucca a Moench (2015), „The Pre-FOMC Announcement Drift“, *Journal of Finance* 70(1) (NY Fed Staff Report 512). Čísla 49 bp, 1994–2011 i „přes 80 % prémie“ odpovídají abstraktu.
- **Známka:** B. Post ale zamlčuje, že po zveřejnění (2011–2015) efekt výrazně zeslábl. Tomu se věnuje navazující literatura, například Kurov et al. (2021) „The disappearing pre-FOMC announcement drift“. Tu jsem v tomto kroku neověřoval.
- **Pro FTMO / pro nás:** Obchodovatelné přes US500 CFD nebo ES a jen 8 obchodů ročně, takže nízké náklady. Výnos 0,49 % na obchod je ale na cíl 10 % málo a efekt nejspíš zmizel. Rychlý test na datech 2015–2025 by stál za to. Relevance STŘEDNÍ.

### 7720722568713358631 (2026-12-18) – Momentum podle 52týdenního maxima (George & Hwang)
- **Co tvrdí:** Cena se vydělí 12měsíčním maximem. Kupuje se 30 % akcií nejblíže maximu, shortuje 30 % nejdál od něj, držení 6 měsíců.
- V USA 1963–2001: nakoupené +1,51 % měsíčně, shortované +1,06 % měsíčně, rozdíl 0,45 % měsíčně před náklady.
- **Zdroj:** George a Hwang (2004), „The 52-Week High and Momentum Investing“, *Journal of Finance* 59(5). Výsledek 0,45 % měsíčně pro 6měsíční držení odpovídá tomu, co je o práci obecně známo. Dílčí čísla jsem v tomto kroku neověřoval.
- **Známka:** B (známá a replikovaná studie). Post poctivě uvádí, že jde o výnos před náklady.
- **Pro FTMO / pro nás:** Long-short tisíců akcií s 6měsíčním držením nejde s FTMO 1:1 a malým výběrem akcií udělat. Výnos 0,45 % měsíčně na challenge nestačí. Relevance NÍZKÁ.

### 7720996455384632615 (2026-12-19) – Connorsova strategie RSI(4) na S&P 500
- **Co tvrdí:** Podmínky: SPY nad 200denním průměrem a RSI(4) pod 25 = nákup. Pod 20 se přikoupí, nad 55 se prodá vše. Obchod trvá asi 5 dní.
- Výsledky: 1993–2008 75 z 85 výher, 2009–2017 60 z 62 výher, průměr 1,32 % na obchod.
- **Zdroj:** Larry Connors, „RSI 25 Strategy“ (kniha Connors a Alvarez, *High Probability ETF Trading*, 2009). Pravidla potvrzuje například https://academy.edgerater.com/?p=13083. Čísla 75/85 a 60/62 jsem nenašel. Connors Research uvádí „přes 90 %“, což je marketingové tvrzení prodejce.
- **Známka:** C. Pravidla jsou z originálu, čísla nejsou ověřitelná a zdroj prodává kurzy. Vysoká úspěšnost s přikupováním skrývá riziko velké ztráty (např. 2008/2020), drawdown post neuvádí.
- **Pro FTMO / pro nás:** Na US500 nebo ES obchodovatelné, swing účet držení přes noc povoluje. Je to příbuzné našemu rychlému testu „−2σ reverze na NQ“, který po roce 2020 přestal fungovat. Nejspíš to dopadne podobně, ale test je levný. Relevance STŘEDNÍ.

### 7721369143970237729 (2026-12-20) – ORB na „stocks in play“ (Zarattini, Barbon, Aziz)
- **Co tvrdí:** Výsledky 2016–2023: výnos 1 637 %, Sharpe 2,81, max. propad 12 %. Stejná pravidla na všech akciích daly 29 %, S&P 500 198 %.
- Pravidla: proražení high/low první 5min svíčky, stop ve vzdálenosti 10 % průměrného denního rozpětí, výstup v 16:00. Obchoduje se jen 20 akcií s nejvyšším relativním objemem za prvních 5 minut.
- Při 30× vyšším objemu než obvykle +0,38 R na obchod. Úspěšnost 48,4 %.
- **Zdroj:** Zarattini, Barbon, Aziz (2024), „A Profitable Day Trading Strategy For The U.S. Equity Market“, Swiss Finance Institute RP 24-98 (https://ideas.repec.org/p/chf/rpseri/rp2498.html). Potvrzeno: „přes 1 600 %“ čistě, Sharpe 2,81, S&P 198 %, 2016–2023, výběr top 20 stocks in play. Přesné číslo 1 637 % v abstraktu není.
- **Známka:** B. Výsledek je čistý po nákladech (dle abstraktu). Páka a velikost pozic v práci ale nejsou zanedbatelné.
- **Pro FTMO / pro nás:** Na FTMO to prakticky nejde. Stocks in play jsou hlavně menší akcie, které tam nejsou, a s pákou 1:1 se denní % výsledek nezopakuje. ORB na NQ jsme už testovali (S10, čistě nula). Relevance NÍZKÁ.

## Shrnutí skupiny

**Nejslibnější testovatelné nápady pro FTMO:**
1. **Křížová overnight reverze indexů** (post 7719867019264298279). Obchoduje US100/US500/US30/US2000 nebo ES/NQ/YM/RTY proti sobě, je tržně neutrální a disperzní filtr dává smysl. Zdroj (Liu et al. 2025) jsem ale nenašel. Testovat jen za realistickou cenu (ne přesný open) a s náklady. Pád Sharpe z 5,52 na 1,67 za VWAP je varování. Liší se od našeho S10, protože jde o relativní, ne absolutní gap.
2. **Pre-FOMC drift** (Lucca a Moench 2015). Jen 8 obchodů ročně, obchodovatelné přes US500 nebo ES, zdroj kvalitní. Hlavní otázka je, jestli efekt přežil po roce 2015. Stačí rychlý test na datech 2015–2025 s náklady.
3. **Connors RSI(4) a odraz od kulatých čísel na EURUSD (Osler).** Obojí je levné na test na denních nebo 5min datech. U RSI(4) čekám podobný osud jako u naší −2σ reverze na NQ (po roce 2020 pryč). U kulatých čísel jsou data z let 1999–2000 stará.

**Varovné signály u účtu:** Série „Day X of showing you the best trading strategies“ vybírá hlavně nejlepší čísla z papírů: Sharpe 4,62 a 5,52, úspěšnost 91,52 %, 60/62. Často jsou to výsledky před náklady nebo s nerealistickou exekucí, nebo jen z jednoho roku či trhu. U některých postů chybí název studie nebo autoři (Directional Change, Liu 2025, Ti et al.), takže je nejde rychle ověřit. Když už zdroj uvádí, většinou existuje a hlavní čísla sedí (Kronos, Singha, Aiche et al., Osler, Lucca a Moench, George a Hwang, Zarattini et al.). Prodej kurzů jsem v této skupině přímo neviděl, ale formát „Want to test it yourself?“ láká na sledování. Drawdowny a náklady post zmiňuje jen výjimečně (pozitivně: George a Hwang „before trading costs“, Aiche „before trading costs“).

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/Velikost pozice|Velikost pozice]] · [[Mapa/Pojmy/Propad účtu|Propad účtu]] · [[Mapa/Pojmy/Permutační test|Permutační test]]
- **Zmiňuje ji:** [[knihovna/neoverene/REGISTR|Registr neověřených zdrojů]]
<!-- /souvisi -->
