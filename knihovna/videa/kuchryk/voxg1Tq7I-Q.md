# Jak vypadá technická infrastruktura profesionálního krypto-tradingu?
https://www.youtube.com/watch?v=voxg1Tq7I-Q · délka NAs · zhlédnuto přes Gemini (gemini-3.5-flash-lite) 20. 12. 2026; výtah = pozorování Gemini, ne doslovný přepis


Jako kritický kvantitativní analytik zde přináhám detailní strukturované shrnutí obsahu videa na základě dostupného přepisu a vizuálních informací:

### 1) Konkrétní obchodní pravidla / strategie
* **Vstup / Výstup / Stop / Trh / Timeframe:** Video popisuje obecnou architekturu trading enginu a zmiňuje, že strategie rozhodují o otevření nebo uzavření obchodu (00:30–00:40), avšak **žádná** konkrétní pravidla, vstupní/výstupní podmínky, stop lossy, konkrétní trhy ani časové rámce (timeframy) nejsou v přepisu ani ve videu specifikovány.

### 2) Tvrzení s čísly (výnos, winrate, Sharpe, drawdown, EV, počet obchodů, období)
* **Náklady/Ceny:** 
  * 1 000 až 1 400 Kč za jednu instanci (Amazon Linux, T3 Medium) (01:50–02:00).
  * 2 500 Kč celkem měsíčně za dvě instance kvůli redundanci (02:00–02:10).
* **Ostatní metriky (výnos, winrate, Sharpe, drawdown, EV, počet obchodů, období):** Ve videu **nejsou** žádné takové kvantitativní výkonnostní metriky uvedeny.

### 3) Metody testování / řízení rizika
* **Risk manažer:** Rozhoduje o velikosti pozice pro daný účet (00:40–00:50).
* **Backtesting engine:** Autor zmiňuje, že mají backtesting engine, ale dodává, že o něm až "někdy příště" (01:50).
* **Monte Carlo, EV, přesné metody řízení rizika:** V přepisu ani ve videu **nejsou** zmíněny.

### 4) Zmínky o prop firmách, poplatcích, nákladech
* **Poplatky a náklady na infrastrukturu:** 
  * Serverové instance (Amazon Linux, T3 Medium): 1 000 až 1 400 Kč za instanci, celkem cca 2 500 Kč měsíčně za dvě instance (kvůli redundanci) (01:50–02:10).
  * Náklady na IP adresy (variabilní pricing kvůli rotaci IP) (01:55–02:05).
* **Prop firmy:** Ve videu **nejsou** zmíněny.

### 5) Co autor prodává nebo propaguje
* V průběhu celého zhlédnutého videa autor **nic neprodává ani nepropaguje** (pouze popisuje technickou architekturu vlastního trading enginu).

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/Náklady a skluz|Náklady a skluz]] · [[Mapa/Pojmy/Prop firmy|Prop firmy]] · [[Mapa/Pojmy/Propad účtu|Propad účtu]]
<!-- /souvisi -->
