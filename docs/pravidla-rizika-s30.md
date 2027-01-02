# Pravidla rizika pro FTMO 2-Step Swing 100k (návrh, 22. 12. 2026)
> 23. 12. 2026: platí menší velikost (0,75 % vol, stop −1,5 %, funded 0,50 %) podle `docs/risk-plan-challenge.md` (Duy vybral 16:16).
Vše v % počátečních 100 000 USD. „sd“ = jedna plánovaná denní volatilita. Výpočty: skripty 01–12 v této složce, tvar dnů S14f, Sharpe zadaný (0 až 1,3), ne změřený.
Směs Sharpů: 0,0 / 0,5 / 0,86 / 1,1 / 1,3 s vahami 15 / 25 / 30 / 20 / 10 % (ODHAD, průměr 0,73).

## A. Čtyři čísla pro challenge
| Pravidlo | Hodnota | Důvod |
|---|---|---|
| 1. Velikost fáze 1 | **1,25 % denní vol** (páka = 1,43 × min(4; 2 % / σ14); medián 2,4×, max. 5,7×) | Optimum je ploché: 1,0–1,5 % dává podobný užitek, 1,5 % jen víc pokusů (09) |
| 2. Velikost fáze 2 | **1,00 % denní vol** (násobek 1,14) | Proti 0,75 % +6 p. b. do roka, většina celého zlepšení (10) |
| 3. Brzda před cílem | Do cíle chybí **≤ 2 % → poloviční velikost** (fáze 1 od +8 %, fáze 2 od +4 %) | Zisk nad cíl je k ničemu, ztráta bolí celá. +1 p. b. (10). Jediný tvar, na kterém se DP shodlo na obou půlkách dat (08) |
| 4. Denní stop | **−2,0 %** od půlnočního zůstatku včetně otevřené ztráty, příkaz na serveru; pak konec dne | Rezerva 1 % na skluz. Stop −2,5 % přidá ~1 p. b., ale denní porušení 1 → 4 % pokusů a při 3× skluzu 34 % (10) |

Co dělat, když cíl splníš dřív než za 4 obchodní dny: zbývající dny jen nejmenší možná pozice. Cíl platí až po zavření pozice.
Nezvětšuj před vlastním termínem ani po ztrátě. FTMO nemá časový limit a DP ukazuje, že zrychlování zvedá hlavně šanci bez výhody (07, 10).

## B. Obchod a den
| Pravidlo | Hodnota | Důvod / zdroj |
|---|---|---|
| Stop obchodu | vzdálenost v % indexu = (2 % + dnešní uzavřený výsledek) / páka. Příklad: páka 2,4 → 0,83 % | Hlídá den jako celek, S14f mívá 1,45 obchodu na aktivní den. Signálový výstup strategie platí dál |
| U podlahy | stop dne = menší z (2 %; vzdálenost k −10 % minus 0,5 %) | Stejně počítáno v simulaci; stop nesmí ležet za podlahou |
| Přikupování ke ztrátě, obchod mimo signál | zakázáno | Zvětšuje sázku po ztrátě; FTMO zakazuje „substantially larger position sizes“ proti ostatním obchodům ([zakázané praktiky](https://ftmo.com/en/forbidden-trading-practices/)). Naše velikosti se liší max. 2× |
| Přes noc | nic nedržet | Swap a mezera ceny; denní limit se počítá z půlnočního zůstatku ([Trading Objectives](https://ftmo.com/en/trading-objectives/)) |

## C. Týdenní a měsíční brzda
**V challenge žádná tvrdá brzda.** Týdenní stop −3 % bere 3 p. b., −4 % bere 1 p. b., měsíční −5 % bere 4 p. b. a −4 % bere 7 p. b. šance do roka; denní porušení nesníží (10).
Místo toho kontrola chyb, ne změna velikosti: týden pod −4,4 sd (−5,5 % při 1,25 %) nebo měsíc pod −10 sd nastává u zdravé strategie v 1 % případů → projít každý obchod proti kódu, než se pokračuje.

## D. Kdy strategii zastavit
Veď součet z = denní výsledek / plánovaná denní volatilita, přes všechny pokusy i paper (velikost ho neovlivní).
| Hranice | Akce |
|---|---|
| Propad součtu od vrcholu ≥ 15 sd | poloviční velikost, soud |
| Propad ≥ **20 sd** | **stop**, zpět do paperu |
| 2 propadlé pokusy za sebou | stop nákupů a soud (rozpočet ~1 080 EUR). Dva neúspěchy v řadě: ~19 % při Sharpe 0,86, ~61 % bez výhody (pokusy brané jako nezávislé) |

Chyby pravidla 20 sd (12), podíl cest, kde sepne:
| Skutečný Sharpe | do 1 roku | do 2 let | do 3 let |
|---|---|---|---|
| 0,86 (planý poplach, chyba 1. druhu) | 10 % | 23 % | 34 % |
| 0,5 | 16 % | 36 % | 51 % |
| 0 (správně) | 29 % → **71 % nezachytí** (chyba 2. druhu) | 59 % | 76 % |
| −1 (správně) | 66 % | 94 % | 99 % |

Ztrátu výhody tedy z výsledků rychle nepoznáš. Waldův sekvenční test s β = 5 % ji při Sharpe 0 zachytí do 3 let jen ve 13 % případů, CUSUM není lepší.
Rychlejší jsou dva testy provedení:
1. **Náklad:** po 30 obchodech porovnej průměrný náklad na stranu s 0,975 bodu. Nad **1,42 bodu** stop a přepočet. Zachytí skutečných 1,725 bodu s 86% jistotou (ODHAD rozptylu skluzu 1,5 bodu).
2. **Shoda s kódem:** každý den stejný směr, čas a počet obchodů. Druhá neshoda za měsíc = stop do vysvětlení (ODHAD).

## E. Víc strategií nebo trhů
- Celkový denní stop −2 % a celková volatilita účtu zůstávají. Dvě strategie: každá ×0,71 při korelaci 0, ×0,62 při 0,3, ×0,58 při 0,5; tři: ×0,58 / 0,46 / 0,41.
- NQ + ES = jedno riziko (korelace 0,92, `docs/risk-management.md`): každá polovina.
- Druhá strategie pomůže jen s dost velkým Sharpe: k S14f s 0,86 musí mít při stejném riziku aspoň 0,36 (korelace 0), 0,53 (0,3), 0,63 (0,5). Dvojice 0,86 + 0,5 s korelací 0,3 dá 0,84, tedy nic.
- Korelaci počítej konzervativně, zaokrouhli nahoru. Víc účtů se stejnou strategií = stejné riziko vícekrát.

## F. Zprávy, výpadky, chyby
| Situace | Pravidlo | Důvod |
|---|---|---|
| FOMC | flat od 13:30 ET, do konce dne nic | Stopu −1,6 sd se dotkne 14,6 ± 3,1 % dnů FOMC proti 4,6 % běžných (12). A zákaz gap tradingu u FTMO |
| CPI, NFP (8:30 ET) | beze změny | 4,3 ± 1,5 % dnů, stejné jako běžně; první vstup až v 10:00 ET |
| Pátek a den před svátkem | od 15:00 ET žádný nový vstup | `docs/ftmo-soulad-s14f.md` |
| Výpadek dat nebo signál o > 1 minutu později | žádný nový vstup; otevřená pozice zůstává jen se serverovým stopem, jinak zavřít | Backtest vstupuje na otevření další minuty; jinou cenu netestoval (hranice 1 minuta ODHAD) |
| Nejde MT5 | zavřít z mobilu, pak telefon na FTMO | ODHAD, připravit předem |
| Špatná velikost nebo směr | hned zavřít, neopravovat dalším obchodem, zapsat do `journal/chyby.md` | Ztráta z chyby je malá jen hned |
| Druhá ruční chyba v týdnu | do konce týdne jen paper | ODHAD |
| Změna pravidel nebo velikosti | jen mezi pokusy, nikdy ve ztrátě | Jinak nejde měřit, co funguje |

## G. Funded účet
- **0,75 % denní vol, pod −5 % polovina**, denní stop −2 %, výplatu žádat od +2 % a nejdřív 14. den.
- Výplaty za rok (směs): ~8 700 USD, účet přežije rok v 82 %. Maximum výplat je při 1,25 % (~11 800 USD), ale přežije jen 21 % účtů. Na 2 roky je maximum kolem 1,0 %.
- I bez výhody vychází ~4 800 USD za rok, protože ztrátu nese FTMO. Výplata tedy výhodu nedokazuje.
- Podíl 80 %, výplata od 14. dne: [ftmo.com](https://ftmo.com/en/faq/how-do-i-withdraw-my-profits/). Poplatek se vrací s první výplatou: [ftmo.com](https://ftmo.com/en/faq/ftmo-account/). Pauza 2 dny na výplatu = ODHAD.
- Pravidlo konzistence se 2-Step netýká: [ftmo.com](https://ftmo.com/en/faq/how-does-your-consistency-rule-work/). Tím padá otevřená otázka v MOZEK.

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/S30|S30]]
- **Témata:** [[Mapa/Pojmy/FTMO a challenge|FTMO a challenge]] · [[Mapa/Pojmy/Stop-loss|Stop-loss]] · [[Mapa/Pojmy/Korelace|Korelace]]
- **Zmiňuje:** [[docs/risk-plan-challenge|Jak zmenšit riziko propadu a zvednout šanci na FTMO (23. 12. 2026)]] · [[docs/risk-management|Risk management projektu (21. 12. 2026, návrh v1)]] · [[docs/ftmo-soulad-s14f|Porušuje S14f pravidla FTMO? (21. 12. 2026)]] · [[journal/chyby|Deník chyb]]
- **Zmiňuje ji:** [[docs/challenge-2026|Kdyby challenge začala v lednu 2026 (Duy 23. 12. 2026 3:33)]] · [[docs/slepa-mista|Registr slepých míst]] · [[docs/strategie-s30-prereg|S30 předregistrace: „Frankfurt + New York“ – jedno pravidlo na dvou…]] · [[docs/test-s30|Test S30: „Frankfurt + New York“, nový model s pravidly rizika (22.…]] · [[knihovna/vyzkum/2026-12-22-doplnek-matematika|Doplněk k S14f: co musí umět a jak ho spravedlivě testovat…]]
<!-- /souvisi -->
