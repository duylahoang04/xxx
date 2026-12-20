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
## 18. 12. 2026 – S12: MAE z nesourodých cen
- Co: v prvním běhu S12 se denní propad (MAE) počítal z upravených high/low a neupravené close → falešně obří propady, FTMO MC 0 % i pro nulovou výhodu.
- Proč: S9 data mají o/h/l/c zpětně upravené a c_raw surové; smíchal jsem je.
- Změna: MAE z upravené close (`c`), ceny pro náklady z `c_raw`. Zjištěno kontrolou „nulová výhoda musí mít nenulovou šanci“. Kritéria ani parametry se neměnily.

## 19. 12. 2026 – S13 v2
- Co: v1 počítala náklad jako pevných 1,6 bp; 1 tick ES byl v letech 2010–16 (cena 1100–2200) 1,1–2,3 bp na stranu. Proč: náklad v bp ze současné ceny.
  Změna: v2 počítá náklad max(podlaha, body/cena). Průměr 2,6 bp/den místo 1,6 bp.
- Co: výběrové období 2010–16 dalo hrubý Sharpe 0,93, mimo něj 0,36. Lekce: silný IS u dávno zveřejněného efektu nic neslibuje; brána K0 nestačí.
## 20. 12. 2026 – S14 (noise-area momentum NQ): kritérium FTMO špatně nastavené velikostí
- Co: v předregistraci jsem pro FTMO zvolil cíl 0,5 % denní vol; kvůli neaktivním dnům a stropu páky vyšlo jen 0,23 % denně (~4 %/rok),
  takže 6měsíční challenge nemohla projít ani se silnou výhodou (0 % vs 0 %).
- Proč: velikost se nezkontrolovala proti cíli 10 % + 6 % před zamčením.
- Změna: v předregistraci vždy spočítat, jakou roční vol/výnos velikost dá, a ověřit, že cíl challenge je v okně dosažitelný.

## 20. 12. 2026 – Instagram @danielbuilds.ai: „10 of 11 profitable years“ u všech 4 strategií
- Co tvrdili: 4 strategie (IBS, TT, zlato, USD/JPY), každá 10 z 11 let ziskových, „real costs“.
- Co vyšlo u nás: IBS a TT na NQ věrohodné (hlavně beta / malý výnos), zlato PF 1,00 a USD/JPY 1,08 (4/10 a 6/10 let).
- Poučení: stejné „10 z 11“ u všech strategií = známka výběru nejlepších výsledků. Ověřit vždy na vlastních datech s předregistrací.
## 2026-12-18 – S10 (ORB + gap z videa QuantPad)
- Co: veřejný nález „velký gap zvyšuje úspěšnost ORB“ se na NQ zopakoval statisticky (p 0,00004), ale po nákladech ztrátový a v OOS filtr nepřidal nic (permutace p 0,53).
- Proč: video počítalo bez nákladů; statistická významnost ≠ obchodovatelná výhoda (stejné jako OFI, Cont 2011).
- Změna: u každého nápadu z videa nejdřív spočítat hrubé R vs. náklady v R, teprve pak testovat filtry.

## 2026-12-18 – S11 (momentum poslední půlhodiny, Baltussen 2021)
- Co: recenzovaný efekt (NQ t 7,97 ve studii) je na NQ 2010–2025 hrubě 0,4 bp/obchod (IS) a −0,1 bp po 6/2020; náklad 0,5–2 bp.
- Proč: studie bez nákladů, koš trhů a delší historie; efekt po zveřejnění zmizel. Bez stopu by jeden obchod vzal až 6,8 % účtu.
- Změna: u intradenních nápadů nejdřív spočítat hrubý bp/obchod na našich datech (5 s skript) a porovnat s náklady; teprve pak soud a plný test.
