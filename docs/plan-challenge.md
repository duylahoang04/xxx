# Plán FTMO challenge se S14f (23. 12. 2026)

**Plán: od 4. 1. 2027 čtyři týdny na demo účtu zdarma (Free Trial), kolem 1. 2. rozhodnutí o koupi jedné challenge, nejvýš dva pokusy.** Koupi rozhoduje Duy, tenhle plán není souhlas s nákupem.
Účet: FTMO 2-Step Swing 100 000 USD. Model: S14f, nic jiného. S43 běží jen nanečisto. Velikost rozhodl Duy 23. 12.: „Střed“ (`docs/risk-plan-challenge.md`).

## Šance (ODHAD, Sharpe 0,86; rozsah = tvar dnů 2010–19 a 2020–26)
| Do kdy | Jeden pokus | Nejvýš dva pokusy | Bez výhody, dva pokusy (štěstí) |
|---|---|---|---|
| půl roku | 3–11 % | 3–11 % | 1–4 % |
| rok | 25–37 % | 25–39 % | 5–16 % |
| 2 roky | 62–63 % | 67–75 % | 17–37 % |
| 3 roky | 68–75 % | 85–87 % | 25–46 % |

**Půl roku s touto velikostí skoro nejde.** Stará větší velikost (1,25 / 1,00 %) měla do půl roku 19–33 %, ale první pokus by častěji propadl (do 3 let projde 56–63 %).
FTMO časový limit nemá, takže „Střed“ kupuje větší šanci za delší čekání. Přepočet: `scripts/plan_challenge_sance.py`.

## Krok 1: příprava do 3. 1. 2027
- [ ] Duy: MT5 na Mac a do telefonu a indikátor signálů podle `docs/mt5-signaly-navod.md`. Heslo jen přímo do MT5. Účet pro Free Trial založit už **v sobotu 2. 1.**, bez něj indikátor vyzkoušet nejde. Nejdřív v Client Area zkontrolovat, zda neběží starý trial.
- [ ] Duy: v indikátoru změnit `InpVelikost` z 0.4011 na **0.8564** (velikost „Střed“), `InpStopUctu` nechat 1.5.
- [ ] Claude: sledování nanečisto běží dál každý všední den ve 22:17.

## Krok 2: Free Trial 4.–31. 1. 2027 (zdarma)
Free Trial trvá 14 dní, končí i při splnění cíle 5 %, porušení limitu nebo když se prvních 7 dní neobchoduje. Dá se opakovat, vždy jen jeden najednou ([FTMO](https://ftmo.com/en/ftmo-free-trial/)). Plán jsou dva za sebou, 2-Step 100k, pokud nabídne typ Swing, tak ten.
Měří se provedení, ne zisk. Čtyři týdny o výhodě nic neřeknou, ani když vydělají.
Duy zapíše u každého obchodu cenu ze zprávy a skutečnou cenu, k tomu cenu bid a ask US100 ve chvíli kliknutí. Skluz se počítá proti ní. Se sledováním nanečisto Claude porovná jen čas a směr, protože futures NQ a CFD US100 se liší o stovky bodů.
Každý pátek a hned po konci trialu Duy uloží z MT5 historii obchodů a pošle ji sem. Do repa patří jen tabulka bez jména a čísla účtu.

**Koupit jen když platí všechno:**
1. Aspoň 30 plnění (vstup i výstup se počítá zvlášť). Když jich je méně, měřit déle.
2. Polovina spreadu + skluz v průměru **nejvýš 1,1 bodu na stranu** (`docs/zabij-s14f.md`).
3. Aspoň 9 z 10 signálů zadaných do 1 minuty. Bez zpoždění je Sharpe 1,33, s 1 minutou 1,10, s 5 minutami 0,95 (před spreadem FTMO), takže záleží na každé vteřině.
4. Žádný obchod bez stopu, žádný vynechaný výstup.
5. Sledování nanečisto nehlásí chybu dat ani neshodu se signály.

**Vyřešit před koupí (registr `docs/slepa-mista.md`):**
- Daně z odměn, dotaz na poradce (7).
- Typ účtu Swing, nebo Standard (9), a měna účtu **USD**. Při jiné měně FTMO strhává 0,7 % z každého zisku i ztráty (podmínky 5.3.4).
- Přepočet 1-Step proti 2-Step (51).
- Písemná odpověď FTMO na vstupy v čase velkých zpráv (10) a vzor smlouvy k financovanému účtu (41).
- Rozhodnutí Duye: propad 6 % od vrcholu, nebo od startu (34), počet obchodů v paperu před koupí (31), konečný termín projektu (37).

Když nevyjde bod 2, challenge se nekupuje. Když nevyjdou body 3–5, opravit a zopakovat 14 dní.

## Krok 3: koupě (nejdřív kolem 1. 2. 2027)
- Cena 100k je 540 EUR. Akce za 439 EUR podle webu FTMO platila 23. 12. jen pro typ **Standard**, ne Swing. Před koupí cenu ověřit znovu.
- Rozpočet na dva pokusy je asi **1 080 EUR**. Kup jen za peníze, které můžeš celé ztratit. Poplatek se u 2-Step vrací s první výplatou ([FTMO](https://ftmo.com/en/faq/what-fees-do-you-charge-and-are-they-recurrent/)).
- Po koupi fázi do 30 dnů spustit, jinak přístup pozastaví.

## Krok 4: pravidla během challenge
| Situace | Co se udělá |
|---|---|
| Běžný den | `InpVelikost` 0.8564 (asi 0,75 % denního pohybu účtu) |
| Ztráta 1 500 USD na obchodu nebo za den | Konec pro ten den. Stop je v MT5 jako skutečný příkaz |
| Ztráta 4 000 USD za týden | Konec do pondělí |
| Účet na 94 000 USD (−6 %) | Pauza a kontrola, **nejvýš 2 týdny** |
| Do cíle zbývají 2 % (fáze 1 od 108 000, fáze 2 od 104 000 USD) | Poloviční velikost, `InpVelikost` 0.4282 |
| Cíl fáze: +10 %, pak +6 %, aspoň 4 obchodní dny | Přestat obchodovat a počkat na ověření |
| Pátek a den před svátkem od 21:00 | Žádný nový obchod |
| Den rozhodnutí Fedu (FOMC) od 19:30 | Zavřít, od 19:30 do 20:30 nic neotvírat. Signál od 20:30 už platí |

Stop 1,5 % se počítá od začátku dne. Po ziskovém obchodu je proto další stop dál, jeden obchod tak může vrátit i dnešní zisk.

Časy jsou pražské. Od 14. do 27. 3. a od 31. 10. do 6. 11. 2027 je všechno o hodinu dřív (USA mění čas jindy než Evropa), takže Fed 17. 3. vychází na 18:30. Zprávy z indikátoru už správný čas píšou.

**Proč pauza nejvýš 2 týdny:** FTMO může účet zrušit, když 30 dní v kuse neotevřeš obchod, nebo když je ztráta mezi 8 a 10 % déle než 30 dní ([podmínky, článek 13.2.3](https://cdn.ftmo.com/docs/terms-and-conditions/b1d80f4da76c4bd4bcd42a5807727e34)). Obchod jen na oko, aby se to obešlo, se počítá jako porušení.
Limity FTMO: denně 3 000 USD, celkem 10 000 USD. Náš denní stop je polovina denního limitu.
Týdenní stop, pauzu a poloviční velikost indikátor nehlídá, hlídá je Duy s Claudem v pátečním souhrnu.
Velikost se nikdy nezvedá, ani po ztrátě, ani kvůli času.

## Krok 5: po challenge
- **Prošla:** financovaný účet na 0,50 % denního pohybu (`InpVelikost` 0.5709), stejné stopy. Zeptat se podpory FTMO, jestli u výplat 2-Step platí pravidlo nejlepšího dne 50 % (`docs/ftmo-soulad-s14f.md`).
- **První pokus padl:** 2 týdny kontrola. Druhý jen když skluz pořád sedí, příčinou nebyla chyba v provedení a sledování nanečisto není mimo rozsah backtestu.
- **Druhý pokus padl:** konec, třetí se nekupuje.

## Meze
Šance stojí na odhadu, že S14f má po zveřejnění a nákladech Sharpe 0,86. Týdenní stop a pauza v číslech nejsou. Model bez výhody by za 3 roky prošel ve 25–46 % případů, takže samotné projití výhodu nedokáže.

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/S14f|S14f]]
- **Témata:** [[Mapa/Pojmy/FTMO a challenge|FTMO a challenge]] · [[Mapa/Pojmy/Stop-loss|Stop-loss]] · [[Mapa/Pojmy/Paper trading|Paper trading]]
- **Zmiňuje:** [[docs/risk-plan-challenge|Jak zmenšit riziko propadu a zvednout šanci na FTMO (23. 12. 2026)]] · [[docs/mt5-signaly-navod|Signály S14f na mobil: návod pro Mac (21. 12. 2026)]] · [[docs/zabij-s14f|Pokus zabít S14f na NQ (21. 12. 2026) – diagnostika, žádný výběr…]] · [[docs/slepa-mista|Registr slepých míst]] · [[docs/ftmo-soulad-s14f|Porušuje S14f pravidla FTMO? (21. 12. 2026)]]
<!-- /souvisi -->
