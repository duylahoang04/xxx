# Doplněk k S14f – téma VOLATILITA (krátká gamma, expirace, VRP) – 2026-12-22

## 1. Závěr (3 věty)
1. **Prémii prodejců opcí na FTMO vydělat nejde.** Bez prodané opce není kdo by nám ji zaplatil: obchodování samotného podkladu má nulové očekávání mínus náklady, ať je implikovaná volatilita jakkoli vysoká (důkaz v kap. 3).
2. **Plnohodnotný doplněk podle brány jsem nenašel (0 kandidátů, kteří splní všechny body).** Gamma dealerů předpovídá *velikost* pohybu, ne směr; dlouhý index podle VRP/VIX sežere swap FTMO.
3. Zbyl **jeden slabý, ale doložený efekt s nuceným účastníkem: „stan vypořádání“ kolem třetího pátku** (K1 USA, K2 Evropa). Je to jen 12 dní v roce a bez důkazu po roce 2021, takže nanejvýš levný vedlejší test, ne řešení ztrátových měsíců.

## 2. Co jsem prošel
- 58 dotazů OpenAlex (363 různých titulů), 19× WebSearch, ~40 abstraktů. SSRN a Wiley 403, neobcházeno.
- **Čteno z větší části:** Baltussen, Terstegge, Whelan, *The Derivative Payoff Bias* (9/2024, hlavní text + tab. I–III, VI, VII, X, A.4). **Jen příslušné kapitoly:** Joensuu 2010 (diplomka Aalto), Guidi 2022 (disertace Bologna/Macquarie, kap. 3), Caporale & Plastun 2021 (souhrn + tabulky obchodů), Almeida, Freire, Hizmeri 2025 (úvod, tab. 1), Golez & Jackwerth 2010 (úvod). Zbytek abstrakty (označeno „abs.“) nebo výtah z webu („web“).
- Žádný backtest, žádné výnosy z našich dat. Simulace v kap. 3 je na umělých číslech.
- Přiznání: S14b má v `vysledky/s14b_vysledky.json` průměr *svých* obchodů v den expirace (`bp_opex`). Pravidla K1/K2 na našich datech nikdo neviděl.

## 3. Jde krátkou opci „vyrobit“ obchodováním podkladu? Ne.
**Rovnice** (zajištění volatilitou σ_h, skutečná σ_R, Δ a Γ dlouhé opce):
`výplata − cena(σ_h) = ∫Δ dS + ½∫Γ S² (σ_R² − σ_h²) dt`
- Prodejce opce, který se zajišťuje, vydělá `½∫Γ S² (σ_impl² − σ_R²) dt`. To σ_impl dostal **v hotovosti od kupce opce**.
- My bez opce držíme jen −Δ, tedy −∫Δ dS. Když ceny nemají paměť, je střední hodnota **přesně 0 pro jakoukoli Δ**. Implikovaná volatilita ve výrazu vůbec není.
- Pro stálou gammu (pozice −k × pohyb od otevření) je zisk přesně `k/2·(Σr² − R²) = −k·Σ_{i<j} r_i·r_j`. „Krátká gamma v podkladu“ je tedy čistá sázka na **zápornou autokorelaci uvnitř dne**, ne na klid ani na drahé opce.

**Kontrola na umělých datech** (200 000 dní, 78 kroků, σ_impl 1,00 %, σ_R 0,85 % = ODHAD, náklad 0,55 bp tam i zpět):
| Paměť cen | hrubě | náklady | čistě | klidný den (<1σ) | velký den (>1σ) | 1% nejhorší |
|---|---|---|---|---|---|---|
| žádná | 0,04 ± 0,11 bp | 1,7 | **−1,6 bp/den** | +26 | −57 | −143 |
| slabý návrat (VR 0,90) | 3,3 | 1,7 | +1,6 | +27 | −54 | −132 |
| slabý trend (VR 1,10) | −3,1 | 1,6 | −4,7 | +26 | −60 | −154 |
| **skutečně prodaná a zajištěná opce, bez paměti** | **+12,0** | | | | | |

Co z toho plyne:
- Těch 12 bp existuje jen v opci. Replikace krásně vydělá v klidných dnech a přesně totéž vrátí ve velkých: **je to zrcadlo S14f. Přidat ji k S14f = zmenšit S14f a zaplatit náklady navíc.**
- Vyplatí se až při poměru rozptylů pod ~0,95. Vědět předem, že bude *klid*, nestačí; musíme vědět, že se cena bude *vracet* (řeší druhé vlákno).
- Navíc se prémie vydělává hlavně **přes noc**: VRP přes noc významná, ve dne často nevýznamná, USA/Evropa/Asie (Papagelis & Dotsis, J. Futures Markets 2025, abs., https://doi.org/10.1002/fut.22589). Proti tomu 0DTE opce mají 2012–3/2025 kladnou VRP i od 10:00 do zavření, ale zisk z jejich „nesprávných cen“ po roce 2022 zmizel (Almeida a kol. 2025, https://fmai.memberclicks.net/assets/docs/Derivatives2025/Almeida.pdf).
- Krypto: prodej volatility na Deribitu FTMO nenabízí. Obrat BTC kolem expirace (FRL 2026, abs., https://doi.org/10.1016/j.frl.2026.110340) neprojde přes ≥ 13 bp nákladů FTMO.

## 4. Tabulka kandidátů
| Pravidlo | Zdroj | Kdo platí | Hrubě vs. náklady FTMO | Po zveřejnění | Obch./rok | Klidné dny? | Skrytý ocas | Data | Známka |
|---|---|---|---|---|---|---|---|---|---|
| **K1 US500, 3. pátek:** long čt 22:00 → pá 15:30, pak short → 18:00 (Praha) | [Baltussen, Terstegge, Whelan 2024](https://www.aeaweb.org/conference/2025/program/paper/N7rsBN2N) (nerecenzovaný WP) | **Nucený:** tvůrci trhu dorovnávají zajištění do ranního vypořádání (záporný „charm“), na ceně jim nezáleží | futures +14,3 bp (t 3,5) a −12,9 bp (t −2,4); obě nohy **27,5 bp** (t 3,9; Sharpe 0,9, po nákladech ES 0,8) vs. ~5,3 bp vč. swapu a skluzu (ODHAD) | vzorek 2003–2021; index po 9/2011: +11,7 a −15,7 bp, tedy do 2021 neslábne. **2022+ nikdo neměřil** | 12 | nezávislé | noční mezera, σ ~105 bp na událost | ES 1m 2022–11/2026 | **C+** |
| **K2 EU50, 3. pátek:** short 12:00 → 13:00 (Praha) po konci průměrování 11:50–12:00 | [Joensuu 2010](https://aaltodoc.aalto.fi/handle/123456789/429) (diplomka, 2000–2009) | **Nucený:** indexoví arbitražéři ruší akciovou nohu do vypořádání | kvartálně medián **−26,6 bp** vs. −0,9 v běžné pátky (p < 0,1 %, obě poloviny; 40 dní). Jen měsíční: −6,2 bp, **neprůkazné**. Náklady ~3,2 bp (ODHAD) | nikdo neměřil; nejbližší je UK níže | 12 (silné 4) | nezávislé | malý, 1 hodina | potíž, viz kap. 5 | **C** |
| UK100: proti pohybu 9:30–10:15, držet do 11:00 (Londýn) | [Guidi 2022](https://amsdottorato.unibo.it/id/eprint/10349/) (2015–2020, 70 expirací) | totéž (aukce EDSP) | index: 6,4 bp kvartálně, 4,1 bp měsíčně, většinou neprůkazné; obrat v 60 / 58 % vs. 48 % běžně. Náklady ~2 bp (ODHAD) | je to období po Joensuu: efekt žije, ale u indexu je malý | 12 | nezávislé | malý | UK100 1m | D |
| Short v den „witching“ (celý den) | [Caporale & Plastun 2021](https://www.brunel.ac.uk/economics-finance-and-accounting/research/pdf/2117-Oct-GMC-Witching.pdf) (2000–2021) | neřeší | S&P 24 bp (t 2,3), Nasdaq 32 bp (t 2,7), Dow 22 bp (t 1,9), bez nákladů | – | 4 | – | – | – | D (jen podpora K1) |
| Krátká gamma v podkladu | kap. 3 | **nikdo** | 0 − 1,6 bp/den | – | 250 | ano, ale nulový součet | **ano, celý** | – | E |
| Long index, když je VRP/contango vysoké | kap. 6 | kupci pojištění | celá prémie indexu 3,6 bp/den vs. swap ~3,8 bp/den | VRP ztratila předpovědní sílu v pandemii | málo | ne | **ano** | VIX zdarma | E |
| Obchod podle gammy dealerů (GEX, 0DTE, pinning) | kap. 6 | dealeři | předpovídá rozptyl, ne směr | – | – | – | – | GEX zdarma, SPX | E pro směr |

## 5. Nejlepší: K1 + K2 jako jeden levný test (nula laděných čísel)
**Pravidla**
- Den: třetí pátek v měsíci; je-li svátek, předchozí obchodní den.
- K1 noha A: koupit US500 ve čt 22:00, prodat v pá 15:30 Prahy. Noha B: short v 15:31, zavřít v 18:00 (studie: vráceno „zhruba do poledne“ New Yorku; její tab. A.4 drží do zavření).
- K2: short EU50 ve 12:01, zavřít ve 13:00.
- Velikost: 1× účet na nohu (σ 60–80 bp = 0,6–0,8 % účtu). Havarijní stop −1 % účtu (náš, ne ze studie). Letní čas USA a Evropy hlídat zvlášť.

**Kde testovat.** Nic se nevybírá, časy určuje burza a studie. K1 jednou na **ES 1/2022–11/2026 (59 událostí)**, tedy po konci vzorku studie. K2 na EU50, jen jako potvrzení mechanismu.
- **Past v datech:** `docs/data-dax-kontrola.md` ukazuje, že HistData jsou do 2018 nejspíš z futures a právě na expirační pátky mají kolem vypořádání mezeru a umělý skok až ~0,35 % (DAX). To je víc než celý efekt. U EU50 je proto bez kontroly použitelné jen 6/2020–12/2023 (~43 událostí, 14 kvartálních).
- Placebo: stejné časy v ostatní pátky. Pokus o zabití: 2× náklady, vstup o 5 minut později, bez 5 nejlepších událostí, zvlášť kvartální a ostatní.

**Proč tomu moc nevěřit**
1. **Síla testu je mizerná:** i kdyby efekt vůbec nezeslábl, čeká se na 59 událostech t ≈ 1,6; při poklesu o 58 % (McLean & Pontiff) jen t ≈ 0,5. DSR s N ≈ 212 projít prakticky nemůže.
2. **Přínos je malý** (ODHAD z čísel studie, 1× účet): K1 ~2,7 %/rok a Sharpe 0,74 bez slábnutí, ~0,75 %/rok a 0,2 s ním. K2 přidá 0,3–1,2 %/rok (σ 45 bp je ODHAD).
3. **Směr není zákon:** v 80. letech index na expiraci klesal a pak rostl (Stoll & Whaley, podle přehledu Joensuu), v USA 1992–2003 nic, a při kladném „charm“ dealerů se znaménko otáčí (−6 až −11 bp mimo kvartální expirace). Pozice dealerů zdarma nemáme.
4. Hongkong a Švédsko (vypořádání průměrem celého dne): žádný obrat. Opce s vypořádáním na zavření a 0DTE ředí ranní expiraci.
5. Média o efektu psala v 9/2023 ([Bloomberg přes Advisor Perspectives](https://www.advisorperspectives.com/articles/2023/09/28/sandp-500-options-quirk-mints-billions-stirring-manipulation-talk)), takže mohl být od té doby vyobchodován.
6. **Nesplní bod 2 brány:** 12 dní v roce, na klid nevázané. Čtvrtek 22:00 a pátek 12:00 mimo Duyovy hodiny = automat.

## 6. Zahozené a proč
- **Pinning na S&P:** 1987–2009 jen u futures v nekvartální měsíce, u indexu ani SPY ne ([Golez & Jackwerth](https://www.uni-konstanz.de/FuF/wiwi/workingpaperseries/WP_Jackwerth-Golez-12-10.pdf)); 2016–2025 v pěti testech nic, naopak dny s velkým open interest mají o 16 % širší rozpětí (Elms 2026, abs., https://doi.org/10.2139/ssrn.6564078).
- **Kladná gamma → návrat uvnitř dne:** směr sedí (Dim, Eraker, Vilkov 2024, abs., https://doi.org/10.2139/ssrn.4692190; Adams a kol. 2024: vyšší gamma = nižší volatilita dalších 10 min, vyprchá do hodiny, [web](https://quantpedia.com/do-sp500-0dtes-options-increase-market-volatility/)). Velikost v bp po nákladech nikdo neuvádí, zisk vidí jen v rychlém zajišťování s nízkými náklady. Patří druhému vláknu.
- **Gamma z veřejných dat:** +1 σ gammy = o ~36 % nižší rozptyl další půlhodiny (Ardia & Vaudescal 2026, abs., https://doi.org/10.2139/ssrn.7202999). Rozptyl, ne směr. Hodí se nanejvýš na velikost S14f.
- **0DTE signály gammy na SPY:** předem zapsaná laťka neprošla v 2025 ani 2026 (Shabanov 2026, abs., https://doi.org/10.2139/ssrn.7782238). Brogaard a kol. tvrdí opak Adamse (0DTE volatilitu zvyšují, web) → není shoda ani na znaménku.
- **Obrat otevření Dow kvůli 0DTE** (Ladia 2026, abs., https://doi.org/10.2139/ssrn.7124578): úspěšnost 59,8 % ve 194 obchodech 2023–3/2026, ale 45 % předtím a pravidla autor tají.
- **Týden expirace (Stivers & Sun 2013):** po zveřejnění se otočil: 2020–11/2026 −0,27 % týdně vs. +0,38 % v běžných týdnech; „slabý týden po expiraci“ se otočil taky, +0,53 % ([ChartingLens](https://chartinglens.com/blog/options-expiration-week-stock-returns), web). Navíc swap za celý týden.
- **VRP / VIX struktura jako signál pro long index:** swap US500 1,81 b ≈ 2,6 bp za noc, i za víkend, tj. ~3,8 bp na obchodní den. S&P futures 2003–2021 vydělaly průměrně 3,6 bp/den, z toho 2,7 přes noc (Baltussen a kol., tab. II). **Držet long index na FTMO má tedy očekávání kolem nuly** a VRP by musela prémii aspoň zdvojnásobit. Slábnutí: VRP ztratila předpovědní sílu v pandemii (J. Forecasting 2026, abs., https://doi.org/10.1002/for.70237); přes třetinu z 29 novějších prediktorů už neplatí ani uvnitř vzorku a polovina zbytku selhává mimo něj (Goyal, Welch, Zafirov, RFS 2024, abs., https://doi.org/10.1093/rfs/hhae044; výsledek přímo pro VRP jsem nečetl). Časování podle VIX futures = tatáž prémie v přestrojení (Akula 2026, `2026-12-22-rok2026-volatilita-udalosti.md`).
- **Vanna, collar JPMorgan, autocally, covered-call ETF, expirace opcí na FX/zlato/ropu:** nenašel jsem studii s pravidlem a čísly po nákladech. VRP měn (Della Corte a kol. 2016) potřebuje placené kotace opcí.
- **Nikkei SQ, ASX 200 (také ranní vypořádání z otevíracích cen):** mechanismus stejný, studii o obratu jsem nenašel; Optiver popisuje jen jeden případ (12. 1. 2024, +1,9 %). Nikkei drahý, AUS200 netestovat bez zdroje.

## 7. Zdarma dostupná data (ověřeno 22. 12. 2026)
CBOE CSV: VIX1D od 13. 5. 2022, VIX9D od 4. 1. 2011, VIX3M od 18. 9. 2009 (`cdn.cboe.com/api/global/us_indices/daily_prices/<symbol>_History.csv`, nutné následovat přesměrování). Denní GEX: SqueezeMetrics DIX.csv (podmínky omezují soustavné stahování).

## 8. Doporučení
K1+K2 nedávat před kandidáty z ostatních témat. Pustit jen tehdy, když bude místo v N a test bude skoro zadarmo; čekat „nerozhodnuto“. **Osobní pravděpodobnost, že projde zamčeným testem: ~10 %** (že efekt v nějaké síle pořád existuje: ~45 %, obojí ODHAD).

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/Opce|Opce]] · [[Mapa/Pojmy/Gamma a dealeři|Gamma a dealeři]] · [[Mapa/Pojmy/SP500|SP500]]
- **Zmiňuje:** [[docs/data-dax-kontrola|DAX (HistData GRXEUR) – kontrola kvality, 22. 12. 2026]] · [[knihovna/vyzkum/2026-12-22-rok2026-volatilita-udalosti|Rok 2026: signály z volatility a událostí (VIX, GEX, FOMC/CPI/NFP,…]]
- **Zmiňuje ji:** [[knihovna/vyzkum/2026-12-22-doplnek-udalosti|Doplněk k S14f – téma UDÁLOSTI (Fed, makrodata, ECB, aukce,…]]
<!-- /souvisi -->
