# Verdikt soudce – S14b

**Verdikt: upravit a pak testovat** (jistota 75 %). Čísla obhajoby jsem ověřil (`docs/test-s14.md`, karta Baltussen: NGE<0 β 6,63 t 4,78; NGE≥0 β 0,82 t 1,03). Žalobce má pravdu ve třech věcech: ES není nezávislé, kritéria 2 a 7 si odporují (S14 měla Sharpe 1,21, ale DSR jen 0,73; `dsr()` používá ODHAD rozptylu 1/T), mechanismus není testován.

## Zdroj peněz
Věrohodný, ale neověřený. Druhá strana (dealeři v záporné gammě, ETF s pákou) rebalancuje podle pravidla. Baltussen to ale měří na poslední půlhodině a my obchodujeme 10:00–15:30, takže přenos je ODHAD. Gamma data nemáme. Zdroj proto nesmí být důvod pro schválení. Musí ho podpořit vzor zisku v datech (úprava 3).

## POVINNÉ úpravy (před zamčením)
1. Změřit korelaci NQ/ES na IS a napsat ji do předregistrace. Kritéria 1–2 hlásit i zvlášť pro 06/2024+.
2. Kritérium 7: předem uvést, jaký Sharpe odpovídá DSR 0,95 (ODHAD ≈ 1,6). Počítat DSR pro N = 112 i 150 s rozptylem Sharpe z reálných pokusů projektu. Kritéria 2 a 7 sladit, rozhoduje přísnější.
3. Test mechanismu s předem napsaným vzorem: zisk podle času vstupu, long vs short, |r_ROD|, dny opexu. Bez předpovězeného vzoru NEPROŠLA.
4. Portfolio Sharpe > 0 bez 10 nejlepších dní a srovnání s intradenním long-only.
5. ES data: rolování a σ_d, včerejší close počítat uvnitř jednoho kontraktu. Holdout vyřadit už při stahování do samostatného souboru.
6. FTMO velikost: předem pásmo OOS denní vol 0,3–0,5 %. MC navíc se Sharpe na polovinu (informativně, práh ≥ 30 %).
7. FTMO pravidla „od 17. 12. 2026“ doplnit URL a datem ověření. Definovat „velikost bodu 3“ a spread CFD.

## Doporučené (nepovinné)
- Půlky OOS ≥ 0,5 místo „> 0“, zpoždění ≥ 50 % Sharpe.
- Blokový bootstrap t.
- Holdout ≥ 0,5 je 12 měsíců šum, berte ho jen jako kontrolu propadu.

## Pro Duye
Strategie je nejslibnější, kterou máme, ale ES je skoro stejný trh jako NQ, takže to není tvrdý důkaz. Než ji pustíme do testu, doplníme měření, proč by měla vydělávat, a srovnáme laťky, aby se nedaly splnit jen náhodou. Holdout zůstává zamčený.

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/S14b|S14b]]
- **Témata:** [[Mapa/Pojmy/Holdout|Holdout]] · [[Mapa/Pojmy/Deflated Sharpe|Deflated Sharpe]] · [[Mapa/Pojmy/SP500|SP500]]
- **Stejný soud:** [[runs/S14b-soud/1-obhajce|S14b-soud: 1-obhajce]] · [[runs/S14b-soud/1-zalobce|S14b-soud: 1-zalobce]]
- **Zmiňuje:** [[docs/test-s14|Test S14: intradenní momentum „pásmo šumu“ na NQ – NEPROŠLA (6 z…]]
<!-- /souvisi -->
