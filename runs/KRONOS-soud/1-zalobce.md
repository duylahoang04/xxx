## Obžaloba (1. kolo)

**Největší riziko:** strávíme čas zlepšováním předpovědi, která ani v dokonalé podobě neprokázala užitek pro naši strategii.

| Tvrzení | Číslo | Zdroj |
|---|---|---|
| Kronos proti HAR skoro nic nepřidal | mini −0,6 % (t −0,47), small −1,8 % (t −1,48), laťka −5 % a t ≤ −2 | `docs/test-kronos-volatilita.md:11-14` |
| Ani dokonalá předpověď průkazně nepomůže S14f | 2019+: Sharpe 1,21 proti 1,06, interval rozdílu −0,07 až +0,38; propad horší (20,6 proti 19,1 %) | `podklady.md:23-25` |
| Přesnější předpověď neznamená lepší obchodování | HAR má QLIKE 0,178 proti 0,370, ale S14f s ním vyšla −0,42 proti −0,28 | `docs/vol-har-kontrola.md:12,15`; `podklady.md:20-21` |
| B nemá čistý test | 7/2024–11/2026 už použito; 1–6/2024 je v tréninku Kronosu | `test-kronos-volatilita.md:21,35`; `kronos-volatilita-prereg.md:7` |
| Vysoké riziko přeučení (ODHAD) | 4,1 mil. parametrů; 2 000 kroků je asi 100 průchodů stejnými daty | `podklady.md:26-27` |
| C je pomalejší, než podklady říkají (ODHAD) | při skutečném zlepšení 5 % a laťce „aspoň 5 %“ je šance projít jen asi 50 %, ne 80 %; skript navíc prvních 120 dní spotřebuje na přepočet, celkem asi 350 dní | `podklady.md:28-29`; `prereg:13`; `kronos_volatilita.py:83` |

**Zdroj peněz:** žádný. Předpověď výkyvů nemá protistranu. Zbývá jen velikost pozice, a tam viz druhý řádek. Kvůli směru trhu bych také nedoučoval: chybí hypotéza, kdo prodělává, a doučení na výkyvy směr netestuje.

**Doučit do dneška?** Technicky to jde. Zmizí ale možnost ověřit model na minulosti a špatný model poznáme až za rok i déle. Každé další přeučení je nová verze a nový pokus. D je lepší než C, ale stojí na slabém testu z B.

**Co uznávám**
- Doučený model jsme netestovali. „Doučení nepomůže“ není dokázáno.
- Peníze to nestojí a jeden průběh trvá asi 45 minut (ODHAD). Příprava dat a kódu bude delší.
- Test předpovědi sám nezvyšuje N.

**Slabiny doporučení hlavní relace a podkladů**
- „Teď nedoučovat“ obstojí jako otázka priority, ne jako jistota.
- „Strop“ platí jen pro jedno použití: velikost nepřímo k výkyvům, měřeno Sharpem. Šance projít FTMO ani denní limit se neměřily.
- V období 2012–2018 měla S14f záporný Sharpe, takže o velikosti pozice říká málo.
- Interval 2019+ sahá do +0,38. Užitek nelze vyloučit.

**Co by mě přesvědčilo (požadavek na test)**
1. Nejdřív bez Kronosu: předem zapsané použití předpovědi, které na S14f v ladicí zóně zvýší šanci projít FTMO aspoň o 5 bodů (ODHAD laťky) a interval rozdílu je celý nad nulou. Dokonalá předpověď slouží jako strop.
2. Teprve potom jeden pokus doučení do 2023. Laťka proti HAR + noc: QLIKE −5 % a t ≤ −2, na datech, která model ani my jsme neviděli (jiný index nebo budoucí dny).
3. Kontrola přeučení: počet kroků zvolit jen na validaci uvnitř tréninku a zapsat předem.

**Verdikt žalobce: A (nedoučovat).** Názor změním po splnění bodu 1.

Vycházel jsem z `/home/user/mf-millionaire-trading/runs/KRONOS-soud/podklady.md` a souborů v něm uvedených. Řeč obhájce jsem nečetl, skripty jsem nespouštěl.

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/Kronos|Kronos]]
- **Témata:** [[Mapa/Pojmy/Volatilita|Volatilita]] · [[Mapa/Pojmy/Přeučení|Přeučení]] · [[Mapa/Pojmy/FTMO a challenge|FTMO a challenge]]
- **Stejný soud:** [[runs/KRONOS-soud/1-obhajce|KRONOS-soud: 1-obhajce]] · [[runs/KRONOS-soud/2-obhajce|KRONOS-soud: 2-obhajce]] · [[runs/KRONOS-soud/2-zalobce|KRONOS-soud: 2-zalobce]] · [[runs/KRONOS-soud/verdikt|KRONOS-soud: verdikt]]
- **Zmiňuje:** [[docs/test-kronos-volatilita|Test: Kronos jako předpověď volatility Nasdaqu (23. 12. 2026)]] · [[runs/KRONOS-soud/podklady|KRONOS-soud: podklady]] · [[docs/vol-har-kontrola|Předpověď volatility seance NQ (9:30–16:00 NY), jen data do 31. 12.…]] · [[docs/kronos-volatilita-prereg|Kronos na Nasdaqu: umí předpovědět volatilitu lépe než náš HAR?…]]
<!-- /souvisi -->
