# S9 „Stejný trend na 30 trzích“, předregistrace (ZAMČENO)

Sepsáno 18. 12. 2026 ve 22:10 (Praha), **po stažení a kontrole dat, před jakýmkoli výpočtem výsledků**. Navazuje na
`docs/plan-s9-mnoho-trhu.md`. Po výsledcích se pravidla, trhy ani kritéria nemění.

## Data
- Databento GLBX.MDP3, `ohlcv-1d`, `.v.0` (přední kontrakt podle objemu) + `.v.1`, 2010-06-07 až 2026-12-17, cena 3,10 USD
  z kreditu (schválil Duy 18. 12.). Skript `scripts/stahni_databento_s9.py`.
- Příprava `scripts/s9_priprav.py`: výnos dne = close předního kontraktu / včerejší close **téhož** kontraktu, takže rolování
  nedělá skok a pohyb dne se nezahodí. Nedělní večerní seance sloučena do pondělí. Kontrola: `vysledky/s9_kontrola_dat.csv`
  (chybějící cena při rolování: 6L 36 dní, ZC 7, ZS 3, ZW 2, 6Z/HO/SI 1, jinak 0; takový den má výnos 0).
- **30 trhů:** indexy ES, NQ, YM, RTY (od 2017-07), NKD; měny 6E, 6J, 6B, 6A, 6C, 6S, 6N, 6M, 6Z, 6L; energie CL, HO, RB, NG;
  kovy GC, SI, HG, PL; dluhopisy ZT, ZF, ZN, ZB; zemědělství ZC, ZW, ZS. Žádný trh se nevyřazuje podle výsledku.

## Období
- Hodnocení: **2011-07-01 až 2025-11-30** (rozjezd ukazatelů od 2010-06). Poloviny: 2011-07..2018-06 a 2018-07..2025-11.
- **Zamčený poslední rok 2025-12-01 až 2026-12-17**: otevře se jednou, jen pro variantu, která splní kritéria 1–4.

## Varianta A = pravidla S6 beze změny, na denních svíčkách, každý trh zvlášť
- Long, když close > SMA50, výstup při close < SMA50; short zrcadlově; obchod na open dalšího dne.
- Stop vstup ± 2 × ATR(20), kontrola na high/low dne (mezera přes stop = výstup na open). Po stopu znovu vstup, pokud stav platí.
- Riziko 1 % z equity trhu, po ztrátě 0,5 %, po zisku zpět 1 %; notional max 2× equity.
- Portfolio A = průměr denních výnosů všech trhů, které mají ten den data (stejná váha).

## Varianta B = časový momentum (Moskowitz, Ooi, Pedersen 2012, *Time Series Momentum*, JFE 104(2), doi 10.1016/j.jfineco.2011.11.003)
- Na posledním obchodním dni měsíce: znaménko 12měsíčního výnosu (252 dní) upravené řady. Pozice drží 1 měsíc.
- Velikost: váha = 40 % / σ, σ = roční ex-ante volatilita z EWMA čtverců denních výnosů s těžištěm 60 dní (δ = 60/61, ×261).
  Parametry 12 měsíců, 1 měsíc, 40 %, těžiště 60 dní jsou z článku (sekce 2.4 a 3). Výhrada: převzato z paměti, článek
  v knihovně zatím není, zdroj je výše; pokud by se lišil, platí tato předregistrace a rozdíl se zapíše jako odchylka.
- Změna pozice za close posledního dne měsíce, výnos od dalšího dne. Váha během měsíce konstantní (zjednodušení, ODHAD).
- Portfolio B = průměr vážených výnosů trhů (jako v článku).

## Náklady (ODHAD, specifikace FTMO CFD neověřené)
- Každá strana 1,5 ticku daného kontraktu na skutečné ceně (A: vstup a výstup; B: |změna váhy| × náklad), u stopu A + 2 ticky.
- Financování CFD 2,5 % ročně z notional za každý den v pozici (1/252).
- Zátěžový test (jen informace): 3 ticky na stranu.

## Kritéria (varianta projde jen při splnění 1–4, pak rozhodne 5)
1. Portfolio Sharpe 2011-07..2025-11 ≥ 0,8 a > 0 v obou polovinách.
2. Deflovaný Sharpe ≥ 0,9; N = 104 (S8 N = 102 + 2 varianty S9); rozptyl Sharpe pokusů = (0,5 ročně)² (ODHAD).
3. Permutační p < 0,05: 1 000 kruhových posunů signálů **všech trhů o stejný** náhodný počet dní (60 až n − 60).
4. FTMO 2-Step (fáze 1 +10 %, fáze 2 +5 %, denní ztráta 5 % podle nejhoršího stavu dne, max. ztráta 10 %, min. 4 obchodní
   dny) do 126 seancí: projití ≥ 40 % a o ≥ 15 p. b. víc než stejná řada bez výhody. 100 000 cest, blokový bootstrap 20 dní.
   Portfolio se škáluje na cílovou volatilitu 5 / 10 / 15 / 20 / 25 % ročně, bere se nejlepší úroveň (a pro informaci i okno 1 260 seancí).
5. Zamčený rok: Sharpe > 0.

## Jednotlivé trhy (jen informace, nic se podle nich nevybírá)
p-hodnota z t = Sharpe × √let, korekce Benjamini–Hochberg FDR 10 % přes 30 trhů, a musí být kladný v obou polovinách.
Trh, který projde jen bez korekce, se hlásí jako „pravděpodobně náhoda“.
