# Postup ověřování neověřených zdrojů (TikTok, jiní uživatelé, jiné AI)

Zavedeno 17. 12. 2026 na přání Duye. Každý kus obsahu z TikToku, od jiných lidí nebo od jiné AI
(Gemini, ChatGPT…) je **hypotéza**, ne fakt. Cíl: ověřit, co je pravda, poučit se z omylů a převzít, co pomůže
k cíli (strategie, která projde prop challenge).

## Kroky (pro každý kus)
1. **Zápis do registru** (`REGISTR.md`): datum, kdo/odkud, co přesně tvrdí (každé tvrzení zvlášť, T1, T2…).
2. **Původ:** dohledat originál (studie přes OpenAlex/arXiv/Semantic Scholar, oficiální stránka firmy,
   dokumentace burzy). Ověřit, že studie existuje, že říká to, co se cituje, a že čísla sedí.
3. **Známka důvěry** pro každé tvrzení:
   - **A** potvrzeno originálem i naším testem,
   - **B** potvrzeno originálem (náš test zatím nebyl),
   - **C** zdroj existuje, ale číslo/závěr se liší nebo je přehnaný,
   - **D** zdroj nenalezen / nejde ověřit,
   - **E** vyvráceno (originál nebo naše data říkají opak).
4. **Test na našich datech** (jen když to Duy výslovně řekne): po nákladech (poplatky, funding, skluz),
   mimo vzorek, proti strategii bez výhody, opravený Sharpe s **kumulativním počtem pokusů projektu**
   (stav 17. 12.: > 9 250), simulace pravidel prop firmy.
5. **Výsledek:**
   - A/B → převzít do `knihovna/` (zásada nebo kandidát na test) a do `MOZEK.md`,
   - C/D/E → zapsat jako poučení do `journal/chyby.md` (co tvrdili, proč je to špatně, jak to poznat příště).
6. **Kontrola cíle:** každý záznam končí větou „Pomůže to k projití challenge? ano / ne / možná, protože…“.
   Když ne, odložit a vrátit se k hlavnímu úkolu.

## Varovné znaky (z dosavadních omylů)
- Prodává kurz, signály, „indikátor“ nebo reset → motivace prodávat, ne pravda (pravidlo 0 Kč).
- Hezká křivka bez nákladů, bez dat mimo vzorek, bez počtu vyzkoušených variant.
- Vysoká úspěšnost s malými zisky → možná skrytý prodej pojištění (chvostové riziko).
- „Order flow / heatmapa předpoví další pohyb“ → náš test 9 208 kombinací říká, že ne (po nákladech).
- Čísla bez zdroje a data, kdy platila.

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/Náklady a skluz|Náklady a skluz]] · [[Mapa/Pojmy/FTMO a challenge|FTMO a challenge]]
- **Zmiňuje:** [[knihovna/neoverene/REGISTR|Registr neověřených zdrojů]] · [[MOZEK|MOZEK]] · [[journal/chyby|Deník chyb]]
<!-- /souvisi -->
