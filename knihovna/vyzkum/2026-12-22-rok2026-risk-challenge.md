# Rok 2026: řízení rizika a velikost pozice pro FTMO 2-Step Swing (100k)

Datum: 2026-12-22 · Autor: quant researcher (agent D) · Téma: bariérový problém „+10 % dřív než −10 %", Kelly s limitem propadu, vol targeting, denní stop, statistiky prop firem a retailu, náklady CFD, disciplína.
Metoda: arXiv API (60 výsledků na dotaz, ~45 dotazů), OpenAlex (2026, ~25 dotazů), Crossref (abstrakty SSRN, protože SSRN web vrací 403 – neobcházeno), Zenodo (otevřené PDF). Prohlédnuto cca 130 titulů/abstraktů, z toho 60+ vážně posouzeno (viz část 4). Studie z vašeho seznamu „už máme" jsem vynechal.
Značky: [Z PAMĚTI] = nevyčteno ze zdroje; ODHAD = moje vlastní výpočet/úvaha. Měsíc u SSRN = OpenAlex u nich uvádí jen „2026-01-01" (zástupné datum), skutečný měsíc nevím; poznal jsem ho jen podle dat uvnitř abstraktu (např. data do listopadu 2026).

---

## 1) Závěr pro Duye (5 vět)

1. Nejdůležitější nález roku: **bez jakékoli výhody (drift 0) je strop šance projít 2-Step 1/3, a žádná velikost pozice ani stop ho nezvýší** (10/(10+10) = 0,50 v 1. fázi, 5/(5+10) = 0,67 ve 2. fázi, dohromady 0,33). Každé procento nad tím musí přijít z reálné výhody, ne z chytrého sázení (Chadeffaud, prosinec 2026, studie je přímo o FTMO-like pravidlech na Nasdaq CFD).
2. Velikost pozice mění jen **kompromis rychlost vs. propadnutí**: bez časového limitu je menší pozice vždy lepší (šance → 1, ale trvá to roky); s limitem „do roka" je optimum kolem denní volatility účtu ~1 % a víc už jen přidává propadnutí. Můj výpočet (ODHAD): při Sharpe 1,0 a ~1 %/den vychází ~63 % pro „obě fáze do roka", při Sharpe 0,8 ~57 % — takže váš odhad 55–61 % je realistický, ale závisí hlavně na tom, jestli skutečné Sharpe S14f je 0,8–1,0, ne 1,33.
3. **Varování k S14f:** nezávislá replikace původní strategie (Delgado, SSRN, data do srpna 2026) ji přesně reprodukuje (Sharpe 1,317), ale **od září 2025 do srpna 2026 má Sharpe −0,46 (−8,1 %)**; jiný autor (Chuk) na NQ 2020–7/2026 našel Sharpe 1,14, ale jen in-sample a 1 bod skluzu na stopech sebere 22 % výnosu. Počítejte s rozpadem, ne s 1,33.
4. Největší páky na zvýšení šance jsou: (a) **druhá nezávislá strategie** (dvě strategie se Sharpe 1,0 a 0,7 a korelací 0 dají ~1,22; ODHAD aritmetika), (b) **přesný soudce** na minutových datech s krajními cenami uvnitř svíčky a serverovým dnem FTMO (u Chadeffauda mění jen volba „zavírací vs. extrémní cena" výsledek z 0,41 na 0,82), (c) **opakování pokusů** (1−(1−p)^N) a vědomé nepospíchání, protože FTMO 2-Step nemá časový limit [Z PAMĚTI/ověřit na ftmo.com].
5. Retail realita: 70–75 % účtů u EU/UK CFD brokerů prodělává (medián 73,5 %), prop challenge projde 6–20 % lidí a ~70 % neúspěchů je z limitů ztráty; u nás tedy rozhoduje disciplína v pravidlech (denní −3 % vlastní limit pod FTMO −5 %, pevné pravidlo velikosti, žádné ruční zásahy – experiment s AI radami ukázal víc obchodování a horší výsledky).

---

## 2) Tabulka studií (seřazeno podle užitečnosti pro projekt)

Hloubka čtení: **CELÁ** = přečteno většinu PDF; **ČÁSTI** = PDF, klíčové sekce/tabulky; **ABSTRAKT** = jen abstrakt (SSRN webu nepřístupný, abstrakt z Crossref/OpenAlex).
Kvalita: většina jsou preprinty/nezávislí autoři, ne recenzované články – uvedeno u každé.

| # | Studie (odkaz) | Měsíc 2026 | Co zjistili + čísla | Hloubka | Zdroj peněz (kdo je na druhé straně) | Pro nás |
|---|---|---|---|---|---|---|
| 1 | Chadeffaud: *Passing a Two-Phase Capital Evaluation as a First-Passage Problem* – https://doi.org/10.5281/zenodo.25088621 (PDF https://zenodo.org/api/records/25088622/files/paper-MaheChadeffaud.pdf/content) | 12 | Pravidla jako FTMO 2-Step (10 % + 5 %, floor −10 %, denně −5 %), Nasdaq-100 CFD z bar serveru FTMO-like evaluátoru, H1 svíčky, 283 startů 1/2021–7/2026 (jen 5,77 nezávislých oken). Strop bez driftu 0,305 (interní rezerva 9 %) / 1/3 (oficiální) pro jakoukoli velikost. Finální politika (long nad 200DMA + vol target 1,6 %/den + AIMD škrcení + režimové brzdy) = projde 0,658 (95 % interval 0,453–0,849), propadne 0,094, medián 193 kal. dnů. **Vše laděno na stejném oknu = in-sample.** Bez driftu tato politika 0,269 (null). Roční Sharpe potřebný pro 0,658: ≥0,76 (0,32–1,31). Škrcení „po 2 ztrátách" nepředpovídá ztráty (pravděp. ztráty po 1/2/3 ztrátových dnech 0,425/0,455/0,440 vs 0,448); ~25 sizing schémat (optimal-f, Grossman-Zhou, CUBIC…) nepřekonalo jednoduchou politiku; ML (149 trhů) bez použitelného kandidáta. Kontrola monitoringu: stejná politika na zavíracích cenách 0,41 → na extrémech uvnitř svíčky 0,82 (tj. levné backtesty lžou). Ztráta 2022: dobré; „falešné starty" (2010, 11, 15, 18) → propadnutí 0,478. | CELÁ (teorie, politika, výsledky, kontroly soudce) | Odměna za riziko: dlouhá akciová prémie (drift indexu 2018–26 17 %/rok při vol 23,5 %; poměr 0,72). Protistrana = kdo drží/ prodává index levněji než riziko; nepredikuje nic. | **Klíčová.** Dává strop, vzorec pro velikost (θ = 2μ/(λσ²)), metodiku soudce (extrémy, serverový den, financování přes rollover, nuly) a důkaz, že pozice sizing nepřidává šanci nad strop. Pozor: daný „denní limit" je 5 % FTMO, ne naše −3 %. |
| 2 | Hall: *Gate Design and Stage-Dependent Incentives in Retail Prop-Trading Evaluations* – arXiv 2609.14859 / SSRN 7453580 (https://arxiv.org/abs/2609.14859) | 9 | Pass rate se dá vyrobit sizingem i při nulové dovednosti: 0,36–0,47 (EOD trailing) vs. měřených 0,168 (Topstep 2025, účty). Skutečná dovednost a agresivní sizing zvedají šanci skoro stejně (q=0,05 při pevné velikosti: 0,101→0,394; optimalizovaná velikost při q=0: 0,434). Trailing „ratchet" bere 14–17 p.b. Publikované míry: FX 2-step ~6–10 %, futures 10–20 %; Swiset (~10 000 lidí): 1-step 20,3 % vs 2-step 11,8 %; ~7 % kupujících dostane výplatu; příčiny neúspěchu: ~70 % limity ztráty (50 % max DD, 20 % denní), čas jen málo. Pozn.: futures model, trailing – FTMO swing má **statický** floor (příznivější). Pracovní verze v23, jediný autor. | ČÁSTI (abstrakt, tab. 2–8, 20, §9) | Provozovatel prop firmy: marže = rozdíl mezi vnímanou a skutečnou šancí; nucení účastníci neexistují, platí poplatky. | Realistické základní míry (6–12 %) pro naši „55–61 %" – ta platí **jen s reálnou výhodou**, ne nulovou; potvrzuje, že sizing ≠ skill. |
| 3 | Delgado: *"Beat the Market" Revisited – nezávislá replikace* – SSRN 7323419, https://doi.org/10.2139/ssrn.7323419 | cca 8–9 (data do 14. 8. 2026) | Replikace Zarattini-Aziz-Barbon na SPY, 2,6 M minutových záznamů 2000–8/2026: původních 1 989 %/Sharpe 1,317 reprodukováno (po úpravě VWAP typické ceny a VWAP potvrzení vstupu – shodné s autorským kódem); 2024: 31,8 % vs 32,2 %. **Po publikaci:** 5/2024–8/2025 Sharpe 1,06 (19,3 %); **2.9.2025–14.8.2026 Sharpe −0,46 (−8,1 %)**; pooled 5/2024–8/2026 Sharpe 0,35. Prohledání filtrů: PBO 38,5–40,9 %; finální zmrazená verze Sharpe 1,27, MDD −14,8 %. | ABSTRAKT | Chyba lidí / reakce na šum (podle původní studie) → **slábne po zveřejnění** (McLean-Pontiff −58 %). Zde první data: poslední rok slabý. | **Přímo S14f.** Dokazuje reprodukovatelnost, ale i pokles; nutný monitor rozpadu. Pozor: toto je SPY, ne NQ CFD. |
| 4 | Chuk: *Noise-band Intraday Momentum in Nasdaq-100 Futures* – SSRN 7609644, https://doi.org/10.2139/ssrn.7609644 | cca 7 (data do 7/2026) | NQ (1 micro kontrakt), 1min data 2020–7/2026: +10,26 USD/den po nákladech (95 % interval +3,27 až +17,25), denní Sharpe 1,14, kladný ve všech 7 letech (dva jen těsně). 1 bod skluzu na stop-fillech = −22 % hrany; 95. percentil MDD 3 406 USD (4 081 při zpoždění + skluzu). Jedna ze 2 přeživších ze 144 předregistrovaných testů; vše in-sample; živě neobchodováno. | ABSTRAKT | Stejný zdroj jako S14f (chyba lidí v reakci na šum/likviditu). | Nezávislá NQ replikace s realistickým exekučním rozpadem; náš CFD spread ~1,5 b je v řádu skluzu, který tam ubírá 22 %. |
| 5 | Radev: *What Survives at a Retail Broker? Four Published Anomalies Re-tested on CFD Data* – SSRN 7772040, https://doi.org/10.2139/ssrn.7772040 | cca 11–12 (data do 26.11.2026) | 19 CFD jednoho evropského brokera 2012–11/2026; TSMOM, krátký reversal, turn-of-month, market intraday momentum; walk-forward, fixed-risk na 10 000 USD, deflace Sharpe pro 846 variant. Jen krátký reversal zůstává kladný po všech nákladech a je statisticky nerozlišitelný od nuly; **financování (swap) největší nákladová složka u denních strategií; spread + slippage dělají intraday momentum nerentabilním.** | ABSTRAKT | Rozdíl mezi „prémií" a náklady retailového CFD – zisk jde brokerovi (spread, swap). | Potvrzuje, že náklady na CFD zabíjejí; ověřit, zda naše S14f používá spread FTMO (nejméně 1,5 b US100) a swap 0 (intradenní). |
| 6 | Lim: *The Price of a Funded Account: An Actuarial Analysis of Prop Firm Challenges* – SSRN 7178078, https://doi.org/10.2139/ssrn.7178078 | 1+ (nejisté) | Standardní 2-step challenge jako první průchod: bez výhody projde 0,50 v „bezfrikčním" modelu, ale 0,30 v základní smlouvě (časový limit); hodnota smlouvy se koncentruje na „sizing ridge" kolem 2 % denní volatility; při populaci s náklady 7,5 % kupujících dosáhne funded. | ABSTRAKT | Firma: marže 56 % (model). | Sedí s Chadeffaudem (0,33) a 3. odstavcem závěru. |
| 7 | Solano Paul: *Passing the prop-firm challenge: rules, calibrated return processes…* – https://doi.org/10.5281/zenodo.23537728 (kód+data ZIP, recenze probíhá) | 10–11 | 17 produktů u 12 firem (pravidla čtena 13.10–17.11.2026), GARCH/FHS/block-bootstrap, intradenní monitoring: **nulová dovednost projde s mediánem 20,4 %** (rozsah 2,0–33,2 %, 409 nastavení); průchod má poměr věrohodnosti jen ~2–3,4 pro obchodníka s 56 % úspěšností vs. nula; cíl:ztráta, deadline a trailing floor řídí neúspěch. | ABSTRAKT | Firma. | Dobrý zdroj pravidel/dat (CSV s odkazy) – rule dataset včetně FTMO. |
| 8 | Burnett & Stones: *Headline Evaluation Fees vs Simulated Expected Cost to First Payout* – https://doi.org/10.5281/zenodo.25295629 (PDF https://zenodo.org/api/records/25295630/files/paper1-prop-firm-expected-cost.pdf/content) | 12 | 163 firem, 148 cen; MC 100 000 cest/kontrakt; pozitivní obchodník (+0,15R) → medián nákladů do první výplaty 1,83× poplatek; **statický floor 1,22×, EOD-trailing 2,68×, intradenní trailing 3,19×.** | ABSTRAKT | Firma. | FTMO swing = statický floor → nejlevnější typ pro nás. |
| 9 | Burnett & Stones: *Eight Years of Mandatory Retail CFD Loss Disclosures* – SSRN 7784578, https://doi.org/10.2139/ssrn.7784578 | 10–12 | 31 UK brokerů (10/2026): medián podílu ztrátových účtů 73,46 % (průměr 70,4 %, rozsah 51–84 %); 404 čtvrtletních pozorování, žádné pod 55 %; 2018→2026 pokles 79,4→69,5 %, stabilní v pásmu 70–75 %. | ABSTRAKT | Broker (spread, swap) a lepší retail obchodníci; ti slabí ztrácejí. | Základní míra pro „kolik retailu prodělává"; ne pro náš systematický případ. |
| 10 | Memarian & Torkfar: *Structural Disadvantage of Active and Leveraged Retail Trading* – SSRN 7738183 / SocArXiv, https://doi.org/10.2139/ssrn.7738183 | 11 | Meta-analýza 5 populací (11,6 M účtů, 98 % SEBI): 88,7 % čistých ztrátářů (CI 68–97 %); roční CFD kohorty 74,5 %; 53 UK/EU CFD brokerů: medián 74,0 % ztrát za 12 měsíců; ruin-barrier 90 % → i +10 %/rok hrubé hrany dává 10leté pravděpodobnosti ztráty 88,65 až >99,99 %. | ABSTRAKT | Retail jako celek platí náklady. | Pozadí. Nepřenosné na validovaný systém, jen odpověď na „kolik prodělává". |
| 11 | Serfaty: *Costs First – 179 Publicly Circulated Short-Horizon Trading Rules* – SSRN 7773300, https://doi.org/10.2139/ssrn.7773300 | 11–12 | 706 testů pravidel bez ladění parametrů (indexy, komodity, měny, krypto; do 11/2026): jen 34 % kladných po nákladech (70 % před náklady na indexech/komoditách), medián t = −0,62, 4 testy projdou, 2 po Bonferroni a ty se zhroutí na jiných datech (Nasdaq pravidla selžou na Dow nebo na 1999–2011). | ABSTRAKT | Většina pravidel nemá žádného „plátce". | Potvrzuje náš „zahozeno": ORB, denní trend atd. |
| 12 | Shulga: *Monitoring Risk in Strategy Evaluation* – SSRN 7709561, https://doi.org/10.2139/ssrn.7709561 | 1+ (nejisté) | Syntetický experiment: přesná šance dotyku fixního limitu za 6 měsíců 31,1 % vs terminální ztráta 10,8 %; denní kontrola 28,0 % (chybí 2,87 p.b.); s denním resetem limitu mezera 19,5 p.b.; s momentově shodnými skoky 99,3 % pro společné porušení. Autor uvádí pomoc OpenAI Codex. | ABSTRAKT | – | Podporuje „nehodnotit na zavíracích cenách". |
| 13 | Matilla Serrano: *The Rules Are the Model* (SSRN 7479818) + *Skill or Variance?* (SSRN 7473404) | 1+ (nejisté) | Stejné cesty P&L, různá pravidla: průchod 28,6 % (ideál) → 23,5 % (statický + konzistence) → 17,2 % (EOD trailing) → 5,0 % (intradenní trailing); denní limit 1 000 USD má největší efekt na průchod; 91,4 % průchodů pochází od lidí s nekladným driftem (populace 5 % dobrých); vysoká variance zvedá průchod negativního driftu na 33,8 % (vs 11,7 % při nižší). | ABSTRAKT | Firma. | Dává orientační váhu pravidel (daily limit, trailing). |
| 14 | Sukhov (SSRN 6942459 *Bayesian Grossman-Zhou*, SSRN 6542019 *Dynamic De-Risking under Drawdown Constraints*); Silverman (SSRN 7412798 *Survival, Not Growth*); Chen & kol. arXiv 2609.23272 *On Control of Drawdown* | 1+ až 9 | Teorie: omezení Kelly propadem → pozice úměrná „polštáři" (equity − floor); u neznámého driftu „dvojí opatrnost" (Bayes GZ: +11 p.b. přežití při 1 roce dat vs plug-in Kelly); maximalizace pouhého přežití degeneruje (držet hotovost), proto nutno užitkové kritérium; exponent sizingu určuje přežití, ne růst. | ABSTRAKT | – | Teoretická podpora pro „zmenšit pozici blízko floor"; ale Chadeffaud ověřil ~25 takových schémat na reálných datech: žádné nepřekonalo jednoduchou konst. vol-target. |
| 15 | Akula: *Volatility Targeting Is Risk Management, Not Alpha* – https://doi.org/10.5281/zenodo.23271926 | 10 | 31 ETF 2008–8/2026, po nákladech a financování: změna Sharpe +0,01 (medián 0); žádný signifikantní (q ≥ 0,77); vol −16 %, nadměrná špičatost 10,3 → 1,9; zisky jen 2008–13 (+0,14), záporné 2014–19 a 2020–26; u zlata/stříbra/komodit hůř (pomalé medvědí trhy při nízké volatilitě). | ABSTRAKT | Žádný – čistý risk-management. | Použít vol target na tvar rizika (ocas), ne jako výnos; u zlata pozor. |

Doplňkově (nižší priorita): Bermin & Holm, *Annals of Finance* 2026-09, https://doi.org/10.1007/s10436-026-00491-2 (Kelly = jediné portfolio s invariantním relativním drawdown-indexem); arXiv 2608.00127 (Drawdown risk beyond Brownian motion, červenec: tabulka očekávaných hloubek a délky propadu podle Sharpe, ČÁSTI; **pro Sharpe 1 a 3 roky 90. percentil max. drawdownu ≈ 1,16× roční volatility, nejdelší zotavení ~1,9 roku v jednotkách rozložení (tabulka 1)** – použít jako lookup kolik nás bude propad bolet); arXiv 2607.20093 (Retail Trader's Ruin: z 6 populárních retail pravidel 0 podpořeno, 4 vyvráceno; survival není limitující při 2× leverage); arXiv 2612.25213 (RCT N=331: AI rady → méně abstinence z 15,1 % na 2,2 %, horší výsledky); NBER w35345 (EEG day traderů: vyšší zapojení před obchodem = slabší disposition effect; pro nás nepoužitelné).

---

## 3) Testovatelní kandidáti (1–3)

### K1. Pravidlo velikosti pozice pro S14f „pod stropem": konstantní cílová volatilita účtu + jedno pravidlo u floor
- **Pravidla (3 volné parametry):** (1) cíl denní volatility účtu σ* ∈ {0,6; 0,8; 1,0 %} (pevně zvolit PŘED testem jednu hodnotu podle tabulky níže); (2) zmenšit σ* na 60 % když equity ≤ −7 % (Chadeffaud: 1,6 → 1,0 %); (3) vlastní denní stop −3 % (nižší než FTMO −5 %).
- **Zdroj peněz:** neplatí se za sizing; odměna přichází z S14f (chyba lidí v šumu). Sizing jen mění tvar rizika.
- **Co potřebujeme:** minutová/H1 data US100 CFD včetně spreadu **z FTMO serveru** (nebo nejblíže), serverový čas dne a rollover, extrémy uvnitř svíčky; S14f denní P&L v bps na kontrakt; náš spread 1,5 b a financování. Soudce: start každých 5 dnů 2021–2026, kontrola na zavíracích vs. extrémních cenách, nulové testy (náhodný směr, náhodný kalendář), zpožděné vstupy o 1 svíčku.
- **Můj výpočet (ODHAD, i.i.d. Student t(4), denní stop −3 %, obě fáze dohromady do 252 dní, bez nákladů nad Sharpe):** šance „funded" (propadnutí):

| Sharpe → | σ 0,4 % | σ 0,6 % | σ 0,8 % | σ 1,0 % | σ 1,2 % |
|---|---|---|---|---|---|
| 0,5 | 5 % (4) | 20 % (15) | 36 % (28) | 46 % (38) | 51 % (42) |
| 0,8 | 8 % (2) | 30 % (11) | 47 % (21) | 57 % (29) | 61 % (34) |
| 1,0 | 11 % (1) | 36 % (8) | 54 % (16) | 63 % (24) | 67 % (28) |
| 1,33 | 18 % (1) | 49 % (4) | 67 % (11) | 74 % (17) | 75 % (21) |

  Bez časového limitu (Brownianský vzorec, obě fáze, Sharpe 1,0): 97 % při σ 0,3 %, 87 % při 0,5 %, 77 % při 0,7 %, 66 % při 1,0 %. Tj. **čas je největší páka** – ale musíte unést dobu čekání (Chadeffaud: medián 479 dnů pro 1. fázi při ¼ expozice proti 40 dnům).
- **Přesně to otestovat:** zda S14f při σ* 0,8–1,0 % splní ≥55 % „funded" a ≤15 % propadu na minutových datech mimo ladění; bootstrap po blocích (interval bude široký, ±0,2).
- **Rizika:** autokorelace/clusters ztrát, gap přes noc (S14f je intradenní – pak ne), rollover; Delgado: slábnutí po 9/2025.

### K2. Monitor rozpadu S14f (předregistrovaný „stop-loss pro strategii")
- **Pravidlo:** předem zapsané prahy pro odpojení nebo snížení rizika na 50 %, např. rolling 120denní Sharpe < 0 → snížit; < −0,5 → zastavit; obnova po 60 dnech Sharpe > 0,5 (parametry ODHAD, nutno ladit jen na starých datech a testovat na období od 9/2025). Důvod: Delgado (−0,46 za 11 měsíců po 1,06) i McLean-Pontiff.
- **Zdroj peněz:** ochrana před tím, že „chyba lidí" zanikne po zveřejnění.
- **Data:** denní P&L S14f 2020–2026 (naše backtesty + paper trading), případně SPY/QQQ minutová data pro kontrolu.
- **Otestovat:** zda by monitor byl zachránil 2018/2022-podobná slabá období, a míra falešného poplachu (po 2+ letech dobrého běhu).

### K3. Druhá, strukturálně nezávislá noha pro snížení rizika challenge (ne trend a ne ORB)
- Z našeho průzkumu rizika vyplývá **cíl, ne strategie**: potřebujeme zdroj peněz s korelací ≈ 0 k S14f (intradenní flat). Z nalezených 2026 věcí je nejblíže **krátký reversal na CFD indexech** (Radev: jediný přeživší, ale statisticky nerozlišitelný od nuly) a **variance risk premium** (arXiv 2608.24786 – opce na SPX 0DTE, Sharpe 4,3–5,8 na jednom roce mimo čas, na CFD nelze; FTMO nenabízí opce; zahodit). Proto K3 = **ověřit, zda slučování dvou nekorelovaných noh zvedne šanci** nad 55–61 % (výpočet: Sharpe sqrt(1²+0,7²)=1,22 při korelaci 0 → tabulka řádek 1,0–1,33 při stejné σ → +8 až +10 p.b., ODHAD) – před tím, než dále investujeme do hledání druhé strategie; potřebujeme jen denní P&L S14f a kandidáta na druhou nohu.
- **Data:** US100 H1/M1, DAX, US500; náklady spread z FTMO.

---

## 4) Zahozené (60+ posouzeno; důvod jednou větou)

Nízká relevance / nedostatečné:
- arXiv 2610.12396 Mixup Barcodes – topologie, žádný sizing/riziko prop.
- arXiv 2608.01494 Conformal Kelly – sázky/predikční trhy, ne CFD.
- arXiv 2604.11577, 2604.17577, 2604.24723 (Kelly pro vícenásobné výsledky) – čistá teorie sázek, jiná struktura.
- arXiv 2607.11888, 2607.04178 – market making/DeFi.
- arXiv 2610.22522 Agentic AI in Automated Markets – AI agenti, ne risk.
- arXiv 2603.01298 Single-Asset Adaptive Leveraged Vol Control – index construction, jen simulace.
- arXiv 2610.03280 – limit vol-target indexů, matematika bez dat.
- arXiv 2610.19239 With Leverage, the Gambler is Not Ruined – 1 000× při L=10 ~50 % (pozor: bez nákladů a limitů, idealizované; poučné jen jako intuice).
- arXiv 2609.14205 CAST, 2610.01325 PPO-HRAP, 2604.09060 Taming the Black Swan, 2610.30557, 2611.19903 – RL/ML „drawdown control" bez náklady/CFD, nad 4 parametry.
- arXiv 2609.35359 (pairs trading PEP-KO) – akcie, selhání OOS.
- arXiv 2608.27734, 2611.14539, 2610.07701, 2608.23808, 2606.00071, 2603.19551 – hodnocení LLM/overfittingu, užitečné pro metodiku, ne pro risk.
- arXiv 2604.27150 (SL/TP pro krypto roj, 900 obchodů, randomizovaný split) – nesouvisí s CFD, výsledek „těsnější stop" nelze přenést.
- arXiv 2607.23068 (NN volatility drag), 2608.04305, 2610.03128 – RL/NN, nevalidní.
- arXiv 2611.27988 (copy-trading blow-ups) – krypto, 69 % propadů bez varování; jen pozadí.
- arXiv 2609.34510, 2609.05663 – krypto/LLM boti, ne CFD.
- arXiv 2610.35887 (ICT AMD na NQ) – čekání na přečtení abstraktu OpenAlex bez abstraktu; nejde ověřit, zahozeno.
- arXiv 2607.19497 (Sepp, trend following) – přehled; naše denní trend neprošlo.
- arXiv 2609.07946 (Boyd: stock/bond/gold) – bez abstraktu, long-only ETF.
- arXiv 2610.36491 (Simple portfolios) – ETF bez páky, ne CFD.
- arXiv 2610.26324 (rule-following AI agents) – krypto, 4 agenti, 2 627 pozic; pozitivní jen pro „stop drží", ne pro člověka.
- Zenodo 22913867 (FTMO 1-Step risk ladder, QuantPropTrader) – vendorská simulace; 94,5 % při 0,75 % rizika vs 32 % při 1 % (3 obchody/den, 1-Step 3 % denní limit) – neověřitelné, ale směrově sedí.
- Zenodo 22066502 (Dynamic take-profit, FTMO backtest) – FX, bez OOS.
- Zenodo 21187189 (Surviving the Fee Wall) – účty <5 000 USD, krypto/akcie.
- Zenodo 20640119 (No-Action Survival Kelly), 21282498 (Survival Inequality), 24090254 – maržový/ruin rámec bez CFD dat.
- SSRN 7184138 (Phantom Generosity; abstrakt nedostupný), 6814738 (Economics of Prop Challenge Models), 7260819 (closed form valuation), 7577238 (40 firem pravidla), 7130338 (Expected Salary of Trader) – abstrakt hotov, užitečné jako pozadí; 7260819: pass pravděpodobnost se liší o 62 % mezi produkty se stejným cílem/DD, ale nic nového pro náš sizing.
- SSRN 7585278, 7600220, 7102020 (vol targeting variace) – nepřístupný abstrakt.
- SSRN 7782122 (Kelly vs drawdown portfolia, Smirnov), 7542498 (snížení expozice v propadech SPY: Sharpe nezlepšeno), 7353078 – jen akcie/ETF, in-sample.
- Journal: Critical Finance Review 2026-06 *Improving volatility-managed portfolios in real time* (Xu) – 197 faktorů akcií, ne CFD index; Financial Markets & Portfolio Management 2026-07 (simplicity beats optimization, 1/N) – podporuje jednoduchost, ale pro faktory; Knowledge-Based Systems 2026-06 (Kelly/VIX put-writing) – opce.
- Preprints.org 202602.1641 (psychologie výsledkově zaměřeného obchodování, review, vyvolá „revenge trading") – kvalitativní; Frontiers in Behavioral Economics 2026-08 (133 studentů, emoce → styl, ne výnos) – simulace studentů; J. Adv. Tech. Res. 2026-12 (9 z 10 retailů ztrácí v Indii, 91 % ztrát FY25–26, náklady +26–28 %) – popisné, jen sekundární data SEBI.
- NBER w35345 (EEG day traders) – neurovědy, nepřenositelné.
- Zenodo promo/kupónové „studie" (FundingPips, Blue Guardian, …) – reklamní spam, ignorováno.

Vynecháno proto, že už je máme: 2605.04004, 2608.03703, 2612.02302, 2612.02999, 2612.03609, 2612.04972, 2612.05866, 2612.08778, 2612.11507, 2612.12087, 2612.13072, 2602.03874, 2611.41189, 2608.21888, 2611.03985, MDPI Commodities 5(4)26.

---

## 5) Otevřené otázky

1. **Pravidla FTMO 2-Step:** zadání uvádí cíl 2. fáze +6 %; Chadeffaud a moje paměť [Z PAMĚTI] mají 5 % (cíl 10 % / 5 %, max ztráta 10 %, denní 5 %, bez časového limitu). Ověřit na oficiálním FAQ FTMO s datem – pro výpočet ceilingu je to 0,67 (5 %) vs 0,625 (6 %).
2. Je naše „vlastní −3 % denně" jen vnitřní pojistka (pak skoro nesnižuje šanci), nebo ho FTMO nastavuje? U FTMO je oficiální limit −5 % [Z PAMĚTI/ověřit]; pod Chadeffaudovým zdrojem jsme počítali s interní rezervou 4 % (D 9 %).
3. **Jaké je skutečné Sharpe S14f v letech 2025–2026 (po 9/2025)?** Delgado ukazuje −0,46 u SPY; potřebujeme to samé na NQ CFD s naším VWAP stopem a spreadem 1,5 b.
4. Jak se mění náš odhad 55–61 %, když Sharpe klesne na 0,5–0,8 a cena skluzu +1 bod (Chuk: −22 % hrany)? Můj hrubý rozsah ~46–57 % při σ=1 %/den (tabulka); je třeba simulace s reálnými denními výnosy S14f (block bootstrap), ne i.i.d.
5. Na čem opravdu stojí rozdíl mezi „funded za rok" a „funded vůbec" – chceme ověřit, zda FTMO 2-Step opravdu nemá časový limit a minimální počet obchodních dnů, a spočítat expected time při σ 0,5–0,7 %.
6. Většina nalezených prací jsou nerecenzované preprinty nezávislých autorů (několik zjevně s pomocí AI – Shulga to přiznává); čísla ber jako směrová, ne jako fakta, než je zopakujeme sami v našem Labu.
7. Chybí nám prakticky jakákoli rigorózní studie pro **druhý nekorelovaný zdroj peněz na CFD** z roku 2026; nejblíže je krátký reversal (Radev), který po nákladech není odlišný od nuly. Je to otázka na další výzkum (nejen sizing).

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/S14f|S14f]]
- **Témata:** [[Mapa/Pojmy/Velikost pozice|Velikost pozice]] · [[Mapa/Pojmy/Propad účtu|Propad účtu]] · [[Mapa/Pojmy/Prop firmy|Prop firmy]]
<!-- /souvisi -->
