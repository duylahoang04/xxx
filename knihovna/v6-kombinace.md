# Kombinace nástrojů: katalog a plán testu (16. 12. 2026)

Zadání Duye: naučit se stovky kombinací nástrojů a najít tu s **nejnižší chybovostí a nejvyšším ziskem**.

**Upozornění k poctivosti:** žádný zdroj nedokládá úspěšnost konkrétní kombinace (viz `v5-manual-nastroju.md`).
Kombinace níže jsou **složené z pravidel, která zdroje popisují**. Zda fungují, rozhodnou jen data.
Při stovkách pokusů se některá kombinace „trefí“ náhodou, proto test běží jako trychtýř s korekcí na počet pokusů (sekce 5).

Každá kombinace = **Režim (R) × Úroveň (L) × Spoušť (T) × Čas (C) × Výstup (X)**.
Generátor: `scripts/kombinace.py` → `knihovna/kombinace.csv`: **16 806 povolených kombinací** (9 208 jen z 1min dat Binance, 1 296 z aggTrades, 6 302 potřebuje Deribit). Pravidla, co spolu nedává smysl (např. fade v trendovém režimu), jsou ve skriptu.

---

## 1. Režim dne (R): „bude dnes trh spíš klidný, nebo trendový?“
| ID | Pravidlo | Data | Zdroj |
|---|---|---|---|
| R0 | bez filtru | – | – |
| R1 | DVOL pod 30denním mediánem (klid) | Deribit | v5 §O, §M |
| R2 | DVOL nad 30denním mediánem (neklid) | Deribit | v5 §O |
| R3 | taker-flow GEX dealerů kladný (cena se lepí) | Deribit obchody | v5 §H, §I; Glassnode |
| R4 | taker-flow GEX záporný (pohyby se zesilují) | Deribit obchody | v5 §H |
| R5 | funding neutrální (průměr 7 dní ≤ 0,01 %/8 h) | Binance metrics | v5 §D2; CryptoQuant |
| R6 | funding přehřátý (> 2σ) | Binance | v5 §D2, §D4 |
| R7 | OI flush (denní změna OI < −2σ) | Binance metrics | v5 §D1, §D4 |
| R8 | OI build-up (denní změna > +2σ) | Binance metrics | v5 §D4 |
| R9 | denní trend nahoru (close > MA50 denně) | Binance | v4 (Grayscale MA50) |
| R10 | denní trend dolů (close < MA50) | Binance | v4 |
| R11 | jen pracovní dny | Binance | v5 §K (víkend 0,6× vol.) |
| R12 | skew: puty drahé (25Δ RR nad 80. percentilem) | Deribit | v5 §M |
| R13 | trendový den: cena mimo IB o > 1× IB | Binance | v5 §L, v3U (CBOT) |
| R14 | rovnovážný den: cena uvnitř IB do 12:00 NY | Binance | v5 §L, v3U |

## 2. Úroveň (L): „kde má smysl jednat?“
| ID | Úroveň | Zdroj |
|---|---|---|
| L1 | VWAP seance NY ±1 SD | v5 §A6 (NinjaTrader), §J |
| L2 | VWAP seance NY ±2 SD | v5 §J (EdgeTools: odchylka ~2,75σ) |
| L3 | POC předchozího dne | v5 §A6, §J |
| L4 | VAH / VAL předchozího dne (70 %) | v5 §A6, v3U |
| L5 | naked POC (posledních 5 dní) | v5 §J |
| L6 | IB high / low (první hodina NY) | v5 §L |
| L7 | anchored VWAP od otevření týdne | v5 §L (Shannon) |
| L8 | max / min předchozího dne | v5 §A2 (ATAS), §J |
| L9 | LVN předchozího dne (průchod) | v5 §A6 |
| L10 | kulaté číslo (násobek 1 000 USD) | v5 §N (Bookmap), QQQ walls |
| L11 | call / put wall BTC (největší OI gamma) | Deribit | v5 §B1 |

## 3. Spoušť (T): „co musí udělat agresoři u úrovně?“ (směr = F fade / K pokračování)
| ID | Pravidlo (z 1min dat: taker buy volume → delta) | Směr | Zdroj |
|---|---|---|---|
| T1 | divergence delty: nové max/min ceny, CVD ne | F | v5 §A3, §E3 |
| T2 | absorpce (náhrada): objem > 2× průměr, rozpětí < 0,5× průměr, delta proti pohybu | F | v5 §A4, §E3 |
| T3 | failed break: průraz úrovně a návrat do 3 svíček | F | v5 §A2, §E3 (ATAS) |
| T4 | průraz potvrzený CVD (CVD nové max s cenou) | K | v5 §A3, §A6 |
| T5 | extrémní taker poměr (> 2σ) a obrat svíčky | F | v5 §D6, CryptoQuant |
| T6 | likvidační kaskáda: OI −1 % za 5 min + obrat | F | v5 §D5, v2L |
| T7 | stacked imbalance ≥ 3 úrovně (z aggTrades) | K | v5 §A2 |
| T8 | návrat k VWAP po dotyku pásma (čistá cena, bez order flow) | F | v5 §A6 (kontrolní skupina) |

## 4. Čas (C) a výstup (X)
| ID | Okno | Zdroj |
|---|---|---|
| C1 | celý den | – |
| C2 | otevření NY: 9:30–12:00 New York | v5 §K (MDPI: peak hodina) |
| C3 | Londýn 03:00–09:30 NY | v5 §S |
| C4 | Asie 18:00–03:00 NY | v5 §S |
| C5 | bez 5 min kolem čtvrthodin a makro zpráv | v5 §K (Kim & Hansen), §Q |

| ID | Výstup | Zdroj |
|---|---|---|
| X1 | cíl VWAP/POC, stop za úroveň + 0,25 ATR | v5 §A6 |
| X2 | pevně 1,5R (stop 1× ATR 14 na 5 min) | ATAS příklady (1,4–5 R) |
| X3 | časový stop 60 min | v2H, v4 |
| X4 | stop 1 ATR, posuvný stop po 1R | – (kontrola) |

## 5. Jak test chrání před náhodou (předregistrováno)
1. **Rozdělení:** ladit 1. 1. 2021 – 31. 12. 2023, ověřit 1. 1. 2024 – 30. 11. 2026 (OOS). Do OOS se nesahá, dokud není výběr hotový.
2. **Náklady:** vstup limitem (maker 0,02 %) jen když se vyplní, jinak obchod není (F11). Výstup stopem taker 0,055 % + slippage 1 bp.
   Nepříznivý výběr −1 bp po vyplnění (Albers 2025).
3. **Trychtýř** (méně pokusů = menší šance na náhodu):
   - Krok 1: každá dvojice L × T bez filtru. Postoupí jen ty s kladným čistým výsledkem a ≥ 100 obchody.
   - Krok 2: k postupujícím přidat filtry R a okna C.
   - Krok 3: výstupy X.
   - Počet všech pokusů se zapisuje (pro korekci).
4. **Korekce:** deflated Sharpe (Bailey & López de Prado) s počtem pokusů, permutační test (náhodné vstupy ve stejných časech),
   Wilsonův 95% interval úspěšnosti. Kombinace „vyhrává“, jen když dolní mez úspěšnosti > 50 % **a** OOS čistý zisk > 0 **a** DSR > 0,95.
5. **Skóre pro Duye:** úspěšnost (win rate), čistý zisk na obchod v bp, profit factor, Sharpe, max drawdown,
   pravděpodobnost projití FTMO/HyroTrader challenge (Monte Carlo 100 000 cest).
6. Každá chyba → `journal/chyby.md`. Postup → `docs/POSTUP.md`.

## 6. Co nejde zdarma / bez dalšího povolení
- R1–R4, R12, L11 potřebují Deribit (z prostředí „mf-millionaire-trading“ jde, z vestavěného ne).
- T7 potřebuje aggTrades (velká data, zdarma z data.binance.vision).
- Akciové filtry (ES/NQ) potřebují Databento (kredit 125 USD), **jen se souhlasem Duye**.

## 7. Jak díly spolu fungují (vysvětlení pro Duye)
Kombinace je jako kontrolní seznam pilota: obchod jen když **všech 5 dílů řekne ano**. Každý díl odpovídá na jinou otázku:
1. **Režim** – jaký je dnes trh? (klidný → obchoduju odrazy; trendový → obchoduju průrazy)
2. **Úroveň** – kde? (jen u míst, kde se velcí rozhodují: VWAP pásmo, POC, max/min včera, IB, gamma zeď)
3. **Spoušť** – teď? (order flow ukáže, kdo u úrovně vyhrává: divergence delty, absorpce, failed break, CVD potvrzení)
4. **Čas** – je v trhu dost lidí? (otevření NY, ne víkend, ne 5 min kolem zpráv)
5. **Výstup** – kdy ven? (cíl a stop dané předem)

### Příklad A: odraz v klidném dni (fade)
R1 DVOL nízko + R3 kladná gamma → dealeři tlumí pohyby, cena se vrací k průměru.
L2 cena dojde na VWAP +2 SD. T1 cena udělá nové maximum, ale CVD už ne (kupci docházejí).
C2 otevření NY. X1 short limitem, cíl VWAP, stop nad maximum + 0,25 ATR.

### Příklad B: průraz v neklidném dni (pokračování)
R4 záporná gamma + R13 cena opustila IB o víc než 1× → dealeři pohyb zesilují.
L8 cena prorazí včerejší maximum. T4 CVD dělá nové maximum spolu s cenou (průraz tlačí skuteční kupci).
C2. X2 long, stop 1 ATR, cíl 1,5R.

### Příklad C: po vyčištění páky
R7 OI flush (pozice s pákou se zavřely) + R6 funding byl přehřátý (data CryptoQuant: po takovém flushi 65 % nahoru, ale jen 17 případů).
L4 cena u včerejšího VAL. T6 likvidační kaskáda a obrat svíčky. X3 časový stop 60 min.

### Proč některé kombinace vyřazujeme
Odraz (fade) v trendovém dni nebo průraz v klidném dni jde proti tomu, co zdroje o režimu říkají. LVN je místo, kde cena projíždí, ne kde se odráží.

### Kontrolní skupina
T8 = stejné úrovně bez order flow. Když kombinace s order flow nebude lepší než T8, order flow nepřidává nic.

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/Order flow|Order flow]] · [[Mapa/Pojmy/VWAP|VWAP]] · [[Mapa/Pojmy/Gamma a dealeři|Gamma a dealeři]]
- **Zmiňuje:** [[knihovna/v5-manual-nastroju|Manuál nástrojů order flow a option flow (BTC, Nasdaq, S&P 500)]] · [[journal/chyby|Deník chyb]] · [[docs/POSTUP|Postup: co jsme udělali a jak jsme k tomu došli]]
- **Zmiňuje ji:** [[knihovna/kvant/09-statistika-preuceni|09 Statistika backtestů a přeučení]]
<!-- /souvisi -->
