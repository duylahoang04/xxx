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
V cyklu 4 byly klíčové rovnice ověřeny proti originálním PDF z arXiv a chyby opraveny přímo v kapitolách; výsledek viz [14-overeni.md](14-overeni.md).

### Cyklus 4 (17. 12. 2026): ověření a nové kapitoly
| # | Kapitola | Stav | Datum |
|---|---|---|---|
| 14 | [Ověření kapitol 02–13 proti originálním PDF](14-overeni.md) | hotovo; část mimo arXiv neověřitelná (síť) | 2026-12-17 |
| 15 | [Krypto mikrostruktura: perpetuals, funding, likvidace, fragmentace](15-krypto-mikrostruktura.md) | hotovo (cyklus 4) | 2026-12-17 |
| 16 | [Rough volatility a mikrostrukturní základy volatility](16-rough-volatility.md) | hotovo (cyklus 4) | 2026-12-17 |
| 17 | [Cross-impact a portfoliová mikrostruktura](17-cross-impact.md) | hotovo (cyklus 4) | 2026-12-17 |
| 18 | [Optimální obchodování se signály a náklady](18-signaly-naklady.md) | hotovo; Gârleanu–Pedersen originál nečten (síť) | 2026-12-17 |
| 19 | [Strojové učení na LOB s poctivou validací](19-ml-lob-validace.md) | hotovo (cyklus 4) | 2026-12-17 |
| 20 | [Reinforcement learning pro exekuci a MM (kriticky)](20-rl-exekuce-mm.md) | hotovo (cyklus 4) | 2026-12-17 |
| 21 | [Tržní design: tick size, maker-taker, poplatky](21-trzni-design.md) | hotovo; SEC pilot jen z výtahů (síť) | 2026-12-17 |
| 22 | [Riziko a kapitál market makera, crowding](22-riziko-mm-crowding.md) | hotovo; Brunnermeier–Pedersen, Khandani–Lo nečteny (síť) | 2026-12-17 |

Od cyklu 4 se arXiv čte doslova (`curl` + `pdftotext`). Zdroje mimo arXiv jsou v této relaci blokované (HTTP 403), proto u nich zůstávají značky [Z PAMĚTI – ověřit]. Seznam hostů k povolení je v [14-overeni.md](14-overeni.md), oddíl 2.

## Návrh dalších pokročilých kapitol (cyklus 5+)
| # | Téma | Klíčové volné zdroje (ověřit dostupnost) |
|---|---|---|
| 23 | Dočtení neověřených klasik po povolení hostů: Almgren–Chriss, Obizhaeva–Wang, Gârleanu–Pedersen, Brunnermeier–Pedersen, Khandani–Lo, Kirilenko a kol., Avellaneda–Stoikov | autorské PDF, NBER |
| 24 | Opční tok a dealerský gamma režim na kryptu (GEX, DVOL, Deribit) | arXiv q-fin.TR (Deribit studie), Baltussen a kol. 2021 |
| 25 | Metaordery a square-root law na kryptu | Donier–Bonart 2015 (arXiv 1412.4503), Bucci a kol. |
| 26 | Odhad mikrostrukturního šumu a realizované volatility s vysokou frekvencí (předprůměrování, realized kernels) | Jacod a kol., Barndorff-Nielsen a kol. |
| 27 | Lead–lag mezi burzami a perp/spot na úrovni milisekund | Hayashi–Yoshida, Huth–Abergel, krypto arXiv |
| 28 | Kauzální inference a falešné objevy ve financích (multiple testing za hranicí kap. 09) | Harvey–Liu, López de Prado, arXiv stat.ME |

## Související dříve (nepřepisovat, jen odkazovat)
- `../karticky/cont-2014.md` (OFI, Cont–Kukanov–Stoikov 2014)
- `../karticky/v2A-orderflow-predikce.md`, `../karticky/v2B-lob-ml.md` (predikce z LOB, DeepLOB)
- `../v7-poznatky-zscored.md` (neověřená série, zásady 1–16)

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/Kniha příkazů|Kniha příkazů]] · [[Mapa/Pojmy/Latence|Latence]] · [[Mapa/Pojmy/Market making|Market making]]
- **Zmiňuje:** [[knihovna/kvant/01-lob-tvorba-ceny|01 Anatomie LOB a mechanismy tvorby ceny]] · [[knihovna/kvant/02-propagator-pamet|02 Propagátor, dlouhá paměť toku příkazů a efektivita trhu]] · [[knihovna/kvant/03-asymetricka-informace|03 Asymetrická informace a adverse selection]] · [[knihovna/kvant/04-market-making|04 Optimální market making]] · [[knihovna/kvant/05-optimalni-exekuce|05 Optimální exekuce a metapříkazy]] · [[knihovna/kvant/06-hawkes|06 Hawkesovy procesy v toku příkazů]] · [[knihovna/kvant/07-fronty-priorita|07 Fronty, priorita a stavově závislé modely knihy]] · [[knihovna/kvant/08-latence-hft|08 Fragmentace trhu, latence a HFT závody]]
<!-- /souvisi -->
