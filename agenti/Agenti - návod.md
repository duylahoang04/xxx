---
tags: [agenti]
---
# Pět agentů

Běží za sebou, během americké seance každou minutu. Každý dělá jednu věc a další si bere jeho výsledek ze složky `agenti/data`. Všechno je pevný kód, žádný odhad AI.

| Agent | Co dělá | Co nastavíš ty |
|---|---|---|
| 1. **Data** | bere data ze zdrojů, které vybereš, zapisuje je a hlídá výpadky | poznámky v `agenti/zdroje` |
| 2. **Signál** | počítá zadanou strategii | poznámky v `agenti/strategie` |
| 3. **Riziko** | může obchod zakázat a při limitu ztráty vše zavře a vypne | [[agenti/nastaveni/Riziko\|Riziko]] |
| 4. **Exekuce** | zapisuje obchody nanečisto a posílá příkazy do MT5, **jen na demo účet** | [[agenti/nastaveni/Exekuce\|Exekuce]] |
| 5. **Dohled** | měří skluz, píše [[agenti/Přehled agentů\|Přehled]] a denní report do `agenti/reporty` | nic |

## Spuštění
1. Nainstaluj Python z [python.org](https://www.python.org/downloads/windows/).
2. Ve složce `agenti/zdroje` zaškrtni `zapnuto` u dat, která chceš použít.
3. Poklepej na `1 Spustit teď.bat`. Během seance běží, dokud okno nezavřeš. Mimo ni proběhne jednou.
4. Automaticky po–pá: `2 Zapnout automaticky.bat`, vypíná to `3 Vypnout.bat`. Počítač musí být zapnutý, notebook v zásuvce.

Zapni je jen na **jednom** počítači. Vault se synchronizuje a dva by si přepisovaly soubory.

## Příkazy do MT5 (demo)
1. Nainstaluj MetaTrader 5, přihlas se na **demo** účet a zapni tlačítko **Algo Trading**.
2. Poklepej na `0 Připravit MT5.bat`.
3. Zapni zdroj [[agenti/zdroje/ceny_mt5|ceny_mt5]].
4. V [[agenti/nastaveni/Exekuce|Exekuci]] změň `kam` na `mt5_demo` a vyplň číslo účtu. Heslo nikam nepiš.

Každý obchod má hned u brokera stop, nejdál tam, kde by došel denní limit. Kdyby počítač nebo program spadl, zůstane jen tenhle stop a pozici musíš zavřít sám.

## Denní report i jinam
Report je poznámka ve vaultu, takže ho máš i v mobilu. Kdo chce zprávu na Discord, přidá ve Windows proměnnou `AGENT_REPORT` s adresou webhooku. Do vaultu ji nepiš.

## Jak zadat zdroj dat
Každá poznámka ve složce `agenti/zdroje` je jeden zdroj. Jméno poznámky jen z písmen bez háčků, číslic a podtržítek. Zdroj platí, když má zaškrtnuté `zapnuto`.

**Připravené zdroje, všechny vypnuté:** [[agenti/zdroje/ceny_mt5|ceny_mt5]] (živé ceny z MT5), [[agenti/zdroje/ceny_nq|ceny_nq]] (soubory s cenami), [[agenti/zdroje/signaly_rucne|signaly_rucne]] (signály vložené ručně), [[agenti/zdroje/vzor_x|vzor_x]] (automaticky z X, placené).

| Položka | Význam |
|---|---|
| `druh` | `ceny` (minutové svíčky), `signaly` (text, ze kterého se pozná nákup, prodej nebo zavřít) nebo `cisla` (jakákoliv hodnota v čase, např. VIX nebo sentiment) |
| `odkud` | `slozka`, `web` nebo `mt5` (jen ceny, k tomu `symbol`) |
| `cesta` | jiná složka než `agenti/vstup/<jméno zdroje>`, nepovinné |
| `url`, `format` | adresa na webu a její formát: `csv`, `json`, `rss` nebo `text`. `{od}` v adrese se nahradí časem posledního záznamu. |
| `klic` | název proměnné Windows s klíčem, začíná `AGENT_`. Samotný klíč do vaultu nepiš. |
| `polozky` | kde je v JSON seznam záznamů, např. `data` nebo `data.items` |
| `sloupce` | když se sloupce jmenují jinak: `{"cas": "created_at", "text": "body"}`. Názvy: `cas`, `open`, `high`, `low`, `close`, `volume`, `text`, `hodnota`. |
| `pasmo` | pásmo časů bez označení: `Praha` (výchozí), `UTC`, `NY`, nebo s posunem, např. `NY+7` |
| `trh` | jen u cen, stejná zkratka jako ve strategii |
| `slova` | jen u signálů: která slova znamenají `nakup`, `prodej`, `zavrit`. Zpráva s více směry najednou se přeskočí. |
| `musi_obsahovat` | bere jen zprávy s některým z těchto slov, nepovinné |
| `platnost_min` | jak dlouho údaj platí v minutách. Bez zadání do konce dne. |

Ve strategii se signál nebo číslo jmenuje `zdroj_` a jméno poznámky, např. `zdroj_signaly_rucne > 0`. Ukázka je [[agenti/strategie/Vzor signály|Vzor signály]].

**Ceny jsou potřeba vždy**, i u strategie jen podle signálů. Bez nich agent neví, za kolik by nakoupil a prodal.

## Jak zadat strategii
Každá poznámka ve složce `agenti/strategie` je jedna strategie. Zkopíruj [[agenti/strategie/Vzor|Vzor]], uprav pravidla a zaškrtni `zapnuto`. Může jich běžet víc, každá má svůj účet. Chybu v zápisu uvidíš v Přehledu a strategie se do opravy nespustí.

Když pravidla změníš, účet začne od nuly. Staré obchody v souborech zůstanou.

| Položka | Význam |
|---|---|
| `trh` | zkratka trhu, stejná jako u zdroje cen, např. `NQ` |
| `casy` | kdy se rozhoduje, čas New York |
| `nakup`, `prodej` | podmínky, které musí platit všechny |
| `zavrit` | podmínky, které pozici zavřou, když platí všechny. Nepovinné. |
| `jinak` | když neplatí nic: `zavri` pozici, nebo ji `drz` |
| `konec` | kdy se vše zavře, nejpozději 16:00. Přes noc se nedrží nic. |
| `stop_pct`, `cil_pct` | stop a cíl obchodu v % ceny, nepovinné. Po stopu se smí v dalším čase vstoupit znovu. |
| `velikost` | `{"typ": "pevna", "paka": 1}` nebo podle volatility jako u [[agenti/strategie/S14f\|S14f]] |
| `max_skok_pct` | když cena přes noc skočí o víc procent, den se vynechá. Nepovinné. |
| `naklad_bodu` | náklad na jednu stranu obchodu v bodech ceny |
| `bez_vstupu_pred_volnem` | časy, kdy se v pátek a před svátkem neotvírá |
| `fomc_zavri` | časy, kdy se v den zasedání Fedu zavírá a neotvírá |

V podmínkách jde použít `>`, `<`, `==`, `+`, `-`, `*`, `/`, čísla a tyto hodnoty:

| Hodnota | Význam |
|---|---|
| `cena` | poslední cena |
| `zdroj_jmeno` | poslední signál (1 nákup, -1 prodej, 0 zavřít) nebo číslo ze zdroje. Když nic neplatí, podmínka neplatí. |
| `otevreni`, `vcera_zavreni` | dnešní otevření, včerejší zavření |
| `vwap` | průměrná cena dne vážená objemem |
| `pasmo_horni`, `pasmo_dolni` | pásmo šumu z posledních `pasmo_dni` dnů (bez zadání 14) |
| `prumer_20` | průměr posledních 20 denních zavření, číslo jde změnit do 50 |
| `max_5`, `min_5` | nejvyšší a nejnižší cena posledních 5 dnů, číslo jde změnit do 50 |
| `max_prvnich_30`, `min_prvnich_30` | nejvyšší a nejnižší cena prvních 30 minut dne |

Ceny jsou jen z americké seance 9:30–16:00 New York.

## Co čekat
- Od rozhodnutí k příkazu do MT5 uplyne pár sekund až minuta.
- Signál ze zprávy se naživo počítá až od chvíle, kdy ho agent načetl, ne od chvíle, kdy vyšel.
- Podle slov se pozná jen jasná zpráva. Ironii ani „nekupuju, no buy“ agent nerozezná.
- S14f potřebuje 15 úplných dnů cen předem. Z MT5 se načtou samy.
- U cen futures dělá přechod na další kontrakt (4× ročně) skok asi o 1 %. Použij spojitý kontrakt nebo US100.
- Agenti neověřují, jestli strategie nebo signály vydělávají.
