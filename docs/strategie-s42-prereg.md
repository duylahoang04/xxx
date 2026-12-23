# Předregistrace S42: ranní směr podle VWAP na NQ (pravidlo z účtu vantxr), návrh 23. 12. 2026

**Stav: ZAMÍTNUTO SOUDEM PŘED TESTEM 23. 12. 2026** (`runs/S42-soud/verdikt.md`). Test neběžel, nic nového se neotevřelo, nic nezamčeno.
Návrat jen s recenzovaným dokladem, kdo ráno prodělává a proč nemůže přestat, a s rozhodnutím, které by výsledek změnil. Podnět: Duy 23. 12. 1:39 „nechcem udělat test?“, zadání koordinátora 1:44 (nejdřív soud, pak zámek, jen data, která máme).
Pravidlo je cizí (TikTok @vantor.quant), rozluštěné v `knihovna/neoverene/REGISTR.md` (N17 podruhé). Nic na něm neladíme.

## Co už víme (viděno 23. 12. bez předregistrace, `scripts/overeni_n17_vantor_nq.py`)
| NQ, náklad FTMO 1,95 b/obchod | Sharpe |
|---|---|
| 2010–2018 | −1,25 (hrubě 0,88) |
| 2019–2024 / 2025–11/2026 / 2019–11/2026 | 0,70 / 1,26 / **0,84** (t 2,4) |
| 2019–11/2026: náklady 2× / vstup o minutu později / bez 10 nejlepších dnů | 0,40 / 0,68 / 0,64 |
| korelace s S14f / 50:50 se S14f proti S14f samotné | 0,25 / 1,34 vs 1,28, p 0,38 |

Tahle čísla **nejsou slepá**. Kritéria 2, 4 a 6 proto nejsou plnohodnotný důkaz. Slepá jsou jen kritéria 1, 3 a 5 (nikdy jsme je nepočítali).
**Strážce dat na NQ skoro jistě řekne NE:** při N = 303 je laťka náhody 1,11 a k deflated Sharpe 0,95 by na 2019–11/2025 bylo potřeba ~1,73 (spočteno 23. 12.).
Autor sám zkoušel 4 025 nastavení a uvádí deflated Sharpe 0,27.

## Zdroj peněz (kdo je na druhé straně)
- **Nucený účastník:** opční dealeři se zápornou gamou a pákové ETF musí obchodovat ve směru pohybu. Zdokumentováno je to pro **posledních 30 minut**
  ([Baltussen a kol. 2021, JFE](https://EconPapers.repec.org/RePEc:eee:jfinec:v:142:y:2021:i:1:p:377-403)), ne pro ráno. Na ranní vstup to je ODHAD.
- **Chyba lidí / pomalé zpracování nočních zpráv:** směr prvních 5 minut na QQQ má hrubě +0,13 R na obchod
  ([Zarattini a Aziz 2023](https://papers.ssrn.com/abstract=4416622)); obchodování podle VWAP popisuje [Zarattini a Aziz 2023b](https://concretumgroup.com/volume-weighted-average-price-vwap-the-holy-grail-for-day-trading-systems/).
- **Proti:** [nezávislé zopakování na 5 indexech](https://www.mql5.com/en/blogs/post/776235) (Krueger 9/2026, blog, nerecenzováno): hrubě sedí (NQ +0,131 R), po spreadu a skluzu **nula**,
  2015–2017 záporné všude. Směr ale nese informaci: pravidlo minus náhodný směr +0,124 R (t 2,1). Kritérium 1 tuhle metodu přebírá.
- Naše **S10** (průraz otevření NQ): 2010–2018 jasná ztráta, 2019–2025 kladné, a závěr zněl „kladné období nevybírat dodatečně“. S42 má stejný tvar.

## Pravidla (pevná)
1. Jeden obchod denně, vstup na open minuty 9:35 NY. Poslední close nad VWAP (close vážený objemem od 18:00) = long, jinak short.
2. Stop 0,25 × A, cíl 1 × A, A = průměrné rozpětí high–low 9:30–16:00 za předchozích 14 seancí. Po zisku 0,25 × A se stop posune na vstup. Konec 15:55 na open.
3. V jedné minutě se nejdřív počítá stop, pak cíl. Otevře-li minuta za stopem, plní se na open.
4. **Přísná verze (rozhoduje):** když minuta posune stop na vstup a zároveň sahá zpět ke vstupu, obchod končí na vstupu (0).
5. Vynechá se den bez minuty 9:30, s méně než 200 minutami nebo se změnou kontraktu od 18:00.
6. Velikost: stejné riziko na obchod. Denní výnos = body / A. Volné parametry: 4 (0,25; 1; 14 dní; posun stopu), všechny převzaté.

## Náklady na obchod tam a zpět (živé spready `docs/ftmo-spready.md`, skluz 1 tick/strana = ODHAD)
US100 1,45 + 0,50 = **1,95 b** · US500 0,60 + 0,50 = 1,10 b · US30 2,10 + 2 = 4,10 b · US2000 1,00 + 0,20 = 1,20 b. S14f se přepočítá na stejných 0,975 b/stranu.

## Data (strážce dat)
- **ES, YM, RTY** do 11/2025: máme zaplacená. Zóny už viděly S14f, S14b a SV1, **tohle pravidlo na nich nikdy neběželo**. Rok 12/2025–11/2026 na nich zůstává zamčený.
- **NQ** IS, OOS i HOLDOUT jsou viděné tímto pravidlem. Nejlepší možný verdikt je KANDIDÁT.
- Nic neviděného se neotevírá. N: +1 první pohled, +1 za NQ, +3 za cizí trhy.

## Kritéria (všechna musí projít)
1. **Cizí trhy, slepé:** denní průměr přes ES, YM, RTY z rozdílu „pravidlo minus náhodný směr“ (průměr long a short se stejným stopem), hrubě, v jednotkách A:
   t (Newey-West, 5 dní) ≥ 2,0 za 2010–11/2025, kladné v obou obdobích (do 2018, od 2019) a aspoň na 2 ze 3 trhů.
2. NQ 2019–11/2026, náklady FTMO, přísná verze: Sharpe ≥ 0,5 a obě poloviny (do 2022, od 2023) > 0.
3. **NQ proti držení trhu, slepé:** alfa k pohybu 9:35–15:55 (v jednotkách A), 2019–11/2026, HAC t ≥ 2,0.
4. NQ 2019–11/2026: Sharpe při 2× nákladech ≥ 0,3 (přísná verze).
5. **Vývojové roky, slepé:** NQ 2010–2018 s dnešním poměrem nákladů k A (medián 12/2025–11/2026): Sharpe > 0. Pevných 1,95 b dává −1,25, protože index byl 5–10× níž.
6. **Doplněk S14f:** 50:50 (stejná volatilita podle 2010–2018) proti S14f, 2019–11/2026: rozdíl Sharpe > 0 s p < 0,10 (párový blokový bootstrap, 20 dní)
   a šance na FTMO do roka (`challenge_do_roka.mc`, 1,25/0,75 %, denní stop −2 %) vyšší aspoň o 3 p. b.
7. Strážce dat (DSR ≥ 0,95 s N z registru) na NQ OOS.

Informace, ne kritéria: čistý výsledek ES/YM/RTY, long a short zvlášť, roky, výsledek v dnech, kdy |pohyb| < 1σ, propad.

## Předpověď předem
Kritérium 1 ~45 %, 2 ~85 %, 3 ~60 %, 4 ~60 %, 5 ~55 %, 6 ~20 %, 7 < 1 %. **Všechna: < 1 %** (ODHAD).
Jediný skutečný přínos testu je odpověď, jestli ranní směr podle VWAP existuje i mimo NQ. Neúspěch = konec nápadu, žádné další varianty.
