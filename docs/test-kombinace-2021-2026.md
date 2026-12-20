# Test 9 208 kombinací nástrojů na BTC (16. 12. 2026)

Zadání Duye: naučit se stovky kombinací nástrojů a najít tu s **nejnižší chybovostí a nejvyšším ziskem**.
Plán testu byl zapsán předem v `knihovna/v6-kombinace.md` §5. Kód: `scripts/kombinace_data.py` (rysy),
`scripts/kombinace_test.py` (všechny kombinace), `scripts/kombinace_vyhodnoceni.py` (výběr, korekce, challenge).
Čísla: `vysledky/kombinace_vysledky.csv` (po nákladech), `vysledky/kombinace_hrube.csv` (před náklady),
`vysledky/kombinace_finale.csv`, `vysledky/kombinace_souhrn.json`.

## Verdikt
**Žádná kombinace neprošla.** Ze 9 208 testovaných kombinací není ani jedna, která by mimo vzorek (2024–11/2026)
vydělávala po nákladech víc, než by dala náhoda. Podle předregistrovaného pravidla je počet vítězů **0**.

| | Výsledek |
|---|---|
| Testováno kombinací | 9 208 (všechny z katalogu, které jdou spočítat z dat Binance) |
| S aspoň 100 obchody v letech 2021–2023 | 3 478 |
| Typický (medián) zisk na obchod po nákladech | **−9,8 bps** (2021–23), **−9,4 bps** (2024–26) |
| Typický zisk na obchod PŘED náklady | **−0,9 bps** (2021–23), **−0,5 bps** (2024–26) |
| Kladné po nákladech v 2021–23 | 25 z 3 478 (0,7 %) |
| Z nich kladné i v 2024–26 | 3 |
| Nejvyšší úspěšnost (win rate) | 48,6 %; žádná kombinace nemá dolní mez úspěšnosti nad 50 % |
| Vítězů podle pravidla (Wilson > 50 %, OOS zisk > 0, DSR > 0,95) | **0** |

### Nejlepší kandidát (jen pro úplnost, není to vítěz)
K12487: den pod 50denním průměrem (R10) + týdenní anchored VWAP (L7) + průraz potvrzený CVD (T4) + otevření NY
9:30–12:00 (C2) + výstup po 60 min (X3).
- 2021–23: 151 obchodů, úspěšnost 39,7 %, +10,0 bps/obchod.
- 2024–26: 137 obchodů, úspěšnost 40,9 %, +4,7 bps/obchod, Sharpe 0,16, max. propad 4,7 %, výnos ~0,9 % ročně (riziko 0,5 %/obchod).
- Permutační test (náhodný směr ve stejných časech): p = 0,056 **před** korekcí na 10 kandidátů (po korekci ~0,5). Deflated Sharpe ≈ 0.
- Pravděpodobnost projití HyroTrader/FTMO 2-Step: **2,9 %** (stejné obchody bez hrany: 1,9 %). 1-Step: 8 %.
  Důvod: 137 obchodů za 3 roky a malá hrana → cíl 10 % se za rok skoro nikdy nestihne.

## Co to znamená (jednoduše)
1. **Nástroje samy o sobě na 1min datech nemají hranu ani před poplatky.** Medián je −0,5 až −0,9 bps na obchod
   ještě před náklady. Náklady jsou 5–10 bps na obchod. Takže to není o „lepší kombinaci“, ale o tom, že pohyby jsou
   proti nákladům malé.
2. **Order flow spouště nepřidávají nic proti obyčejnému dotyku úrovně.** Před náklady: divergence delty −0,7 bps,
   failed break −0,8, průraz s CVD −1,1, taker extrém −0,9, likvidace −3,5, kontrolní „jen dotyk“ −0,8 bps.
   To sedí se studiemi (order flow předpovídá BTC jen na 0,1–3 s; `knihovna/karticky/v2A`, `v2B`).
3. **Limitní vstup má cenu:** vyplní se hlavně, když cena jde proti nám (nepříznivý výběr). To je vidět v hrubých číslech.
4. Pár kombinací vypadalo dobře v 2021–23 (až +12 bps), ale v 2024–26 se to obrátilo. Přesně proto testujeme mimo vzorek.

## Co jsme přesně testovali
- **Data:** Binance BTCUSDT perpetual 1min, 2021-01-01 až 2026-11-30, 3 110 400 svíček, 0 chybějících
  (data.binance.vision, SHA256 ověřeno). Delta = taker buy − taker sell objem. OI po 5 min a funding z Binance metrics.
- **Kombinace:** R (režim) × L (úroveň) × T (spoušť) × C (čas) × X (výstup) podle `knihovna/v6-kombinace.md`.
  Netestováno (data tu nejsou): R1–R4, R12, L11 (Deribit: DVOL, GEX, skew, walls) a T7 (aggTrades) = 7 598 kombinací.
- **Definice** všech spouští, vstupů a výstupů jsou v hlavičce `scripts/kombinace_test.py`, zapsané před výsledky.
  Kde zdroj neříká přesné číslo, je to ODHAD (např. okno 3 svíček, 30min extrémy, koš profilu 0,1 %).
- **Náklady:** vstup limitem maker 0,02 % + 1 bp nepříznivý výběr; výstup cílem maker 0,02 %; stopem/časem taker 0,055 % + 1 bp slippage
  (Bybit/HyroTrader). Vstup jen pokud cena limit přejde. Stop i cíl ve stejné svíčce = počítá se stop.
- **Velikost:** riziko 0,5 % účtu na obchod, páka max 2×. Jedna pozice najednou.
- **Rozdělení:** výběr jen na 2021–2023, ověření 2024–11/2026.
- **Korekce:** deflated Sharpe (Bailey & López de Prado 2014, N = 9 208), permutace 2 000×, Wilsonův interval.
- **Challenge:** Monte Carlo 100 000 cest z dnů 2024–26: 2-Step (10 % + 5 %, denní 5 %, max 10 %), 1-Step HyroTrader
  (10 %, denní 4 %, max 8 %), max 365 dní na fázi. Vnitrodenní propad = průběžný součet uzavřených obchodů (ODHAD, mírně optimistické).

## Doporučení pro další krok (k cíli: projít prop challenge)
- Minutové kombinace nástrojů jako hlavní strategie **opustit**. Nástroje použít jen jako filtr nebo místo vstupu.
- Otestovat delší horizont (hodiny až dny), kde je pohyb mnohem větší než náklady: denní trend (MA50, 10denní maximum)
  se žebříčkem propadu, což je nejlépe podložený směr ve studiích (`knihovna/karticky/v4-ziskovost-po-nakladech.md`).
  Předem zapsat pravidla, pak teprve testovat.
- Deribit (DVOL, GEX) z tohoto prostředí nejde (www.deribit.com je blokovaný, history.deribit.com DVOL nevrací).
  Má smysl ho doplnit až jako filtr pro strategii, která sama něco vydělává.
