# Kvantová znalostní báze („mozek“ – mikrostruktura, HFT, institucionální finance)

Účel: dlouhodobá, navazující znalostní báze na úrovni quant researchera / market makera.
Režim: **jen studium** (Duy 17. 12. 2026). Žádné backtesty ani strategie v těchto cyklech.
Zdroje: jen legální a zdarma (arXiv q-fin, SSRN, disertace přes CORE/BASE, open-access skripta, kurátorované GitHub seznamy).
Žádné retailové indikátory ani populární knihy.

## Pravidla zápisu
- Každá kapitola: problém → definice → rovnice (LaTeX, každá proměnná definovaná) → předpoklady → omezení → čísla z dat → zdroje s hloubkou čtení → otevřené otázky.
- Co jsem v daném cyklu **nečetl doslova**, ale znám z literatury, je označeno **[Z PAMĚTI – ověřit]**.
- Nová kapitola navazuje na „Otevřené otázky“ předchozí. Nic neopakovat, jít hlouběji.

## Obsah
| # | Kapitola | Stav | Datum |
|---|---|---|---|
| 01 | [Anatomie LOB a mechanismy tvorby ceny](01-lob-tvorba-ceny.md) | hotovo (cyklus 1) | 2026-12-17 |
| 02 | [Propagátor, dlouhá paměť toku, efektivita](02-propagator-pamet.md) | hotovo (cyklus 2) | 2026-12-17 |
| 03 | [Asymetrická informace: Kyle, Glosten–Milgrom, PIN/VPIN](03-asymetricka-informace.md) | hotovo (cyklus 2) | 2026-12-17 |
| 04 | [Market making: Avellaneda–Stoikov, GLFT, Cartea–Jaimungal](04-market-making.md) | hotovo (cyklus 2) | 2026-12-17 |
| 05 | [Optimální exekuce: Almgren–Chriss, Obizhaeva–Wang, metapříkazy](05-optimalni-exekuce.md) | hotovo (cyklus 2) | 2026-12-17 |
| 06 | [Hawkesovy procesy v toku příkazů](06-hawkes.md) | hotovo (cyklus 2) | 2026-12-17 |
| 07 | [Fronty a priorita: queue-reactive, Cont–de Larrard, mikrocena](07-fronty-priorita.md) | hotovo (cyklus 2) | 2026-12-17 |
| 08 | [Fragmentace, latence, HFT závody](08-latence-hft.md) | hotovo (cyklus 2) | 2026-12-17 |
| 09 | [Statistika backtestů a přeučení](09-statistika-preuceni.md) | hotovo (cyklus 2) | 2026-12-17 |

### Rozšíření (Duy 17. 12. 2026): moduly ve stylu Citadel / Jane Street
| # | Modul | Obsah | Volné zdroje | Stav |
|---|---|---|---|---|
| 10 | [Rozhodování, pravděpodobnost, teorie her](10-rozhodovani-hry.md) | Bayes, EV, Kelly, optimal stopping, aukční teorie, Kyle a Glosten–Milgrom jako hry | MIT OCW, Stanford skripta, arXiv | hotovo (cyklus 3) |
| 11 | [Stochastický počet a statistický aparát](11-stochasticky-pocet.md) | Brownův pohyb, Itôovo lemma, martingaly, Girsanov, modely volatility, statistické učení bez přeučení | Stanford/MIT poznámky, *The Elements of Statistical Learning* (oficiální volné PDF autorů) | hotovo (cyklus 3; ESL nečteno, server nedostupný) |
| 12 | [Architektura nízkolatenčních systémů](12-nizkolatencni-architektura.md) | paměť, cache locality, lock-free struktury, síťové protokoly, proč OCaml (Jane Street) a C++ (Citadel) | *Real World OCaml* (dev.realworldocaml.org), blog.janestreet.com, veřejné materiály o výkonu C++ a Linuxu | hotovo (cyklus 3) |
| 13 | [Pokročilé opce a market making](13-opce-vol-surface.md) | dynamika implied vol, volatility surface (SABR, SVI), Řekové v reálném hedgingu, inventářové riziko | arXiv q-fin.PR/TR, univerzitní přednášky | hotovo (cyklus 3) |


## Poctivost čtení v cyklech 2–3
Kapitoly 02–13 psali pomocní výzkumní agenti přes nástroj WebFetch, který vrací **výtah z PDF (sumarizaci menším modelem), ne doslovný text**.
Rovnice jsou proto buď přepsané z výtahu, nebo vlastním odvozením ověřené (vždy označeno). Kapitola 01 byla čtena doslova.
Prioritou dalšího cyklu je **ověřit klíčové rovnice proti originálním PDF** (až bude arxiv.org dostupný přímo).

## Návrh dalších pokročilých kapitol (cyklus 4+)
| # | Téma | Klíčové volné zdroje (ověřit dostupnost) |
|---|---|---|
| 14 | Ověřovací cyklus: klíčové rovnice 02–13 proti originálům | arXiv PDF přímo |
| 15 | Krypto mikrostruktura: perpetuals, funding, likvidace, fragmentace burz | Makarov–Schoar 2020, He a kol. (perpetuals), studie BitMEX/Binance |
| 16 | Rough volatility a mikrostrukturní základy volatility | Gatheral–Jaisson–Rosenbaum 2018, El Euch–Rosenbaum |
| 17 | Cross-impact a portfolio mikrostruktura | Benzaquen–Mastromatteo–Eisler–Bouchaud 2017 |
| 18 | Optimální obchodování se signály (alpha decay, náklady) | Gârleanu–Pedersen 2013, Cartea–Jaimungal signály |
| 19 | Strojové učení na LOB s poctivou validací | Sirignano–Cont 2019, Kolm–Turiel–Westray 2021, Briola a kol. |
| 20 | Reinforcement learning pro exekuci a market making (kriticky) | Nevmyvaka–Feng–Kearns 2006, Spooner a kol. 2018 |
| 21 | Regulatorní a tržní design: tick size, maker-taker, batch aukce | Budish a kol., SEC tick pilot studie |
| 22 | Riziko a kapitál market makera: inventář, funding spirála, crowding | Brunnermeier–Pedersen 2009, Khandani–Lo 2007 |

## Související dříve (nepřepisovat, jen odkazovat)
- `../karticky/cont-2014.md` (OFI, Cont–Kukanov–Stoikov 2014)
- `../karticky/v2A-orderflow-predikce.md`, `../karticky/v2B-lob-ml.md` (predikce z LOB, DeepLOB)
- `../v7-poznatky-zscored.md` (neověřená série, zásady 1–16)
