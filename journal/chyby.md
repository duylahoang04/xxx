# Deník chyb

Každá chyba: datum, co se stalo, proč, co jsme změnili, jak jsme to ověřili.

## 2026-12-16 – nulové náklady v cache numba (test kombinací)
- **Co:** vyhodnocení top 10 kombinací ukázalo kladný průměr výnosu u kombinace, která měla po nákladech záporný zisk.
- **Proč:** funkce `simuluj` brala náklady z globálních konstant a numba je při `cache=True` „zapekla“ do uložené verze.
  Diagnostický běh bez nákladů (BEZ_NAKLADU=1) uložil verzi s nulovými poplatky a další skript ji použil.
- **Co jsme změnili:** náklady se předávají jako argument (`NAKLADY`), cache vypnutá. Vše přepočítáno.
- **Ověření:** hlavní tabulka (medián −9,8 bps) je stejná před i po opravě; finále teď sedí s hlavní tabulkou
  (K13765 −3,6 bps i v permutaci a challenge). Kontrola challenge na syntetických datech: nulová hrana projde fází 1 v 38 %.

## 2026-12-16 – pandas asi8 v jiných jednotkách (test S5)
- **Co:** první běh testu S5 dal 0 obchodů.
- **Proč:** `DatetimeIndex.asi8` vrací čísla v jednotkách indexu (zde sekundy/mikrosekundy), ne vždy v nanosekundách. Časový výstup 16:00 NY tak ukazoval na začátek dat.
- **Co jsme změnili:** převod přes `.values.astype("datetime64[m]")`. **Ověření:** 6 957 signálů, obchody ukončené nejpozději 16:00 NY.

## 2026-12-17 – denní výnos jako rozdíl equity (test S6)
- **Co:** `metriky` v `scripts/test_s6_denni_trend.py` počítala denní „výnos“ jako rozdíl normované equity, ne jako procento.
- **Proč:** `np.diff(np.r_[1.0, eq])` místo `eq / eq_předchozí − 1`.
- **Dopad:** equity 0,95–1,12, takže Sharpe a MC posunuté o < 5 %. Verdikt S6 se nemění.
- **Co jsme změnili:** nový kód (S8) počítá procentní výnos. S7 počítal správně.

## 2026-12-17 – chyba přístupu: testovali jsme bez laťky (diagnóza)
- **Co:** S1–S7 jsme posuzovali bez toho, abychom znali Sharpe, který challenge v daném čase potřebuje. Velikost pozic (5–7 % vol ročně)
  neodpovídala 6měsíčnímu cíli (optimum ~15–20 %) a MC měl vymyšlený limit 730 dní.
- **Proč:** pravidla prop firmy jsme dávali do MC až na konci, ne na začátek jako cíl.
- **Co jsme změnili:** `scripts/challenge_matematika.py` = laťka pro každou předregistraci (6 měsíců: Sharpe ~1,0 pro 40 %).
  Podrobně `docs/diagnoza-backtestu.md`.

## 2026-12-17 – výhoda S6 se nepřenesla na jiný trh (S8)
- **Co:** S6 (Sharpe 0,67 BTC/ETH) beze změny na NQ 2010–2026 = Sharpe −0,10, permutace p 0,72.
- **Proč:** 3 roky dat = chyba Sharpe ±0,6; krypto výsledek byl nejspíš šum nebo vlastnost kryptu.
- **Co jsme změnili:** každý kandidát musí projít i na jiném trhu s dlouhou historií, než se o něm uvažuje pro challenge.

## 2026-12-17 – rolování NQ.c.0 na expiraci (data Nasdaq)
- **Co:** audit S8 zjistil, že kontinuální `NQ.c.0` přechází na nový kontrakt až po expiraci: pátek 9:29 NY → neděle 18:00.
  Poměrová úprava v `scripts/nq_priprav.py` tento skok vynuluje, takže pohyb trhu za tu dobu chybí (66 rolování, nejhorší −10,3 %).
- **Dopad:** S8 ≈ +0,04 Sharpe, verdikt beze změny. Pro minutové a stopové testy na NQ je to ale chyba.
- **Co změníme:** před dalším testem na NQ rolovat ~8 dní před expirací (oba kontrakty v datech), nebo stáhnout `NQ.v.0` (podle objemu)
  jen se souhlasem Duye a s cenou z `get_cost`.

## 2026-12-18 – přirážka CFD na trzích s nízkou volatilitou (test S9)
- **Co:** TSMOM (S9 B) má hrubě Sharpe 0,42, s přirážkou financování 2,5 % ročně z notional −0,54.
- **Proč:** cílová volatilita dává u klidných trhů (2leté dluhopisy, měny) vysokou páku, a přirážka se platí z notional, ne z rizika.
- **Co jsme změnili:** u každého testu pro CFD prop firmu počítat náklad financování vůči riziku pozice a klidné trhy buď vynechat
  předem, nebo použít skutečné swapy firmy (FTMO swapy ověřit v MT5). Verdikt S9 se tím nemění (laťka ~1,0).
