# S10 předregistrace: ORB (open range breakout) jen ve dnech s velkým nočním gapem – NQ

Zamčeno PŘED během testu (18. 12. 2026, schválil Duy: „ano udělej ten test“).
Zdroj hypotézy: video QuantPad (Thomas), ES 1m, vývoj 2010–2020: win rate ORB 1:1 roste s velikostí gapu
po kvintilech 42 → 52 %, p = 0,000012; plochý open ztrátový (docs/videa-quantpad.md). Neověřený zdroj, test = replikace na NQ.

## Data
`data/nq_1m_adj.parquet` (Databento NQ.c.0 1m, poměrově upravené rolování, 2010-06-07..2026-11-30).
Čas NY (tz America/New_York), jen po–pá, jen RTH 9:30–16:00.
- **Vývoj (IS):** 2010-06 .. 2018-12. **OOS:** 2019-01 .. 2025-11. **Holdout zamčený:** 2025-12 .. 2026-11 (neotvírat bez Duye).
- Vyřadit dny: rolovací (jiný `kontrakt` než předchozí den), < 380 RTH minut (zkrácené seance), chybí 9:30 nebo předchozí close.

## Pravidla (pevná, bez ladění)
- Opening range (OR) = high/low minut 9:30–9:59.
- Událost = první 1m svíčka od 10:00 do 15:30, která **zavře** nad OR high (long) / pod OR low (short). Max 1 obchod denně.
- Vstup = open následující minuty. Stop = druhá strana OR. Cíl = vstup ± (vstup − stop) → 1:1.
  Timeout = close svíčky 15:59. Stop i cíl ve stejné minutě → počítá se stop.
- Gap = |open 9:30 − close předchozího RTH dne| / ATR20 (ATR z RTH denních svíček, jen předchozích 20 dní).
- **Filtr H1:** gap ≥ 60. percentil gapů z předchozích 250 obchodních dní (= horní dvě pětiny, bez pohledu do budoucna).
- Náklady (jako S8): 1,5 ticku na stranu, výstup stopem + 2 ticky, tick 0,25, z reálné ceny `c_raw`. Bez financování (intraday).
- Velikost: riziko 1 % equity na obchod (Duyovo pravidlo; při 1 obchodu denně se žebřík neuplatní).

## Testované varianty (počet pokusů = 2)
- H0: všechny ORB události (kontrola, čekáme žádnou výhodu).
- H1: ORB + filtr gapu.
- Jen diagnostika (nepočítá se jako pokus o výběr): tabulka R po kvintilech gapu (hranice z IS), long vs short.

## Kritéria (H1 musí splnit všechna)
1. IS: kladná monotónní závislost mean R na kvintilu gapu (Spearman přes obchody, p < 0,05) = replikace.
2. OOS: čisté mean R > 0 a t ≥ 2,0; bootstrap 95% interval mean R celý nad 0.
3. OOS Sharpe (denní výnosy, 1 % riziko) ≥ 0,5; při 2× nákladech stále > 0.
4. Permutační test filtru (OOS): 10 000× náhodně vybrat stejný počet dnů z H0 událostí; p < 0,05.
5. Zpoždění vstupu o 1 a 5 minut: mean R > 0.
6. FTMO 2-Step MC (blokový bootstrap 20 dní, 100 000 cest, okno 126 seancí, cíl 10 % + 5 %, denní 5 %, max 10 %, min 4 dny):
   pravděpodobnost projití ≥ 10 p. b. nad nulovou výhodou (stejné výnosy posunuté na průměr 0).
Navíc se vykáže deflated Sharpe s efektivním N ≈ 106 (104 dosud + 2).

Verdikt: splní 1–6 → kandidát na papírové sledování; holdout jen po souhlasu Duye. Jinak NEPROŠLA.
Pozn. FTMO zakazuje „gap trading“ před zprávami a před zavřením trhu; S10 obchoduje po otevření a zavírá v den, to není ten případ (ověřit u FTMO).
