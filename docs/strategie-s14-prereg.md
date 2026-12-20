# S14 předregistrace: intradenní momentum „pásmo šumu“ na NQ (Zarattini, Aziz, Barbon 2024)

Zamčeno commitem PŘED spuštěním testu (20. 12. 2026). Po zamčení se pravidla ani kritéria nemění.
Podnět: TikTok @kovaalpha „Day 1“ (registr N8) → testujeme **původní** verzi studie, ne optimalizovanou verzi Maróy (2025).

## Zdroj
Zarattini, Aziz, Barbon (2024), *Beat the Market: An Effective Intraday Momentum Strategy for S&P500 ETF (SPY)*,
Swiss Finance Institute RP 24-97, [RePEc](https://ideas.repec.org/p/chf/rpseri/rp2497.html), SSRN 4824172.
Studie (SPY 2007–2024, po nákladech): 1 985 % celkem, 19,6 %/rok, Sharpe 1,33.
Plný text nedostupný (SSRN 403, St. Gallen mimo síť). Pravidla níže podle prezentace autorů (Bear Bull Traders, Money Show 2024),
souhrnu CXO Advisory a veřejných implementací (TradingView „Noise Area Bands“). **ODHAD:** přesný vzorec hranice (max/min s předchozím close)
a velikost pozice (cíl 2 % denní volatility, páka max. 4×) jsou z těchto sekundárních zdrojů, ne z PDF.

## Pravidla (NQ 1m, RTH 9:30–16:00 New York)
- Platný den: ≥ 380 minut, začíná 9:30, stejný kontrakt jako předchozí den (dny rolování vynechány kvůli chybě NQ.c.0).
- σ_t pro každou minutu dne = průměr |close_t / open_9:30 − 1| z **14 předchozích** platných dnů.
- Horní hranice UB_t = max(open dnes, close včera) × (1 + σ_t), dolní LB_t = min(open dnes, close včera) × (1 − σ_t).
- Rozhodnutí jen v 10:00, 10:30, …, 15:30 podle close minuty končící v daný čas; vstup open další minuty.
- Bez pozice: cena > UB → long; cena < LB → short.
- Long: výstup, když cena < max(UB_t, VWAP_t); short: výstup, když cena > min(LB_t, VWAP_t). Po výstupu může v dalším rozhodnutí vzniknout nový vstup (i opačný).
- Vše se zavře v 16:00 (close 15:59).
- Velikost (studie): páka = min(4, 2 % / σ_d), σ_d = sm. odchylka denních výnosů NQ (close→close RTH) z 14 předchozích dnů.
- Náklady: 1,5 ticku (0,375 b.) na stranu z `c_raw`. Zátěže: 2× náklady; CFD = +3 ticky na každém výstupu.

## Období
IS 2010-06..2018-12 (jen popis), **OOS 2019-01..2025-11 (rozhodující)**, holdout 2025-12..2026-11 zamčený (otevře se jen když projde vše).
Pozor: studie pokrývá 2007–2024, takže OOS se se studií překrývá; jediná data mimo studii jsou 2024-06+ a holdout.

## Kritéria (všechna, jinak NEPROŠLA a nic se nepřelaďuje)
1. OOS čistý Sharpe (denní výnosy) ≥ 1,0 a t průměru ≥ 2.
2. OOS při 2× nákladech Sharpe > 0 a se zátěží CFD Sharpe > 0.
3. Obě poloviny OOS (2019-01..2022-06, 2022-07..2025-11) čistý Sharpe > 0.
4. Slábnutí: hrubý Sharpe OOS ≥ 50 % hrubého Sharpe IS.
5. Zpoždění vstupu o 1 a 5 minut: OOS čistý Sharpe > 0.
6. Permutace (náhodné otočení směru každého obchodu, 10 000×) na OOS: p < 0,05.
7. Deflated Sharpe (efektivní počet pokusů projektu N = 107) ≥ 0,95.
8. FTMO 2-Step Swing MC (denně 3 %, max. 10 % statická, cíle 10 % / 6 %, min. 4 dny, okno 6 měsíců, bloky 20 dnů z OOS),
   velikost pro FTMO = cíl 0,5 % denní volatility (ODHAD volba, ať denní limit 3 % ≈ 6σ), páka max. 4×:
   úspěšnost ≥ úspěšnost bez výhody + 10 p. b.
