# S16 předregistrace: Instagram @danielbuilds.ai – kanálový průraz zlato a denní rozsah USD/JPY

Zamčeno commitem PŘED stažením a spuštěním (20. 12. 2026). Zdroj: Duyovy snímky (reel „Comment algo“), deklarováno
„2016–2026, 1-min data, real costs“: zlato win 58 %, PF 1,39; USD/JPY win 46 %, PF 1,22; obojí „10 of 11 profitable years“.
Data: Databento GLBX.MDP3 GC.v.0 (zlato) a 6J.v.0 (JPY futures; USD/JPY = 1/6J, průraz nahoru u USD/JPY = průraz dolů u 6J,
obě strany se obchodují, takže pravidlo je symetrické). Minutová data, když budou ≤ 10 USD; jinak hodinová (pak fill na open další hodiny, ODHAD horší přesnost).

## A) Channel Breakout zlato
- Hodinové svíčky (z minut). Close hodiny > nejvyšší high předchozích 175 hodin → long; close < nejnižší low 175 h → short. Vstup open další minuty.
- Stop 0,5 %, cíl 1 % od vstupu. Trailing: jakmile je zisk ≥ 0,5 %, stop se posouvá 0,5 % za nejlepší cenou (výklad „trailing stop from +0,5 %“, ODHAD).
- Jeden obchod na průraz: nový vstup až po návratu close dovnitř kanálu. Když se stop i cíl trefí ve stejné minutě, počítá se stop.
## B) Daily Range Breakout USD/JPY (6J)
- Server FTMO = čas Atén (UTC+2/+3). V 06:00 serveru: high/low posledních 6 hodin (00:00–06:00). Stop příkazy na obou stranách, první vyplněný ruší druhý.
- Stop ztráty = druhá strana rozsahu. Výstup ve 21:00 serveru. Jen pondělí až pátek.

## Náklady
Futures 1,5 ticku/stranu (GC tick 0,10 USD, 6J tick 0,0000005) + při stopu 1 tick skluz. CFD zátěž: 2× náklady; zlato přes noc + swap 5 % ročně z nominálu (ODHAD, ověřit v MT5).

## Období
IS 2016-01..2020-12, **OOS 2021-01..2025-11 (rozhodující)**, holdout 2025-12..2026-11 zamčený. Autor ladil na 2016–2026 → OOS se překrývá s jeho daty.

## Kritéria (každá strategie zvlášť, všechna)
1. OOS čistý Sharpe (denní, 1× nominál) ≥ 0,5 a t ≥ 2.
2. OOS při 2× nákladech (zlato i se swapem) Sharpe > 0.
3. Obě poloviny OOS (2021-01..2023-06, 2023-07..2025-11) Sharpe > 0.
4. Permutace (náhodné otočení směru obchodů, 10 000×) p < 0,05.
5. Zpoždění vstupu o 1 minutu (u hodinových dat o 1 hodinu): Sharpe > 0.
6. Deflated Sharpe (N = 111) ≥ 0,95.
7. FTMO 2-Step Swing MC (3 %, 10 %, 10 %/6 %, min. 4 dny, 6 měsíců, bloky 20 dnů z OOS), páka = 1 % / σ denního výnosu ve dnech s obchodem, max. 10×:
   úspěšnost ≥ bez výhody + 10 p. b.
