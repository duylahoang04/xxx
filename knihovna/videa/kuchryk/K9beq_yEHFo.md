# Jsi ve ztrátě? Takhle zjistíš, jestli je to vpořádku...
https://www.youtube.com/watch?v=K9beq_yEHFo · délka 172s · zhlédnuto přes Gemini (gemini-3.5-flash-lite) 20. 12. 2026; výtah = pozorování Gemini, ne doslovný přepis


Jako kritický kvantitativní analytik ti přináším přesné shrnutí informací obsažených ve videu, rozdělené do požadovaných bodů. Nic si domýšlením nepřidávám; co ve videu zaznělo, to je uvedeno níže.

### (1) Konkrétní obchodní pravidla / strategie
* **Trh:** Bitcoin (zmíněno v čase 01:46).
* **Vstup, výstup, stop, timeframe:** Ve videu **nejsou** žádná konkrétní pravidla pro vstup, výstup, stop-loss ani použitý timeframe uvedeny.

### (2) Tvrzení s čísly
* **Počet obchodů v algoritmickém backtestu:** 1 300 uzavřených obchodů (čas 01:05).
* **Historický (původní) drawdown strategie na Bitcoinu:** -18,33 % (čas 02:00).
* **Výsledky Monte Carlo simulace (po 1 000 náhodných záměnách pořadí obchodů):**
  * V 50 % případů drawdown nepřevýšil -20,7 % (čas 02:03).
  * V 75 % případů drawdown nepřevýšil -24 % (čas 02:08).
  * V 95 % případů (standard pro tradery) maximální drawdown nepřekročil -30,3 % (čas 02:10–02:30).

### (3) Metody testování / řízení rizika
* **Monte Carlo simulace:** Matematická technika využívající náhodný výběr (zákon velkých čísel) k odhadu rozsahu a pravděpodobnosti možných výsledků v nejistých situacích. V tradingu se aplikuje na algoritmický backtest tím, že se nahodile prohodí pořadí již uskutečněných obchodů (např. 1 000krát), aby se získala distribuce možných budoucích drawdownů (čas 00:20–02:30).
* **Algoritmický backtest / equity křivka:** Používá se jako výchozí data (včetně statistik a historického maximálního drawdownu) pro následnou Monte Carlo simulaci (čas 01:05).
* **Velikost pozice, EV, backtest (jiné než Monte Carlo):** Žádné konkrétní vzorce pro velikost pozice ani očekávanou hodnotu (EV) nejsou ve videu detailně vysvětleny; video pouze zmiňuje existenci profesionálního programatického backtestu (čas 02:35).

### (4) Zmínky o prop firmách, poplatcích, nákladech
* Žádné zmínky o prop firmách, poplatcích ani nákladech se ve videu **nevyskytují**.

### (5) Co autor prodává nebo propaguje
* **Interaktivní návod zdarma:** Návod krok za krokem, který provádí základy backtestingu (cílený na lidi bez zkušeností s profesionálním programatickým backtestem), dostupný přes odkaz v popisku videa (čas 02:35–02:45).
* **Odběr kanálu:** Autor vyzývá k odběru pro více obsahu ze světa profesionálního tradingu (čas 02:47).

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/Propad účtu|Propad účtu]] · [[Mapa/Pojmy/Monte Carlo|Monte Carlo]] · [[Mapa/Pojmy/Bitcoin|Bitcoin]]
<!-- /souvisi -->
