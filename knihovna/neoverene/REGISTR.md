# Registr neověřených zdrojů

Postup a známky A–E: `POSTUP-OVERENI.md`. Nejnovější nahoře.

| # | Datum | Odkud | Tvrzení | Známka | Kde je rozbor |
|---|---|---|---|---|---|
| N2 | 17. 12. 2026 | Gemini (text, který Duy poslal) | Claude nejde provozovat v mikrosekundách; mozek oddělit od reflexů | B (viz níže) | tento soubor, N2 |
| N1 | 17. 12. 2026 | TikTok @zscored (série o mikrostruktuře a matematice prop firem) | 16 zásad | většinou B/D: studie existují, čísla jsem znovu neověřoval | `../v7-poznatky-zscored.md` |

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
