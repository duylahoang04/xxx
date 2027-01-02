# Registr neověřených zdrojů

Postup a známky A–E: `POSTUP-OVERENI.md`. Nejnovější nahoře.

| # | Datum | Odkud | Tvrzení | Známka | Kde je rozbor |
|---|---|---|---|---|---|
| N23 | 23. 12. 2026 | TikTok @matfinaps ([video 25. 10. 2026](https://www.tiktok.com/@matfinaps/video/7700621983721000214)) | „Twin Continuation“ na NQ, průlom swingu + ranní momentum, 1 078 obchodů od 2018, +386 075 USD, úspěšnost 68,7 %, opřeno o tři studie | **B**: kopie sedí na 13 z 13 obchodů ve videu a dává podobná čísla. Chybí náklady a roky před 2018. Test **neprošel 1/5**: po nákladech FTMO Sharpe 1,58 od 2018, ale −0,26 v letech 2010–17 | `../../docs/test-n23.md` |
| N22 | 23. 12. 2026 | TikTok @tradingelder ([video 2. 11. 2026](https://www.tiktok.com/@tradingelder/video/7703661542645959966)) | „Kontext, místo, potvrzení“ na S&P a Nasdaqu, 72 % dnů v zisku, profit factor 3,7, říjen +172 000 USD | **D**: výpis od brokera v 19 prošlých videích není. Mechanická verze **neprošla 0/5**, prodělává i bez poplatků (Sharpe S&P −1,68 / −1,25, Nasdaq −0,61 / −0,54), dnů v zisku 47–50 % | `../../docs/test-n22.md` |
| N21 | 23. 12. 2026 | Instagram @thatonequant ([reel 22. 12. 2026](https://www.instagram.com/reel/DhQUxx6ho3T/)) | Průlom prvních 30 minut na NQ, vítěz ze 100 000 verzí +154 186 USD na 2023–24, na 2025–26 selhal; varování před přeučením | **A**: čísla jdou zopakovat (143 687 USD, PBO 17,5 proti 17,2 %, pořadí 24 877 proti 24 126). Strategie sama **neprošla 0/5**, v letech 2010–22 prodělávala | `../../docs/test-n21.md` |
| N20 | 23. 12. 2026 | Instagram a TikTok @astongilltrading (Aston Gill, [reel 17. 12. 2026](https://www.instagram.com/reel/DhDdOQbJO_Y/)) | „7 strategií, 608 313 USD v simulaci 2020–2026, ani jeden ztrátový rok“, postavila je AI „Vader“ | **C**: jen simulace, vybráno 7 z 22; Blackout a Havoc jdou přibližně zopakovat, Sovereign a Reaper ne; z 15 testovaných strategií neprošla žádná (`../../docs/test-n20.md`); největší strategie po zmrazení pravidel vydělává o ~70 % míň; prodává licence | tento soubor, N20 |
| N19 | 22. 12. 2026 | TikTok @williamgiskegjerde0 (14 obrázků, 22. 12. 2026) | 10 slavných signálů na BTC má pravdu 42–56 %, žádný nevydělá po poplatku; jeho AI „Theta“ 58,7–74,3 % | signály **A** (zopakováno, sedí na desetiny), AI **D** (podezření na únik dat, stejný obrázek jsme vyrobili únikem přes jiné mince) | `N19-giskegjerde-10-signalu.md` |
| N18 | 21. 12. 2026 | Instagram Nishant (@nishantaqc, reel 24. 10. 2026) | 3 projekty pro kvantové firmy: povrch volatility, režimy trhu, backtester po událostech | **B** (správné, kariérní obsah); režimy už testovány (S25, 0/4) | `../../docs/audit-nezavisly-2026-12-21.md` |
| N17 | 20. 12. 2026, znovu 23. 12. | TikTok @vantor.quant (přezdívka vantxr, celý účet: 10 příspěvků 8.–15. 12. 2026) | „VNTR algo“ NQ+zlato (2 MNQ + 10 MGC), 431 dní, +143 690 USD, Sharpe 2,34, 90 %+ zelených měsíců, „live“ na Topstepu | **C** (backtest vnitřně sedí a bot existuje, ale „LIVE“ účet je Topstep Practice; 4 025 nastavení, jeho vlastní deflated Sharpe 0,27 „NOT PROVEN“; výhoda zlata jen 2025+; Nasdaq část má od 2019 čistý Sharpe 0,84) | tento soubor, N17 podruhé |
| N16 | 20. 12. 2026 | TikTok @arc.light2 („Quantis“, foto, 12/2026) | NQ+zlato, 3 225 obchodů 2020–10/2026, 22/22 zelených měsíců, Sharpe 2,89, t 7,8 | **C** (vnitřně konzistentní, ale 2025–26 = 0,47 R/obchod vs průměr 0,136 R; roky 2020–23 jen ~7k/rok, 2021 +1k; dvě různá čísla pro 2025/2026; MC míchá obchody nezávisle) | tento soubor, N16–N17 |
| N15 | 20. 12. 2026 | Instagram Bryan Liu (reel 11. 10. 2026) | 5 datových zdrojů zdarma pro quant projekty | **B** (zdroje existují); pro nás jen FRED, ostatní makro/krypto | tento soubor, N11–N15 |
| N14 | 20. 12. 2026 | Instagram „After Hours Quant“ (Liam, reel 30. 11. 2026) | 6 typů strategií se vzorci | **B** (vzorce správné, sám píše „not backtested“); vše kromě párů a market makingu už máme otestované | tento soubor, N11–N15 |
| N13 | 20. 12. 2026 | Instagram @sorhan.hq (reel 24. 11. 2026) | quant předpovídá denní výnosy, korelace ~5 % stačí, plat 100–200 tis. USD | **B** pojem (IC), **D** plat | tento soubor, N11–N15 |
| N12 | 20. 12. 2026 | Instagram @mirkovicdev (reel 23. 10. 2026) | 4 knihovny „výzkumu hedge fondu“ | **B** (PySR, arch, MAPIE existují), 4. knihovna (Hawkes) nečitelná → ODHAD tick | tento soubor, N11–N15 |
| N11 | 20. 12. 2026 | Instagram @graduate_ml (reel 23. 10. 2026) | gradient descent a backpropagation | **B** (matematika správně), pro FTMO bez užitku | tento soubor, N11–N15 |
| N10 | 20. 12. 2026 | Instagram @jantje.algo (reel 10. 12. 2026) | 5 chyb backtestu: pohled do budoucnosti, fill přes gap, výběr podle dnešního close, stop i cíl v jedné svíčce, špatná data | **B** (věcně správně, naše testy 1–4 už ošetřují) | tento soubor, N10 |
| N9 | 20. 12. 2026 | Instagram @danielbuilds.ai (reel „Comment algo“, 4 strategie) | IBS S&P, TT DAX, kanál zlato, rozsah USD/JPY; win 46–62 %, 10 z 11 let ziskových | IBS a TT na NQ: **čísla sedí (A/B)**, ale FTMO neprojde (S15); zlato a USD/JPY **C** (S16: PF 1,00 a 1,08, ziskové roky 4/10 a 6/10, tvrzení přehnané) | `../../docs/test-s15.md`, `../../docs/test-s16.md` |
| N8 | 20. 12. 2026 | TikTok @kovaalpha, celý účet (57 příspěvků) | studie o strategiích + vzdělávací matematika | většinou **B** (zdroje sedí), titulky **C** (výběr nejlepších čísel), několik **D** | `kovaalpha-ucet.md` |
| N7 | 20. 12. 2026 | TikTok @kovaalpha („Day 13 of showing you the best trading strategies“) | 5min ORB jen na 20 „akciích ve hře“: 1 637 %, Sharpe 2,81, propad 12 %, 2016–2023 | **B** pro hlavní čísla (souhlasí s abstraktem studie), **D** pro detaily (48,4 %, 29 %, 0,38 R: plný text nedostupný), **C** pro rámec „nejlepší strategie“ | tento soubor, N7 |
| N3 | 17. 12. 2026 | TikTok „Bryan“ (video z 2. 10., „learn these concepts for quant finance“) | 28 studijních zdrojů v 7 tématech | B (zdroje existují), pro náš cíl většinou nepodstatné | tento soubor, N3 |
| N2 | 17. 12. 2026 | Gemini (text, který Duy poslal) | Claude nejde provozovat v mikrosekundách; mozek oddělit od reflexů | B (viz níže) | tento soubor, N2 |
| N1 | 17. 12. 2026 | TikTok @zscored (série o mikrostruktuře a matematice prop firem) | 16 zásad | většinou B/D: studie existují, čísla jsem znovu neověřoval | `../v7-poznatky-zscored.md` |

## N20: @astongilltrading, „7 strategií Vader bez ztrátového roku“ (23. 12. 2026)

Zdroje: [reel](https://www.instagram.com/reel/DhDdOQbJO_Y/), 17 dalších videí z [jeho TikToku](https://www.tiktok.com/@astongilltrading) (přepis zvuku a tabulky z obrazu), [obchod QuantFlow System na Whopu](https://whop.com/quantflow-system/).
Přehrání: `scripts/overeni_n20_vader.py`, `vysledky/n20_vader.json`.

**Co tvrdí a co sám ukazuje**
- 22 strategií na mikro Nasdaq (MNQ), 7 z nich má všechny roky 2020–2026 v zisku. Pod každou tabulkou je „Simulated backtest results“. Živý účet ani výplatu neukazuje.
- Jeho vlastní testy: přes celou historii vydělává 18 z 22, při dvojnásobném skluzu 16, druhý výpočetní program potvrdil 14 z 22.
- Legion (17 průlomů naráz, 275 298 USD, Sharpe 4,35): rok 2026 +77 400 USD, z toho po zmrazení pravidel za září až listopad jen +7 914 USD (433 obchodů). To je 2 600 USD měsíčně proti ~8 700 předtím, **o ~70 % míň** (ODHAD, pokud číslo za 2026 zahrnuje i test dopředu). Blackout po zmrazení drží (+7 592 USD za 4 měsíce).
- Prodej: „jen 100 licencí, zbývá 37“ říká stejně 5., 8., 13., 19. i 22. 12.; v jiných videích je totéž „completely free“. Starší produkt QuantFlow System: 113 členů, 1 recenze (ceny 99 USD měsíčně, 299 navždy, 599 kopírka jen z výsledku vyhledávače, stránky produktů už nejdou otevřít).

**Přehrání jeho pravidel na našich datech** (náklad jako u něj, 1,18 bodu na obchod; stopy a cíle neříká, proto 526 nastavení)
| Strategie | Pravidlo z jeho videí | Všech 7 let v zisku | Střední Sharpe 2010–14 / 2015–19 / 2020–23 / 2024–26 (náklad 0,7 bp z ceny) | Jeho Sharpe |
|---|---|---|---|---|
| Blackout | závěr 30min svíčky za bariérou z včerejšího rozpětí, na správné straně VWAP | 75 ze 150 | 0,68 / 0,43 / 1,28 / 1,28 | 2,59 |
| Havoc | průlom ráno jen ve směru konce noci | 60 ze 192 | 0,49 / 0,33 / 1,05 / 0,87 | neukázal |
| Reaper | průlom první hodiny, konec po 3 hodinách | 3 ze 64 | 0,98 / −0,06 / 0,56 / 0,57 | 2,52 |
| Sovereign | průlom otevření, jeden denně | 0 ze 120 | 0,14 / −0,41 / 0,32 / 0,34 | 2,79 |

- **Proč to jde:** Nasdaq se od roku 2020 během dne často rozjede jedním směrem a drží ho. Z toho žije i S14f (od 2020 Sharpe 1,24) a S43. Není to jen štěstí: bez výhody by z 526 nastavení vyšly průměrně 3 celé zelené, nejlepší se Sharpe kolem 0,8.
- **Proč to vypadá líp, než je:** začíná v roce 2020, vybírá vítěze a sčítá zisky bez uvedení kapitálu. Před rokem 2020 je efekt třetinový až poloviční.
- Naše nejlepší nastavení ze 150 (Blackout) má Sharpe 1,94, jeho 2,59; ze 17 nejlepších dohromady 1,90, jeho Legion 4,35.

**Hodí se nám to?** Ne jako nový model. Blackout má s S14f korelaci 0,47 a s náklady FTMO střední Sharpe 1,1–1,2, tedy totéž co S14f. Roky 2020–2026 navíc nejsou důkaz: pravidla známe právě proto, že v nich vyšla.
Audit nic nevybírá, proto se N nemění. Kdyby se z něj něco bralo, přičíst všech 526 nastavení.

**Pomůže to k projití challenge?** Nepřímo: potvrzuje S14f z jiné strany. Kupovat ani napojovat na účet nic.

**Úplný test (Duy 23. 12. 11:12):** 15 z 22 strategií podle všech 73 videí, plán zamčený předem. **0 z 15 prošlo.** Nejblíž Eclipse (3 z 5), v podstatě S14f jen na long. Legion, Sovereign a Reaper na jeho čísla nedosáhnou žádným nastavením. Tabulka: `../../docs/test-n20.md`.

## N17 podruhé: celý účet @vantor.quant (23. 12. 2026)

Zdroj: všech 10 veřejných příspěvků ([profil](https://www.tiktok.com/@vantor.quant)), hlavně obrazovky bota ve [videu z 12. 12.](https://www.tiktok.com/@vantor.quant/video/7718355821104614687).

**Strategie (z jeho obrazovek):**
- „NQ VWAP OPEN“: 2 MNQ, jeden obchod denně v 9:35 NY podle polohy ceny vůči VWAP seance od 18:00 (nad = long, pod = short), stop 0,25 × průměrné denní rozpětí za 14 dní, cíl 1 × rozpětí, po zisku 1R stop na vstup, konec 15:55. Rozluštěno přesně (viz test níže).
- „GOLD EMA BRACKET“: 10 MGC, 15min svíčky, EMA 9/21/50, long i short dle seřazení EMA, stop 10 USD, cíl 15 USD, konec 16:00, 4–6 obchodů denně. Nese skoro celý zisk (10/2025: zlato +28 000, NQ +1 821 USD).
- Denní limit −1 500 USD. Běh přes API Topstepu, hlášky do Telegramu, obrazovky napodobují Bloomberg.

**Co je pravda:** obchod z 9. 12. (long 10 MGC 3 850,8 → 3 865,8, 18:30–18:37 NY) sedí s 5min daty Yahoo. Obchody z 29. 10. 2025 sedí s našimi 1min daty zlata (posun 235,4 USD = zpětně navázané kontrakty) a EMA 9/21/50 vyšly stejně na 0,1.

**Co nesedí:**
1. „LIVE“ účet má označení PRAC-V2-… = [Practice Account](https://help.topstep.com/en/articles/8284134-practice-account), simulace zdarma s 150K. Výplatu nikde neukázal.
2. Jeho vlastní tabulka: 4 025 zkoušených nastavení, deflated Sharpe 0,27 „WEAK“, verdikt „PROMISING / NOT PROVEN“. V textech k videím to nepíše.
3. Test „+40 USD na obchod“ odečetl 9 440 USD = 236 × 40, tedy jednou za **den**. V lednu měl 5,9 obchodu denně → správně asi −55 000 USD, z OOS 103 700 by zbylo ~48 000 (ODHAD).
4. −1 500,00 je oříznutí výpočtem max(den, −1 500). V záznamu bota z 10/2025 končily zastavené dny na −1 502 až −1 900.
5. Zelené měsíce 90 % / 85 %, jinde vlastní statistika 74 %. Šance na výplatu 72,6 % (5 MGC) i „85 %+“ (3 MGC) je jen dosažení 5 ziskových dnů ≥ 150 USD, ne vyplacená částka.
6. Propad −20 717 USD proti limitu účtu 4 500 USD.

**Pátky:** v 1/2026 a 6. 2. 5 ze 6 pátků na stopu. Na stopu ale končí 48 % všech dnů OOS (náhoda aspoň 5 ze 6: 9 % pro předem daný den, ~38 % pro kterýkoli den týdne). V 10/2025 byly všechny 4 pátky ziskové. Sám změřil „Gold Fridays Only“ −6,38 % za 1–11/2026 a má verzi „NO FRIDAYS“ = filtr vybraný podle období, které vydává za neviděné.

**Naše kontrola** (`scripts/overeni_n17_vantor.py`, přibližná rekonstrukce zlaté části, korelace s jeho 20 dny 0,79–0,88, ne přesný kód; stop v % ceny, náklady 34 USD/obchod ODHAD):

| Období | Hrubý Sharpe | Čistý Sharpe |
|---|---|---|
| 2010–2024 (5 úseků, 3 varianty) | −0,8 až 0,35 | −3,1 až −1,05 |
| 1–11/2025 | 1,0 až 1,9 | 0,2 až 1,0 |

Výhoda zlata existuje jen v prudkém růstu zlata 2025. Přesný vstup do zlata se nepodařilo rozluštit (přes 5 000 kombinací proti jeho 21 dnům, nejvýš 5 přesných shod). Holdout zlata 12/2025–11/2026 se neotevřel. Zlatá část není náš kandidát (kdyby se jím stala, přičíst všechny zkoušené varianty).

**Nasdaq část** (`scripts/overeni_n17_vantor_nq.py`, pravidla sedí: 7 ziskových obchodů z 10/2025 dává 711 b, u něj také; rok 2026 +10,7 tis. USD, u něj +10,9 tis.):

| Období | Hrubý Sharpe | Futures (1,21 b/obchod) | FTMO (1,95 b/obchod) |
|---|---|---|---|
| 2010–2018 | 0,88 | −0,45 | −1,25 |
| 2019–2024 (on tato data nejspíš neviděl, ODHAD) | 1,20 | 0,89 | 0,70 |
| 2025–11/2026 | 1,51 | 1,35 | 1,26 |
| 2019–11/2026 | 1,28 | 1,00 | **0,84** (t 2,4) |

Kontroly s náklady FTMO od 2019: vstup o minutu později 0,68; dvojnásobné náklady 0,40; bez 10 nejlepších dnů 0,64. Korelace s S14f 0,25. Spojení 50:50 se S14f: Sharpe 1,34 vs 1,28 (S14f tu má starý nižší náklad), propad −12,8 vs −20,1 denních σ, p 0,38 = zlepšení není prokázané.
**Není to důkaz:** bez předregistrace, na viděných datech NQ, při N ≈ 280 pokusech t 2,4 nestačí. Soud 23. 12. řádný test (S42) nedoporučil spouštět: laťka chce ~1,73 a není doložené, kdo ráno prodělává (`runs/S42-soud/verdikt.md`). Do N přičten 1. Upravená verze S43 (jen silné dny) na přání Duye: 2019–11/2026 čistě 1,05, neprošla 3/5, `docs/test-s43.md`.

**Pomůže to k projití challenge?** Zlato ne, Nasdaq část možná jako doplněk S14f. Oprava staršího zápisu níže: směrodatná chyba Sharpe 2,34 za 431 dní je 0,77 (ne 1,5); 95% interval 0,8–3,8.

## N16–N17: dva „NQ + zlato“ algo účty z TikToku (20. 12. 2026)

Kontrola čísel (Quantis): E[R]=0,576·0,97−0,424=0,135 R ✓, Kelly 0,139 ✓, t=0,136/0,995·√3225=7,8 ✓. Ale 2025–26: 91 129/650 = 140 USD = 0,47 R/obchod a win 69 % vs celek 0,136 R a 57,6 % → „v3.3 live setup“ je laděná na období, které ukazuje. Roční sloupce 2025 35 184 a 2026 43 432 vs součet měsíců 40 784 a 50 345 (jiná verze pravidel). 2020–23 dohromady ~28k (2021 +1 030) → výhoda hlavně 2024–26 = režim (býčí zlato, rally NQ). MC „0,2 % ztrátových let“ míchá obchody nezávisle, skutečná historie má rok 2021 skoro nulový.

VNTR: IS 195 dní +40k, OOS 236 dní +103,7k (OOS lepší = podezřelé, nebo režim 2025–26). Max DD −20 717 USD; denní stop −1 500 „research rule, not in the bot code“, ale je to nejčastější výsledek dne (171 z 431). Výběr velikosti zlata a stopu z mřížky ~90 kombinací na stejných datech. Sharpe 2,34 z 1,7 roku: SE ≈ √((1+SR²/2)/1,7) ≈ 1,5. Na FTMO 100k (denní 3 000, max 10 000) by DD 20,7k účet zničil; velikost /4 → ~83 USD/den.

Co si vzít: (1) oba profitují z NQ + zlata 2024–26; (2) VNTR profil (43 % zelených dní, výhra/ztráta 1,94, šikmost +1,24) = intradenní momentum jako naše S14; (3) Quantis má 8 nekorelovaných modelů (ρ≈0). Kandidát pro nás: S14 (pásmo šumu) i na zlatě jako druhý trh portfolia – vlastní předregistrace, 1m GC data (ODHAD ~10–15 USD, cena přes get_cost před nákupem).

## N11–N15: další Instagram reely (20. 12. 2026)

Oficiální zdroje k reelu N10 (@jantje.algo): TradingView podpora „Strategy produces unrealistically good results by peeking into the future“ https://www.tradingview.com/support/solutions/43000614705 a Pine dokumentace Repainting https://tradingview.com/pine-script-docs/concepts/repainting (`request.security` s `lookahead_on` bez posunu `[1]` = pohled do budoucnosti). Přeučení backtestu: Bailey, Borwein, López de Prado, Zhu (2014) „Pseudo-mathematics and financial charlatanism“, Notices AMS; Harvey & Liu (2015) „Backtesting“, JPM; Harvey, Liu & Zhu (2016) RFS.

- **N11 @graduate_ml:** ŷ=f(x;W), L=Σ(ŷ−y)², δ^ℓ=(W^{ℓ+1})ᵀδ^{ℓ+1}⊙σ'(z^ℓ), w←w−η∇L. Správně. Zdroj: Rumelhart, Hinton, Williams (1986) Nature 323:533–536. Pro FTMO nic.
- **N12 @mirkovicdev („Comment REPOS“):** PySR https://github.com/MilesCranmer/PySR (symbolická regrese, arXiv 2305.01582); arch https://github.com/bashtage/arch (K. Sheppard; GARCH, bootstrap, test SPA Hansen 2005 JBES, StepM); MAPIE https://github.com/scikit-learn-contrib/MAPIE (konformní intervaly); 4. „Hawkes, jak jeden příkaz spouští další“ – název nečitelný, ODHAD tick https://github.com/X-DataInitiative/tick (JMLR 18, 2018). Užitečné pro nás: arch (SPA/StepM = test „je nejlepší ze N strategií jen štěstí“, doplněk DSR). PySR = stroj na přeučení, nepoužívat bez zámku OOS.
- **N13 @sorhan.hq:** „přesnost ~5 %“ = informační koeficient (korelace předpovědi a výsledku). Grinold (1989) „The Fundamental Law of Active Management“, JPM 15(3); Grinold & Kahn, Active Portfolio Management. IC 0,05 denně je dobrý signál jen díky tisícům akcií (IR ≈ IC·√breadth). Pro nás: na 1–2 trzích (NQ) je breadth malá, takže IC 0,05 nestačí. Plat = D.
- **N14 After Hours Quant:** momentum Jegadeesh & Titman (1993) JF, časové Moskowitz, Ooi, Pedersen (2012) JFE; mean reversion z-skóre; trend MA křížení; páry Gatev, Goetzmann, Rouwenhorst (2006) RFS; breakout (Donchian); market making r = s − qγσ²(T−t) = Avellaneda & Stoikov (2008) Quantitative Finance 8(3). U nás: trend S6/S8/S9, momentum S9/S11/S14, breakout S10/S16, mean reversion S15 – nic kromě S14 neprošlo blízko. Páry netestovány (FTMO má málo párových CFD), market making na FTMO nejde.
- **N15 Bryan Liu (pravděpodobně týž „Bryan“ jako N3):** Alpha Vantage https://www.alphavantage.co, FRED https://fred.stlouisfed.org, CoinGecko https://www.coingecko.com/en/api, EIA https://www.eia.gov/opendata, BLS https://www.bls.gov/developers. Pro nás: FRED (sazby, makro filtr) zdarma; intradenní futures máme lepší z Databento.

## N10: Instagram @jantje.algo, 5 chyb backtestu (20. 12. 2026)
Staženo bez přihlášení (yt-dlp). Tvrzení: 1 989 nápadů, 247 „zemřelo“ na chybu v kódu; jediný řádek s `lookahead_on` dal PF 90.
Kontrola u nás: 1–4 už ošetřeno (vstup další svíčku, fill max(open, stop), žádné řazení, stop dřív než cíl). Nové: kontrola spike/špatných dat
a **závislosti na nejlepších dnech**. S14: největší obchod +10,4 % = 9. 4. 2025 (skutečný růst NQ po odkladu cel, ne chyba);
top 10 dnů = 51 % zisku, bez nich OOS Sharpe 1,21 → 0,70 (bez top 5 0,92). Převzít do S14b: test bez top N dnů, alarm PF > 3, náhodné vstupy, zpoždění.
**Pomůže to k projití challenge?** Ano nepřímo: chrání nás před falešným výsledkem před nákupem challenge.

## N7: TikTok @kovaalpha, ORB na „akciích ve hře“ (20. 12. 2026)
**Jak strategie funguje (podle snímků):**
1. Každý den v 9:35 New York se u všech amerických akcií porovná objem prvních 5 minut s průměrem prvních 5 minut za 14 dní
   (relativní objem, RV). Vezme se 20 akcií s nejvyšším RV („stocks in play“, obvykle akcie se zprávou, výsledky apod.).
2. První 5min svíčka zelená → nákupní stop příkaz na jejím high. Červená → prodejní stop na low (short). Doji se neobchoduje.
3. Stop ztráty = 10 % průměrného denního rozpětí (ATR 14 dní) od vstupu. Příklad ze snímku: ATR 1,50 USD → stop 0,15 USD.
4. Bez cíle zisku: co nezastaví stop, se zavře v 16:00.

**Původ (krok 2):** Zarattini, Barbon, Aziz (2024), *A Profitable Day Trading Strategy For The U.S. Equity Market*,
Swiss Finance Institute RP 24-98, [SSRN 4729284](https://papers.ssrn.com/abstract=4729284),
[abstrakt na RePEc](https://ideas.repec.org/p/chf/rpseri/rp2498.html) (čteno 20. 12. 2026).
Abstrakt potvrzuje: >7 000 akcií USA 2016–2023, top 20 akcií ve hře, čistá výkonnost „přes 1 600 %“, Sharpe 2,81,
roční alfa 36 %, S&P 500 ve stejném období 198 %. Navazuje na jejich starší studii *Can Day Trading Really Be Profitable?*
([SSRN 4416622](https://papers.ssrn.com/abstract=4416622), ORB na QQQ).
**Plný text jsem nečetl:** SSRN vrací 403 a repozitář St. Gallen není v povolené síti. Detaily níže jsou ze sekundárních
zdrojů ([CXO Advisory](https://www.cxoadvisory.com/individual-investing/intraday-trading-of-overactive-stocks-via-opening-range-breakout/),
[QuantConnect replikace](https://www.quantconnect.com/research/18444/opening-range-breakout-for-stocks-in-play/)):
filtry cena > 5 USD, průměrný objem ≥ 1 mil. akcií/den, ATR > 0,50 USD, RV ≥ 100 %; riziko 1 % účtu na obchod,
páka max. 4×, start 25 000 USD, „po provizích“; roční výnos 41,6 % vs ~15 % S&P. QuantConnect replikace: Sharpe 2,40, beta −0,04.

| Tvrzení z TikToku | Známka | Poznámka |
|---|---|---|
| T1 1 637 %, Sharpe 2,81, 2016–2023 | **B** | abstrakt: „přes 1 600 %“, Sharpe 2,81 |
| T2 S&P 500 +198 % | **B** | abstrakt |
| T3 propad 12 % | **D** | v abstraktu není, plný text nečten |
| T4 úspěšnost 48,4 % | **D** | plný text nečten |
| T5 stejná pravidla na všech akciích jen +29 % | **D** | abstrakt jen říká, že výběr akcií ve hře výrazně pomáhá |
| T6 RV ≥ 30× → +0,38 R na obchod, klidné akcie mírně ztrátové | **D** | plný text nečten |
| T7 „nejlepší strategie“ | **C** | jedna studie, žádný zamčený test mimo vzorek, spoluautor A. Aziz provozuje komerční komunitu day traderů (Bear Bull Traders) → zájem na tom, aby day trading vypadal výdělečně (ODHAD motivace) |

**Slabiny (proč 1 637 % neuvidíme):**
- **Páka a velikost pozice.** Stop 10 % ATR je velmi těsný (typicky 0,2–0,5 % ceny). Riziko 1 % na obchod pak znamená
  pozici 2–5× účtu na **jednu** akcii; proto strop 4×. Velkou část výnosu dělá páka, ne výhoda. Jak přesně strop
  rozděluje 20 pozic, nevím (plný text nečten).
- **Náklady.** Při stopu 0,15 USD stojí 2 centy skluzu na vstupu (stop příkaz při průrazu) a 2 centy na výstupu
  ~0,27 R, provize 2 × 0,0035 USD/akcie ~0,05 R (ODHAD, příklad ze snímku). Studie podle CXO počítá jen provize;
  jestli i skluz, nevím. U akcií ve hře (zprávy, široký spread v prvních minutách) je skluz větší než u běžných akcií.
- **Likvidita / kapacita.** Akcie ve hře jsou často menší firmy; u nich pozice 3× účtu může hýbat cenou.
- **Survivorship.** Není jasné, jestli data obsahují akcie, které později zmizely z burzy. Bez nich je výsledek přikrášlený.
- **Žádný zamčený test mimo vzorek** a období 2016–2023 zahrnuje boom drobných investorů 2020–2021, kdy byly
  „akcie ve hře“ extrémně živé. U nás všechny intradenní efekty (S10 ORB + gap na NQ, S11, rychlé kontroly NQ) po roce 2020 zeslábly nebo zmizely.
- **FTMO.** (a) Akcie jen jako CFD a jen velké firmy (např. AMD, AVGO, JPM, PLTR přidané 03/2026,
  [FTMO trading update](https://ftmo.com/en/blog/trading-updates/trading-update-19-mar-2026/)); akcie ve hře jsou většinou mimo nabídku.
  (b) Páka na akciové CFD u Swing účtu **1:1** ([FTMO blog](https://ftmo.com/en/blog/a-few-answers-to-your-questions/), starší článek, ověřit v MT5)
  → strategie potřebuje až 4× → výnos klesne cca 4× a víc. (c) Denní limit 3 %: 20 obchodů × 1 % riziko = při špatném dni až −20 %.
  Muselo by být riziko ~0,1–0,15 % na obchod.

**Cena dat pro vlastní test (ODHAD, přesně spočítá zdarma `metadata.get_cost` v Databento s klíčem):**
- Varianta A, jen akcie dostupné na FTMO (~desítky velkých firem), minutové svíčky 2018–2025: **~1–5 USD** z kreditu (~100 USD).
- Varianta B, celý trh USA bez survivorship (Nasdaq ITCH od 05/2018): denní svíčky všech + prvních 5 min všech + celý den jen u 20 vybraných
  → **~10–40 USD**. Plný minutový archiv všech akcií by stál víc (stovky USD, ODHAD), není potřeba.
- Varianta A odpovídá na naši otázku (dá se to obchodovat na FTMO?); B jen ověří studii.

**Závěr:** Studie existuje a hlavní čísla z TikToku sedí. Je to ale jedna studie od lidí, kteří day trading prodávají,
s velkou pákou, těsným stopem citlivým na skluz a bez zamčeného testu. Pro FTMO je převod slabý (malý výběr akcií, páka 1:1, denní limit).
**Pomůže to k projití challenge?** Možná jen varianta A (velké akcie na FTMO), a i ta s malou nadějí: na NQ jsme ORB už testovali (S10) a po nákladech nevydělal.
Test jen na výslovný pokyn Duye.

## N3: TikTok „Bryan“, seznam zdrojů pro quant finance (17. 12. 2026)
Video netvrdí nic o trhu, jen doporučuje, co se učit. Nedá se tedy testovat na datech, jen ověřit, že zdroje existují a co stojí.
Popisek „napiš resources a pošlu odkazy“ je lov na komentáře a sledující (ODHAD motivace).
Ověřeno 17. 12. 2026 webem a ze známých zdrojů (u známých kurzů jsem web znovu neprocházel: ODHAD, že jsou stále zdarma).

| Téma | Zdroje | Zdarma? | Pro nás |
|---|---|---|---|
| Matematika | 3Blue1Brown, MIT OpenCourseWare, Khan Academy, Paul's Online Math Notes | ano | jen intuice, pro cíl nepotřebné |
| Python | Harvard CS50P, Kaggle Learn, learnpython.org, QuantConnect Learning Center | ano | kód píše Claude; hodí se spíš parťákovi |
| „SQL a analýza dat“ | Harvard Stat 110, Seeing Theory, StatQuest, Khan statistika | ano (StatQuest kniha placená, videa zdarma) | **užitečné pro Duye**: pravděpodobnost, proč 34 % úspěšnost při 2R = nula, proč hodně pokusů = falešné objevy. Pozor: SQL ve slajdu vůbec není, je tam jen pravděpodobnost |
| Hádanky | Jane Street puzzles, IBM Ponder This, Project Euler, Puzzling StackExchange | ano | příprava na pohovor, nepotřebné |
| Brain teasery | Brainstellar (zdarma), QuantGuide (free + placené cca 20–35 USD/měs., ceny se v různých zdrojích liší), LeetQuant (Product Hunt „Free“), PuzzledQuant (**nenalezeno, D**) | částečně | příprava na pohovor do quant firmy, nepotřebné |
| AI/ML | Google ML Crash Course, fast.ai, Kaggle Learn, scikit-learn MOOC (Inria) | ano | ML u nás jen pro volatilitu/režim (zásada v7), kurz netřeba |
| Finanční trhy | QuantStart (články zdarma, knihy placené), QuantConnect, CME Group Education, MIT 18.S096 (2013, nástupce 18.642 z 2024) | většinou ano | **CME Education užitečné** (futures ES/NQ, později FTMO); MIT 18.S096 volitelně |

Zdroje ověření: [MIT OCW 18.S096](https://ocw.mit.edu/courses/18-s096-topics-in-mathematics-with-applications-in-finance-fall-2013/pages/instructor-insights),
[srovnání QuantGuide](https://quantvault.org/quantvault-vs-quantguide.html) (konkurenční web, opatrně), [MyntBit](https://myntbit.com/compare/quantguide),
[LeetQuant na Product Hunt](https://www.producthunt.com/products/leetquant), [Brainstellar](https://www.datainterview.com/blog/datainterview-vs-brainstellar).

**Závěr:** nejsou to blbosti, jsou to známé a většinou bezplatné kurzy. Jde ale o plán, jak se dostat na pohovor do quant firmy,
ne jak projít prop challenge. Polovina (hádanky, brain teasery, Python, ML) nám nepřinese nic.
**Převzít:** Seeing Theory (1 večer) + vybrané přednášky Stat 110 (pravděpodobnost, podmíněná pravděpodobnost, zákon velkých čísel)
a CME Education (futures) až přijde na řadu ES/NQ. Pravidlo 0 Kč dodrženo, nic placeného.
**Pomůže to k projití challenge?** Jen nepřímo: Duy lépe pochopí, proč testy padají. Neodvádět od hlavního kroku (S6 v2).

## N2: Gemini o rychlosti Clauda (17. 12. 2026)
Tvrzení a ověření:
- **T1 „Mikrosekundy fyzikálně nejdou.“** → **B, pravda.** Světlo ve vlákně jede cca 5 µs na km
  ([CommScope](https://www.commscope.com/globalassets/digizuite/2799-latency-in-optical-fiber-systems-wp-111432-en.pdf?r=1),
  [TeleGeography](https://blog.telegeography.com/its-time-to-learn-about-latency)). Praha → datacentrum v USA
  je cca 7 000–9 000 km, tedy jen cesta tam a zpět aspoň 70–90 ms, reálně víc: skutečné trasy internetu jsou
  v mediánu cca 3× delší než teoretické minimum ([Bozkurt a spol., arXiv 1811.10737](https://arxiv.org/abs/1811.10737)).
  Vzdálenosti jsou ODHAD (velká kružnice, nevím přesně, kde běží servery).
- **T2 „Haiku potřebuje aspoň 200–500 ms na první slovo.“** → **C, Gemini to podcenil.** Měření Claude Haiku 4.5:
  cca 0,66–1,0 s do prvního slova podle poskytovatele
  ([Artificial Analysis](https://artificialanalysis.ai/models/claude-4-5-haiku/providers), čteno 17. 12. 2026),
  jeden nezávislý test cca 0,6 s ([DEV Community](https://dev.to/kunal_d6a8fea2309e1571ee7/5-llm-apis-tested-for-latency-real-data-2026-3e4o)).
  S přemýšlením („reasoning“) 10–19 s. Závěr stejný, jen ještě silnější: Claude je pomalejší, než Gemini napsal.
- **T3 „Mozek odděl od reflexů: Claude píše a testuje kód, hotový bot běží bez Clauda.“** → **B, souhlasí** s naší
  architekturou (`docs/ARCHITEKTURA.md`) od 16. 12. 2026.
- **T4 „HFT používá malé ML modely v C++/FPGA na serverech u burzy (colocation).“** → **D/B, obecně známé**, primární
  zdroj jsem nedohledával. Pro nás nepodstatné: rychlostí nikdy nevyhrajeme (zásada 2 ve v7).

**Co přebíráme:** nic nového, jen potvrzení. Upřesnění pro MOZEK §5.6: Claude potřebuje cca 1 s na první slovo,
proto smí rozhodovat jen tam, kde jedno rozhodnutí platí hodiny až dny (denní trend, ranní režim, rozbor chyb).

**Pomůže to k projití challenge?** Nepřímo ano: potvrzuje, že máme hledat výhodu na denním grafu (S6), ne v rychlosti.
„Brutální zrychlení“ pro nás znamená zrychlit **výzkum**: nápad z TikToku → pravidla → test → verdikt za minuty,
ne za den. To je návrh další práce (viz MOZEK §5.6).

## N24: Instagram @hanzikvx, „11 skillů pro Claude pohřbilo tradery“ (23. 12. 2026)
Zadání Duye: stáhnout a najít nástroje na obchody politiků a významných osob. Přečten jen popis příspěvku, video Instagram bez přihlášení nepustil.
- **Balík samotný:** autor ho posílá za komentář „TRADER“, veřejný odkaz jsem nenašel. Známka **D** (nejde ověřit). Funkce z popisu máme jinde zdarma.
- **Tvrzení „uvidíš, co kupují politici“:** pravda, ale pozdě. Zákon dává 45 dní. Ve vzorku 175 obchodů zveřejněných 17. 8.–3. 9. 2026 byl medián 27 dní,
  17 % přes 45 dní, polovina obchodů za 1–15 tis. USD (data LuxAlgo market-trackers-data, malý vzorek).
- **Vydělá to?** Průměrně ne: Chen a Sacerdote, NBER w35041 (2026), 2012–2023: portfolia zákonodárců trh nepřekonávají, drží se doporučení a nálady. Kopírování nákupů po zveřejnění 2020–2024
  záporné (Göteborg, jen výtah). Výjimka: vedoucí členové Kongresu, efekt i ode dne zveřejnění, data 1995–2021 (Wei a Zhou, VoxEU, jen výtah).
- **Vedení firem dohromady:** Seyhun (QJE 1992), data 1975–1989, čisté nákupy předpovídaly trh na rok dopředu. Staré a pomalé, pro S14f se nehodí.
- **Nástroje:** `scripts/kdo_nakupuje.py` (AlphaYou, bez klíče, údaje do 21. 12. 2026), [market-trackers](https://github.com/LuxAlgo/market-trackers) (MIT, Kongres, vedení firem, fondy, COT, Fed; hotové
  výpisy Kongresu končí zářím, novější si musí stáhnout sám). Kopie v `/mnt/project-files/sklad/politici-a-insideri/`, market-trackers jsme nespustili.
- **Pomůže to k projití challenge?** Jako signál pro Nasdaq ne. Jako přehled ano. Trhem hýbou spíš výroky a rozhodnutí (cla, Fed), ty hlídá zpravodajský bot. Do N nic, netestováno.

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/Zlato|Zlato]] · [[Mapa/Pojmy/Průraz|Průraz]] · [[Mapa/Pojmy/Strojové učení|Strojové učení]]
- **Zmiňuje:** [[knihovna/neoverene/POSTUP-OVERENI|Postup ověřování neověřených zdrojů (TikTok, jiní uživatelé, jiné AI)]] · [[docs/test-n23|N23: „Twin Continuation“ z TikToku @matfinaps (23. 12. 2026)]] · [[docs/test-n22|N22: „kontext, místo, potvrzení“ z TikToku @tradingelder (23. 12.…]] · [[docs/test-n21|N21: průlom prvních 30 minut na Nasdaqu, reel @thatonequant (23.…]] · [[docs/test-n20|N20 podrobně: test 15 strategií „Vader“ (23. 12. 2026)]] · [[knihovna/neoverene/N19-giskegjerde-10-signalu|N19: TikTok @williamgiskegjerde0, „I tested 10 famous trading…]] · [[docs/audit-nezavisly-2026-12-21|Nezávislý audit projektu (21. 12. 2026 večer, jiný model než autor)]] · [[docs/test-s15|Test S15: IBS a Turnaround Tuesday na NQ (Instagram…]]
- **Zmiňuje ji:** [[docs/slepa-mista|Registr slepých míst]] · [[docs/strategie-s42-prereg|Předregistrace S42: ranní směr podle VWAP na NQ (pravidlo z účtu…]] · [[journal/chyby|Deník chyb]] · [[runs/S42-soud/1-obhajce|S42-soud: 1-obhajce]] · [[runs/S42-soud/1-zalobce|S42-soud: 1-zalobce]]
<!-- /souvisi -->
