# Signály S14f na mobil: návod pro Mac (21. 12. 2026)

Indikátor `mt5/S14f_signaly.mq5` jen posílá zprávy. Nemá v sobě žádnou funkci pro zadání obchodu, obchody zadáváš ty.
Hesla zadávej jen přímo do MT5, nikdy do chatu.

## A. MT5 na Macu (jednou)
1. Stáhni MT5 pro Mac z [oficiální stránky](https://www.metatrader5.com/en/terminal/help/start_advanced/install_mac) a nainstaluj.
2. **File → Login to Trade Account**: číslo účtu, heslo a server z Free Trialu (najdeš je v Client Area FTMO).
3. V **Market Watch** (vlevo) najdi `US100.cash`, pravým tlačítkem **Chart Window**. Nahoře přepni graf na **M1**.

## B. Mobil (jednou)
1. Nainstaluj aplikaci **MetaTrader 5** a povol jí oznámení.
2. V aplikaci otevři **Settings** a opiš **MetaQuotes ID** (může být až v části **Messages**).
3. Na Macu v MT5: **Tools → Options → Notifications**, zapni **Enable Push Notifications**, vlož ID a klikni **Test**.

## C. Indikátor (jednou)
1. V MT5 otevři **Tools → MetaQuotes Language Editor** (nebo F4).
2. **File → New → Custom Indicator → Next**, jméno `S14f_signaly`, pak pořád **Next** a **Finish**.
3. Smaž celý text, vlož obsah souboru `S14f_signaly.mq5` a klikni **Compile** (F7). Dole musí být **0 errors**.
4. V MT5 vlevo v **Navigator → Indicators** přetáhni `S14f_signaly` na graf US100.cash M1 a dej **OK**.
5. Na mobil přijde zkušební zpráva. Vlevo nahoře v grafu je text „S14f – jen signály, nic neobchoduje“.

> **Pro Free Trial a challenge (23. 12. 2026):** v nastavení indikátoru změň `InpVelikost` na 0.8564, jinak bude pozice poloviční. Viz `docs/plan-challenge.md`.

## Každý všední den
- Do 15:50 zapni Mac a MT5. Mac v nabíječce, víko otevřené, automatické uspání vypnuté.
- **15:55** přijde „S14f běží, data v pořádku“ a dnešní velikost a účet. Velikost zkontroluj, po novém přetažení na graf se vrací na 0.4011. **Když nepřijde, indikátor neběží.**
- 16:00–21:30 přijde zpráva jen při změně pozice. Zadej ji hned a stop dej do MT5 jako skutečný příkaz.
- Když cena zasáhne stop, další kontrola pošle „DENNÍ STOP“ a ten den už žádný obchod nepřijde. Do té doby nic nového neotvírej (indikátor nevidí tvůj účet, počítá ze svíček).
- Velikost měň jen mimo obchodování. Změna po 16:00 platí až další den. Indikátor měj jen na jednom grafu.
- **21:58** přijde „ZAVŘI vše“, když máš otevřený obchod.
- Asi 2 týdny v březnu (14.–27. 3. 2027) a týden na přelomu října a listopadu je všechno o hodinu dřív (jiný letní čas v USA).

## Co zprávy znamenají
| Zpráva | Co udělat |
|---|---|
| `16:30 PRODEJ US100.cash 2.75 lotu, cena 26049.5, stop 26594.3` | Prodej 2,75 lotu, stop 26594.3 (příklad pro účet 100 000 a velikost 0.8564) |
| `Vstup měl být už dřív, kontrola vypadla.` | Zmeškaný vstup, raději vynech |
| `předchozí kontrola vypadla, nic se nemění: prodej` | Zkontroluj, že držíš, co zpráva píše |
| `18:30 ZAVŘI prodej US100.cash` | Zavři otevřený prodej |
| `POZOR, 7 min pozdě!` | Mac spal. Nový obchod raději vynech, zavření proveď |
| `ZAVŘI HNED pozici z minulého dne` | Mac včera spal při konci dne. Zkontroluj MT5 a zavři |
| `data nejsou připravena: chybí celý den` | Dnes zatím žádné signály. Nech MT5 běžet, data se stahují |
| `chybí dnešní data` | Kontrola se vynechává. Podívej se na otevřenou pozici |

## Pro techniky
- Logika = `scripts/ftmo_soulad_s14f.den_obchody` (cílová pozice, pátek/svátek od 15:00 NY, FOMC 13:30). Dny FOMC jen pro 2027, **pro 2028 doplnit**.
- Místo VWAP s objemem prostý průměr typické ceny (MT5 nemá objem burzy): shoda 99,4 % rozhodnutí 2019–11/2025.
- Velikost: páka min(4; 2 %/σ14) × 0,4011 jako v paperu. Stop = denní ztráta 1,5 % účtu (R1) včetně dnešních zavřených obchodů podle signálů, bez nákladů.
- Zkrácené dny v USA (24. 12., den po Díkůvzdání…) se neobchodují, backtest je také nemá.
- Test: `mt5/test/` přehraje indikátor (přeložený jako C++ s náhradou funkcí MT5) na datech NQ 2019–11/2026 a porovná s Pythonem.
- Překlad ověřen v pravém MetaEditoru (21. 12. 2026, Wine 12): 0 errors, 0 warnings. Shoda s Pythonem na NQ 2019–11/2026: 23 199 z 23 244 rozhodnutí;
  všech 12 odlišných dnů leží v okně po 19. 6. 2019 (tehdy se obchodovalo) a kolem burzovních zastávek v březnu 2020 (jiná hranice úplného dne).
- Výpadky (`mt5/test/vypadek.cpp`): 1 921 dnů, vynechaná kontrola, spánek Macu, spánek přes noc, restart, nedostupný mobil, hodiny napřed i změna velikosti, 0 chyb. Po úpravách 23. až 25. 12. znovu nepřeloženo v MetaEditoru.
- Čas serveru se řídí USA ([FTMO](https://ftmo.com/en/blog/trading-updates/trading-update-5-mar-2026/)).
- Neověřeno: běh na živých cenách FTMO, doručení na mobil.

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/S14f|S14f]]
- **Témata:** [[Mapa/Pojmy/Zprávy a události|Zprávy a události]] · [[Mapa/Pojmy/Nasdaq|Nasdaq]] · [[Mapa/Pojmy/Stop-loss|Stop-loss]]
- **Zmiňuje:** [[docs/plan-challenge|Plán FTMO challenge se S14f (23. 12. 2026)]]
- **Zmiňuje ji:** [[Návody/Návody|Návody]] · [[docs/mt5-robot-navod|Robot S14f do MT5: návod pro Mac (2. 1. 2027)]]
<!-- /souvisi -->
