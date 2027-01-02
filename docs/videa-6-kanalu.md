# 6 YouTube kanálů: co nám pomůže (21. 12. 2026)

Zadání Duye: projít kanály @smbcapital, playlist PLy4-81DKa2jtOZa_0gbzhULNPbs9qhP2-, @bmgunduz, @raffaellociotta,
@IQCapital_io, @TheLewisWJackson a vytáhnout, co pomůže projektu (hlavně 2. strategie nezávislá na S14f). Nenechat se oklamat.

## Co se skutečně zhlédlo (poctivě)
- Kanály mají dohromady 2 645 videí (~780 h). Malé kanály celé, SMB (2 053 videí) a Lewis (464) jen výběr podle názvu
  (backtest, quant, edge, gap, momentum, prop firm, risk…; bez opcí). Výběr = 308 videí.
- Gemini (skill `watch`) zhlédla **180 z 308**: playlist 10/11, BMG 9/9, Raffaello 33/48, IQ 30/60, SMB 74/151, Lewis 24/29.
  Zbytek zastavil denní limit Gemini zdarma (HTTP 429). Dá se dokončit po obnovení limitu.
- Výtahy jsou pozorování Gemini, ne přepisy. Čísla a časy ověřit ve videu, než na nich něco postavíme.
- Postup: 3 agenti (každý jeden blok kanálů, přísné zadání) → Žalobce (Ďáblův advokát) útočil na všechny kandidáty.
  Podrobnosti: `knihovna/videa/sest-kanalu/` (výtahy po videích + závěry agentů).

## Hlavní závěr
Žádné video nemá zároveň přesná pravidla a ověřitelný důkaz. Hotová 2. strategie odtud nepřišla.
Kanály jsou z velké části prodej (mentoring, challenge, komunity). Důvěryhodnost: SMB C, Raffaello D, IQ Capital D, Lewis D, playlist a BMG E (bez pravidel).

## Kandidáti po útoku Žalobce
| Kandidát | Zdroj | Verdikt |
|---|---|---|
| Návrat do value area po failed auction (NQ, 2–15 min, cíl POC/protilehlá hrana) | IQ CGjT1Yi46S8, UTd7PiaOaGc | **Levný test zaslouží.** Mean-reversion = opačný zdroj než S14f (kdo platí: chycení breakout obchodníci a jejich stopy). Máme NQ 1m. Win rate 60–65 % je jen tvrzení. Nutná přesná definice předem, korelace s S14f. |
| VIX škálování velikosti | SMB GiaMrKrmDu8 | Ne strategie, jen řízení velikosti S14f. Zisk ×2,4 ale DD ×1,85 (bez nákladů). Levná kontrola. |
| Payday okna (indexy 12.–18. v měsíci, 1.–18. 12.) | IQ vKh_YJAzh8E | Slabé: CAGR 5,15 % < buy&hold 8,67 %, vybraná okna. Nekorelované, ale TOM u nás už nic. Spíš ne. |
| AUD/USD–NZD/USD 4H divergence | Raffaello VrgCFbHn2mA | Jen „72 % na Myfxbook“, chybí definice. FX data nemáme. Ne teď. |
| Krypto čt–ne nad SMA20 | Lewis ULfzDlCh8tg | Z „4 mil. testovaných“ = data mining, 8 týdnů důkazu, varianta už zamítnutého trendu BTC. Ne. |
| COT + týdenní úrovně | Raffaello n6MVooKK5gg | Diskrece, není pravidlo. Ne. |
| MNQ ATR pásmo, CRT falešný průraz | IQ snaP5117MxI, z1Z72VJGt08 | Stejný trh a čas jako S14f / žádný důkaz. Ne. |

## Užitečné poznatky mimo strategie
- Monte Carlo šance na projití challenge (host IQ: 49,8 % na 1 pokus, 93,6 % na 4) = to, co už děláme (`forward-risk`).
- Živé tvrzení vs. objektivní backtest se lišilo ~3× (PF 4,03 vs 1,38). Čísla z videí brát s velkou slevou.
- Ziskový trader (PF 1,47) přesto ztratil 5 funded účtů: rozhoduje velikost pozice, ne jen očekávání.
- Kill pravidla stanovit před testem (Lewis zahodil strategii +384 % kvůli DD 45 %).
- Hromadné AI hledání strategií bez korekce na počet pokusů = past → u nás registr pokusů + DSR (už máme).
- U rychlých botů žerou poplatky až 2/3 zisku; vysoký win rate neříká nic o ocasu ztrát.
- Tvrzení „1 z 20 projde, 7 % dostane výplatu“ (Raffaello ETcaoG87rnE) bez zdroje = ODHAD základní míry.

## Další krok (překonáno, viz Revize 23. 12. níže)
1. Prereg + soud + test „návrat do value area“ na NQ 1m (2010–11/2025, holdout zamčený), s korelací k S14f.
2. Volitelně: dokončit zbylých 128 videí po obnovení limitu Gemini.

## Revize 23. 12. 2026 (novější model, kontrola proti výtahům videí)
Přečteny všechny výtahy s konkrétním pravidlem (Raffaello, Lewis, IQ, SMB; u SMB asi 80 % textu), ne samotná videa. Nic se netestovalo.

**Hlavní závěr platí:** hotová druhá strategie v těch videích není. Doporučený kandidát (value area) mezitím **neprošel**: S26, 0/5,
Sharpe −0,01, úspěšnost 44,6 % místo tvrzených 60–65 % (`docs/test-s26.md`). Tabulka výše je v tomto bodě překonaná.

**Opravy chyb v původním rozboru:**
1. *Value area „bez backtestu“*: nepřesné. Host v UTd7PiaOaGc (12:20) mluví o 60–65 % z backtestu. Nedoložil ho a náš test ho nepotvrdil.
2. *Payday „horší než prosté držení“*: špatný důvod. 5,15 % ročně vzniklo při 23 % času v trhu, poměrná část držení by dala ~2 %.
   Zamítnutí drží z jiných důvodů: okna vybraná zpětně, bez nákladů, a swap CFD (~8,5 % ročně na US500 × 23 % času ≈ 2 % ročně, ODHAD)
   sebere větší část náskoku.
3. *„Živá čísla bývají 3× lepší“*: stálo na jednom videu (PF 4,03 za 22 dní vs 1,38). V snaP5117MxI je to obráceně (živě 1,25, backtest 1,53).
   Z toho žádné pravidlo neplyne. Platí jen: krátkým sériím nevěřit.
4. *„5 účtů ztratil kvůli velké pozici“*: příčinu výtah neuvádí, byla domyšlená.
5. *ATR pásmo „vysoká korelace s S14f“*: neověřeno a spíš naopak, long nákup na spodním pásmu je sázka na návrat. Správný důvod zamítnutí:
   nejsou parametry pásma, náklady ani mimo-vzorkový test.
6. *AUD/NZD „nemáme FX data“*: neplatí, HistData má minutové FX zdarma (použito v S28). Zamítnutí drží: chybí definice i důkaz.
7. *VIX velikost*: zisk ×2,4 při DD ×1,85 znamená lepší poměr zisk/DD (13 → 17). Bez nákladů a na VXX, proto to nic nedokazuje pro S14f.

**Přidáno:** VWAP strategie M. Contiho (wm4A6qo0g3I) při 64 % výher, stopu 80 a cíli 40 b. vychází u longů −3,2 b. na obchod ještě před náklady
(na nulu je třeba 66,7 %); shorty s cílem 50 b. +3,2 b., pokud 64 % platí pro obě strany. Jeho „93,6 % na 4 pokusy“ je jen 1 − (1 − 0,498)^4,
tedy důsledek opakování, ne síly strategie. První kontrola každého videa: úspěšnost × cíl − neúspěšnost × stop − náklady.

**Doporučení:** zbylých 128 videí nedokončovat. Ze 180 vzešel jeden test a ten neprošel.

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/Korelace|Korelace]] · [[Mapa/Pojmy/Stop-loss|Stop-loss]] · [[Mapa/Pojmy/AI agenti|AI agenti]]
- **Zmiňuje:** [[docs/test-s26|Test S26: návrat do value area po neúspěšném průrazu (NQ 1m), 21.…]]
- **Zmiňuje ji:** [[docs/strategie-s26-prereg|Předregistrace S26: návrat do value area po neúspěšném průrazu (NQ…]]
<!-- /souvisi -->
