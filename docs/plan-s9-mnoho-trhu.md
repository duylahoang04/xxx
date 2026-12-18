# Plán S9: stejný trend na mnoha trzích (návrh předregistrace, 17. 12. 2026)

**Stav: NÁVRH.** Zamkne se (commit) až po ověření ceny dat a seznamu trhů FTMO, **před stažením výsledků**. Nic zatím neběží.
Zadání Duye (17. 12. 22:17): „najdi data od ropy, zlata, top 20 forexových měn, S&P 500… projdi různé trhy a hledej trh,
ve kterém můj test vychází pozitivně.“

## Hlavní past: „hledat trh, kde to vyjde“
Na 25 trzích vyjde zhruba 1–2 trhy „významně“ čistě náhodou (25 × 5 %). Kdybychom vybrali ten nejlepší, opakujeme chybu S6:
výsledek ze šumu. Proto:
1. **Hlavní verdikt dělá celé portfolio** (všechny trhy se stejným rizikem), ne vybraný trh.
2. Jednotlivé trhy se hlásí jen s korekcí na počet trhů (Benjamini–Hochberg, FDR 10 %) a musí být kladné v obou polovinách období.
3. **Poslední rok (12/2025–11/2026) je zamčený** a otevře se jen jednou, pro finální kandidát.
4. Pravidla se nemění podle trhu (žádné ladění na trh).

## Varianty (jen 2, předem)
- **A = pravidla S6 beze změny** (MA50 long+short, stop 2×ATR20, riziko 1 % → 0,5 % po ztrátě, max 2× equity).
- **B = klasický časový momentum (TSMOM)** podle Moskowitz, Ooi, Pedersen 2012 (*Time Series Momentum*, JFE): znaménko
  12měsíčního výnosu, pozice škálovaná na cílovou volatilitu trhu, rebalanc měsíčně. Přesné parametry doplnit z článku
  v knihovně před zamčením (zdroj nutný, nevymýšlet).
Portfolio: každý trh stejný podíl rizika; celková volatilita portfolia se zvolí podle laťky (`scripts/challenge_matematika.py`).

## Trhy (seznam ověřit v FTMO Free Trial / MT5, co FTMO skutečně nabízí)
- Indexy: S&P 500 (ES), Nasdaq 100 (NQ), Dow (YM), Russell 2000 (RTY), případně DAX, Nikkei.
- Měny (CME futures, ekvivalent párů FTMO): EUR, JPY, GBP, AUD, CAD, CHF, NZD, MXN a další dostupné do ~15 (Duy chce „top 20“,
  v CME futures jich likvidních tolik není; doplnit z ověřeného seznamu).
- Komodity: ropa WTI (CL), zlato (GC), stříbro (SI), měď (HG), zemní plyn (NG).
- Dluhopisy (jen pokud je FTMO nabízí): 10letý (ZN), 30letý (ZB).
- Krypto: BTC, ETH (Binance, už máme).

## Data
- Databento `GLBX.MDP3`, **denní svíčky `ohlcv-1d`, kontinuální podle objemu `.v.0`** (ne `.c.0`: ta roluje až na expiraci,
  viz chyba v `journal/chyby.md`), 2010-06 až 2026-11. Nejdřív `get_cost`, stáhnout **jen se souhlasem Duye a s cenou**
  (zbývá ~105 USD kreditu, platí 6 měsíců od registrace).
- Klíč Databento musí být v `.env` prostředí, kde test poběží (v tomto vlákně není).
- Náklady: ticky na stranu podle trhu (ODHAD), přirážka financování CFD 2,5 % ročně (ODHAD), specifikace FTMO ověřit ručně.

## Kritéria (návrh)
1. Portfolio Sharpe celé období 2010–11/2025 ≥ 0,8 a > 0 v obou polovinách.
2. Deflovaný Sharpe ≥ 0,9 (N = efektivní N projektu + 2 varianty).
3. Permutační p < 0,05 (náhodný posun signálů na všech trzích současně).
4. FTMO 2-Step do 126 seancí ≥ 40 % a o ≥ 15 p. b. víc než bez výhody.
5. Zamčený poslední rok: Sharpe > 0.

## Jak to zrychlit agenty
- Stažení a příprava dat: 1 skript, 1 běh.
- Výpočet: trhy rozdělit do 4 skupin (indexy, měny, komodity, dluhopisy+krypto) a pustit 4 agenty Lab souběžně se stejným kódem.
- Na konci agent Auditor (jako u S8) nezávisle zkontroluje kód a čísla, než to uvidí Duy.
