# MOZEK: všechno, co Claude ví o projektu (předávací dokument)

> **Pro jakoukoli AI, která tento projekt přebírá (Claude, GPT, Gemini…):** přečti tento soubor celý jako první.
> Pak `CLAUDE.md` (pravidla), `mozek/prepis-chatu.md` (celý rozhovor s Duyem) a soubory, na které tu odkazuji.
> Stav k 23. 12. 2026, 21:20 (Praha). Když máš málo času, stačí sekce 0. Aktualizuj ho na konci každé session.
> Repo se na GitHubu jmenuje `duylahoang04/xxx` (dříve `mf-millionaire-trading`). Otevřené PR viz sekce 11.
> Starší podrobnosti z období BTC (16.–17. 12.) jsou zkrácené; plné znění v historii gitu a v `docs/POSTUP.md`.

---

## 0. Stav teď (23. 12. 2026, doplněno 2. 1. 2027): kde se liší od textu níž, platí tohle
**Kde jsme:** jediná strategie, která po nákladech vydělala i na datech, na kterých se neladila, je **S14f** na Nasdaqu. Nic jiného testem neprošlo, celkem N = 599 pokusů.
**Co chce Duy (23. 12. 19:47):** nevěří žádnému jednomu modelu, ani S14f. Chce **sadu modelů, které si navzájem kryjí mezery**. Změny trhu bere jako normální věc.

**Nanečisto běží (po–pá 22:17, report https://claude.ai/artifact/JjsuoE12jhoBkEnkKzwcak):**
| Model | Od | Kdy se rozhodne |
|---|---|---|
| S14f (účet +2,70 % po 22. 12., 3 obchody) | 16. 12. | konec při −10 % od startu nebo −15 % od vrcholu, pohled po 100 obchodech, po 250 dnech v mínusu konec |
| S43, upravený vantxr, riziko 0,5 % | 23. 12. | konec při −24,2 R od vrcholu nebo v mínusu po 50 obchodech, hodnocení po 100 |
| Twin, věrná kopie a verze s malým stopem | 24. 12. | konec při −8,1 % / −6,1 %, hodnocení po 100 obchodech (~9 měsíců), první výsledek 28. 12. |
| Tým: S14f + Twin (jen průlom) + S43 na jednom účtu, stejné riziko | 24. 12. | `docs/tym-stin.md`: konec při −14,8 %, pohled po 120 dnech, rozhodnutí po 250, první výsledek 28. 12. |
| AI volí velikost (14:43) | 22. 12. | první pohled po 60 dnech, závěr po 250 |

S43, Twin a Tým jsou výjimky z Duyova pravidla (do paperu jen model, který projde testem), schválil je sám (Tým 23. 12. 21:19).

**Riziko platí „Střed“ (Duy 16:16):** 0,75 % denní vol v obou fázích, stop obchodu i dne −1,5 %, týden −4 %, pauza −6 %, poloviční velikost 2 % před cílem, nejvýš 2 pokusy, funded 0,50 %. Zapsal ho i do `ai-obchodni-tym/config/pravidla.yaml`.

**Mapa mezer (od 2019, `docs/test-tym2.md`):** střední dny kryjí Twin a S43. **Klidné dny (42 % dní) nekryje nikdo**, dny s obratem (2 %) jen slabě S27 a S43.
Tým 5 modelů od 2019 +20,5 % ročně proti 13,2 % u S14f, ale v letech 2011–18 horší, p 0,165 → neprošel. Report https://claude.ai/artifact/WSDyaKLSWAufs9mEm75ZpH.
Model na klidné dny (S51) neprošel: chybí lepší předpověď klidného dne (AUC 0,71, potřeba asi 0,8).

**Předpovídací bot pro S14f neprošel (VD1/VD2, 23. 12. 20:16, `docs/test-velky-den.md`):** AI z dubna 2025 velké dny nepoznala (AUC 0,46) a S14f zhoršila (Sharpe 0,26 proti 0,35, 6/2025–11/2026).
Výpočet bez AI (VIX, noční pohyb) 0,70, laťku těsně netrefil, jen stopa. Model na klidné dny R1 (S51) proto zůstává zavřený. Dnešní AI se měří dopředu, první pohled po 60 dnech. Report https://claude.ai/artifact/FEX4MGVpdWXP92GNEP1Az1.

**Hlavní poznatky 23. 12.:**
1. S14f vydělává v pár velkých dnech. Bez 5 nejlepších dnů v roce je v mínusu (−2,9 % ročně od 2019). Je to cena za tvar strategie, ne chyba.
2. Modely s různým zdrojem zisku spolu skoro nechodí (korelace od 2019 0–0,19). To je cennější než další filtr. Přidání dobře vypadajících modelů ale zpětně přikrášlí čísla.
3. Vypínat modely podle posledních 12 měsíců nepomáhá, stejný díl je stejně dobrý.
4. Strategie z TikToku a reelů (Vader 0/15, N21, N22, N23 Twin) vypadají skvěle od 2018–2020, ve starších letech prodělávají. Autoři starší roky neukazují.
5. Úspěšnost bez stopu klame: Twin má stop 4× dál než cíl, menší stop pomohl na NQ i S&P (0,12 / 1,11).
6. Stovky akcií (S50, J1) nepřidaly nic proti samotnému indexu. Nový zdroj dat vždy porovnat se stejným pravidlem bez něj.
7. Větší šance na challenge = menší sázka a trpělivost, projití do půl roku = velká sázka. Oboje najednou nejde.
8. Zprávy a lidé: po označených příspěvcích Trumpa se NQ za 30 minut typicky hýbe jako jindy (619 příspěvků), výjimky jsou velké (9. 4. 2025 4,1 %). Obchody politiků se zveřejní za ~27 dní. Obojí jen přehled, ne signál.
9. AI na své minulosti nejde poctivě testovat, protože ji zná. Starší AI na dnech po jejím vydání ano.

**Hlídač osob (PR 74 a 81 sloučené):** Trump, Bílý dům, Fed, Musk, Huang, Bessent. Zprávy čte Claude po–pá v 15:12 a 19:12 a Duyovi píše jen důležité. V prosinci hýbe Nvidií kauza kolem jejího šéfa, čekat prudké pohyby Nasdaqu.

**Další kroky:** (1) klidné dny: hledat zdroj zisku, který nepotřebuje předpověď dne; (2) tým S14f + Twin + S43 se sleduje nanečisto jako jeden účet (Duy schválil 23. 12.), podíly neladit; (3) Free Trial FTMO 4.–31. 1. 2027 kvůli skluzu, indikátor MT5 do 3. 1. s `InpVelikost` 0,8564 (`docs/plan-challenge.md`); (4) koupě challenge nejdřív začátkem února a jen po Duyově schválení; (5) bot Metaculus čeká na otevření žádosti o kredit.
**Novinky 2. 1. 2027:** kamarád (GitHub Dragonyxxer) přidal PR 91: `agenti/` (pět agentů pro Windows), `Mapa/` (poznámky z Obsidianu) a `Návody/`. Sloučeno spolu s PR 89 (hlídač) a 90 (opravy indikátoru).
- Jeho S14f dává stejné obchody i výsledky jako naše na 517 dnech 2024–11/2026.
- Příkazy do MT5 nechat vypnuté (`nastaveni/Exekuce.md`, `kam: nanecisto`), dokud na stejném účtu běží `mt5/S14f_robot.mq5`, jinak by se obchody zdvojily. Kontrola „jen demo“ placenou challenge nezastaví, u FTMO jsou demo všechny účty.
- Obsidian se s repem nesynchronizuje sám, změny se posílají jako PR.
- Paper: S14f +1,62 % (3 obchody, stav k 29. 12.), Twin −0,13 %, Tým −0,17 %. Dny 30. a 31. 12. chybí, Yahoo k nim nemá ceny.

**Cíl zisku na S14f (S14x, 2. 1. 2027, `docs/test-s14x.md`):** neprošlo 3 z 5, N = 599. Cíl kolem 1 % dá podobný zisk a klidnější dny (Sharpe od 2019 1,11 proti 0,97, p 0,21 u vybraného 0,75 %), 0,25 % výhodu ničí, 10 % se nepoužije. S14f beze změny, další výstupy na těchto datech nezkoušet. Mapa všech cílů po 0,1 % a dvojic se stopem (`scripts/mapa_s14x.py`): nejlepší nastavení je v každém období jiné.
**Pravidla na jednom místě:** https://claude.ai/artifact/NJb1xv7v9KUFvJiFnXZL9J, na konci sedm rozporů. Čtyři Duy rozhodl 2. 1. 2027 (`docs/latka-a-konec.md`): jedna pevná laťka, −6 % jen pauza, žádné další výjimky v paperu, otázka 100 obchodů až po zkušebním účtu. Konec S14f nanečisto vybral na kartě. Čeká jen termín projektu.
**Robot (Duy 2. 1. 2027: systém má obchodovat sám):** `mt5/S14f_robot.mq5` zadává obchody, velikost i stop podle S14f a hlídá limity „Střed“. Jen na účtu, jehož číslo je v nastavení, začíná na Free Trial. Návod `docs/mt5-robot-navod.md`, přeložený soubor `/mnt/project-files/mt5/S14f_robot.ex5`. FTMO roboty povoluje. Pravidlo „systém neobchoduje“ je zrušené, AI sama obchody dál nezadává.

**Čeká na Duye:** rozhodnout, jestli má být repo dál veřejné, a vyměnit staré klíče.

## 1. Kdo je Duy a jak s ním mluvit
- **Duy Hoang La**, ekonom/trader, neprogramuje (kód píše a spouští AI). Mluví česky. Piš česky, jednoduše, celými větami, bez žargonu
  (nebo ho vysvětli). Časy uváděj v pražském čase.
- Má málo času, často se vrací po hodinách → začni výsledkem, ne postupem.
- **Sám říká, že má tendenci odbočovat. Drž ho na cestě k cíli**: po každé vedlejší otázce připomeň další krok k cíli.
- Chce **hloubku**: studie číst celé, ne kousky, a poctivě říct, kolik bylo přečteno.
- Chce **„černé na bílém“**: každé tvrzení podložené zdrojem nebo daty. Co je odhad, označit slovem **ODHAD**.
- Chce **samostatnost**: když řekne „uč se 20 minut“, učit se celých 20 minut, i když je hotovo dřív.
- Když řekne „jen se uč, nezkoušej strategie“, netestuj strategie.
- Jeho priority pro strategii (16. 12. 0:50): **malá ztrátovost (nízký drawdown), co nejvyšší ziskovost, vyšší Sharpe.**
  Chce počítat do setin a „miliony scénářů“ (Monte Carlo) s kontrolou přeučení.
- Tým: Duy (strategie, financování, důkaz backtestu) + parťák (automatizace, hledání děr). Jméno parťáka zatím neznámé.

## 2. Cíl projektu
- **Dokázat, že AI trading není „slop“.** Úspěch = projít certifikací fundovaného (prop) účtu a dělat ~1 % měsíčně.
  Později 10 fundovaných účtů × 200k USD, pak živý účet.
- **Hypotéza padá, když:** po backtestu a paper tradingu první koupený fundovaný účet neprojde.
- **Termín:** 6 měsíců (do ~června 2027).
- **AI = Claude:** čte zprávy, rozhoduje podle pevných pravidel, vysvětluje každý obchod, učí se z chyb. Mix autonomního
  obchodování a signálů, do kterých může Duy zasáhnout.
- **Strategie:** původně daytrading s order flow + option flow na BTC. Po testech (sekce 5.2) je hlavní trh **Nasdaq (NQ / US100)**,
  účet **FTMO 2-Step Swing** (denní limit ztráty 3 %, max. ztráta 10 %, cíl 10 % + 6 %; potvrdil Duy 18. 12., ověřit při nákupu).
- Plán po fázích: `docs/PLAN.md` (1. základy a data → 2. backtest → 3. paper trading → 4. jeden challenge).

## 3. Nepřekročitelná pravidla (Duy je řekl výslovně)
1. **„Nevymýšlej si.“** Každé obchodní pravidlo musí mít zdroj s odkazem. Odhad = ODHAD.
2. **0 Kč.** Jen zdarma. Nic placeného (data, API, knihy, účty) bez Duyova souhlasu a předem spočítané ceny.
3. API klíče jen v `.env` (je v .gitignore). Nikdy je nevypisovat.
4. Pravidla prop firem jen z jejich oficiálních stránek s datem ověření.
5. Backtest vždy s přesnými poplatky, slippage, pravidly prop firmy a testem mimo vzorek (OOS).
6. Každou chybu zapsat do `journal/chyby.md`. Postup ke každému výsledku do `docs/POSTUP.md`.
7. Po každé session zápis do **Notion deníku**: https://app.notion.com/p/4373201df20481d1b9a0cf1b8977d847
   Od 22. 12. je to **jedna stránka** (nahoře MOZEK, pod ním deník po dnech). Nové zápisy patří na její konec, žádné podstránky.
8. Starý repozitář `ai-obchodni-tym` **nepoužívat** („zapomeň ho“).
9. Pirátské knihy ne (nelegální). Placené knihy jen legálně, s jeho souhlasem a cenou.
10. Architektura: **kód = motor** (běží každý tick), **AI = mozek** (jen v rozhodovacích bodech). Šetřit tokeny:
    nejdřív číst `docs/` a `knihovna/`, pak web. Opakované úkoly převést na skript. Viz `docs/ARCHITEKTURA.md`.

## 4. Prop firma
- **FTMO 2-Step Swing, US100/US500 CFD** (`docs/ftmo-pravidla-2step-swing.md`, ověřeno 18. 12.): denní limit 3 %, max. ztráta 10 % statická,
  cíl 10 % + 6 %, bez časového limitu, min. 4 obchodní dny. FTMO nemá dluhopisy, CFD mají swap.
  FTMO Futures (`docs/ftmo-futures-pravidla.md`) = alternativa bez swapu, ale zákaz držení přes noc.
- Ostatní firmy (HyroTrader, Propr, Breakout, FXIFY…) jen jako záloha, srovnání v `docs/prop-firmy.md`.

## 5. Co jsme se naučili (výzkum)
### 5.1 Rané období BTC (16.–17. 12.) – uzavřeno
- ~106 studií (`knihovna/karticky/`): order flow předpovídá BTC jen na sekundy a po poplatcích nevydělá. Intradenní BTC strategie
  ziskovou po nákladech mimo vzorek nedokládá žádný zdroj. Z té doby zůstává: **žebříček propadu** (Talyxion) a **filtr nákladů**
  (obchodovat jen když očekávaný zisk > 2× náklady).
### 5.2 Testy (stav 20. 12.)
Všechny s náklady, OOS a Monte Carlo pro prop firmu. Detail v `docs/test-*.md`. Laťka (diagnóza 17. 12., `docs/diagnoza-backtestu.md`):
FTMO do 6 měsíců potřebuje Sharpe ~1,0; štěstím projde 20–30 %. Efektivní počet pokusů projektu N ≈ 128 → laťka náhody Sharpe ~0,98–1,0.
| Strategie | Výsledek |
|---|---|
| S1 Shen večerní momentum (BTC 1 min) | NEPROŠLA: −7 až −8 bp/obchod, Sharpe ~−2 |
| 9 208 kombinací nástrojů (BTC 1 min) | NEPROŠLO: 0 vítězů |
| S5 Duyův VWAP odraz | NEPROŠLA: −0,68 R/obchod, Sharpe −2,1 |
| Hull Suite (denní) | nepřidává nic proti MA50 |
| S6 denní trend MA50 long/short (BTC, ETH) | NEPROŠLA (2/5): Sharpe ~0,67, DD < 6 %, výnos ~3,5 %/rok |
| S7 trend + carry, cílová vol (BTC+ETH) | NEPROŠLA (1/9): Sharpe ~0,3, PBO 0,90 |
| S8 = S6 na NQ 2010–2026 | NEPROŠLA: Sharpe −0,10 |
| S9 denní trend na 30 futures trzích | NEPROŠLA: portfolio Sharpe −0,72 / −0,54 (Moskowitz) |
| S10 ORB + velký gap (NQ) | NEPROŠLA (2/6): efekt gapu je, po nákladech nevydělá |
| S11 momentum poslední půlhodiny (NQ, Baltussen) | NEPROŠLA (0/9): hrubě 0,4 bp vs náklady 2 bp |
| Rychlé kontroly NQ (přelom měsíce, převažování, −2σ) | fungovalo do 2019, po 2020 zmizelo |
| Replikace NBER převažování 60/40 (ES vs ZN) | slibné na futures: Sharpe 0,99 (po zveřejnění 0,43–0,50) |
| S12 převažování na FTMO CFD US500 | NEPROŠLA (1/10): swap CFD sní výhodu, FTMO nemá dluhopisy |
| S13 / S13 v2 převažování v seanci (ES) | NEPROŠLY (1/7, 3/10): čistý Sharpe 0,07–0,16. Převažování uzavřeno |
| **S14 „pásmo šumu“ intradenní momentum (NQ, Zarattini 2024)** | **NEPROŠLA 6/8, ale NEJLEPŠÍ dosud**: OOS 2019–11/2025 Sharpe 1,21 po nákladech (t 3,1), ~17,6 %/rok, DD 15 %, permutace p 0,0008, 2× náklady 1,02. Chybí: DSR 0,73 (laťka náhody 0,99) a FTMO 6 měs. (chybně malá velikost). Varování: 2010–18 jen 0,25 → možná režim |
| S15 IBS / Turnaround Tuesday (NQ, Instagram) | NEPROŠLY (3/7, 4/7): čísla z reelu sedí, ale IBS = hlavně beta, TT malý výnos; FTMO ~0 % |
| S16 zlato kanál 175 h / USD/JPY denní rozsah (Instagram) | NEPROŠLY (1/7, 3/7): PF 1,00 a 1,08, „10 z 11 let ziskových“ nesedí (4/10, 6/10) |
| **S14b = S14 na NQ + ES, velikost pro FTMO** (`docs/test-s14b.md`) | **NEPROŠLA 7/10**, audit bez chyby. Portfolio OOS Sharpe 1,06 (t 2,78), ES jen 0,76 a v IS −1,10, DSR 0,59. FTMO bez termínu 99,5 %, ale do 6 měsíců 0,02 %, do roku 2,7 % → výhoda je malá a pomalá. Mechanismus: zisk hlavně long (4,9 vs 1,2 bp) a ve dnech s velkým pohybem od včerejška (horní třetina 7,4 bp vs dolní 0,3 bp) |
| **S14c = S14 + A velikost podle síly dne / B dny zpráv / C posun stopu** (`docs/test-s14c.md`) | Všechny NEPROŠLY. **A nejsilnější stopa:** IS 0,25 → 0,66 (p 0,0003), OOS 1,33, FTMO do roka 3 → 10,6 %, ale DSR 0,80 a expozice IS 0,93 mimo pásmo. B (zprávy) a C (stop do zisku) beze změny |
| **S14d = D bez stopu / A2 opravená expozice** (`docs/test-s14d.md`) | D horší: OOS 0,80 vs. 1,21, max DD 13,7 vs. 6,3 % → stop zůstává. A2 = stejný Sharpe jako A (OOS 1,33), FTMO 10,6 %, DSR 0,80 → NEPROŠLA 6/8, holdout zavřený. Audit po testu čistý |
| **S14e = risk pravidla R1 denní stop −1,5 % / R2 ½ riziko od −3 % / R3 pauza −5 %** (`docs/test-s14e.md`) | DOPLNIT DŮKAZ (OOS bez dnů pod −3 %). IS: ztráta financovaného účtu 8,9 → 0,5 %, výnos stejný; projití challenge beze změny (~3 %). R2 nese efekt; R3 v challenge jen mění porušení na pauzu. Návrh: R1+R2 do paperu |
| S18 přelom měsíce US500 | STAŽENO před testem: stejný efekt už zamítla rychlá kontrola 18. 12. (chyba postupu v journal/chyby.md) |
| Měnový carry (rešerše 21. 12.) | ZAMÍTNUT bez testu: swap FTMO vyplácí max ~1,5 %/rok (API FTMO) |
| **S19 = S14 na zlatě, nová data 2010–2019** (`docs/test-s19.md`) | **NEPROŠLO**: Sharpe −0,02, 2× náklady −0,85, p 0,52. Zlato 0,41 v 2020–25 byl režim → simulace S17 (NQ + zlato 43 %) padá. Audit potvrdil |
| **S14f = S14 s opraveným vstupem podle studie** (`docs/test-s14f.md`, `docs/audit-s14-vs-studie.md`) | **NOVÝ ZÁKLAD**, 6/8: chyba kódu (13 % longů pod VWAP, 11 % zavřít+hned otevřít) opravena. OOS 1,33 (t 3,41), IS 0,46, DSR 0,82, 2× náklady 1,16, po zveřejnění 0,99. Paper běží na S14f od 21. 12. |
| S14g walk-forward S14f (`docs/test-s14g.md`) | **pevná zůstává**: 2013–11/2025 WF 1,16 vs 1,01 (p 0,14), 2019+ 1,26 vs 1,33, 2020–11/2025 1,33 vs 1,48; klouzavé okno od 2022 honilo krátká okna. |
| S20 S14f na Nikkei NKD, Tokio (`docs/test-s20.md`) | **neprošla**: čistě −1,03, hrubě 0,95 (nezávislé na NQ, korelace ~0); náklady NKD 2,7–4,2 bp/stranu. Bod nuly ~0,7 ticku → jen kdyby FTMO JP225 spread ≤ ~3 body. |
| S21 S14f + potvrzení ES (`docs/test-s21.md`) | **neprošla**: IS 0,75 vs 0,46, ale OOS 1,21 vs 1,34, 2023–25 1,01 vs 1,50; challenge do roka 62 vs 70 %. Další filtry nezkoušet. |
| Soulad S14f s FTMO (`docs/ftmo-soulad-s14f.md`, 21. 12. 12:10) | pravidlo „gap trading“: v pátek/před svátkem ≤ 2 h před zavřením US100 (22:50 CET) žádný vstup → bez vstupu 15:00/15:30 ET; v den FOMC flat od 13:30 ET. Cena Sharpe od 2020 1,44→1,40. Zapojeno do paperu. Consistency u výplat 2-Step nejasné (zeptat se podpory). |
| Report S14f (Claude Doc https://claude.ai/artifact/EtBEghceBfbx4b2JYrGjb2, `scripts/report_s14f.py`) | 1 % denní vol, stop −2 %: 2010–26 Sharpe 0,83 (2× náklady 0,39), 2020+ 1,37 (1,24), 2010–19 0,46 (−0,20); max DD −29 % (2× −59 %), 2020+ −14 %; RR 2,0, úspěšnost 38 %, PF 1,22; měsíční tabulka `vysledky/report_s14f_mesice_*.csv`. |
| S24 S14f na Dow YM a Russell RTY (`docs/test-s24.md`) | **neprošla**: OOS YM 0,04 (hrubě 0,41), RTY −0,71; motor ověřen na NQ (1,32). Výhoda S14f je specifická pro Nasdaq. Komodity zamítnuty předem (náklady 1,3–2 % denního rozpětí). N = 131, kredit Databento ~12 USD. |
| S26 návrat do value area po neúspěšném průrazu, NQ (video IQ Capital, `docs/test-s26.md`) | **neprošla 0/5**: OOS −0,01 (hrubě 0,48), IS −2,57, 2× náklady −0,49, korelace s S14f −0,03, portfolio horší (0,51 vs 1,19). Mean reversion po průrazu na NQ nefunguje. N = 133. |
| **S27 obrat po dni se zápornou gammou dealerů, NQ přes noc** (opční tok, `docs/test-s27.md`) | **neprošla 6/8**, ale nejslibnější druhý zdroj zisku: OOS 0,88 (2× náklady 0,83), IS 0,21, korelace s S14f 0,12, součet 1,18 vs 1,05. Chybí DSR (0,34) a FTMO (víc porušení). Jen ~30 epizod, 10 nocí nese většinu zisku, od 2023 slabá. Žádné varianty. N = 134. **Rok 12/2025–11/2026 (jeden běh 22. 12.): jen 5 nocí, −0,8 %, součet 0,98 vs 1,06.** Obchoduje hlavně v krizích (76 nocí v 2022, 0 v 2024) → jako doplněk pro ztrátové měsíce nepoužitelná. |
| **S28 návrat dolaru kolem denních fixingů** (EUR, JPY, GBP; Krohn a kol. 2024, `docs/test-s28.md`) | **neprošla 0/8**: 2013–19 Sharpe 1,61, ale 2020–26 −0,38 (hrubě 0,15). Efekt po konci vzorku studie zmizel. ~470 obchodů/rok, korelace s S14f 0, součet horší (0,74 vs 1,22). N = 139. Minutová data měn 2012–11/2026 v `/mnt/project-files/data/s28/` (UTC, zóny už viděné). |
| **S29 pásmo šumu na DAX a dalších indexech** (data zdarma HistData, `docs/test-s29.md`) | **DAX prošel 5/5, těsně**: čistě 0,48 (od 2019 0,35, 2× náklady 0,21, p 0,033), korelace s NQ 0,09. S dopočtem díry 2020–23 spíš 0,27–0,38. Koš DAX + Francie + Británie neprošel (−0,22). Hrubě 6 indexů 0,85 (p 0,0001). Hongkong hrubě 1,17, čistě −0,10 při odhadnutém spreadu 9 b → má smysl jen při spreadu ≤ ~4 b. |
| **S30 „Frankfurt + New York“** = S14f na NQ (⅔) + DAX (⅓) + pravidla rizika (`docs/test-s30.md`) | **KANDIDÁT 5/5**: Sharpe 1,11 vs 1,05, od 2019 0,91 vs 0,88, ztrátové měsíce od 2019 34 vs 44 %, rok 12/2025–11/2026 1,23 vs 1,12. Challenge do roka s opakováním po srážce 65,0 % (S14f starý plán 56,4, S14f nová pravidla 64,6). **Audit: lepší než S14f prokazatelně není**, bez dat DAX chybí 6/2020–12/2023, kdy S14f měla 1,58; s doplněnou dírou od 2019 S30 0,93–1,08 vs S14f 1,20. Jen stín v paperu. **N = 199.** |
| **S31 = DAX a S30 na úplných datech** (díra 2020–23 z brokera FXOpen, `docs/test-s31.md`) | DAX sám 5/5: 0,45 (doplněná léta 0,38). **S30 vs S14f 1/4: nastejno** (1,20 vs 1,15, od 2019 1,21 vs 1,20, propad od 2019 21,2 vs 20,1 %, challenge po srážce 64,6 vs 63,1 %). Základ zůstává S14f, S30 jen stín. Platí místo odhadu díry v řádku S30. **N = 201.** |
| **S40 předpověď počasí → zemní plyn** (první test, který nestojí na ceně; NOAA zdarma, `docs/test-s40.md`) | **neprošla 4/6**: hrubý Sharpe 0,76 (2010–19) → 0,75 (12/2020–12/2026, nevidělo se), čistě 0,63, t jen 1,88, DSR 0,11. Na FTMO −0,12 kvůli swapu plynu, smysl jen na vlastním futures účtu. Žádné varianty. N = 221. |
| **S33 ropa uvnitř dne, pravidla S14f** (`docs/test-s33.md`) | **neprošla 1/6**: hrubý Sharpe 1,37 do 2018, ale −0,38 v letech 2019–11/2026 (čistě −1,17). Uzavřeno. Předtím 53 variant doplňku S14f bez úspěchu. N = 278. |
| **S41 počasí na topném oleji, kukuřici a sóji** (`docs/POSTUP.md`) | zamítnuto ve vývoji 2010–19: součet −0,18. |
| **S42 ranní směr podle VWAP na NQ** (pravidlo z TikToku vantxr, `runs/S42-soud/verdikt.md`) | **zamítnuto soudem před testem** 23. 12.: první pohled 2019–11/2026 čistě 0,84, laťka chce ~1,73; není doložené, kdo ráno prodělává; výsledek by nic nezměnil. +1 do N za první pohled (304). |
| **S43 upravený model vantxr** (jen dny, kdy je cena v 9:34 aspoň 0,3 rozpětí od VWAP; `docs/test-s43.md`) | **neprošla 3/5**: 2019–11/2026 čistě 1,05 (S14f 1,06), 2× náklady 0,87, DSR 0,44. Korelace s S14f 0,19, spolu 1,38, ale p 0,13. Vydělává ve stejných velkých dnech jako S14f. Neladit, N = 329. Od 23. 12. běží jen jako stín v paperu (Duyova výjimka). |
| **S32 = S14f s velikostí podle síly dne a směru noci** (0,5× až 1,5×, `docs/test-s32.md`) | Vybráno na 7 cizích trzích (p 0,002), ne na Nasdaqu. NQ 2019–11/2026 Sharpe **1,36 vs 1,23**, celé 1,43 vs 1,19, lepší i při 2× nákladech a po zveřejnění studie. **Zamčený test ale 3/6 → neprošla** (p 0,14, propad 20,7 vs 19,7 %, challenge po srážce 62,4 vs 63,4 %; rok 2025 −0,59 vs 0,30). Základ zůstává S14f, S32 stín v paperu, nepřelaďovat. **N = 212.** Nižší náklady (0,375 b místo 0,975 b, futures) by S14f zvedly na 1,35. |
| **KR1 krypto top 10** (trend, nákup po likvidacích, short nových mincí proti BTC, `docs/test-kr1.md`) | Nohy samy **neprošly** (OOS 0,11 / 1,50 a pak 0,12 v zamčeném roce / 0,56). Součet K **KANDIDÁT**: 2024–11/2025 1,16, 12/2025–11/2026 1,05, korelace s S14f 0,07, ale DSR 0,03–0,08, bez 10 nejlepších dnů 0,20 a na FTMO nejde (swap 30 % ročně). Do paperu ne. **N = 348** (před sloučením vláken). Test vždy na tehdejší top 10, ne dnešní (trend 1,43 vs 0,64). |
| **TikTok 10 signálů** (N19) | Pravda: na BTC 42–56 % správně, po poplatku 0 ziskových; na indexech a zlatu ~50 %. AI „Theta“ 74 % = nejspíš únik dat. |
| **SV1 = strategie z Duyových videí** (`docs/test-sv1-videa.md`) | **Neprošlo.** Nákup propadu nad 200denním průměrem na 4 US indexech 5/7: čistý Sharpe 0,44 (2010–2026), korelace s S14f −0,09, nejlepší tvar doplňku, ale slabý. Rotherův VWAP scalping na ES prodělává ve všech 9 variantách i s jeho filtrem VIX (44–54 % výher místo 75–80 %). GARCH video = velikost pozice, tu máme. |
| **SV2 = lineární regrese slabých signálů** (nápad z Quant Model Tier Listu, `docs/test-sv2-regrese.md`) | **neprošla 2/7**: čistý Sharpe 0,09, 98 % dnů long, tedy držení indexu mínus swap. S S14f horší (1,06 vs 1,19). N = 237 na větvi HLAVNÍ CHAT, vlákna se musí sečíst. |
| **S33 = hledání doplňku S14f** (8 rodin, 53 variant, `docs/test-s33.md`) | **Neprošlo nic** (výběr na datech do 2018). Sázka na klid nevydělává přes cenu ani přes prodej opcí. Jediná stopa ropa WTI uvnitř dne: hrubě 1,4, na burze 0,6–0,8, na FTMO −0,95 (spread 8 centů). Soud ji odložil, data od 2019 otevřena 23. 12., viz řádek o ropě výš. N 274. |
| **S51 = model na klidné dny na NQ vedle S14f** (Duyův nápad, 3 pravidla, `docs/test-s51.md`) | **Neprošlo nic** (jen 2013–2018). Nejlepší: v 10:30 proti pohybu, čistě 0,36, po 2016 nula. S dokonalou znalostí klidného dne by to bylo 1,7–2,1, s dnešním odhadem (AUC 0,71) to nestačí. Znovu jen když AI dosáhne AUC kolem 0,8. S14f v předpovězeném klidu neprodělává. N 533. |
| **Tým 2 = S14f + Twin průlom + S43 + S27 + DAX** (modely kryjí mezery, `docs/test-tym2.md`) | **Neprošel.** Sharpe od 2019 1,72 proti 1,10, 2011–18 0,93 proti 1,12, p 0,165. Vypínání modelů podle 12 měsíců nepomohlo. Klidné dny (42 %) nekryje nikdo. |
| **VD1/VD2 = předpovídací bot pro S14f** (Duyův nápad: AI starší než data, `docs/test-velky-den.md`) | **Neprošlo.** AI z dubna 2025 velké dny nepoznala (AUC 0,46), S14f s ní 0,26 vs 0,35 (6/2025–11/2026). Číselný model bez AI 0,70, lepší než náhoda v 94,2 % (laťka 95): jen stopa. Dnešní AI se měří dopředu. N +4 |
| **S50 model na akciích** (28 pravidel, 2005–2018, `docs/test-s50.md`) | **Neprošlo nic.** Víc slabých signálů na 500 akciích čistě 0,53. Akcie uvnitř dne hrubě 2,6, ale zisk 3–4 bp na stranu sní náklady. Nejlepší: šíře trhu jako signál pro index (J1) čistě 1,13, k S14f ale přidá jen 0,04–0,07. Na 2019–3/2026 pak J1 NEPROŠLA, viz řádek níže. |
| **J1 šíře trhu na 2019–3/2026** (jeden test, `docs/test-j1.md`) | **NEPROŠLA 0/6.** Čistý Sharpe −0,44, hrubě −0,13 (2005–2018 1,01). S14f by zhoršila z 1,00 na 0,63. Stovky akcií nepřidaly nic proti samotnému indexu. Konec, bez variant. N = 358. |
| **N20 strategie Vader z TikToku** (15 z 22, `docs/test-n20.md`) | **Neprošlo nic (0 z 15).** Eclipse 3/5 = S14f jen na long, přidá +0,18 / +0,09, p 0,14. Legion, Sovereign, Reaper nejdou zopakovat. Nekupovat, dál neladit. N 373. |
| **Tým S14f + 5 strategií Vader (+ S43)** (`docs/test-tym.md`) | **NEPROŠLO 2/6.** Při stejném riziku od 2020 +13 / +23 % zisku, 2010–2019 −14 / −3 %, p 0,47 / 0,19. Výběr bez znalosti budoucnosti 1,01 proti S14f 1,14. Neladit. N 383. |
| **N21 průlom prvních 30 minut NQ** (reel @thatonequant, vítěz ze 100 000 verzí, `docs/test-n21.md`) | **NEPROŠLO 0/5.** 2023–24 Sharpe 1,99 (tam vybráno), 2010–22 −0,43, 2025–26 0,03. Čísla z videa sedí, autor sám ukazuje přeučení. Ranní průlomy NQ uzavřené (S10, N20, N21). N 384. |
| **N22 „kontext, místo, potvrzení“** (TikTok @tradingelder, návrat k včerejší value area, `docs/test-n22.md`) | **NEPROŠLO 0/5** na ES i NQ. Sharpe ES −1,68 / −1,25, NQ −0,61 / −0,54, prodělává i bez nákladů. Potvrzení podle skutečných nákupů a prodejů (BTC) oproti odhadu ze svíček nic nepřidá. Návraty k value area uzavřené (S26, N22). N 391. |
| **N23 „Twin Continuation“** (TikTok @matfinaps, průlom swingu + ranní momentum na NQ, `docs/test-n23.md`) | **NEPROŠLO 1/5**, kopie ale sedí na 13 z 13 jeho obchodů. Po nákladech FTMO Sharpe 2010–17 −0,26, od 2018 1,58 (autor starší roky neukazuje). Se S14f korelace 0,34, přínos −0,38 / +0,42. Průlom na S&P od 2018 t 3,1, Dow a Russell slabé. Pět úprav průlomu neprošlo, nejlepší menší stop 2 × ATR (0,12 / 1,11, na S&P lepší v obou obdobích). Dál neladit. Od 24. 12. 2026 běží jako stín v paperu ve dvou verzích (`docs/twin-stin.md`), verdikt po 100 obchodech. N 575. |
| S23 větší pozice ×1,5 v den reakce na výsledky 7 megafirem (`docs/test-s23.md`) | **KANDIDÁT**: 5/5 srovnání (2019+ 1,11→1,18 při 2× nákladech, challenge 61→63,5 %), DSR 0,68. Jen stín v paperu (`ucet_S23_pct`), rozhodne paper. N = 129. |
| S22 S14f (opravený vstup) na zlatě (`docs/test-s22.md`) | **neprošla**: čistě 0,22 (poloviny −0,01/0,45), hrubě 0,88, 2× náklady −0,44. Zlato i Nikkei mají hrubý signál, ale náklady ho sní → rozhodne spread na FTMO. |
| **S14f na zamčeném roce 12/2025–11/2026** (`docs/test-s14f-holdout.md`) | **POTVRZENO**: Sharpe 1,19 (2× náklady 1,11; NQ držení 0,28), interval −0,17–2,29. FTMO 0,5–0,75 % s R1+R2: +7,5/+11,4 %, DD −4,1/−6,2 %, fáze 1 nedokončena. Holdout spotřebován. |
| Video ER + logistická regrese (PR 17) | zamítnuto soudem: OOS AUC 0,529 (≈ hod mincí) |
| Simulace S14 na NQ + zlato 2020–11/2025 (PR 20, otevřený) | Sharpe 1,35 (pod laťkou ~1,6), ~1 %/měsíc, max. propad 7,6 %, 69 % zelených měsíců, FTMO do roka 43 %. Doporučení: challenge zatím nekupovat |
**Závěr:** intradenní order flow na BTC i denní trend selhaly. Jediná potvrzená strategie je **S14f** na Nasdaqu. Další krok viz sekce 0.
### 5.3 Nástroje order flow / gamma (16. 12.)
- Slovník a manuály: `knihovna/slovnik-nastroju.md`, `knihovna/v5-manual-nastroju.md`, `knihovna/nastroje-prakticky.md`.
- Hlavní poznatek: prodejci nástrojů úspěšnost nedokládají. Nástroje použít jako **filtr režimu a místa vstupu**, ne jako signál.
  9 208 kombinací nástrojů na BTC = 0 vítězů (`knihovna/v6-kombinace.md`).

### 5.5 Neověřené zdroje (TikTok @zscored aj.) → `knihovna/v7-poznatky-zscored.md`
Neověřený zdroj = hypotéza. Dohledáme původní studii, otestujeme, a teprve pak použijeme.
**Postup a známky A–E:** `knihovna/neoverene/POSTUP-OVERENI.md`, **registr všech kusů:** `knihovna/neoverene/REGISTR.md`
(vlastní vlákno „Ověřovat neověřené zdroje z TikToku“). Omyly jdou do `journal/chyby.md` jako poučení.
16 převzatých zásad ze série @zscored, hlavní:
- Order flow a heatmapa jen jako kontext. „Zdi“ v knize nejsou závazek (rušení, víc burz).
- Výhodu hledat u **nucených účastníků** (likvidace, funding, expirace, ETF toky) a v tom, co velké firmy nechtějí:
  **držet riziko delší dobu**. Rychlostí nikdy nevyhrajeme.
- Prop účet = pohlcující hranice → optimalizovat **přežití**. Každá simulace se srovnává se **strategií bez výhody**.
- **Počítat všechny pokusy v projektu** (zatím > 9 250) pro opravený Sharpe. Hezká křivka nic nedokazuje.
- **Šíře:** stejná pravidla na více trzích. ML jen na volatilitu a režim, ne na předpověď dalšího ticku.
- Stres test skluzu stopek 5/20/50 bp (likvidita mizí při prudkém pohybu).

### 5.5b Kvantová znalostní báze (`knihovna/kvant/`)
- Studijní cykly na pokyn „Pokračuj“ / „Uč se dál“: navázat na „Otevřené otázky“ poslední kapitoly, jen volné zdroje, žádné testy.
- Hotovo 17. 12.: kapitoly 01–13 (LOB, propagátor, Kyle/GM/PIN/VPIN, market making, exekuce, Hawkes, fronty, HFT a latence, statistika přeučení, rozhodování a Kelly, stochastický počet, nízkolatenční architektura, opce a vol surface). Kap. 02–13 čteny přes výtahy → další cyklus = ověření rovnic proti originálům (kap. 14), pak 15+ podle README.
- Klíčové pro projekt: laťka Sharpe z náhody roste s počtem pokusů (kap. 09); efektivní N projektu je dnes ~113 (korelované pokusy), viz 5.2. Kelly je horní mez, u prop účtu s bariérou menší sázka – kap. 10.

### 5.6 Mozek vs. reflexy (rychlost)
- Claude (jazykový model) **nikdy nebude obchodovat v mikro- ani milisekundách**: síť + výpočet = stovky ms až sekundy.
  Ověřeno 17. 12. (registr N2): světlo ve vlákně 5 µs/km, Praha–USA tam a zpět ≥ 70–90 ms (ODHAD vzdálenosti),
  Claude Haiku 4.5 cca 0,7–1,0 s do prvního slova (Artificial Analysis), s přemýšlením 10–19 s.
  Claude tedy smí rozhodovat jen tam, kde jedno rozhodnutí platí hodiny až dny.
- Proto (`docs/ARCHITEKTURA.md`): **kód = reflexy** (vstup, stop, limity prop firmy, ms), **Claude = mozek**
  (píše a testuje kód, ráno nastaví režim, večer rozebere chyby). HFT dělají malé ML modely v C++/FPGA u burzy, to není naše hra.
- Na denním grafu rychlost nehraje roli. „Zrychlení“ pro nás = **rychlejší výzkum** (skripty, automatické testy, hotový
  motor backtestu, který přijme nové pravidlo a za minuty vrátí verdikt), ne rychlejší obchody.

### 5.7 Postup a nové nástroje (18.–20. 12.)
- **Soud strategií** (`.claude/agents/obhajce|zalobce|soudce.md`, skill `/soud`, PR 8): obhájce a žalobce paralelně, soudce rozhodne.
  Běží před testem (návrh) i po něm. U S14–S16 vynechán kvůli šetření tokenů → u S14b ho spustit.
- **Agent /quant** (quant researcher, PR 9): hledá studie a předá 1–3 kandidáty. Nejdřív rychlá kontrola hrubý zisk vs náklady, pak soud a test.
- **Pravidla testu:** předregistrace zamčená commitem před během, holdout (poslední rok dat) se otevírá jen při splnění všech kritérií,
  pravidla se po testu nepřelaďují, počítadlo pokusů N pro deflated Sharpe, chyby do `journal/chyby.md`.
- **Videa:** neurotrader888 MCPT (permutační test celé optimalizace, `docs/mcpt-permutacni-test.md`), QuantPad (`docs/videa-quantpad.md`),
  kanál **@vaclavkuchryk** (31 videí, `docs/videa-kuchryk.md`, PR 8): hlavní myšlenka **portfolio mnoha nekorelovaných strategií**
  („s jednou strategií nemáš šanci“), stop podle typu strategie, výstup rozhoduje, prop firmy reálně projde ~5–10 %.
- **TikTok @kovaalpha** (celý účet, 54 sérií, 333 slidů, `knihovna/neoverene/kovaalpha-ucet.md`, PR 11): čísla nevymýšlí, ale vybírá
  nejlepší výsledky. Z něj N7 = ORB na „akciích ve hře“ (Zarattini, Barbon, Aziz 2024; netestováno, potřebuje data akcií)
  a kandidát „pásmo šumu“ → S14.
- **Instagram @danielbuilds.ai:** 4 strategie → S15 a S16, všechny neprošly.
- **Jiné AI (Gemini, ChatGPT, 18. 12.):** projekt „nejistý, ale smysluplný“; challenge zatím nekupovat, audit kódu, alternativa Topstep.

- **Instagram/TikTok 20. 12. večer** (`knihovna/neoverene/REGISTR.md` N10–N17): 5 chyb backtestu (@jantje.algo, oficiální zdroj TradingView support 43000614705 + Pine Repainting), knihovny PySR/arch/MAPIE (arch = test SPA „nejlepší z N je štěstí?“), informační koeficient (Grinold 1989: IC 0,05 vydělá jen na tisících akcií), 6 typů strategií, datové zdroje (FRED). Žádná nová testovatelná výhoda.
- **TikTok účty „NQ + zlato“ (Quantis, VNTR), N16–N17, známka C:** jen backtest, vyladěno na trend 2024–26, VNTR propad −20,7k a denní stop „není v kódu bota“. 23. 12. prověřen celý účet VNTR: „LIVE“ = Topstep Practice, zlatá část před 2025 po nákladech ztrátová, Nasdaq část (VWAP v 9:35) od 2019 čistý Sharpe 0,84 na FTMO, korelace s S14f 0,25 = řádný test S42 zamítl soud ještě před spuštěním (REGISTR, N17 podruhé).
- **FTMO limit:** max. 400 000 USD na obchodníka/strategii, podíl na zisku až 90 % (ftmo.com/en/faq/how-many-accounts-can-i-have/, 20. 12.).
- **Data:** zlato GC 1m 2019-11..2026-11 v `/mnt/project-files/data/s17/gc_1m.parquet` (9,03 USD; kredit Databento ~69 USD; klíč jen ve vlákně „Spustit test S9“). Holdout 12/2025–11/2026 stále zamčený (Duy potvrdil 20. 12.).
- **PR:** 18, 19 sloučeny; 20 (S17) otevřený; konflikty PR 1, 2, 3, 13 vyřešeny 20. 12.

### 5.8 Lekce 20. 12. večer (Duyovy otázky)
- **Jednoduchost vyhrává** (ověřeno): naivní 1/N porazilo 14 optimalizovaných modelů mimo vzorek (DeMiguel, Garlappi, Uppal 2009,
  https://doi.org/10.1093/rfs/hhm075). Čím víc parametrů a pokusů, tím víc přeučení (Bailey, Borwein, López de Prado 2016,
  https://doi.org/10.21314/jcf.2016.322). → Pravidlo v `CLAUDE.md`: málo parametrů, každý pokus do N.
- **Velikost pozice:** zatím stejná logika pro všechny obchody (cílová volatilita, Moreira & Muir 2017). Data S14b ale ukazují, že
  „kvalitní“ dny (velký pohyb od včerejšího close) vydělávají ~25× víc → kandidát na velikost podle kvality, jen přes novou předregistraci.
- **Makro a zprávy:** dny zpráv CPI/NFP/FOMC nesou velkou část výnosu akcií (Savor & Wilson 2013, https://doi.org/10.1017/s002210901300015x).
  Kandidát: větší velikost / filtr v dny zpráv, otestovat na S14 (kalendář FOMC z federalreserve.gov).
- **Stop-loss:** S14 má trailing výstup na max(UB, VWAP), to je stop. Momentum stop potřebuje, mean reversion často ne (Kaminski & Lo 2014,
  https://doi.org/10.1016/j.finmar.2013.07.001). Na prop účtu s denním limitem 3 % je tvrdý stop povinný v každém případě.
- **RR S14** (`vysledky/s14_obchody.csv`, 3 473 obchodů 2010–11/2025): win rate 37,7 %, průměrný zisk / průměrná ztráta 1,94, profit factor 1,17.
- **Odkazy 20. 12.** (`/mnt/project-files/odkazy/2026-12-20-odkazy-1.md`, `-2.md`): bereme ml-quant.com (zdroj studií), nákladový model
  Bacidore (½ spreadu + σ·√(objem/obrat)), náhodné vstupy jako kontrolní skupina. HFT články pro nás nic.

### 5.9 Lekce 21. 12.
- **Zprávy (Duy 20:02):** S14f zprávy nečte, vidí je v ceně. Velké dny (např. 9. 4. 2025 cla, +10,4 %) jsou dny zpráv a nesou zisk. Velikost podle
  zpráv: S14c (dny CPI/Fed) nic, S23 (výsledky top-7 firem 1,5×) malé zlepšení, běží jako stín. Ruční zásahy podle titulků = největší riziko (vynechá velký den).
- **Order flow / option flow:** S14f nepoužívá (jen 1m OHLCV + VWAP). OFI (Cont 2011) na NQ předpovídá jen okamžitě; gamma dealerů: denní historie GEX od 2011 je veřejná (SqueezeMetrics, podmínky omezují soustavné stahování), test S27 viz §5.2.
- **Videa (6 kanálů, 180/308 zhlédnuto):** do pravidel nic nového, jen potvrzení postupu (živě ~3× horší než backtest, velikost rozhoduje, kill pravidla předem).
  Jediný kandidát S26 (návrat do value area) NEPROŠEL → mean reversion po průrazu na NQ nefunguje; průrazy spíš pokračují (proto funguje S14f).
- Velikost pozice nemění Sharpe; zvyšuje zisk i riziko stejně. FTMO projití zvedne jen silnější/další výhoda nebo pojistky, které dovolí větší velikost bez porušení (R1+R2).
- Stop posouvaný s VWAP/pásmem je součást výhody S14 (bez stopu OOS 0,80, propad 2×); posun do zisku navíc nic nepřidá.
- Než navrhnu nápad, zkontrolovat MOZEK §5.2 a docs/ (S18 už byl zamítnutý). Simulace bez testu na neviděných datech je hypotéza (S17 → S19 padla).
- FTMO swap zabíjí carry a držení indexu přes noc; intradenní strategie swap neplatí.
- **Kde je FTMO levné (23. 12., `docs/ftmo-spready.md`, `scripts/naklady_ftmo.py`):** náklad tam i zpět jako podíl denního pohybu: US100 0,5 %, GER40 0,6 %, US30 0,7 %, zlato 1,1 %,
  US500 a JP225 1,2 %, měny 2–2,4 %, ropa a stříbro 3–4 %, krypto ~8 %. S14f se skutečným spreadem od 2019: US100 1,28, GER40 0,37, ostatní ≤ 0,2. Nízký spread je podmínka, ne zdroj zisku.

### 5.10 Závěry 22. 12. (všechna vlákna)
- **Základ zůstává S14f. Do paperu nejde nic nového.** Duy 10:37: do paperu jen model, který projde backtestem, přežije pokus o zabití a doplňuje slabiny S14f. S30 a S32 dál neřešit.
- **Druhý model není podmínka projití.** S14f s opatrným Sharpe 0,8: jeden pokus do roka 47 %, bez limitu 55 %, s opakováním 61 % do roka a 91 % do dvou let. Samotné štěstí s opakováním 33 % do roka. (Vše ODHAD ze simulace.)
- **Klidné dny nejsou chyba S14f, ale cena za velké dny.** Stejný tvar dá pásmo i na náhodné ceně. Doplněk hodnotit podle společného účtu a korelace.
- **S33** (QUANT RESEARCHER, 8 rodin, 53 variant): nic. Jediná stopa je ropa WTI uvnitř dne: hrubě ~1,4, na burze 0,6–0,8, na FTMO −0,95 (spread 8 centů). **23. 12. rozhodující test ropy na 2019–11/2026 neprošel (1/6, hrubě −0,38) → uzavřeno.**
- **KR1 krypto top 10** (PR 57): nohy samy neprošly; součet 1,16 a 1,05, ale bez 10 nejlepších dnů 0,20 a swap FTMO 30 % ročně. Do paperu ne. TikTok s 10 signály: po poplatcích nevydělá žádný.
- **S40 předpověď počasí → zemní plyn** (PR 55): 4/6 neprošla, čistě 0,63, na FTMO −0,12. Hrubý efekt se na nových letech zopakoval (0,76 → 0,75). Uzavřeno, stejné pravidlo lze jednou spočítat na roce 2027. Na topném oleji, kukuřici a sóji efekt není (S41, 23. 12.).
- **S27 na roce 2026:** jen 5 nocí, −0,8 % → jako doplněk uzavřeno.
- **Futures prop firmy** jsou pro S14f horší než FTMO 2-Step 100k: nejlepší +1,7 tis. vs. +8,7 tis. USD na účet za 24 měsíců (ODHAD).
- **Spread US100 při otevření New Yorku** (16:00–16:15) 1,45 bodu, stejně jako Duyova měření. Nezměřený zůstává jen skluz.
- **Nová cesta mimo trading:** turnaje předpovědí jen pro AI (Metaculus, zdarma). Bot je napsaný a vypnutý, rozhoduje Duy.
- **Počet pokusů N se musí sčítat přes vlákna:** po sloučení S27, S40, SV1, SV2 a S33, S41 a ropy je N = 303 (s prvním pohledem S42 a s S43 329), s kryptem KR1, J1, Vader (N20), N21, N22, S51, N23, Tým 2 a VD1/VD2 je N = 582 (23. 12.). Registry při slučování spojit, nepřepisovat.
- Lekce: spread změřit před zamčením nákladů; podezřele dobrý výsledek = nejdřív hledat chybějící data; víc než 5 velkých agentů naráz vyčerpá limit účtu.

### 5.11 Půl roku na FTMO (23. 12.)
- Se S14f (opatrně 0,8) a dnešní velikostí 1,25 % je šance do půl roku jen asi 25 % i s opakováním; při 2 % asi 50 % a průměrně 1,7 pokusu; bez výhody 30 % (ODHAD, `docs/test-s50.md`). Do půl roku rozhoduje velikost víc než model.
- S14f + S43 (korelace 0,19, spolu 1,38 na 2019–11/2026, přínos neprokázán, p 0,13): po stejné srážce asi Sharpe 1,0, při 2 % asi 57 % do půl roku (ODHAD).
- Prop firmy s akciemi nejsou pro široký model vhodné (`docs/test-s50.md`).

### 5.12 Velikost sázky a propad (23. 12., ROZHODNUTO: „Střed“)
- **Platí (Duy 16:16):** 0,75 % vol v obou fázích, stop obchodu i dne −1,5 %, funded 0,50 %. První pokus do 3 let 67–74 % proti 56–63 % u dosavadních 1,25 / 1,00 % (Sharpe 0,86, ODHAD), medián 11–15 místo 6–8 měsíců. `docs/risk-plan-challenge.md`.
- Opatrná varianta 0,50 % a stop −1 % splní pravidlo 1 % na obchod: bez limitu 81–91 %, medián ~2 roky. Do půl roku (5.11) naopak rozhoduje velká sázka, oba cíle najednou nejdou.
- Risk manažer vetoval 1,00 % se stopem −2 %. Duy pak v `ai-obchodni-tym/config/pravidla.yaml` nastavil 1.5 u denního stopu, rizika na obchod i otevřeného rizika (ověřeno 24. 12.). Limit účtu je 3 %, komentář v souboru Duy opravil 24. 12. Před každým návrhem velikosti ten soubor přečíst.
- Druhý model pomůže až od Sharpe ~0,5 při korelaci 0,19; při 0 škodí.
- **Rok 2026 se „Středem“** (`scripts/report_2026.py`, přehrání, ne test): S14f +14,7 % (propad −5,7), 5× Vader +9,9 % (−6,0), S14f + Vader +11,7 % (−4,9), s S43 +14,9 % (−5,3). Všech 15 strategií Vader v průměru +0,3 %. Challenge s S14f od 2. 1.: 2. fáze +4,1 %, se starou velikostí padla 30. 1. Report: https://claude.ai/artifact/GouNLGgjhpkdP74vonmYNW
- **Report Twin** (`scripts/report_twin.py`, `reporty/`, přehrání, ne test): 2018–26 +18,5 % ročně, 2010–17 −1,6 %, 2026 +20,6 %; bez 5 nejlepších dnů v roce od 2018 +4,5 % (S14f −0,9 %).

- **Plán krok za krokem:** `docs/plan-challenge.md` (Free Trial 4.–31. 1. 2027, podmínky koupě, pravidla za běhu, nejvýš 2 pokusy). Se „Středem“ je šance do půl roku jen 3–11 %, do roka 25–39 %, do 3 let se 2 pokusy 85–87 % (ODHAD). FTMO může účet zrušit po 30 dnech bez obchodu nebo při ztrátě 8–10 % déle než 30 dní. Koupi zatím Duy neschválil.

## 6. Data
- V souboru NQ 1 min chybí 4 pátky ročně, kdy končí kontrakt (zjištěno 23. 12. při N21, 1,6 % dnů). Týká se všech testů na něm, zatím nedoplněno.
- **NQ 1m 2010–11/2026** (Databento, zpětně upravené rolování): `/mnt/project-files/data/nq_1m_2010-2026_adj.parquet`, `docs/data-nasdaq-1m.md`.
- **30 futures trhů denně** (S9): `/mnt/project-files/data/s9/`. **ES + ZN 1h**: `data/s12f/`. **Zlato GC + 6J 1h**: `data/s16/`.
- **Databento:** z kreditu 125 USD zbývá **~12 USD** (21. 12.). Klíč je jen v `.env` vlákna „Spustit test S9“, v cloudu
  chybí (dodat jako secret). Klíč dvakrát unikl do chatu → **přegenerovat**. Každý nákup dat jen se souhlasem Duye a cenou předem.
- **Binance** (BTC/ETH 1m, aggTrades → vlastní CVD), **Deribit**, **Hyperliquid**, OpenAlex, arXiv, nber.org: zdarma.
- **YouTube** z cloudu nejde přímo → skill `watch` přes Gemini (GEMINI_API_KEY) nebo Duyův počítač.

## 7. Prostředí a nástroje
- Repo: `duylahoang04/xxx` (dříve `mf-millionaire-trading`), větev `main`. **21. 12. 2026 ověřeno: je VEŘEJNÉ**, čeká na rozhodnutí Duye (`docs/slepa-mista.md` č. 1).
  Kopie bez přepisu chatu `mf-millionaire-trading-verejne` je zatím soukromá.
- Sdílená data projektu: `/mnt/project-files/data/` (mimo git).
- Cloudové prostředí projektu: „mf-millionaire-trading“ (env_0137xpGY7LwKmpMsAK174LSa), povoleno: OpenAlex, arXiv,
  Binance, Bybit, Deribit, YouTube. Navíc nepoužívané „Obchodní výzkum (data + YouTube)“ (Duy ho může smazat).
- Notion deník: odkaz výše. Paměť projektu (Claude): `/channel_private/`, rejstřík `MEMORY.md`.
- Skills (18. 12.): 15 aktivních v `.claude/skills/` (vzorce quantdesk, riziko, Sharpe, Kelly, Monte Carlo, video). Přehled a katalog dalších: `docs/skills-prehled.md`.
- Skills (23. 12.): přibyly `ponytail` (nejmenší změna kódu) a `residual-edge-analyzer` (alfa vs. držení trhu), 4 málo používané skryty kvůli tokenům. Headroom, omniroute a Kronos nepřidány, důvody v `docs/skills-prehled.md`.
- Kronos (23. 12.): předpověď volatility NQ NEPROŠLA proti HAR (`docs/test-kronos-volatilita.md`), směr netestován. Soud: teď nedoučovat (85 %). Ostatní stažené skills: `sklad/INDEX.md`.
- Market Pulse (23. 12.): číselný model šířky výsledků za 10 dní PROŠEL 4/4 (`docs/market-pulse-model.md`, `prognozy/ciselny_model.py`). Předpovídá šířku, ne směr; čeká na turnaj 27Q1.

## 8. Otevřené otázky na Duye (starší, aktuální seznam je v sekci 0)
- Spread US100: **Duy změřil sám na webové platformě FTMO (Free Trial 200K) 21. 12. 20:15 = 1,45 bodu** (≈ 0,73/stranu = náš test 2× nákladů, Sharpe 2020+ ~1,24).
  Kontrola 21:32 = znovu 1,45 → spread hotový. Skluz změří až paper/první obchody. Platforma ukazuje čas serveru UTC+2 (o 1 h víc než Praha).
- **Bezpečnost:** za Duye se NIKDY nepřihlašovat, hesla z chatu nepoužívat ani neukládat, doporučit změnu + 2FA.
- ~~Konzistence u 2-Step~~ vyřešeno: 2-Step se netýká ([ftmo.com](https://ftmo.com/en/faq/how-does-your-consistency-rule-work/)).
- Spread HK50 a GER40 na FTMO (stačí snímek z webové platformy) a skluz US100. Chce Duy někdy automat na DAX (9:00–17:30)? Sám je dostupný 16–22 h.
- Klíč Databento jako secret v cloudu + přegenerovat (unikl do chatu). Kredit ~12 USD. Data nekupovat, dokud se strategie nedoladí (Duy 21. 12.).
- Zveřejnění repa pro kamaráda (veřejná kopie `mf-millionaire-trading-verejne`, odloženo).

## 9. Historie rozhodování o dalším kroku (platí sekce 0)
**Rok 2026 přehraný jako challenge (23. 12., `docs/challenge-2026.md`):** S14f první pokus od 2. 1. propadla 30. 1. (−10,9 %), druhý od 2. 2. prošla 3. 8.; rok +19,7 % ve velikosti challenge. S43 +10,7 % při riziku 0,5 %, fáze 1 nedokončená. Leden 2019–2026 na první pokus: 4 z 8. Návrh Duyovi: 4–6 týdnů Free Trial kvůli skluzu, pak jeden pokus s rozpočtem na dva; na rok papíru nečekat.
**Nejnovější (22. 12. noc):** přehled roku a model S30 pro Duye https://claude.ai/artifact/PTncr8juYvd5j8Vg6svckV.
Report S30 po letech a měsících (22. 12., stejná podoba jako report S14f): https://claude.ai/artifact/NWavobpxGZ8HzBMhrbhY6S (`scripts/report_s30.py`).
**Základ zůstává S14f s novými pravidly rizika** (56 → 63 % do roka s opakováním po srážce, úplná data S31), S30 vypnutá: 1,25 % / 1,00 %, polovina na posledních 2 % před cílem, stop −2 % (`docs/pravidla-rizika-s30.md`). Váhy ani okna nepřelaďovat.
**S32 (22. 12. dopoledne):** zvětšení silných dnů vypadá líp, zamčený test neprošlo.
**S30 a S32 vypnuté z paperu (Duy 22. 12. 10:37):** do paperu jde jen model, který projde testem, přežije pokus o zabití a doplňuje slabiny S14f (klidné dny).
**S33 (22. 12. odpoledne):** doplněk S14f se nenašel. Ztráta v klidných dnech je cena za velké dny, ne chyba. Další doplněk hledat podle společného účtu a skutečných spreadů FTMO, ne podle klidných dnů.
**Futures firmy (`docs/sim-futures-prop.md`):** pro S14f horší než FTMO 2-Step 100k (nejlepší +1,7 tis. vs. +8,7 tis. USD za 24 měsíců na účet). Nové úpravy S14f vybírat jen na cizích trzích (`docs/vyvoj-s32-plan.md`).
**Nová cesta mimo prop firmu (22. 12. odpoledne):** turnaje, kde předpovídá jen AI (Metaculus, zdarma, další sezona nejspíš v lednu 2027). Důkaz dovednosti AI za jednu sezonu, peníze malé. Bot `prognozy/bot.py` je připravený
a vypnutý, chybí účet a klíče od Duye (jen do GitHub Secrets). Přehled platforem `knihovna/vyzkum/2026-12-22-jina-hra.md`. Držení plynu a měn přes noc na FTMO zabíjí swap.
Štěstí bez výhody do roka s opakováním je 31–38 %, ne 15 % (`docs/politika-challenge-s30.md`).
Strážce: laťka nikdy neklesá, varianty z návrhu se počítají do N přes `navrh()`.
**Dokumenty pro Duye:** report S14f https://claude.ai/artifact/EtBEghceBfbx4b2JYrGjb2, kompletní popis strategie + verze pro kamaráda
https://claude.ai/artifact/7icTHboT48ZikbMhwz99pt, graf obchodů na svíčkách https://claude.ai/artifact/QhNgewiLQDEup25FomhW9q, denní report paper tradingu https://claude.ai/artifact/JjsuoE12jhoBkEnkKzwcak (aktualizuje se po–pá po 22:17)
(zdroj `/mnt/project-files/vizualizace/`). Víc prop účtů a časové limity: `docs/prop-firmy-vice-uctu.md`.
**Živé signály (21. 12. 23:50):** `mt5/S14f_signaly.mq5` = indikátor pro MT5 na Duyově Macu, jen push zprávy na mobil, nic neobchoduje. Návod
`docs/mt5-signaly-navod.md`. ODLOŽENO (22. 12.): Duy teď nechce nic instalovat ani zadávat; vrátit se k tomu i k měření skluzu před koupí challenge.
**Matematika doplňku (22. 12., `knihovna/vyzkum/2026-12-22-doplnek-matematika.md`):** S14f s poctivým Sharpe 0,8 projde na jeden pokus v 55 % (bez limitu), s opakováním po neúspěchu 61 % do roka a 91 % do dvou let (průměrně 1,5–1,7 pokusu; bez výhody do roka 33 %).
Menší velikost 0,5 % projde v 84 %, ale medián 25 měsíců. Druhý model se Sharpe 0,5 by přidal jen +4 p. b. → **druhý model není podmínka úspěchu**.
**Průzkum 22. 12. (11 témat, `knihovna/vyzkum/2026-12-22-doplnek-*.md`):** volatilita, události, noc, pomalé portfolio, praktici, komodity, vlastní knihovna = nula kandidátů. Spready FTMO jsou veřejně živě na ftmo.com/en/symbols (`docs/ftmo-spready.md`).
**Paper opraven 22. 12.** (náklad 0,975 b/stranu, challenge 1,25 % vol, očekávání 4,1 bp a Sharpe 1,02): `paper/README.md`.
**Pořadí teď:** (1) spread ověřen 1,45 (20:15 i 21:32) → HOTOVO; (2) paper S14f ≥ 100 obchodů; (3) ~~dotaz na konzistenci~~ vyřešeno;
(4) druhá nezávislá strategie jen ze studií (drift před FOMC, noc vs den, obrat po extrémních dnech), žádné další filtry na S14f;
(5) challenge až po paperu, rozhoduje Duy.
**Pravidla FTMO v provozu S14f:** pátek/před svátkem bez vstupu od 15:00 ET, FOMC flat od 13:30 ET; stop jako příkaz v MT5; velikost ručně nepřifukovat. Slabina: dekáda 2010–19 slabá, propad trval ~4,7 roku → na FTMO malá velikost + R2.
**Zabijácké testy S14f** (`docs/zabij-s14f.md`): přežije náklady do 3× (2019+), zpoždění, sousední parametry, krize; padá při plnění za nejhorší cenu minuty → měřit skluz na FTMO, laťka ≤ ~1,1 bodu/stranu.
**Strážce dat** (`docs/strazce-dat.md`): každý test přes `scripts/strazce_dat.py`; NQ IS/OOS/HOLDOUT už viděné → nanejvýš KANDIDÁT, potvrdit v paperu.
Základ = **S14f** (NQ, OOS 1,33, DSR 0,82; zamčený rok 12/2025–11/2026 Sharpe 1,19 = potvrzeno). Nezávislý druhý zdroj zisku zatím není (S18, carry, S19 zlato padly).
FTMO 2-Step nemá časový limit: S14f s pojistkami R1+R2 při 0,50–0,75 % denní vol projde do 2 let ~58–64 %, medián 18–21 měsíců,
porušení ~0–0,5 % (ODHAD z OOS, `docs/ftmo-cas-projiti-s14f.md`). Bez pojistek je 0,75 % hazard (40 % porušení).
1. ~~Walk-forward S14f~~ HOTOVO (S14g, `docs/test-s14g.md`): přelaďování po roce nepomohlo průkazně (p 0,14), 2019+ horší,
   2025 −0,03 vs 0,42. Pevná S14f zůstává. Ladit na posledních 3 letech = honit šum.
2. **Challenge do roka** (`docs/challenge-do-roka.md`, kandidát): fáze 1 1,25 % vol + denní stop −2 % bez R2, fáze 2 0,75 %;
   ODHAD 55–70 % do roka, 1,3–1,5 pokusu (~540–1 100 EUR). Paper zapisuje stín `ucet_CH_pct`.
3. **Paper trading** S14f + stín A + pojistky R1+R2 (od 21. 12.) aspoň 100 obchodů (~5 měsíců), vypínač odchylky.
3. Spread US100 na FTMO Free Trial → pak jeden challenge s R1+R2. Počítač nekupovat (sekce 5.6).

## 10. Jak tohle „vědomí“ přenést do jiné AI
1. Dej jí přístup k repu (nebo nahraj ZIP repa).
2. Jako první zprávu jí pošli: *„Přečti MOZEK.md, CLAUDE.md a mozek/prepis-chatu.md. Dodržuj pravidla v sekci 3.
   Pokračuj sekcí 9.“*
3. Všechno podstatné je v souborech, ne v hlavě AI. Proto vše nové hned zapisovat do repa a Notionu.

## 11. Otevřené PR v `duylahoang04/xxx` (stav 23. 12. 21:20)
- **PR 79** tým modelů, tento MOZEK a obsah **PR 82** (test bota). **PR 81** hlídač bez e-mailů. Všechny tři sloučené 23. 12. ve 21:22.
- Všechny ostatní z 22. a 23. 12. (55–77) jsou sloučené.
- Starší otevřené: PR 2 (zpravodajský bot), PR 1 a 13 (staré BTC, lze zavřít).

<!-- souvisi -->
---
## Souvisí
- **Kam dál:** [[Mapa/Strategie/S14f|S14f]] · [[Mapa/Strategie|Strategie]] · [[docs/latka-a-konec|Pevná laťka a konec S14f nanečisto (2. 1. 2027)]] · [[docs/plan-challenge|Plán FTMO challenge se S14f (23. 12. 2026)]] · [[docs/risk-plan-challenge|Jak zmenšit riziko propadu a zvednout šanci na FTMO (23. 12. 2026)]] · [[docs/mt5-robot-navod|Robot S14f do MT5: návod pro Mac (2. 1. 2027)]] · [[Mapa/Agenti|Agenti]] · [[docs/POSTUP|Postup: co jsme udělali a jak jsme k tomu došli]] · [[journal/chyby|Deník chyb]]
<!-- /souvisi -->
