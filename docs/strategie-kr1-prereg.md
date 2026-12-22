# Předregistrace S33: krypto, tři nové zdroje peněz na 10 největších mincích, 22. 12. 2026

Duy 22. 12. 2026: „model čistě na krypto, top 10 krypto na trhu“ a „nechci stavět okolo něčeho, co už nám vyšlo, ale zbrusu novou věc“.
Nestaví na S14f. Vývoj jen na datech do 31. 12. 2023.

## Zdroj peněz
| Noha | Kdo prodělává a proč nemůže přestat | Typ | Podklad |
|---|---|---|---|
| **T trend** | Drobní obchodníci, kteří reagují pozdě a drží ztráty. Přestat mohou, proto čekám slábnutí. | chyba lidí | Han, Kang, Ryu: 28denní momentum v kryptu, data 2014–2023 (`knihovna/karticky/v2O-momentum-krypto.md`) |
| **L likvidace** | Zadlužený držitel longu, kterému burza pozici prodá za každou cenu. Přestat nemůže, prodej je automatický. | nucený účastník | vlastní hypotéza, žádná studie to přímo neměří |
| **N nové mince** | Kupci nově uvedené mince. Zakladatelé a fondy jim postupně prodávají odemčené tokeny. | nucený/časovaný prodej | [Messari 2025](https://ambcrypto.com/messari-data-shows-binances-2025-listings-down-71-on-average/), [Presto](https://beincrypto.com/binance-listed-tokens-negative-return) |

**Upřímně:** u N je z médií předem známo, že nové mince v roce 2025 padaly. Rok 2025 tedy u N nic nepotvrzuje, rozhoduje až 12/2025–11/2026.
BTC a ETH do 11/2026 už viděly testy S6 a S7 (denní trend, slabý výsledek), T proto není úplně čistá.

## Data
data.binance.vision, perpetual futures USDT-M (`scripts/data_krypto.py`), všech 935 trhů včetně zrušených. **Top 10 podle tehdejšího stavu**
(medián obratu za 30 dní, změna 1. den v měsíci), ne dnešních deset. Na dnešních deseti měl trend 28 dní na vývoji Sharpe 1,43, na tehdejších jen 0,64.

## Pravidla (pevná, `scripts/krypto_strategie.py`, výchozí hodnoty funkcí)
- **T:** směr = průměr znamének výnosu za 7, 14 a 28 dní, long i short, velikost 2 % denní volatility na minci děleno 10. Přepočet jednou denně 00:00 UTC.
- **L:** cena za hodinu spadne o víc než 4 σ (σ ze 7 dnů) a počet otevřených pozic ve stejné hodině klesne o víc než 3 %. Koupit na příští 5min svíčce, prodat po 4 hodinách, 10 % účtu na minci.
- **N:** short každé nové mince od 7. do 90. dne, proti tomu stejně velký long BTC, nejvýš 10 % na minci, denní obrat > 5 mil. USD.
- **K = T + L + N**, každá noha přeškálovaná na 10 % roční volatility podle 2022–2023 (0,421 / 1,277 / 0,187). Neladí se.
- **Náklady:** poplatek 0,05 % na stranu, skluz 0,01 % (T), 0,03 % (L), 0,05 % (N), skutečný funding. Skluz je ODHAD.

Vývoj do 2023: T 0,84 (2022–23 0,73), L 0,43, N 0,39, K (2022–23) 1,12. Prohlédnuté varianty: přibližně 130 (hodiny dne, okna trendu, carry, obrat, likvidace, stáří mince).

## Kritéria (OOS 1/2024–11/2025), pro každou nohu a pro K
1. Čistý Sharpe ≥ 0,5 a kladný v roce 2024 i v 1–11/2025.
2. Sharpe > 0 při dvojnásobných nákladech.
3. Placebo p < 0,05: T proti kruhovému posunu signálu (1 000×), L proti náhodným časům na stejných mincích (1 000×), N proti shortu starších mincí (stáří 180–700 dní, stejný počet). U K se nepočítá.
4. DSR ≥ 0,95 (strážce dat).

Kdo splní 1–3, otevře se mu zamčený rok 12/2025–11/2026: potřebuje Sharpe > 0 i při dvojnásobných nákladech. Splní-li 1–3 a zamčený rok, je to **KANDIDÁT**; s DSR **PROŠLO**. Jinak konec, žádné varianty.

## Předpověď předem (ODHAD)
T 0,3, L 0,4, N 0,8, K 0,8. Šance, že aspoň jedna noha bude KANDIDÁT, asi 35 %.
