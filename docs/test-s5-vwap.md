# Test S5 „Odraz na VWAP ve směru trendu“ (Duy) – 16. 12. 2026

Pravidla: předregistrace `docs/strategie-duy-v1.md` (zapsáno před testem, po výsledcích se nemění).
Kód: `scripts/test_s5_vwap.py`. Čísla: `vysledky/s5_varianty.csv`, `vysledky/s5_souhrn.json`, výpis `vysledky/s5_vypis.txt`.

## Verdikt
**Neprošla.** Žádná z 32 variant nevydělává, ani v letech 2021–23, ani v 2024–11/2026.
Šance na projití HyroTrader 2-Step je prakticky **0 %**, u 1-Step **0,01 %**.

| Vítěz výběru na 2021–23: P2 + P3, cíl 2R | 2021–23 | 2024–11/2026 (ověření) |
|---|---|---|
| Obchodů (za měsíc) | 178 (4,9) | 151 (4,3) |
| Úspěšnost | 36,0 % | 34,4 % (dolní mez 27,3 %) |
| Potřebná úspěšnost na nulu po nákladech | 54,9 % | 55,4 % |
| Zisk na obchod | −0,63 R (−6,3 bps) | **−0,68 R (−9,4 bps)** |
| Profit factor | 0,72 | 0,56 |
| Sharpe | −1,39 | −2,11 |
| Výnos za rok / max. propad | −8,4 % / 30,6 % | −10,5 % / 33,6 % |
| Nejhorší den / týden | −1,6 % / −3,1 % | −1,6 % / −2,1 % |
| Deflated Sharpe (N = 32) | | ≈ 0 |
| Permutace (náhodný směr) | | p = 0,91 |
| HyroTrader 2-Step / 1-Step | | ≈ 0 % / 0,01 % |

P2 = denní trend souhlasí (MA50), P3 = cena opustila rozpětí první hodiny seance ve směru obchodu.
Týdenní brzda (−3 % → poloviční riziko) nic nezměnila: nejhorší týden v ověření byl −2,1 %, brzda se nespustila.

## Proč to nefunguje (jednoduše)
1. **Samotný odraz nemá výhodu ani před poplatky.** Bez nákladů je úspěšnost ~33 % a zisk ~0 R na obchod.
   Při cíli 2R je 33 % přesně hranice nuly. Odraz od VWAP tedy funguje jako hod mincí.
2. **Stop je moc blízko na poplatky.** Medián stopu je 21 bps (čtvrtina obchodů pod 14 bps). Vstup trhem + výstup stopem
   stojí ~13 bps, tedy přes polovinu rizika. Ztráta pak stojí ~1,6 R a výhra dá ~1,6 R místo 2 R.
   Na nulu by bylo potřeba vyhrát ~55 % obchodů, ve skutečnosti to je 34 %.
3. Potvrzení P1–P5 výsledek mírně zlepšují (méně obchodů), ale žádné neotočí znaménko.

## Přesné provedení
- Data: Binance BTCUSDT perp 1m 2021-01 až 2026-11 (0 chybějících minut), funding podle skutečných 8h sazeb.
- VWAP od 00:00 UTC. Okna: Londýn 08:00–11:30 (London time), NY 09:30–12:30 (NY time), Po–Čt.
- Trend, signál, stop, cíl, časový výstup 16:00 NY, riziko 1 % / 0,5 % po ztrátě / konec dne po 2 ztrátách, max 3 obchody,
  páka max 2× přesně podle předregistrace. Upřesnění detailů jsou v hlavičce skriptu (zapsáno před výsledky).
- Náklady: vstup taker 0,055 % + 1 bp, výstup cílem maker 0,02 %, stopem/časem taker 0,055 % + 1 bp.
- Zprávy: okna ±30 min kolem CPI/NFP (8:30 NY) a FOMC (14:00 NY) se s okny vstupu nepřekrývají (ověřeno: 0 minut),
  takže pravidlo nic nevyřadilo.
- Výběr vítěze jen podle Sharpe 2021–23, pak ověření 2024–26. Monte Carlo 100 000 cest, max 365 dní na fázi.
- Poznámka: max. propad se počítá jako součet (bez restartu účtu), proto u nejhorších variant přesahuje 100 %.

## Co dál (k cíli)
Pravidla S5 v1 se už nemění. Pokud chce Duy odraz od VWAP zkusit znovu, musí to být **nová verze s novým testem** a jiným
principem, ne jen jiným číslem. Data ukazují dvě věci, které by nová verze musela vyřešit:
1. širší stop (nad cca 60–100 bps), aby poplatky byly malá část rizika, tedy delší časový rámec (15 min–1 h svíčky),
2. vstup limitem (maker) místo trhem.
Obojí je ale jen odhad směru (ODHAD). Hrubá výhoda odrazu je zatím nulová, takže samo o sobě to nestačí.
Nejlépe doložený směr zůstává denní trend (MA50, 10denní maximum) s žebříčkem propadu (`docs/test-kombinace-2021-2026.md`).
