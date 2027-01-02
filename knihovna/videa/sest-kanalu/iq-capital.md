# IQ Capital – výstup (z výtahů Gemini, ne z přepisů)

## 1) Kdo a co prodává, důvěryhodnost: D
Kanál patří prop firmě IQ Capital (iqap.io). Prodává challenge od 9 USD a masterclass. Skoro každé video je rozhovor nebo live soutěž s hosty a končí reklamou. Čísla hostů (výplaty, win rate 65–95 %) jsou jen tvrzení. Nezávislý audit jsem ve výtazích nenašel. Pár hostů ukázalo objektivní backtest, a ty jsou nejužitečnější.

## 2) Kandidáti na 2. strategii
**A) Kalendářní okna „payday“ (vKh_YJAzh8E, 08:31, 41:50, 47:00, 66:00).**
- Pravidla: denní data. Long na indexu 1.–18. prosince a 12.–18. dne v měsíci. Short NZD/USD 21. 9.–2. 10. Výstup časem, bez stopu.
- Zdroj zisku: vynucené toky (měsíční vklady do fondů, konverze měn kvůli daním na konci roku).
- Trhy: US100, US500 a FX jsou u FTMO.
- Důkaz: jen TradingView backtest hosta. CAGR 5,15 % proti 8,67 % u buy&hold. Sharpe chybí.
- Chybí: přesné dny, kolik oken bylo vybráno (riziko vyladění na datech), swapy CFD, test na nevyladěných datech.
- Proč ji uvádím: je nejlíp nezávislá na S14f. Výnos je ale nízký.

**B) Návrat do value area po failed auction (CGjT1Yi46S8 22:30–27:30; UTd7PiaOaGc 00:00:27).**
- Pravidla: NQ, 2–15 min. Cena vyjede ven z VAH/VAL a vrátí se zpět dovnitř. Vstup tržně. Výstup POC (částečný), protilehlá hrana value area (plný). Stop za swing. Cíl 2R.
- Zdroj zisku: stopy lidí chycených při falešném průrazu.
- Důkaz: jen tvrzení, win rate 60–65 %. Žádný backtest.
- Chybí: přesná definice „návratu“ (kolik svíček, kolik tiků). Naše NQ 1m data stačí na test.
- Je to mean-reversion, takže korelace s momentem S14f by měla být nízká až záporná. To je ODHAD.

**C) MNQ 5min ATR pásmo (snaP5117MxI 07:56–09:21, 16:45–19:14).**
- Pravidla: long po dotyku spodního ATR pásma knotem, limitní příkaz, TP 2×ATR, SL 1,5×ATR, bez otevírací svíčky. Short po svíčce s dlouhým horním knotem, vstup na otevření další, výstup po 1 svíčce.
- Důkaz: backtest long PF 1,53 (DD 2 614 USD), short PF 1,41. Živě údajně PF 1,25 na 703 obchodech (jen tvrzení).
- Chybí: perioda ATR a definice pásma. Také nevíme, zda backtest počítal poplatky.
- Počítej s vysokou korelací s S14f, protože je to stejný trh a stejný čas.

**D) Falešný průraz předchozí svíčky, „CRT“ (z1Z72VJGt08 08:35–21:20; CUFpKkBnrp8 00:46).**
- Pravidla: svíčka C2 prorazí extrém C1 a zavře uvnitř. Vstup na průrazu opačně. TP na druhém extrému C1, pevně 1,5R.
- Důkaz: žádný. Tvrzení o 70–85 % win rate při 1,5R nedává smysl.
- Je to levně testovatelná hypotéza, nic víc.

## 3) Užitečné poznatky
- **Šance na projití:** Conti (wm4A6qo0g3I 32:42) počítal 20 000 Monte Carlo běhů pravděpodobnosti projití challenge. Vyšlo 49,8 % na jeden pokus a 93,6 % na čtyři. Stejný postup (`forward-risk`) použijeme na každou naši strategii.
- **Živé vs. objektivní:** u O4ASr0fh7O8 host tvrdí živě PF 4,03 (22 dní). TradingView backtest na 486 obchodech dává PF 1,38. Při srovnávání tvrzení z videí počítej s propastí kolem 3×.
- **Zisk neznamená přežití:** Ellie (10A35tNGm1A 17:18) má PF 1,47 na 103 obchodech a přesto 5 vyfouknutých financovaných účtů. Hlídej velikost pozice, ne jen očekávání.
- **Denní rozpočet ztráty:** Cimi si určuje pevný limit dne (wdvMzTfJ1IE 21:33, −3 500 USD). Je to jednoduchá pojistka, ale nic nového.

## 4) Marketing nebo neověřitelné
- Výplaty a „champion“ účty: 1,5 M, 2 M, 166 k USD, tvrzení.
- h52a9zFp1d8: zlato v 18:00, držení 1 min 14 s, bez pravidel. Pro ruční obchodování s minutovým zpožděním nepoužitelné.
- Win rate 70–95 % (Rk2G9E7axXw, 10A35tNGm1A) a diskreční order flow (Bookmap, DOM, footprint) bez pravidel.
- Matteo Conti VWAP (wm4A6qo0g3I): jde o VWAP odraz, který jsme už zamítli. Navíc risk 80 b. proti zisku 40 b.
- nlLGlVJGrtw: čísla jsou zmatená (Sharpe 2,2, „Q3 2026“). Prodává software.
- O4ASr0fh7O8 (Hurst + autokorelace + breakout): je to momentum na NQ, tedy kopie S14f. Backtest bez nákladů a bez OOS.

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/Nasdaq|Nasdaq]] · [[Mapa/Pojmy/Průraz|Průraz]] · [[Mapa/Pojmy/Korelace|Korelace]]
<!-- /souvisi -->
