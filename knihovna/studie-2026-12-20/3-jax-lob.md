---
name: 3-jax-lob
description: JAX-LOB (Frey et al., arXiv 2308.13289, 2023) – simulátor knihy objednávek na GPU pro RL exekuci; pro nás hlavně jako zdroj poznatků o skluzu a exekuci, ne jako strategie.
---
# JAX-LOB: GPU simulátor knihy objednávek (Frey, Li, Nagy, ... Zohren, Calinescu; arXiv 2308.13289v1, 25. 8. 2023)
Zdroj: /mnt/project-files/studie/2026-12-20/txt/3-jax-lob.txt. Odkazy níže = sekce/tabulka z tohoto článku.

## 1) O čem to je jednoduše
Je to **nástroj, ne strategie**. Autoři postavili program, který na grafické kartě (GPU) simuluje knihu objednávek burzy
(kdo chce kolik koupit/prodat za jakou cenu) a umí jich běžet tisíce naráz (Abstract, Sekce 4.3). Slouží k trénování
umělé inteligence (RL), která má **vykonat velký příkaz levně** (optimální exekuce, Sekce 1, 5.2). Žádný zisk ze
obchodování se netvrdí. Článek je krátká ukázka (workshop styl), ne hotový výsledek.

## 2) Klíčové myšlenky
- Kniha = dvě pole objednávek (nákup/prodej), každá objednávka má cenu, množství, ID, čas; pravidlo „cena, pak čas příchodu“ (Sekce 4, 4.1, rov. 1–5).
- Tři operace: přidat, zrušit, spárovat (match). Zprávy: limitní, zrušení, smazání, tržní příkaz (Sekce 4.2).
- Paralelismus přes `vmap`: spouští se mnoho knih najednou; každá kniha sama je sériová (Sekce 4.3).
- **Replay historie:** data LOBSTER (rekonstrukce knihy z NASDAQ zpráv), 10 úrovní, okna po 30 min, 100 zpráv na krok (Sekce 5.1.1, 6).
  Počáteční stav knihy = jedna objednávka na cenovou úroveň se součtem objemu (zjednodušení, Sekce 5.1.1).
- **RL exekuce:** akce = velikosti příkazů na 4 cenách (far touch, mid, near touch, pasivní); odměna = zisk oproti VWAP (rov. 9–10);
  na konci se zbytek dokoupí tržním příkazem minutu před koncem (Sekce 5.2.3–5.2.5). Síť: rekurentní PPO (Obr. 2, Sekce 6.1).
- Srovnání s TWAP (rovnoměrné rozložení příkazu v čase) jako základní měřítko (Sekce 6.3).

## 3) Čísla (vše z článku)
- Rychlost jedné zprávy na GPU 2080 Ti při 1000 knihách paralelně: 2,6 µs (limit/cancel/cross) vs. CPU 3,6–7 µs a RL4MM 4,9–37,9 µs (Tab. 5). Při N=100 pozic v knize.
- Čas jedné zprávy v jedné knize: 0,08–0,25 ms (Tab. 1, 3). Velká tržní objednávka 10 000 ks: 2,3 ms vs. 0,13 ms u nuly (Tab. 2).
- Čas na krok prostředí: RL4MM 5,9 ms; CPU 3,5 ms; GPU 10 prostředí 13,8 ms, 1000 → 0,66 ms, 10 000 → 0,46 ms (Tab. 6). ≈5× rychlejší než CPU (Sekce 5.3).
- Trénink RL: **550 vs. 74 kroků/s, ≥7×** (Sekce 1, 6.2, Obr. 3; hardware A40 vs. 32jádrový EPYC).
- Kvalita RL agenta: **jen kvalitativně** – na 1 dni dat (1. 4. 2021, AMZN) agent v tréninku překonal TWAP (Obr. 4, Sekce 6.3). Žádné číslo úspory, žádný OOS test.

## 4) Předpoklady a slabiny
- **Data:** LOBSTER = akciové zprávy NASDAQ (TSLA 2. 1. 2015, AMZN duben 2021, Sekce 5.3, 6). Nejsou to futures NQ/ES. Cena LOBSTER se v článku neuvádí → ODHAD: je placená, **nekupovat bez tvého souhlasu a spočítané ceny**.
- **Odezva trhu:** replay historických zpráv se na náš příkaz nemění – jen přímý dopad, ne reakce ostatních (Sekce 3). Skluz tedy bývá **podhodnocený** pro velké příkazy.
- Zjednodušení knihy: jedna objednávka na úroveň; kniha má pevnou kapacitu N, nesmí se zaplnit (Sekce 4, 5.1.1). Autoři sami píšou, že mohou existovat nenalezená úzká místa (Sekce 4.3).
- Žádný test mimo vzorek, jeden den, λ=0 (bez složky driftu) (Sekce 6.3, 7) → o zisku RL exekuce nelze nic tvrdit.
- Rychlostní srovnání je mezi jejich vlastními implementacemi, ne s tržním standardem; „5×“ je jen proti jejich CPU verzi. V textu je překlep „Table 2“ místo Table 6 (Sekce 7).
- Vyžaduje GPU (testováno 2080 Ti, A40); my GPU nemáme (ODHAD – ověřit).

## 5) UŽITEČNÉ PRO NÁS
1. **Realistický skluz, ne „pevných 0,25 tiku“:** článek ukazuje, že tržní příkaz „projde knihou“ (walk the book) a jeho cena roste s velikostí (Sekce 3, Tab. 2). Pro 1–5 kontraktů NQ/ES je dopad malý; skluz = hlavně půl spreadu + zpoždění. Do backtestu dát skluz jako **funkci velikosti a volatility**, ne konstantu. Jak: u každé strategie spočítat zisk při skluzu 1×, 2×, 3× předpokladu; strategie, která při 2× padne, je křehká.
2. **Pasivní vs. aktivní vstup:** agent vybírá mezi far touch (platí spread), near touch (čeká, může se nenaplnit) a mid (Sekce 5.2.3). Pro nás: backtest musí rozlišit, zda limitní příkaz **by se naplnil** (jen pokud cena prošla, ne dotkla); jinak je zisk nadsazený. Konkrétně: plnit limit až při proražení o ≥1 tik.
3. **Měřítko exekuce (VWAP/TWAP):** odměna = rozdíl proti VWAP (rov. 9–10). Zaváděcí test: u každé papírové obchodní sady měřit „implementation shortfall“ = skutečná cena vs. cena signálu a vs. TWAP za pár minut. Skript, ne ruční práce.
4. **Pozor na zbytek na konci:** tržní dokoupení zbytku před koncem (Sekce 5.2.5) připomíná FTMO futures „bez držení přes noc“ – pravidlo plošného zavření 1 min před koncem implementovat do backtestu stejně a **včetně nákladu**.
5. **Rychlé paralelní backtesty:** princip „fixní velikost polí + vmap = tisíce scénářů najednou“ (Sekce 4, 4.3) lze použít i bez GPU: numpy/Numba vektorizace tisíců bootstrapů a Monte Carlo drawdownů pro FTMO simulátor (denní limit 3 %, max ztráta 10 %). Úspora tokenů: jeden skript, ne ruční běhy.
6. **Přeučení a šum:** autoři sami uvádějí nízký poměr signál/šum a riziko přeučení na konkrétní dny jako hlavní problém (Sekce 4). Potvrzuje naše zjištění; RL na jednom dni (Sekce 6.3) je ukázka, **jak ne** validovat. Nepoužívat RL exekuci jako „strategii“.
7. **Neprioritní:** RL exekuce nemá pro účet 100k smysl (malé příkazy, likvidní NQ/ES); přínos je koncepční (náklady), ne přímo kód.

## 6) Míra přečtení
Přečteno celé: 585 řádků textu (Abstrakt, Sekce 1–7, tabulky 1–6, popisy Obr. 1–4, reference). Obrázky 3 a 4 jen z titulků (čísla kroků/s jsou ze Sekce 1). Nic nebylo ověřováno mimo text článku.

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/Zprávy a události|Zprávy a události]] · [[Mapa/Pojmy/Kniha příkazů|Kniha příkazů]] · [[Mapa/Pojmy/AI agenti|AI agenti]]
<!-- /souvisi -->
