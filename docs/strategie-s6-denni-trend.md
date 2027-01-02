# Strategie S6 „Denní trend + Duyovo řízení rizika“, předregistrace v1

Sepsáno 17. 12. 2026 ve 12:35 (Praha), **před testem**. Po zveřejnění výsledků se pravidla nemění. Každá změna znamená novou verzi a nový test.
Kde Duy ani zdroj neurčil přesné číslo, je to **ODHAD**.

## Proč S6
- S1 (Shen), kombinace nástrojů (9 208 variant) a S5 (VWAP) na minutách neprošly. Na krátkém horizontu jsme nenašli výhodu, která by přežila náklady.
- Studie ukazují spíš na trend na denním horizontu. Zdroj: `knihovna/karticky/v4-ziskovost-po-nakladech.md` (Grayscale MA50, Quantpedia MAX(10)).
- Test Hull Suite 16. 12. ukázal, že MA50 jen long na perpu vynesl OOS CAGR 24,32 %, Sharpe 0,83 a max DD 28,50 %. Šance na projití challenge byla jen 20 %, protože se obchodovalo celým kapitálem a 5% denní limit nevydržel.
- S6 proto přidává **velikost pozice podle stopu a Duyova pravidla rizika**.

## Pozor na „vypálená“ data
MA50 long už jsme viděli na BTC OOS 2024–11/2026 a na spotu 2018–2026 (test Hull). Tato období proto **nejsou čistá**.
**Čistý kontrolní vzorek je ETHUSDT perp 2021–11/2026.** Na ETH jsme se zatím nedívali. O verdiktu rozhoduje hlavně on.

## Pravidla
**Data:** Binance BTCUSDT perp, 1m svíčky 2021-01 až 2026-11, z nich denní svíčky (den UTC). Minuty slouží ke kontrole stopu a denní ztráty uvnitř dne.

**Signál (2 varianty):**
- **V1 MA50:** long, když denní close > SMA50(close). Výstup, když close < SMA50.
- **V2 MAX10:** long, když close je nejvyšší za 10 dní. Výstup, když close je nejnižší za 10 dní.

Zdroj: Grayscale MA50 a Quantpedia MAX(10). Výstup u V2 je ODHAD.

**Směr (2 varianty):** A = jen long, B = long i short (zrcadlově).

**Vstup:** signál na close dne, obchod na open dalšího dne jako market (taker).

**Stop (2 varianty):** počáteční stop = vstup ± k × ATR(20) z denních svíček, k ∈ {2, 3} (ODHAD). Stop-market se kontroluje na minutách.

**Velikost pozice:** riziko % účtu / vzdálenost stopu. Pozice je max 2× zůstatek, což je limit HyroTrader na funded účtu.

**Řízení rizika Duye** převedené na denní horizont:
- základ 1 % na obchod,
- po ztrátovém obchodu 0,5 %,
- po 2 ztrátách po sobě se ten den UTC nic neotvírá,
- po ziskovém obchodu zpět na 1 %.

Duyovo „další den zpět na 1 %“ by na denním horizontu znamenalo vždy 1 %. Proto se riziko vrací na 1 % až po zisku (ODHAD převodu).

**Náklady:**
- vstup i výstup taker 0,055 % + 1 bp skluz,
- u stopu navíc 5 bp skluz (ODHAD na mezery),
- funding podle skutečných 8h sazeb.

**Zprávy:** S6 drží pozice dny, takže se zprávám nevyhýbá. Zpravodajský bot bude jen varovat (to je zvláštní vlákno).

**Počet pokusů:** 2 signály × 2 směry × 2 stopy = **8 variant**.
Vítěz se vybere jen podle IS Sharpe. Žebřík propadu podle Talyxionu (−2 % propad → riziko ×0,8, −4 % → ×0,6, −6 % → pauza 1 den) se testuje **jen na vítězi** jako 9. pokus.

## Hodnocení
- **IS** 2021–2023: tady se vybírá vítěz.
- **OOS** BTC 2024–11/2026: jen informace, protože data nejsou čistá.
- **Čistý vzorek:** ETHUSDT perp 2021–11/2026, stejná pravidla i čísla.
- **Monte Carlo HyroTrader 2-Step** (100 000 cest), blokový bootstrap po 20 dnech, aby se zachovaly trendy:
  - cíl 10 % a 5 %, denní ztráta 5 % statická z počátečního zůstatku podle intraday equity (přísnější výklad), max ztráta 10 %,
  - min. 4 obchodní dny,
  - **30 dní bez uzavřeného obchodu = konec účtu** (pravidlo HyroTrader, `docs/prop-firmy.md`).
- Statistika: deflovaný Sharpe přes 9 pokusů a permutační test.

**Kritéria úspěchu (předem):**
- OOS Sharpe ≥ 0,5
- max DD účtu ≤ 8 %
- ETH Sharpe > 0
- šance na projití 2-Step ≥ 40 %
- deflovaný Sharpe ≥ 0,9
- permutační p < 0,05

Jinak S6 **neprošla**.

## Otevřené riziko
Pravidlo „30 dní bez uzavřeného obchodu“ může denní trend porušit, když pozice dlouho drží. Test to bude měřit. Případné řešení, například částečné uzavření, je až další verze. Je potřeba ověřit u podpory HyroTrader.

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/S6|S6]]
- **Témata:** [[Mapa/Pojmy/Stop-loss|Stop-loss]] · [[Mapa/Pojmy/Permutační test|Permutační test]] · [[Mapa/Pojmy/Prop firmy|Prop firmy]]
- **Zmiňuje:** [[knihovna/karticky/v4-ziskovost-po-nakladech|Vlna 4 (samostudium 16. 12.): Co na BTC vydělává po nákladech a…]] · [[docs/prop-firmy|Prop firmy pro náš projekt (ověřeno 2026-12-15)]]
<!-- /souvisi -->
