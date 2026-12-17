# Registr neověřených zdrojů

Postup a známky A–E: `POSTUP-OVERENI.md`. Nejnovější nahoře.

| # | Datum | Odkud | Tvrzení | Známka | Kde je rozbor |
|---|---|---|---|---|---|
| N3 | 17. 12. 2026 | TikTok „Bryan“ (video z 2. 10., „learn these concepts for quant finance“) | 28 studijních zdrojů v 7 tématech | B (zdroje existují), pro náš cíl většinou nepodstatné | tento soubor, N3 |
| N2 | 17. 12. 2026 | Gemini (text, který Duy poslal) | Claude nejde provozovat v mikrosekundách; mozek oddělit od reflexů | B (viz níže) | tento soubor, N2 |
| N1 | 17. 12. 2026 | TikTok @zscored (série o mikrostruktuře a matematice prop firem) | 16 zásad | většinou B/D: studie existují, čísla jsem znovu neověřoval | `../v7-poznatky-zscored.md` |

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
