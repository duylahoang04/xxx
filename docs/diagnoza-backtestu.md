# Diagnóza: co v backtestech děláme špatně a co s tím (17. 12. 2026)

Zadání Duye (17. 12. 22:02): „co děláme špatně, co můžeme zlepšit, naprav to, přemýšlej, co se děje“.
Prošel jsem kód a výsledky S1–S7, spočítal laťku z pravidel FTMO (`scripts/challenge_matematika.py`) a provedl jeden nový
předregistrovaný test S8 (`docs/test-s8.md`).

## Krátce
Kód je až na drobnosti v pořádku. Chyba je v **přístupu**: hledali jsme strategie bez toho, abychom věděli, jak silná výhoda
na challenge vůbec stačí, měřili jsme na příliš krátkých datech a většinu času jsme strávili tam, kde náklady sežerou všechno.

## 1. Nevěděli jsme, jakou laťku máme přeskočit (hlavní chyba)
Spočítal jsem šanci na projití FTMO 2-Step pro strategii s daným Sharpe a nejlepší velikostí pozice
(`vysledky/challenge_matematika_nejlepsi.csv`, 20 000 cest na bod, tlusté konce, vnitrodenní minimum; model = ODHAD).

**Současná pravidla FTMO (10 % + 5 %, denní ztráta 5 %, max 10 %, bez časového limitu):**
| Sharpe strategie | do 6 měsíců | do 1 roku | bez limitu (5 let) |
|---|---|---|---|
| 0 (žádná výhoda) | 21 % | 26 % | 31 % |
| 0,5 | 29 % | 38 % | 62 % |
| 0,7 | 34 % | 44 % | 74 % |
| 1,0 | 41 % | 54 % | 87 % |
| 1,5 | 52 % | 69 % | 98 % |
| 2,0 | 62 % | 79 % | 99 % |

**Nová pravidla FTMO Swing od 17. 12. 2026 (fáze 2 6 %, denní ztráta 3 %, pokud se nás týkají):**
do 6 měsíců Sharpe 0 → 9 %, 1,0 → 20 %, 2,0 → 40 %.

Co to znamená:
- **Do 6 měsíců (Duyův rámec) s šancí ≥ 40 % potřebujeme Sharpe aspoň ~1,0**, při nových pravidlech ~2,0.
  Nejlepší, co máme, je 0,3–0,67, a to jen na kryptu.
- **Bez časového tlaku stačí mnohem méně:** skutečná výhoda se Sharpe 0,5 projde v ~62 %, pokud obchodujeme pomalu
  (malá volatilita ~7,5 % ročně) a necháme tomu klidně roky. FTMO časový limit nemá.
- **Štěstí projde v 20–30 %.** Jedna prošlá challenge proto nic nedokazuje. Důkaz, že AI trading „není slop“, musí stát
  na statistice (mnoho obchodů, více trhů), ne na jednom úspěchu.
- S6 a S7 jsme navíc dimenzovali na ~5–7 % ročně volatility. Pro 6 měsíců je nejlepší ~15–20 %. Velikost pozice
  jsme volili „bezpečně“ a potom se divili, že challenge trvá roky.

## 2. Krátká data = měříme šum
- Krypto OOS 2024–26 jsou 3 roky. Chyba odhadu Sharpe je ≈ 1/√roky ≈ **±0,6**. Sharpe 0,67 se tak nedá odlišit od nuly ani od 1,2.
- Důkaz: S6 beze změny na 16 letech Nasdaqu (S8) dala **−0,10**. Výhoda z kryptu se nepřenesla.
- BTC 2024–26 jsme už viděli mnohokrát (Hull, S6, S7), takže není čistý.

## 3. Hledali jsme tam, kde to nejde
- 9 208 minutových kombinací, Shen a VWAP běžely na Binance s náklady ~13 bp na obchod tam a zpět. Hrubá výhoda byla 0–1 bp.
  Minutová strategie s takovými náklady nemá šanci, ani kdyby byla dobrá.
- Na FTMO US100 by náklady byly řádově menší (ODHAD ~1–2 bp, specifikace US100 zatím neověřena), ale samotný hrubý signál
  u S5 (VWAP) byl nulový i bez nákladů.

## 4. Jeden trh nestačí
- Trend na jednom trhu má podle literatury Sharpe kolem 0,3; na desítkách nezávislých trhů 0,7–1,0
  (Moskowitz, Ooi, Pedersen 2012, „Time Series Momentum“; Hurst, Ooi, Pedersen 2017, „A Century of Evidence on Trend-Following“;
  čísla ODHAD z paměti, ověřit v knihovně). Naše výsledky 0,3–0,67 přesně odpovídají jednomu až dvěma trhům.
- BTC a ETH jsou silně korelované, takže to je spíš jeden trh než dva.

## 5. Chyby v kódu (malé)
- **S6:** denní „výnos“ byl rozdíl normované equity, ne procentní výnos (`metriky` ve `scripts/test_s6_denni_trend.py`).
  Equity se pohybovala 0,95–1,12, takže vliv na Sharpe < 5 %. Opraveno v novém kódu (S8). S7 počítá správně.
- **S6, S7 Monte Carlo:** limit 730 dní na fázi je vymyšlený. FTMO a HyroTrader limit nemají, Duyův rámec je ale 6 měsíců.
  Měřili jsme tedy něco mezi. Nová laťka počítá 6 měsíců, 1 rok a 5 let zvlášť.
- **S7:** cílová volatilita „úroveň / 2,33 / √2“ dala páku ~0,11×, tedy ~7 % ročně. To byla volba z předregistrace, ne chyba
  výpočtu, ale pro 6 měsíců je to asi třikrát méně, než je optimum.

## Co jsem napravil hned
1. `scripts/challenge_matematika.py` = laťka pro každý další test. Každá předregistrace bude mít cíl „Sharpe ≥ X podle okna“.
2. `docs/strategie-s8-prereg.md` + `scripts/test_s8_nq_trend.py`: S6 beze změny na NQ 2010–2026 (1 pokus). **Neprošla.**
   Denní trend na jednom trhu tím podle pravidel končí.
3. Opravený výpočet denních výnosů a MC pro FTMO s okny 6 měsíců / 5 let a baseline bez výhody (v S8).

## Co dál (doporučení)
1. **Šíře: stejný trend na ~15–25 trzích, které FTMO nabízí** (indexy, měny, zlato, ropa, dluhopisy). Jediná cesta,
   kterou literatura podporuje k Sharpe ~0,8–1,0. Potřeba denní data více futures: Databento kredit (zbývá ~105 USD),
   denní svíčky jsou levné (cenu ověřím přes `get_cost` před stažením). Potřeba Duyův souhlas.
2. **Rozhodnout časový rámec.** Bez 6měsíčního tlaku stačí výhoda Sharpe ~0,5 a malá volatilita. S tlakem potřebujeme ~1,0.
3. **Zamknout poslední rok dat** (12/2025–11/2026) na všech trzích jako finální kontrolu, na kterou se nikdo nedívá,
   dokud nebude jeden finální kandidát.
4. Minutové strategie zkoušet jen na NQ s náklady FTMO (až budou ověřené ve Free Trialu), ne na Binance.
