# Výtah: Raffaello Ciotta, playlist investorů, BMG (podle pozorování Gemini)

## 1) Autoři a důvěryhodnost
- **Raffaello Ciotta (Inner Market Dynamics):** tvrdí, že spravuje 6,5 M USD pro hedge fond. Prodává placený 12týdenní mentoring a affiliate odkazy na prop firmy a copiery. Zdarma dává COT tabulku. Důvěryhodnost **D** (živý účet a výnos 1,55 M USD jsou jen tvrzení, bez třetí strany). Z asi 35 videí má pravidla jen 4.
- **Playlist o investorech (Cohen, Soros, Tepper…):** životopisné dokumenty, nic neprodávají. Důvěryhodnost **E** (0 pravidel).
- **BMG (kariéra quanta):** kariérní rady a vlastní značka. Důvěryhodnost **E** pro strategie. Jediné „pravidlo“ je mean-reversion/stat-arb bez parametrů (65XoXkh6VcY).

## 2) Kandidáti na 2. strategii (přísně: jen 2, oba slabí)
**A) Pár AUD/USD–NZD/USD, 4H divergence** (VrgCFbHn2mA, 05:07–12:28)
- Pravidla: dva páry s denní korelací >80 %, 4H čárový graf. Vstup, když jeden pár udělá vyšší high a druhý nižší, a po potvrzení zavřením další 4H svíčky. SL 2× ATR(14), TP 1:1.
- Zdroj zisku: návrat korelovaných aktiv k vztahu (mean-reversion). Kdo platí: neuvedeno. ODHAD: nepozorní obchodníci a toky.
- FTMO: ano, FX.
- Důkaz: jen „72 % win rate na Myfxbook“ (tvrzení). Bez počtu obchodů, období, drawdownu.
- Chybí: přesná definice divergence, okno korelace, velikost pozice, spread a swapy. Pozor: 72 % při RR 1:1 je podezřele hezké a „20× funded“ je selekce přeživších.

**B) COT směr + týdenní úrovně na indexech** (n6MVooKK5gg, 08:45–27:30)
- Pravidla: směr z COT (CFTC), vstup v po/út u týdenního open/high/low/close a 50 % úrovně. SL = předchozí high/low + 1× „excess ATR P90“. TP 1:1 až 1:2. Týdenní graf na úrovně, 1–4H na vstup.
- Zdroj zisku: tvrdí hedging velkých fondů. Nepodloženo.
- FTMO: ano (US500, US100, US30). Korelace s S14f pravděpodobně vyšší (index long/short), neověřeno.
- Důkaz: žádný (jedna ukázka +5 %).
- Chybí: jak z COT vznikne směr (indikátor „Leverage Fund Strength Index“ ve videu JL7XCUJBI64 Gemini nepopsala), definice „excess ATR P90“, trigger vstupu. Dnes je to diskrece, ne pravidlo.

Ostatní (COT flip, Dr-JiwHJ0FY) nemají přesná pravidla ani důkaz.

## 3) Poznatky k prop firmám a riziku
- ETcaoG87rnE (02:10, 09:20): tvrzení „7 % ze 300 000 traderů dostalo výplatu, 1 z 20 projde, průměrný výdělek 4 %“. Zdroj neuveden, nutno ověřit. Použitelné jen jako ODHAD základní míry úspěchu.
- Náklady: challenge 350–500 USD, trade copier ~8–9 USD/měsíc za účet (tvrzení, ověřit u FTMO).
- BWMIW7c7i0o: rámec „EV challenge = P(projití) × výplata − poplatky“ (bez čísel). Spočítáme sami z OOS a Monte Carla.
- hDj3ivS4Q10: COT se prý má vydávat dvakrát týdně. Ověřit na cftc.gov, než na tom něco postavíme.

## 4) Marketing / neověřitelné
Dubaj a auta, „6,5 M pod správou“, „1,55 M zisk“, rozmazané smlouvy, „žádný drawdown“, „prop firmy jsou fake capital“ (protiřečí jeho jiným videím), mentoring „s garancí“. Biografie investorů (Cohen: insider informace) nejsou přenositelné. Závěr: z těchto kanálů nepřišla žádná hotová druhá strategie. Nanejvýš nápad A k vlastnímu testu.

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/FTMO a challenge|FTMO a challenge]] · [[Mapa/Pojmy/Prop firmy|Prop firmy]] · [[Mapa/Pojmy/Korelace|Korelace]]
<!-- /souvisi -->
