# Jak se pracuje s nástroji order flow a option flow (praxe)
Stav 2026-12-16. Zdroje: průvodci traderů a prodejců (Mind Math Money, SpotGamma, Optimus, TradingView), Bouchaud (Collège de France), kurz Institut Louis Bachelier.
**Důležité:** žádný z praktických zdrojů neukazuje backtest ani úspěšnost svých pravidel. Pravidla níže jsou **tvrzení traderů** → u nás jen hypotézy k otestování. Videa (TradingView, Optimus, kurz ILB) zatím nečtena – YouTube je zablokovaný.

## Order flow

| Nástroj | Co měří / jak se počítá | Jak to čtou tradeři | Důkaz | Jak to otestujeme my |
|---|---|---|---|---|
| Footprint | objem nákupů a prodejů na každé ceně uvnitř svíčky | kde agresivně nakupují/prodávají | žádný | z tick dat Binance (strana takera) |
| Delta | nákupy − prodeje (taker) ve svíčce | kladná = agresivní kupci | žádný; ve studiích taker flow předpovídá jen sekundy (Albers 2021) | delta za 30 min před vstupem jako potvrzení (F) |
| CVD (kumulativní delta) | průběžný součet delty | divergence: cena nové minimum, CVD ne → býčí | „velmi spolehlivé" bez dat (Mind Math Money) | test divergence 30–120 min vs náhoda |
| Absorpce | velký objem na jedné straně, cena úroveň neprorazí | silný hráč „pohlcuje" | bez prahu, bez dat | definovat práh (ODHAD: objem > 3× průměr, pohyb < 0,1 %) a testovat |
| Initiation | velký objem při rychlém pohybu | začátek trendu | bez dat | – |
| Volume profile, POC | cena s největším objemem; uzly vysokého/nízkého objemu | POC a uzly = podpora/odpor; přes „díry" cena rychle projde | anekdota (BTC „odrazil se 3×") | vzdálenost od denního POC jako filtr |
| DOM / kniha | stojící příkazy | čtení „zdí" | spoofing: ~31 % velkých příkazů *mohlo* klamat (Fabre 2025) | knihu jen na časování a ochranu (F5) |
| Nerovnováha knihy | (bid − ask)/(bid + ask) na nejlepší ceně | – | předpovídá další trade/tick (Gould & Bonart 2015; kurz ILB) | F5: neklást limit proti silné nerovnováze |

## Option flow (gamma)

| Nástroj | Výpočet | Čtení | Důkaz | U nás |
|---|---|---|---|---|
| GEX | Γ × pozice dealera × násobitel × spot² × 0,01 (na 1 % pohybu) | kladná: dealeři tlumí (reverze), záporná: zesilují (momentum) | akademicky částečně: Baltussen 2021, Pearson 2006 (volatilita); SpotGamma sama: efekt „podmíněný, ne vždy velký" | F4, pozice dealerů = **ODHAD** (dlouhé cally, krátké puty) |
| Zero gamma (flip) | spot, kde součet GEX mění znaménko | nad = klid, pod = volatilita | žádný backtest | test jako filtr režimu |
| Call/put wall | strike s největší gammou | magnet / odpor / zrychlení – **i sama SpotGamma si odporuje** | žádný | nepoužívat jako signál |
| Vanna, charm | změna delty s IV / s časem | toky dealerů před expirací | jen vysvětlení | později |
| Hedging dealera | 1 000 callů × delta 0,4 × 100 = dealer koupí 40 000 akcií | – | aritmetika | – |

## Co si z praxe bereme
1. Delta/CVD a absorpce dávají smysl jako **potvrzení** v našem okně, ne jako hlavní signál.
2. GEX režim (kladný/záporný) je nejlépe podložený (akademicky), zdi a magnety ne.
3. Prahy, které tradeři neuvádějí, musíme stanovit **před** testem (pre-registrace), jinak hrozí přeladění.

## Známí order flow / option flow tradeři (ověření 2026-12-16)
Ověřený výsledek (audit) nemá skoro nikdo; níže stav důkazu.
- **Fabio Valentini** (NQ scalper, order flow + auction market theory): Robbins World Cup, čtvrtletní soutěže: Q4 2023 2. místo 68,6 %, Q1 2024 3. 89,5 %, Q4 2024 2. 218,3 %, Q1 2025 3. 169,7 % (citováno FuturesHive, oficiální tabulky neověřeny). Pravidla z rozhovoru (neověřeno): riziko ~0,25 %/obchod, velikost A/B/C (1 / ½ / ¼), po 3 ztrátách v řadě 30 min pauza, část zisku na +1R, posun stopu po +1,5R, stop 1–2 ticky za absorpcí; jen první 2–3 h po otevření NY; 15m směr, 1m příprava, 15s vstup.
- **Andrea Unger** (automatizovaný, 4× vítěz World Cup dle vlastních slov, 2012 doloženo brokerem): pravidla nezveřejňuje.
- **Axia Futures** (Londýn, market profile + order flow): „sedmi- až osmimístné" výsledky jen tvrzené.
- **Noel Smith / Kai (Cem Karsan)**: opce/volatilita, CAGR „přes 16 %" od 2017, volatilita ~10 % (vlastní údaj).
- **QVR (Benn Eifert)**: volatilitní fond 1,6 mld. $, 2026 ztráta ~30 % a ukončení → i špičky v opcích prodělávají.
**Pro nás:** soutěže odměňují nejvyšší % výnos (riziko, přežívající vítězové), prop challenge odměňuje přežití. Bereme risk management (0,25 %/obchod, stop po 3 ztrátách, velikost podle kvality setupu), ne scalping na 15 s (studie: automatizovaně po poplatcích nevychází).

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/Gamma a dealeři|Gamma a dealeři]] · [[Mapa/Pojmy/Order flow|Order flow]] · [[Mapa/Pojmy/Volatilita|Volatilita]]
- **Zmiňuje ji:** [[mozek/prepis-chatu|Přepis chatu Duy ↔ Claude (projekt mf-millionaire-trading)]]
<!-- /souvisi -->
