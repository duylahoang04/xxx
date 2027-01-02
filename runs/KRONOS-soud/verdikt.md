## Verdikt: `zamítnout` pro teď (varianta A, nedoučovat)
**Jistota (úsudek):** 85 %, že teď ne. Zda by doučení zlepšilo předpověď, nevíme, netestovalo se to.

| Bod | Vítěz | Ověřené číslo | Soubor |
|---|---|---|---|
| Nedoučený Kronos nestačí | žalobce | mini −0,6 % (t −0,47), laťka −5 % a t ≤ −2 | `docs/test-kronos-volatilita.md` |
| O doučeném test nic neříká | obhájce | výslovně uvedeno | tamtéž |
| B není čistý test | žalobce | NQ do 11/2026 viděno, čistý je jen PAPER od 1. 12. 2026 | `config/zony_dat.json` |
| C trvá déle | žalobce | 230 + 120 dní na přepočet = ODHAD 350 | `scripts/kronos_volatilita.py:83` |
| Strop +12 b. je prokázaný | nikdo | interval od +0,4 b. | `podklady.md:44` |

### Nová měření: orientační, ne důkaz
- Interval stojí na 200 opakováních po 4 000 cestách. Hranice +0,4 je v mezích šumu a je to jediné ze čtyř srovnání nad nulou.
- „Strop“ je strop přesnosti, ne užitku: v 2012–2018 dopadla dokonalá předpověď nejhůř (−0,52).
- Stop dne −2 % brání dosažení denního limitu 3 %, takže přínos pro limit se nezměřil.
- Simulace FTMO nemá strop páky 4, tabulka Sharpe ano. Vliv neznámý.
- Chybí srovnání s HAR.

### Lineární přepočet neobstojí
- 0,4–0,6 b. počítá od σ14, Kronos ale soupeří s HAR + noc. Ten už QLIKE snížil z 0,370 na 0,160 (2012–2018). Stejnou úměrou vyjde ODHAD jen 0,2–0,3 b.
- Ani úměra není doložená: v 2012–2018 lepší předpověď Sharpe zhoršila.
- Posun HAR o 10 % k dokonalé je ODHAD −19 % QLIKE, tedy víc než laťka. Sharpe přesto klesl z −0,42 na −0,45. S14f tam ale výhodu neměla.
- Platí jen: přínos je nejspíš malý a neměřitelný, znaménko nejisté.

**Shoda přišla příliš snadno.** Obě strany převzaly stejný chybný přepočet a doplněk nepřepočítaly. Závěr přesto drží: chybí použití, čistý test i zdroj peněz (předpověď nemá protistranu).

### Odpovědi
1. **Doučit?** Teď ne, ani kvůli směru trhu. Ten potřebuje vlastní předregistraci.
2. **Problém s doučením do dneška?** Technicky ne. Zmizí ale kontrola na minulosti a zbude asi 350 obchodních dní čekání. I pak by skutečné zlepšení 5 % prošlo laťkou jen asi v polovině případů.
3. **Kdy názor změnit?** Musí platit vše:
   - předem zapsané použití, kde HAR + noc proti σ14 zvedne šanci na FTMO aspoň o 2 b. a interval je nad nulou,
   - simulace se stropem páky, aspoň 1 000 opakováními a skutečným denním limitem,
   - pak jeden pokus B, kroky zvolené jen na datech do 2023, stejná laťka,
   - potvrzení na čistých datech.

   B jen ze zvědavosti je možné, ale nic nepotvrdí.

**K opravě:** denní limit je v `MOZEK.md` 3 %, v `/home/user/ai-obchodni-tym/config/ftmo.yaml` 5 %. Ověřit u FTMO. Soubor `docs/diagnoza-backtestu.md` jsem nenašel, měřítko náhody 20–30 % jsem proto neověřil.

Skripty jsem jen četl, nespouštěl.

### Pro Duye
Kronos teď nedoučuj: i kdyby předpovídal výkyvy o trochu lépe, šanci projít FTMO by to nejspíš skoro nezměnilo. Doučení do dneška by nic nerozbilo, ale neměli bychom na čem ověřit, že funguje, a čekali bychom přes rok. Že teď nemá přednost, je dost jisté; že by nikdy nepomohlo, to nevíme.

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/Kronos|Kronos]]
- **Témata:** [[Mapa/Pojmy/FTMO a challenge|FTMO a challenge]] · [[Mapa/Pojmy/Volatilita|Volatilita]]
- **Stejný soud:** [[runs/KRONOS-soud/1-obhajce|KRONOS-soud: 1-obhajce]] · [[runs/KRONOS-soud/1-zalobce|KRONOS-soud: 1-zalobce]] · [[runs/KRONOS-soud/2-obhajce|KRONOS-soud: 2-obhajce]] · [[runs/KRONOS-soud/2-zalobce|KRONOS-soud: 2-zalobce]]
- **Zmiňuje:** [[docs/test-kronos-volatilita|Test: Kronos jako předpověď volatility Nasdaqu (23. 12. 2026)]] · [[runs/KRONOS-soud/podklady|KRONOS-soud: podklady]] · [[MOZEK|MOZEK]]
<!-- /souvisi -->
