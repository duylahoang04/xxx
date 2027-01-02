# Rok 2026: intradenní strategie a mikrostruktura indexů (výzkum pro S14f a US100 CFD)

Datum: 22. 12. 2026. Autor: quant researcher (agent A). Zdroje jen zdarma (arXiv API, OpenAlex, Zenodo, WebSearch). SSRN stránky vrací 403 (Cloudflare) – neobcházel jsem; u SSRN studií proto znám jen název a autora (viz „hloubka“).

## 1) Závěr pro Duye (5 vět)

1. Rok 2026 přinesl hlavně **negativní a auditní studie**: téměř všechny nezávislé testy „Opening Range Breakout“ (ORB) a podobných intradenních pravidel po nákladech nevycházejí kladně (Klinger: 188 355 variant na 29 trzích, průměrná varianta ztrácí na všech; Elangovan: z 67 retailových strategií neprošla žádná).
2. Jediná, která „přežívá“, je úzký ORB na Nasdaq-100 – a ta má po přesném provedení **polovinu zisku** oproti běžnému backtestu (+0,07 R místo +0,15 R na obchod), protože minutové/5min svíčky nepoznají, co se dotklo dřív (stop-vstup vs. stop-ztráta). To je nejdůležitější poznatek pro S14f: máme ji **otestovat na 1minutových datech FTMO US100 a hlásit obě pořadí**.
3. Studie „Beat the Market“ (Zarattini) jsem v roce 2026 nenašel replikovanou na našem stylu čitelně: existují nezávislé replikace (SSRN Delgado, Chuk, Paz – názvy ano, text 403), ale přečetl jsem jen Elangovana, který testuje **jinou** Zarattiho strategii (akcie „in play“) a ukazuje, že zisk **zhltne spread** (edge +0,08 % vs. náklady 0,30 %).
4. Druhou nezávislou strategii s jiným zdrojem peněz jsem v tématu intradenní/0DTE **nenašel**; 0DTE gamma a „pinning“ studie vycházejí nejednoznačně a nejsou obchodovatelné na CFD. Poctivě: toto téma druhou strategii nedodá.
5. Užitečné jsou 3 věci: (a) přísnější měření provedení S14f, (b) předpověď **rozsahu** (ne směru) rána z asijské/londýnské seance jako filtr/velikost pozice (Sodikov a kol., R² 0,36), (c) horní mez pravděpodobnosti projití challenge ≈ 1/3 u strategie bez driftu (Chadeffaud) – realistické očekávání.

## 2) Tabulka studií (seřazeno podle užitečnosti pro nás)

Hloubka: CELÉ = přečten celý text (PDF); ABSTRAKT = jen abstrakt (OpenAlex/Zenodo/arXiv); NÁZEV = jen název (SSRN 403).

| # | Studie / odkaz | Měsíc 2026 | Co zjistili (čísla) | Hloubka | Zdroj peněz („kdo je na druhé straně“) | Pro nás |
|---|---|---|---|---|---|---|
| 1 | Klinger: *Opening-Range Breakouts Across 29 Markets: OOS Evidence and the Same-Bar Ambiguity Bias* – https://doi.org/10.5281/zenodo.25252521 (Zenodo, ne recenzováno, autor provozuje charting platformu) | 12 | 188 355 variant, 29 CFD trhů (5min + spread brokera ×1,5, Capital.com/MT5). Průměrná varianta OOS (2025–26) ztrácí na všech 28 trzích (−0,03 R DAX … −0,44 R platina). Jediný částečný přeživší: Nasdaq-100 úzký box + stop-vstup: +0,149 R (t 4,66, 1 772 obchodů, 14 let kladných) na 5min barech 2011–2024; po přehrání na 1min v MT5 **jen +0,071 R**, 3 z 14 let záporné. 18 % dnů (311/1 720) mělo opačné znaménko; bar-level +0,33 R vs. realita −0,05 R. S&P 500: žádné pravidlo neprošlo (−0,10 R). Dow: „objev“ t 7,8 byl artefakt přeskakování dnů. | CELÉ | Neřeší (ORB = „chyba lidí“/nucený účastník stopů?) – autor to netvrdí; ODHAD: slábne. | **Klíčové.** Náš S14f je příbuzný („pásmo šumu“). Ověřit na 1min FTMO datech obě pořadí (stop dřív/později) a 1,5× spread. Potvrzuje, že S&P/Dow nefunguje (shodně s naším ES/Dow neúspěchem). |
| 2 | Elangovan: *The ORB on Stocks in Play: The Edge Is Real, the Profits Are Not* – https://doi.org/10.5281/zenodo.25454711 | 12 | Replikace Zarattini-Barbon-Aziz 2024 (SSRN 4729284). Před náklady +0,083 % (2016–23) a +0,094 % (2024–26) na obchod, kladné všech 11 let, t 6,6 / 3,6; při jen provizi reprodukuje +2 670 %, Sharpe 1,86 (paper 2,81). Se spreadem z kotací: −0,200 % / −0,235 %, každý rok záporný. Limit příkazy: edge zmizí (−0,016 %), plní se hlavně neúspěšné průrazy. Pořadí cen v minutě: „vždy výhra“ +4 161 % vs. „vždy ztráta“ −100 %. | CELÉ | Edge je malý reálný (momentum po neobvyklém objemu = pomalá reakce/nucený tok), ale protistrana = tvůrce trhu, který inkasuje spread. | Jiná strategie než S14f (akcie, ne index), ale **stejná lekce o spreadu a pořadí v minutě**. Index CFD má spread ~1,5 b. na ~20 000 b. = ~0,75 bp, tedy řádově lepší než akcie (27 bp) – proto indexový S14f jde, akciový ne. |
| 3 | Elangovan: *Predictable but Not Tradeable* – https://doi.org/10.5281/zenodo.25451119 | 12 | 67 pre-registrovaných testů retailových strategií na akciích/futures/opcích 2016–2026: 55 bez vzorce ani před náklady, 7 vzorec smazaný náklady, 1 přežila (nešla v malém účtu), 4 málo obchodů. Velikost pohybu jde předpovědět, směr většinou ne. | ABSTRAKT | – | Podporuje: nehledat další „směrové“ intradenní pravidlo; hledat spíš předpověď **velikosti** pohybu. |
| 4 | Sodikov, Loose, van Heeswijk: *Intraday spillovers across global sessions … forecasts of US equity index futures ranges*, Finance Research Open 2026, https://doi.org/10.1016/j.finr.2026.100192 | 10 | NQ 30min 2009–2025 (4 021 dnů), test 2022–25. Předpověď rozsahu rána NY (9:30–11:00) z asijské/londýnské seance + gap: MSE −14,6 % vs. HAR (Clark-West p 0,002), OOS R² 0,245 → 0,356. Rozsah rána 17 b. (2009) → 213 b. (2025). Střed nočního gapu dosažen do 11:00 v 70,26 % dnů (klesá s velikostí gapu). Londýnský rozsah = nejlepší prediktor. Lineární ≈ stromy ≈ LSTM. | ABSTRAKT | Ne strategie – předpověď volatility (riziko). | **Použitelné**: filtr dnů / velikost pozice S14f podle očekávaného rozsahu (vola-targeting). Jednoduché, lineární, málo parametrů. Směr neslibuje. |
| 5 | Chadeffaud: *Passing a Two-Phase Capital Evaluation as a First-Passage Problem* – https://doi.org/10.5281/zenodo.25088621 | 12 | Challenge 10 % + 5 %, max −10 %, denní −5 %: u strategie bez driftu je horní mez pravděpodobnosti projití 1/3 (0,305 s interní rezervou) při jakékoli velikosti pozice. CFD Nasdaq-100 hodinové svíčky ze serveru brokera 12/2017–7/2026, spread v bodech: long-only nad 200denním průměrem + vola-targeting + AIMD: funded 0,658 oken (95 % interval 0,453–0,849), bust 0,094, medián 193 dnů; vyžaduje Sharpe ≥ 0,76 (0,32–1,31). Sharpe samo o sobě „řadí špatně“ (přidání noční vol. složky zvedlo Sharpe 1,40 a snížilo P(funded) z 0,41 na 0,23). | ČÁSTEČNĚ (abstrakt + metoda, ne všechny tabulky) | Zde je zdroj = driftu indexu (odměna za riziko akcií), ne alfa. Pozor: bull sample 2018–2026. | **Měřítko**: P(projití) odhadujte přímo (first-passage), ne Sharpe; pozor na riziko bustu. Není to přesně FTMO (denní limit 5 %, my −3 %). |
| 6 | Burnett, Stones: *Headline Evaluation Fees vs. Simulated Expected Cost to First Payout* – https://doi.org/10.5281/zenodo.25295629 | 12 | 163 prop firem, 100 000 drah: při +0,15 R/obchod střední náklad do výplaty 1,83× poplatek; statický drawdown 1,22×, denní trailing 2,68×, intradenní trailing 3,19×. | ABSTRAKT | – | Potvrzuje, že statický drawdown (FTMO) je nejlevnější. Okrajové. |
| 7 | Rocha Varejao: *Does price return to a frozen anchored-VWAP after a stretch? ES futures 2010–8/2026* – https://doi.org/10.5281/zenodo.23679031 | 10 | 144 buněk; návrat k VWAP častější než náhodně: +4,4 / +4,9 p.b. (2010–17), +1,7 / +1,1 (held-out 2018–21), +1,3 / +0,8 (2022–8/2026). Efekt 2,4–6,2× větší dříve; v 2022–26 žádná z 82 podmínek nepřežila family-wise korekci. | ABSTRAKT | Chyba lidí (reverze k VWAP), slábne – přesně dle McLean-Pontiff. | **Zamítnout jako druhou strategii.** Je to pravdivá, ale zaniklá reverze. Dobré pro lepší pochopení VWAP stopu S14f. |
| 8 | Elms: *Does Options Open Interest Pin the Underlying? Five Tests on 2,294 Days* – https://doi.org/10.5281/zenodo.19540115 | 4 | 1,6 mil. záznamů SPY opcí + ES 1min 2016–2025: žádné „pinning“; jediný významný výsledek: dny s nejvyšším ATM open interest mají o 16 % širší denní rozsah (p<0,001) – ve shodě s gamma amplifikací (Barbon & Buraschi 2021), ne s pinningem. | ABSTRAKT | Dealeři v short gamma zesilují pohyb (nucený účastník). | Dává smysl: **dny s vysokým OI/short gamma = větší rozsah → pásmo šumu je pak širší.** Data OI zdarma nemáme (placené/OPRA) → ODHAD, že použít nelze zatím. |
| 9 | Noguer i Alonso: *Zero-Day Options on a Strike Grid: Gamma Concentration and Return Variance* – https://doi.org/10.5281/zenodo.25248964 | 12 | SPXW, 80 seancí: koncentrace gamma vzrostla ve 39 z 41 párů dat; vztah ke kvadrátům čtvrthodinových výnosů; 12 137/24 598 trojic lag-2 shoda (≈ 49 %, tj. náhoda); dealerské pozice a kauzální dopad **neidentifikovány**. | ABSTRAKT | Dealerská gamma – autoři sami říkají, že neprokázali. | Nepoužitelné pro obchod; jen kontext. 80 dnů = malý vzorek. |
| 10 | Febo: *Sixteen Years of Nasdaq Futures Against Chance* – https://doi.org/10.5281/zenodo.23224047 | 10 | NQ, 62 mil. ticků: model nepřekonává apriorní pravděpodobnost 1/(1+rr); hrubé EV −0,017 R (interval s nulou), po nákladech −0,093 R; zjištěn artefakt: časem ukončené obchody označené jako plná ztráta zkreslují o 0,13 R; z 9 intradenních setupů (53 testů, FDR) **žádný objev**; „přenocování“ zmizí po odečtení driftu indexu. | ABSTRAKT | – | Důležité: **drift-adjusted null** – naše S14f je intradenní, ale ověřit, že není jen long-bias na rostoucím indexu (rozdělit long/short). |
| 11 | Flores Rangel: *Empirical Audit of Intraday Signals and 0DTE Options on SPY* – https://doi.org/10.5281/zenodo.25365798 | 12 | Pre-registrace SHA-256, zapečetěný OOS: trend-retracement 496 sezení: hrubě +0,006 R, OOS záporné; 0DTE „zisk“ +13 až +20 % prémie je iluze konvexity (podhodnocená IV); při násobiteli ~1,45 −3,5 % na obchod; ES, SPY close auction, 6E/6J: nic nepřežilo. | ABSTRAKT | – | Potvrzuje: 0DTE opce nejsou cesta (a stejně je na CFD nemáme). |
| 12 | Syed: *The 10:00 Range Retest (NAS100 CFD)* – https://doi.org/10.5281/zenodo.24435864 a *Tested Combo v2* – https://doi.org/10.5281/zenodo.24501219 | 11 | Mechanicky 230 sezení 2026: −0,03 R (interval −0,23…+0,17), 158 obchodů; ruční obchody +6,3 R (11 obchodů) = nesrovnatelné (úsudek). Combo v2 (ORB s trendem + „noise band“ Zarattiho): +0,23 R po nákladech, 83 obchodů, interval −0,03…+0,49; **noise-band setup „na nule“**, na S&P záporné. | ABSTRAKT | – | Nezávislé potvrzení: noise-band na NAS100 v 2026 ≈ 0; **pozor, náš S14f 2026 na zamčeném roce** – porovnat. Malý vzorek, autor vlastní indikátor. |
| 13 | Iwanaga: *Prior day S&P 500 returns → intraday returns of Nikkei 225 futures*, Finance Research Open, https://doi.org/10.1016/j.finr.2026.100108 | 2 | Vyšší včerejší výnos S&P → nižší výnos v prvních 30 min Nikkei a vyšší 30 min před koncem; mechanismus netestován. | ABSTRAKT | Autor: rozdílná frekvence rebalancingu. | Slabé; Nikkei CFD S14f už neprošlo. |
| 14 | Goyal, Jegadeesh, Wu: *Price Impact in Closing Auctions, Opening Auctions…*, JFQA, https://doi.org/10.1017/s0022109026102592 | 3 | Dopad je nižší v závěrečné aukci než v kontinuálním obchodování (kromě microcapů); otevírací aukce nelikvidní; anomálie 17–41 bp/rok, bez microcapů 9–21 bp v aukcích. | ABSTRAKT | – | Pro CFD nepoužitelné (nemáme přístup do aukce), jen potvrzuje, že otevření je drahé. |

Zarattini, Aziz, Barbon (2024, „Beat the Market“, SFI 24-97, SSRN 4824172): SPY 2007–early 2024 +1 985 % čistě, 19,6 %/rok, Sharpe 1,33 (zdroj: souhrn z https://www.sfi.ch/de/publications/n-24-97-beat-the-market-an-effective-intraday-momentum-strategy-for-s-p500-etf-spy přes WebSearch; není to z roku 2026). Poznámka: náš OOS Sharpe 1,33 se shoduje s jejich číslem; příčina je shoda, ne kontrola.

## 3) Testovatelní kandidáti (1–3)

**K1 – Audit provedení S14f na 1minutových datech US100 CFD (priorita 1).**
- Cíl: zjistit, kolik z S14f edge je artefakt „stop i vstup ve stejné svíčce“ (Klinger +0,149 → +0,071 R; Elangovan +4 161 % vs. −100 %).
- Pravidla: žádná nová strategie. Přehrát S14f na 1min (ideálně tick) US100 z FTMO/MT5 serveru; zapsat výsledek pro 3 pořadí: nejhorší, nejlepší a z ticků. Spread = skutečná historie ×1,5 a ×2.
- Data: 1min US100 + spread z MT5 demo terminálu (zdarma); histdata.com 1min Nasdaq-100 2011–2024 (zdarma, Klinger).
- Ověřit: kolik obchodů má nejednoznačnou minutu, jak se mění Sharpe a FTMO simulace; rozdělit long/short vs. drift indexu (Febo).

**K2 – Předpověď rozsahu rána (volatility) jako velikost pozice/filtr S14f (priorita 2).**
- Pravidla (≤3 parametry, ODHAD jak implementovat podle Sodikov a kol.): očekávaný rozsah rána = lineární regrese z (rozsah Asie, rozsah Londýna, |gap|), vše známé před 9:30 NY; velikost pozice nepřímo úměrná předpovědi (vola-targeting), nebo nevstupovat v nejvyšších ~10 % předpovědí.
- Data: 30min US100 (už máme), Asijská/Londýnská seance z CFD 24h dat.
- Test: OOS (např. 2022–2026 pevně), srovnání Sharpe, max. propad a FTMO P(projití) vs. S14f beze změny; započítat jako +1–3 parametry do N pro deflated Sharpe.

**K3 – Měření P(projití) first-passage místo Sharpe (priorita 3, nástroj, ne strategie).**
- Převzít Chadeffaudovu metodu: přehrát S14f po všech startovních dnech s pravidly FTMO (denní −3 % interní, −10 %, +10 %/+6 %), hlásit funded/bust/timeout a interval block-bootstrap. Horní mez ≈ 1/3 při nulovém driftu = realistická laťka.
- Data: máme.

Druhou nezávislou strategii (korelace ≈ 0) z tohoto tématu **nenavrhuji** – nic neprošlo.

## 4) Zahozené (s důvodem)

- 2605.04004 (MNQ falsification) – už máme.
- 2605.11423 (VVG klasifikátor MNQ) – 40 dnů, 8 směrových konfigurací žádná neprošla (T 1,46).
- 2605.17724 (LSTM vs GB na MNQ) – přesnost 50,0–50,9 %, p 0,135 / 0,515 → nic.
- 2610.35887 (ICT AMD model NQ) – žádná směrová informace nad trend režimem; signál 44 % dnů.
- 2611.12141 (foundation modely na NQ/ES) – 0/160 buněk poráží no-change.
- 2604.26063 (VP-MACD na indexech) – laditelný indikátor, nízká důvěra, bez nákladů uvedených v abstraktu.
- 2610.31141 (institucionální obchodníci, Sharpe 16–63) – hypotetické sledování toků, nedostupné nám.
- 2608.00858 (měření HFT) – bez obchodního pravidla.
- 2603.07600, Deep hedging 0DTE (JFS), 2609.33470 LiveOption – ocenění/hedging opcí, ne naše CFD.
- Frl 110340 (Bitcoin opce expirace/gamma) – krypto, jiný trh.
- Frl 110474 (LETF a SPX opce, Goel) – pozice dealerů v opcích, bez obchodního pravidla pro index.
- Zenodo „E8/Phi-resonant ORB“ série, FHAT notes, „Gamma Flip“, „Hidden Force“, „Death of Fundamental Analysis“ – bez dat/ověření, marketingové.
- 23912605 (ORB na akciích S&P 2024–25) – 191 obchodů, −7,7 %; užitečné jen jako varování (chyby v cenách), akcie.
- 23223430 (order blocks na ETF) – 1 z 12 instrumentů kladný; SPY vs. VOO rozpor = nepřenositelné.
- 23256715 (VWAP + ML na BTC) – 8 z 25 konfigurací kladných, krypto.
- 22367090 (intradenní režimy FX), 24512826 (SPY „tripwire“ HMM) – jednoduchá pravidla vola vyhrávají nad HMM (v souladu s naším HMM filtrem, který neprošel); kontext, ne strategie.
- 22261313 (Anderson, intradenní ARMA futures) – deteriorace po 2012, equity indexy lepší; ale kontraktově laděné modely = nestabilní, mnoho parametrů.
- 21789477 („Gaps always fill myth“) – abstrakt bez čísel, odkaz na komerční web.
- 21754442 (Elangovan, hindsight-selection, SGX) – metodika (pozor na výběr „nejextrémnější odchylky dne“), jiný trh; užitečné jako kontrolní seznam.
- JRFM 19010046 (překrývající se výnosy nafukují TSM) – kontrola metodiky denního trendu, ne intradenní.
- FRL 111219 (LLM-kód → tiché implementační zkreslení), NAJEF 102707 (overnight → první půlhodina; bez abstraktu), JBEF 101220 – nečteno / bez abstraktu.
- SSRN (jen název, 403): „Beat the Market Revisited“ (Delgado, 7323419), „Noise-band Intraday Momentum in NQ“ (Chuk, 7609644), „ORB Does Not Survive Trading Costs: 225 cells“ (7428398), „Does ORB work in NQ? Pre-registered“ (Yau, 7785739), „Opening gap and intraday breakouts NQ“ (Marx, 7740185), „Out-of-sample SPY intraday momentum“ (Paz, 7290621), „Costs First: 179 rules“ (7773300), „Session Microstructure and the Momentum Mirage“ (7435081), „Opening-Range Reversal in Dow futures … 0DTE hedging pressure“ (7124578), „Expected Intraday Range and VIX, NQ“ (7154758), „Gamma Signal Is Not a Trade“ (7782238), „Intraday Gamma-Variance Channel“ (7202999), „Prop-Firm Challenges: barrier model“ (7445798), „Payoff of hedged prop accounts with static drawdown“ (7579458). Tyto jsou **nepřečtené**; z názvů vyplývá stejný trend (náklady zabíjejí ORB). Kdo je přístupný (Duy přes prohlížeč / SSRN PDF), stojí za přečtení hlavně 7323419, 7609644, 7740185, 7785739.
- Zbytek (≈100 titulů: elektřina, aukce, krypto, Indie/Brazílie/Korea, astronomie atd.) – mimo téma.

## 5) Otevřené otázky

1. Co přesně děláme v S14f při dotyku vstupu i stopu ve stejné minutě? Máme 1min a tickova data US100 z FTMO serveru, nebo jen svíčky vyšší periody?
2. Je S14f výsledek (OOS 1,33; 37 % ztrátových měsíců) citlivý na „dobré“ pořadí v rámci svíčky? (K1 odpoví.)
3. Jak vypadá S14f na 2026 vs. Syed (noise-band ≈ break-even na NAS100 2026 – malý vzorek, autor vlastní indikátor)? Zamčený rok už test 12/2025–11/2026 dělal – porovnat s tímto číslem.
4. Dají se zdarma získat open interest/gamma data pro US100/QQQ? Elms a Barbon-Buraschi naznačují zesílení pohybů, ale bez dat nelze.
5. Nenalezeno: nezávislá strategie s jiným zdrojem peněz v intradenním tématu 2026. Ve které z ostatních výzkumných složek (nucené toky, volatilita/události, FX/komodity) je nejblíž? Doporučuji hledat tam, ne v intradenních pravidlech.

Poznámka k metodě: hledal jsem po měsících přes OpenAlex (publication_year:2026) a arXiv API (sortBy=submittedDate), dotazy: intraday momentum, noise area, opening range, 0DTE, dealer gamma, VWAP, closing/opening auction, overnight vs intraday, last half-hour, leveraged ETF rebalancing, prop firm challenge, index CFD spread/impact, VIX1D, time-of-day. Přes 150 titulů prohlédnuto, ~60 relevantních posouzeno, 14 do tabulky. Zdroje: arXiv API https://export.arxiv.org/api/query, OpenAlex https://api.openalex.org/works, Zenodo https://zenodo.org/api/records.

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/S14f|S14f]]
- **Témata:** [[Mapa/Pojmy/Gamma a dealeři|Gamma a dealeři]] · [[Mapa/Pojmy/Opce|Opce]] · [[Mapa/Pojmy/Průraz|Průraz]]
<!-- /souvisi -->
