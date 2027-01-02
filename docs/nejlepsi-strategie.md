# Nejlepší strategie z order flow a option flow + jak zvednout win rate

Stav: 2026-12-15. Podklad: ~100 studií v `knihovna/karticky/` (seznam a hloubka čtení dole).
Vše níže je **hypotéza k otestování**, ne ověřená strategie. Každé pravidlo má zdroj.

## 1. Co jsme zjistili (krátce)

1. **Order flow předpovídá jen sekundy až ~2 minuty** a po poplatcích nevydělá
   (Albers 2021: se standardními poplatky všechny trhy ztrátové; Bieganowski 2026: BTC p = 0,75;
   Cont-Cucuringu-Zhang 2023: OOS R² na 1 min záporný; Kim & Hansen 2026: 0,5 bp hrubě vs 5 bp poplatek).
   → **Žádný scalping.** Order flow použijeme jen na *časování vstupu* a *ochranu*.
2. **Option flow u BTC nepředpovídá směr, jen volatilitu** (Alexander 2022 dočteno: imbalance opčních
   obchodů nepředpovídá výnos na 1 h, 1 den ani 5 dní; Chi & Hao 2020; Almeida 2024).
   Výjimka k ověření: risk reversal 25Δ na denním horizontu (Neo 2026, jen abstrakt).
   → Opce = **filtr režimu**, ne signál.
3. **Nejsilnější doložený intraday vzorec pro BTC = intraday momentum** (Shen, Urquhart, Wang 2022):
   úspěšnost 58,1 %, zisk 0,096 %/obchod, break-even 10 bps, Sharpe 1,72 – **ale data jen do 2020** a
   edge slábne (2020 Sharpe 0,21).
4. **Win rate se nejvíc zvedá souhlasem dvou nezávislých signálů** (Gao a kol. 2018: z 54 % na 77 %,
   za cenu méně obchodů a nižšího ročního výnosu) a **filtrem režimu** (Shen: efekt jen ve dnech
   vysokého objemu a volatility; Baltussen 2021: jen při záporné gammě dealerů).
5. **Meta-labeling (ML filtr) zvedá přesnost realisticky o 2–5 p.b., ne o 20** (Deng 2026: +0,4 až +5,2;
   Nousiainen 2021: +2). Vyšší win rate může snížit celkový zisk → měříme **očekávání na obchod po nákladech**.
6. Klasická technická analýza na BTC **mimo vzorek selhává** (Hudson & Urquhart 2019: nejlepší pravidlo
   v roce 2018 −0,1 %; Wei 2024: po korekci přežije jen 1 z 7 851 pravidel).

## ⚠️ Aktualizace 2026-12-16: kandidát č. 1 NEPROŠEL
Test na BTC 2021–11/2026 (vlákno „Naučit se nástroje z videí a otestovat strategii", `docs/test-shen-2021-2026.md` na větvi claude/project-thread-m518il): −7 až −8 bps na obchod po maker nákladech, Sharpe ~ −2, ne lepší než náhoda; filtr aktivních dnů nepomohl. Podle pre-registrace S1 končí.
**Další v pořadí:** kandidát č. 2 (fade po extrémním pohybu, De Nicola 2021) a samostatný test, zda filtry režimu (GEX 4 režimy, typ dne, víkend) mají vlastní hodnotu – už ne jako doplněk S1.

## 2. (ZAMÍTNUTO) Hlavní strategie (kandidát č. 1): „Večerní momentum s filtry"

**Základ (Shen 2022, pravidla přesně podle studie):**
- ONFH = výnos od 17:00 EST předchozího dne do 30 min po otevření s nárůstem objemu (~9:30–10:00 EST).
- SLH = výnos 16:00–16:30 EST.
- 16:30 EST (21:30 UTC): long pokud ONFH > 0 a SLH < 0; short pokud ONFH ≤ 0 a SLH ≥ 0; jinak nic.
- Výstup 17:00 EST. Jen **maker (limitní) příkazy** – taker 11 bps round-trip by sežral edge (break-even 10 bps).

**Filtry, které mají zvednout win rate (každý se testuje zvlášť i dohromady):**

| # | Filtr | Pravidlo | Zdroj | Typ |
|---|---|---|---|---|
| F1 | Souhlas signálů | obchodovat jen když ONFH i SLH dávají stejný směr (už v pravidle) | Shen 2022; Gao 2018 (54 → 77 %) | win rate |
| F2 | Den vysokého objemu/volatility | objem a realizovaná vol. první části dne v horní třetině za 60 dní | Shen 2022 (R² 3,86 % vs nevýznamné); Gao 2018 | win rate |
| F3 | Long strana silnější | po ONFH > 0 plná velikost, po ONFH ≤ 0 poloviční | Shen 2022 (R² 1,89 % vs 0,11 %) | očekávání |
| F4 | Gamma režim | obchodovat momentum jen při záporné GEX dealerů (Deribit) | Baltussen 2021 (β 6,63 vs 0,82); Pearson 2006 | win rate; **ODHAD** – pozice dealerů na Deribitu neznáme |
| F5 | Nevstupovat proti knize | když imbalance nejlepší nabídky silně proti nám (|I| > 0,6), počkat / zrušit | Lipton 2013; Gould & Bonart 2015 | ochrana maker plnění |
| F6 | Makro zprávy | žádný vstup ±15 min kolem plánovaných US zpráv | Takahashi 2025; Jeon 2026 | ochrana |
| F7 | Přeplněné pozice | když funding v horních 5 % za 90 dní, nebrat long | Christin 2022; He 2024 | ochrana |
| F8 | Riziko skoku | rozšiřující se spread + abnormální taker tok → nevstupovat | Scaillet 2017 | ochrana |
| F9 | Po kaskádě | 7 dní po likvidační kaskádě poloviční velikost | Lim 2026; Sepper 2026 | velikost |
| F10 | Ne přesně na :00/:15/:30 | limit klást s posunem 1–2 min | Hansen 2021; Kim & Hansen 2026 | plnění |
| F11 | Neplněný limit = žádný obchod | když se limit nevyplní do 5 min, obchod vynechat (ne taker); v backtestu −1 bp po plnění | Albers 2025 (živý test Binance BTC); Fabre & Ragel 2023 | realismus |

**Kandidáti na další filtry (vlna 3, jen k testu, přidají se jen pokud zlepší OOS výsledek):**
- F4b: místo znaménka GEX 4 režimy dealerů GEX × DOOD (OptionMetrics 2022); z Deribitu zdarma (obchody mají stranu).
- F12: typ dne podle market profile – momentum jen v trendových dnech (rozšíření > 2× initial balance; CBOT 1996).
- F13: víkend poloviční velikost (Kaiko 2024/2026: víkend ~½ objemu).

**Velikost pozice:** podle jistoty meta-modelu (zlomkový Kelly, max. dle pravidel prop firmy)
– Yarbakhsh 2023; Nousiainen 2021 (velikost místo tvrdého filtru).

## 3. Záložní strategie (kandidát č. 2): „Fade po extrémním pohybu"
- Po pohybu ≥ 3σ za 1–2 h vstup proti pohybu limitem, držení 1–2 h.
- De Nicola 2021: záporná autokorelace 30 min–4 h, zisk 0,49 % (3σ) až 1,81 % (6σ) na obchod, **hrubě**.
- Rozpor: Caporale 2019 (momentum po abnormálním dni) → rozhodne náš test. Nekombinovat se S1 ve stejný den.

## 4. Co jsme zamítli a proč
- Scalping na order flow (viz bod 1). VPIN (Andersen & Bondarenko 2011, 2013: slabší než objem a RV).
- Opční skew/IV spread jako směr (funguje na týdny u akcií: Xing 2010, Lin & Lu 2014).
- Pinning (BTC objem vs OI, Avellaneda 2011). Klasické TA (Hudson & Urquhart 2019).
- Čtvrthodinový efekt (Kim & Hansen 2026: pod poplatkem). Velké příkazy v knize jako signál (spoofing, Fabre 2025).

## 5. Realistické očekávání (ODHAD)
- Základní pravidlo: win rate ~55–58 % (Shen do 2020; po 2020 možná méně).
- S filtry F1–F2(–F4): cíl **60–65 %** při 30–50 % obchodů. Vyšší čísla (70–85 %) ze studií jsou na sekundách nebo bez nákladů.
- Rozhoduje očekávání po nákladech a pravděpodobnost projití prop challenge, ne win rate.

## 6. Jak to otestujeme (pre-registrace, nic se nemění po pohledu na výsledky)
1. Data Binance/Bybit BTC 1min 2021–2026 + Deribit (pokud zdarma). In-sample 2021–2023, out-of-sample 2024–2026.
2. Náklady: maker 0,02 %/stranu (HyroTrader/Bybit), slippage odmocninovým modelem (Donier & Bonart 2015), funding.
3. Nejdřív: **přežil Shenův edge po 2020?** Když ne, S1 končí.
4. Každý filtr samostatně, pak kombinace; srovnání s náhodnými obchody; korekce na více testů.
5. Simulátor pravidel prop firmy (denní a max. ztráta).

## 7. Počet a hloubka čtení
Viz `docs/POSTUP.md` sekce 10. Kartičky: `knihovna/karticky/` (v2A–v2S + 17 samostatných).

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/Gamma a dealeři|Gamma a dealeři]] · [[Mapa/Pojmy/Bitcoin|Bitcoin]] · [[Mapa/Pojmy/Order flow|Order flow]]
- **Zmiňuje:** [[docs/POSTUP|Postup: co jsme udělali a jak jsme k tomu došli]]
- **Zmiňuje ji:** [[mozek/prepis-chatu|Přepis chatu Duy ↔ Claude (projekt mf-millionaire-trading)]]
<!-- /souvisi -->
