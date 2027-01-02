# Jak projít FTMO 2-Step do roka s > 50 % (21. 12. 2026) – ODHAD, KANDIDÁT

Duy 21. 12. 10:51: „udělej všechno pro projití challenge do roka nad 50 %“. Strategie se nemění (S14f), mění se jen **velikost sázky,
denní stop a opakované pokusy**. Skript `scripts/challenge_do_roka.py`, tabulka `vysledky/challenge_do_roka.csv`.
Bootstrap bloků 20 dní z S14f 2019–11/2026 (data už viděná → podle strážce jen KANDIDÁT, potvrdit paperem). Pravidla FTMO 2-Step Swing:
cíl 10 % a 6 %, denní limit 3 % poč. kapitálu, max. ztráta 10 %, min. 4 dny. Poplatek 100k ~540 EUR (ftmo.com, v akci 439 EUR;
vrací se s první výplatou). Nula = stejná volatilita bez výhody (štěstí).

## Proč dosavadní nastavení nestačilo
Při 0,5 % denní vol s R1+R2 projde do roka jen 17 % (Sharpe 1,3) – sázka je moc malá na cíl 10 %. R2 (poloviční velikost v propadu)
chrání, ale brzdí. Největší zabiják je **denní limit 3 %**, ne celková ztráta.

## Výsledky (20 000 cest, do 12 měsíců, s opakováním po porušení)
| Nastavení | Sharpe 1,31 (historie) | Sharpe 1,0 (srážka po zveřejnění) | Štěstí (Sharpe 0) |
|---|---|---|---|
| 0,5 % vol, R1 1,5 % + R2 (dosud) | 17 % | 8 % | – |
| 1,5 %/1,0 % vol, bez pojistek | 71 % (3,8 pokusu) | 59 % (4,4) | 22 % |
| 1,5 %/1,0 % vol, R1 1,5 % | 73 % (1,4) | 58 % (1,6) | 14 % |
| **1,25–1,5 % / 0,75 % vol, R1 2,0 %** | **69–71 % (1,2–1,3)** | **55–57 % (1,3–1,5)** | 14–17 % |
| 1,5 %/1,0 % vol, R1 2,5 % | 81 % (1,3) | 70 % (1,4) | 27 % |

## Doporučení (kandidát, 3 čísla)
- **Fáze 1:** velikost 1,25 % denní vol (2,5× dnešní paper), **denní stop −2 %** (rezerva 1 % k limitu 3 % na skluz), bez R2.
- **Fáze 2:** 0,75 % denní vol, stop −2 %. Funded účet: zpět na 0,5 % + R1+R2 (+R3).
- Rozpočet na 1–2 pokusy (~540–1 100 EUR). Při Sharpe 1,0 ~55 % do roka, při historickém ~70 %.
Rizika: stop −2,5 % je těsně pod limitem (skluz/mezera = porušení) → zvoleno −2 %. Nejlepší výsledky jsou na kraji mřížky (vyšší vol
= víc šance i víc poplatků); nejít výš než 1,5 %. Páka do 4× (FTMO US100 Swing páku ověřit). Spread US100 na FTMO zatím neměřený.
> 23. 12. 2026: Duy vybral menší velikost „Střed“ (0,75 % vol, stop −1,5 %), viz `docs/risk-plan-challenge.md`. Paper ji používá.

Paper od 21. 12. 2026 zapisuje stínový sloupec `ucet_CH_pct` (fáze 1, stop −2 %).

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/FTMO a challenge|FTMO a challenge]] · [[Mapa/Pojmy/Stop-loss|Stop-loss]] · [[Mapa/Pojmy/Náklady a skluz|Náklady a skluz]]
- **Zmiňuje:** [[docs/risk-plan-challenge|Jak zmenšit riziko propadu a zvednout šanci na FTMO (23. 12. 2026)]]
- **Zmiňuje ji:** [[docs/politika-challenge-s30|Politika velikosti sázky pro challenge: závěr (22. 12. 2026)]] · [[docs/strategie-s23-prereg|Předregistrace S23: S14f + větší pozice v den reakce na výsledky…]] · [[runs/S20-soud/1-obhajce|S20-soud: 1-obhajce]] · [[runs/S20-soud/podklady|S20-soud: podklady]] · [[runs/S21-soud/verdikt|S21-soud: verdikt]]
<!-- /souvisi -->
