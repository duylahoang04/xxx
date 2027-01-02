# Test S26: návrat do value area po neúspěšném průrazu (NQ 1m), 21. 12. 2026

**Verdikt: NEPROŠLO, 0 z 5 kritérií.** Předregistrace `docs/strategie-s26-prereg.md` (zámek cd76df0), kód `scripts/test_s26.py`,
výsledky `vysledky/s26_vysledky.json`. Soud před testem byl zkrácený na 1 kolo: obhájce, žalobce a soudce. Soudce nařídil 6 úprav,
všechny jsou zapracované před zámkem (mezera přes stop se plní na open, profil jen z předchozí plné seance, strop páky 4×,
méně než 300 obchodů znamená nerozhodnuto, neúspěch znamená konec).

| Metrika | OOS 2019–11/2025 | IS 2010-06–2018 |
|---|---|---|
| Sharpe po nákladech 1× | **−0,01** (poloviny −0,53 / 0,51) | **−2,57** |
| Sharpe hrubě (bez nákladů) | 0,48 | −0,21 |
| Sharpe při 2× nákladech | −0,49 | – |
| Průměr R na obchod po nákladech | −0,009 (hrubě +0,024) | −0,157 |
| Úspěšnost obchodů | 44,6 % | – |
| Obchodů | 1 676 (~243 ročně) | – |
| Medián vzdálenosti stopu | 0,19 % ceny | – |
| Bootstrap p | 0,50 | – |
| Zpoždění vstupu 1 min | −0,25 | – |
| Korelace s S14f | −0,03 | – |
| Portfolio S14f + S26 (2×) | 0,51 vs samotná S14f 1,19 | – |
| DSR (N 133) | 0,004 | – |

Long −0,08, short 0,06. Kladné roky jsou jen 2022, 2024 a 2025. Všech 9 let IS je záporných.

## Co to znamená
- Výhoda ani hrubě nepřežila. V IS je záporná už před náklady. V OOS je hrubě slabě kladná (0,48), ale náklady 1,5 ticku na stranu
  ji smažou. Stopy jsou úzké (medián 0,19 % ceny), takže náklady tvoří velkou část R.
- Kladné roky 2022–2025 jsou roky silného obchodování opcí s krátkou expirací a vysoké volatility. Není to stabilní výhoda.
- Nekorelovaná je (−0,03), ale nevydělává. Do portfolia by S14f zhoršila z 1,19 na 0,51.
- Potvrzuje to předpověď: na Nasdaqu ve stejných hodinách intradenní pohyby spíš pokračují (S14f), než se vracejí.
- Tvrzení z videa (výhra 60–65 %) neplatí ani hrubě: úspěšnost je 44,6 % při cíli POC.

## Konec nápadu
Podle předregistrace se žádné varianty nezkouší (cíl protilehlá hrana, jiný koš, jiný čas, filtry). N = 133.

## Chyba v kódu (zapsaná v journal/chyby.md)
Import `ftmo_soulad_s14f` přepsal `OOS_END` na 11/2026, takže se načetl i holdout NQ 12/2025–11/2026. Ten už byl spotřebovaný testem S14f.
Do žádného kritéria nevstoupil, protože OOS i IS se filtrují podle data. Rok 2026 jsme smazali z výsledků a kód opravili
(`S.OOS_END` se nastaví po importech).

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/S26|S26]]
- **Témata:** [[Mapa/Pojmy/Náklady a skluz|Náklady a skluz]] · [[Mapa/Pojmy/Nasdaq|Nasdaq]] · [[Mapa/Pojmy/Stop-loss|Stop-loss]]
- **Zmiňuje:** [[docs/strategie-s26-prereg|Předregistrace S26: návrat do value area po neúspěšném průrazu (NQ…]] · [[journal/chyby|Deník chyb]]
- **Zmiňuje ji:** [[docs/videa-6-kanalu|6 YouTube kanálů: co nám pomůže (21. 12. 2026)]] · [[runs/S27-soud/podklady|S27-soud: podklady]]
<!-- /souvisi -->
