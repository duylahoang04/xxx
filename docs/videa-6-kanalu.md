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

## Další krok (rozhoduje Duy)
1. Prereg + soud + test „návrat do value area“ na NQ 1m (2010–11/2025, holdout zamčený), s korelací k S14f.
2. Volitelně: dokončit zbylých 128 videí po obnovení limitu Gemini.
