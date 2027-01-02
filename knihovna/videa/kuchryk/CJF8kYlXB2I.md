# Winrate je ti k ničemu... | Expected Value | MonteCarlo analýza
https://www.youtube.com/watch?v=CJF8kYlXB2I · délka 688s · zhlédnuto přes Gemini (gemini-3.5-flash-lite) 20. 12. 2026; výtah = pozorování Gemini, ne doslovný přepis


Podrobné shrnutí videa z pohledu kritického kvantitativního analytika:

### (1) Konkrétní obchodní pravidla / strategie
* **Ve videu nejsou uvedena žádná konkrétní obchodní pravidla, strategie, vstupy, výstupy, stop lossy, trhy ani timeframe.**

### (2) Tvrzení s čísly (výnos, winrate, Sharpe, drawdown, EV, počet obchodů, období) s časem ve videu
* **05:18** – Příklad očekávané hodnoty (expected value) uvedený v procentech: $0{,}05\,\%$ za jeden obchod.
* **05:32** – Příklad po 80 obchodech: $0{,}05\,\% \times 800$ (v řeči autor chybmo zmínil 800 namísto 80) = očekávané zhodnocení $+40\,\%$. *(Poznámka: Matematicky $0{,}05 \times 80 = 4\,\%$, ale autor ve videu explicitně řekl 800 a z toho odvodil $40\,\%$, viz čas 05:30–05:40).*
* **08:44** – Příklad nastavení Monte Carlo analýzy: vytvoření **1 000 kombinací** (resufflingu) equity křivek.
* **09:10** – Příklad maximálního drawdownu v originálním backtestu: **$10\,\%$**.
* **09:20** – Příklad vyššího drawdownu v rámci Monte Carlo kombinací: **$19\,\%$**.

### (3) Metody testování / řízení rizika
* **Expected Value (Očekávaná hodnota – EV):** Esenciální metrika systematického obchodování určující přítomnost „edge“ (výhody) v trhu (01:10–01:30). Vzorec je popsaný jako winrate vynásobený průměrným ziskem minus losrate vynásobený průměrnou ztrátou (vyjádřitelné monetárně nebo procentuálně) (01:30–02:10).
* **Path dependence (Závislost na cestě):** Teorie zohledňující pořadí a distribuci výnosů, která určuje průběh equity křivky (06:15–06:30).
* **Monte Carlo analýza:** Metoda založená na promíchání (*resufflingu*) jednotlivých obchodů z historického datasetu/backtestu za účelem simulace tisíců možných scénářů budoucího vývoje a predikce hlubších drawdownů (08:00–09:40).

### (4) Zmínky o prop firmách, poplatcích, nákladech
* **07:30** – Zmínka o **prop tradingu** a výzvách, kde má trader specifické limitace a kde mu série ztrát může „spálit“ účet, čemuž lze předejít pomocí Monte Carlo analýzy.
* *Žádné konkrétní poplatky ani náklady nejsou ve videu zmíněny.*

### (5) Co autor prodává nebo propaguje
* **11:15** – Autor **neprodává žádný konkrétní produkt ani službu**, pouze vybízí diváky k odběru kanálu („pokud by vás zajímalo více kontentu ze světa algoritmického obchodování tak určitě tady nechte odběr“).

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/Monte Carlo|Monte Carlo]] · [[Mapa/Pojmy/Propad účtu|Propad účtu]] · [[Mapa/Pojmy/Náklady a skluz|Náklady a skluz]]
<!-- /souvisi -->
