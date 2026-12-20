# S15 předregistrace: Instagram @danielbuilds.ai – IBS a „Turnaround Tuesday“ na NQ

Zamčeno commitem PŘED spuštěním (20. 12. 2026). Zdroj: Duyovy snímky z Instagramu (reel „Comment algo“), 4 strategie,
deklarováno „Backtest 2016–2026, 1-min data, real costs“, každá „10 of 11 profitable years“. Žádná studie ani kód není uveden.
Testujeme jen to, na co máme data zdarma (NQ 1m 2010–11/2025). Zlato (175h kanál), USD/JPY (rozsah 6 h) a DAX potřebují
hodinová/minutová data, která nemáme (Databento klíč v tomto prostředí není) → netestováno.

## A) IBS (na snímku S&P 500, my NQ jako náhrada; US100 je na FTMO)
- 15:55 New York: IBS = (cena − low dne) / (high dne − low dne), rozsah RTH 9:30–15:55.
- Bez pozice a IBS < 0,20 → koupit (open minuty 15:55). V pozici: prodat při dalším 15:55 s IBS > 0,5. Bez stopu, bez cíle. Jen long.
## B) Turnaround Tuesday (na snímku DAX 40, my NQ jako náhrada – jen informativně)
- Pondělí od 9:35 NY: koupit poprvé, když cena < průměr 40 denních close (close RTH). Prodat úterý 15:55. Bez stopu.

## Náklady a velikost
- Futures: 1,5 ticku/stranu. CFD FTMO: + swap long 8,5 % ročně z nominálu za každou noc (víkend 3 noci; ODHAD z S12).
- Výnos 1× nominál; Sharpe z denních výnosů (dny bez pozice = 0).

## Období
IS 2010-06..2018-12, **OOS 2019-01..2025-11 (rozhodující)**, holdout 2025-12..2026-11 zamčený. Pozn.: autor ladil 2016–2026 → OOS se překrývá.

## Kritéria (každá strategie zvlášť, všechna)
1. OOS čistý Sharpe (futures) ≥ 0,5 a t ≥ 2.
2. OOS CFD se swapem Sharpe > 0.
3. Alfa proti NQ (regrese denních výnosů na buy & hold NQ) v OOS: t ≥ 2.
4. Obě poloviny OOS (do 2022-06 / od 2022-07) čistý Sharpe > 0.
5. Permutace načasování (stejný počet obchodů a délka držení, náhodné vstupní dny, 5 000×) p < 0,05.
6. Deflated Sharpe (N = 109) ≥ 0,95.
7. FTMO 2-Step Swing MC (3 %, 10 %, cíle 10 %/6 %, min. 4 dny, 6 měsíců, bloky 20 dnů z OOS), páka = 1 % / σ denního výnosu
   v dnech s pozicí, max. 4×: úspěšnost ≥ bez výhody + 10 p. b.
