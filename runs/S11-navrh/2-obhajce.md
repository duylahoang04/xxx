# Obhájce, 2. kolo – S11

## Co vyvracím
1. **Gamma filtr (hlavní útok).** Číslo NQ β 6,36 (t 7,97) je bezpodmínečné, tedy přes všechny dny (baltussen-2021.md ř. 15). Obchodovat každý den je proto přesně to, co bylo změřeno. Filtr by potřeboval gamma dealerů z opčních dat OI, která v repu ani zdarma nemáme (pravidlo 0 Kč), a byl by to druhý laděný parametr. Požadavek je neoprávněný jako kritérium. Jako ODHAD-proxy diagnostika by šel.
2. **„Nejde o NQ.“** NQ i ES mají vlastní řádek (NQ 6,36, t 7,97; ES 6,18, t 4,97; ř. 15). Sharpe 1,73 jsem nepoužil jako číslo pro NQ.
3. **Požadavek 5 (žádný obchod > 3 % účtu) je přehnaný.** Při sizingu 1 σ = 1 % to znamená zakázat událost 3 σ, která se při tlustých chvostech v ~1 700 obchodech stane. Strop 10× equity už v prereg je (ř. 14). Oprávněné je uvést nejhorší obchod a MC s minutovým MAE, ne tvrdý strop.
4. **Požadavek 2 (≥ 3× náklad) je přehnaný.** U SPY spread ubral zhruba třetinu hrubého výnosu (6,7 → 4,5 %; v2H ř. 5). Stačí hrubý průměr ≥ 2× náklad (ODHAD prahu) a break-even uvedený.
5. **Harvey t > 3** nepatří na replikaci efektu, který má t 7,97. Pro IS replikaci stačí t ≥ 2.
6. **Požadavek 3 (obě poloviny OOS kladné bez března 2020)** jako t ≥ 2 je nad sílu vzorku. Stačí kladný průměr a bod odhad.

## Co uznávám
- **Překryv OOS se studií** je pravdivý (17 z ~83 měsíců). Žádám, aby období od 6/2020 bylo hlášeno zvlášť, kladný průměr, bez t ≥ 2.
- **Sharpe a pátky:** √(252/201,6) ≈ 1,12 je správně. Pátky musí být nulové dny, nebo roční faktor √201,6.
- **MAE v MC** má být výslovně v prereg (S10 ho měl, test_s10_orb_gap.py ř. 186).
- **CFD spread:** podklady ho nemají. Přidat jako zátěž 3 ticky na výstupu a uvést break-even v bp.
- **Zpoždění:** přidat t ≥ 1 a výstup o 1 min později.
- **Definice** průměru v bp/R, sizingu a chybějících minut, plus „vždy long“ a β v 2 σ (SE ≈ 6,36/7,97 ≈ 0,8) jako diagnostika.
- **DSR s N ≈ 107** uvést předem jako kritérium s prahem a s tím, co se stane po průchodu i neprůchodu.
- **Holdout** otevřít jednou, jen po splnění kritérií. Je málo silný (~200 obchodů), potvrdí směr, ne Sharpe. ES jako kontrola, ne další pokus, a není nezávislý.

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/S11|S11]]
- **Témata:** [[Mapa/Pojmy/Nasdaq|Nasdaq]] · [[Mapa/Pojmy/SP500|SP500]] · [[Mapa/Pojmy/Gamma a dealeři|Gamma a dealeři]]
- **Stejný soud:** [[runs/S11-navrh/1-obhajce|S11-navrh: 1-obhajce]] · [[runs/S11-navrh/1-zalobce|S11-navrh: 1-zalobce]] · [[runs/S11-navrh/2-zalobce|S11-navrh: 2-zalobce]] · [[runs/S11-navrh/podklady|S11-navrh: podklady]] · [[runs/S11-navrh/verdikt|S11-navrh: verdikt]]
- **Zmiňuje:** [[knihovna/karticky/baltussen-2021|Baltussen, Da, Lammers, Martens (2021) – Hedging Demand and Market…]]
<!-- /souvisi -->
