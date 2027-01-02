# Strategie S5 „Odraz na VWAP ve směru trendu“ (Duy), předregistrace v1

Zapsáno 16. 12. 2026 ve 14:10 (Praha), **před testem**. Po zveřejnění výsledků se pravidla nemění. Každá změna = nová verze s novým testem.
Kde Duy ani zdroj neurčil přesné číslo, je to **ODHAD** (označeno).

## Odpovědi Duye (16. 12.)
1. Vstup: odraz na VWAP. 2. Držet hodiny, běžně cíl 2:1, silné setupy nechat běžet. 3. NY + Londýn.
4. Riziko 1 %, po ztrátě 0,5 %, po další ztrátě konec dne; další den zpět 1 %. 7. Po–Čt, max 3 obchody denně.
Doplněno: jen ve směru trendu; „silný setup“ neví → vybrat nejlepší kombinaci potvrzení testem; zprávy: pauza kolem CPI/FOMC/NFP.

## Pravidla
**Data a náklady:** Binance BTCUSDT perp 1m 2021-01 až 2026-11 (stejná data jako test kombinací). Bybit/HyroTrader:
vstup market taker 0,055 % + 1 bp skluz, výstup cílem limit maker 0,02 %, stopem/časem taker 0,055 % + 1 bp skluz.
Funding se počítá podle skutečných 8h sazeb, pokud pozice přes čas fundingu drží.

**VWAP:** denní, kotva 00:00 UTC, typická cena (H+L+C)/3 × objem. (ODHAD: krypto nemá otevírací zvon; alternativa „VWAP od otevření seance“ se netestuje, aby nebylo víc pokusů.)

**Okna vstupu:** Londýn 08:00–11:30 London time, New York 09:30–12:30 NY time (letní čas řeší časová zóna). Po–Čt. (ODHAD délky oken)

**Trend (směr obchodu):** long jen když za posledních 60 min bylo ≥ 45 zavření nad VWAP a VWAP je výš než před 60 min. Short zrcadlově. (ODHAD)

**Signál odrazu:** v trendu nahoru svíčka 1m s low ≤ VWAP a close > VWAP. Vstup na otevření další svíčky.
**Stop:** pod minimum posledních 15 min, nejméně 0,5 × ATR(14) na 15min svíčkách pod vstupem. (ODHAD)
**Cíl (základ):** 2 × riziko. **Časový výstup:** 16:00 NY téhož dne.

**Řízení rizika (Duy):** 1 % účtu na obchod (podle vzdálenosti stopu), po ztrátě 0,5 %, po 2 ztrátách za den konec dne.
Další den 1 %. Max 3 obchody denně, jedna pozice najednou, páka max 2× (HyroTrader).
Varianta navíc (návrh Claude): týdenní brzda, po −3 % za týden riziko na polovinu do konce týdne. Testuje se zvlášť.

**Zprávy:** žádný vstup 30 min před a po zveřejnění CPI, NFP (zaměstnanost USA) a rozhodnutí FOMC (data z oficiálních kalendářů BLS a Fed).

## „Silný setup“ = potvrzení, které vybere test (předem daný seznam)
| ID | Potvrzení | Zdroj |
|---|---|---|
| P1 | delta signální svíčky ve směru obchodu (kupci převažují u longu) | v5 §A3 |
| P2 | denní trend souhlasí (close včera vs. MA50 denně) | v4 Grayscale MA50 |
| P3 | trendový den: cena opustila rozpětí první hodiny seance ve směru obchodu | v5 §L |
| P4 | funding neutrální (průměr 7 dní ≤ 0,01 %/8 h) | v5 §D2 |
| P5 | žádný OI flush (denní změna OI > −2σ) | v5 §D4 |
Varianty: základ bez potvrzení, každé P samostatně (5), každá dvojice (10) = **16 variant**.
Výstup u každé: (a) pevně 2R, (b) „silný běh“: po 2R posuvný stop 1R za maximem, konec 16:00 NY. Celkem **32 pokusů** (+ týdenní brzda u vítěze).

## Vyhodnocení (stejné jako v6 §5)
- Výběr jen na 2021–2023, ověření 2024–11/2026.
- Vítěz: Wilsonova dolní mez úspěšnosti > hranice zisku při 2R po nákladech, OOS čistý zisk > 0, deflated Sharpe > 0,95 při N = 32, permutační test p < 0,05.
- Pro Duye: úspěšnost, zisk na obchod (bps a R), profit factor, Sharpe, max propad, nejhorší den/týden, počet obchodů za měsíc,
  pravděpodobnost projití HyroTrader 2-Step a 1-Step (Monte Carlo 100 000 cest).

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/VWAP|VWAP]] · [[Mapa/Pojmy/Zprávy a události|Zprávy a události]] · [[Mapa/Pojmy/Náklady a skluz|Náklady a skluz]]
<!-- /souvisi -->
