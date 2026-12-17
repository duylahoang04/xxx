# Kandidáti strategií a co nám chybí (17. 12. 2026)

Zadání Duye (17. 12. 22:23): „ulož to jako věci, co nám chybí, a vytvoř různé strategie, které by mohly fungovat,
a proč by měly fungovat. Otestujeme je na trzích, které najdeš, ale až budeme pracovat a já řeknu.“
**Nic z toho není otestované.** Každý kandidát před testem dostane vlastní předregistraci a laťku podle
`scripts/challenge_matematika.py` (do 6 měsíců Sharpe ~1,0, bez časového limitu ~0,5).

Značení zdroje: **[karta]** = přečteno, je v `knihovna/karticky/`; **[z paměti]** = známá studie, čísla neověřená, před testem
přečíst a zapsat kartu (pravidlo „nevymýšlej si“).

## Proč by vůbec něco mělo fungovat
Výhoda vydrží jen tam, kde někdo **platí z jiného důvodu než zisku** (zajišťuje se, musí obchodovat, nese riziko, které
ostatní nechtějí). Ke každému kandidátovi proto píšu, kdo platí.

## Pořadí (podle síly důkazů a toho, jak sedí na FTMO)

### 1. Intradenní momentum trhu (poslední půlhodina) ⭐
- **Pravidlo:** výnos od včerejšího close do 15:30 NY > 0 → long poslední půlhodinu, jinak short. Výstup v close 16:00.
- **Kdo platí:** dealeři opcí se zápornou gammou a pákové ETF musí ke konci dne nakupovat po růstu a prodávat po poklesu
  (zajištění). Nejde o informaci, proto se cena v dalších dnech částečně vrací.
- **Zdroj:** Baltussen, Da, Lammers, Martens 2021, JFE **[karta `baltussen-2021.md`]**: 62 futures 1974–2020, Sharpe bez poplatků
  akcie 1,73, dluhopisy 1,62, komodity 1,42, měny 0,87; **NQ R² OOS 3,76 %**; funguje 1974–99 i 2000–20. Gao, Han, Li, Zhou 2018
  **[karta `v2H`]**: SPY Sharpe 1,08, po spreadu 4,5 % ročně.
- **Trhy:** NQ, ES (nejsilnější), dluhopisy, zlato, ropa, měny.
- **Rizika:** zveřejněno 2018/2021, efekt mohl slábnout; jen ~1 obchod denně a malý pohyb za 30 min, takže rozhodují náklady.
  Silný jen při záporné gammě a ta zdarma k dispozici není. FTMO: v pátek nevstupovat (zákaz obchodu ≤ 2 h před víkendovým zavřením).
- **Data:** NQ 1m máme (nutná oprava rolování); ostatní trhy 1m z Databento.

### 2. Trend na mnoha trzích (časové momentum)
- **Pravidlo:** znaménko 12měsíčního výnosu, pozice podle volatility, desítky trhů naráz (plán `docs/plan-s9-mnoho-trhu.md`).
- **Kdo platí:** trhy na zprávy reagují pomalu (nedoreakce), pak přestřelí; zajišťovatelé (hedgeři) platí za přenos rizika.
- **Zdroj:** Moskowitz, Ooi, Pedersen 2012, JFE; Hurst, Ooi, Pedersen 2017 („A Century of Evidence on Trend-Following“)
  **[z paměti]**: diverzifikovaně Sharpe ~0,7–1,0, jeden trh ~0,3. Naše S6–S8 odpovídají jednomu trhu.
- **Trhy:** indexy, měny, zlato, ropa, dluhopisy, krypto.
- **Rizika:** slabší dekáda 2010–2020 pro trendové fondy [z paměti]; swapy CFD u FTMO při držení týdnů.

### 3. Long index řízený volatilitou
- **Pravidlo:** být long index (NQ/ES), velikost pozice nepřímo úměrná nedávnému rozptylu (méně v bouřlivých dobách).
- **Kdo platí:** akciová riziková prémie (investoři chtějí za riziko akcií zaplatit). Volatilita roste víc, než roste
  očekávaný výnos, takže omezení v bouři zlepší poměr výnos/riziko.
- **Zdroj:** Moreira, Muir 2017, JF („Volatility-Managed Portfolios“) **[z paměti]**; kritika mimo vzorek Cederburg a kol. 2020 **[z paměti]**.
  Náš S8 ukázal, že prosté držení NQ mělo 2010–26 Sharpe 0,92 (jen informace, Nasdaq byl nejlepší index období).
- **Rizika:** na prop účtu velký propad v krachu (březen 2020); dlouhodobý Sharpe indexů je spíš 0,3–0,4.

### 4. Kalendářní efekty jako filtr (přelom měsíce, před zasedáním Fedu)
- **Pravidlo:** long index poslední obchodní den měsíce + první 3 dny; long 24 h před oznámením FOMC.
- **Kdo platí:** pravidelné toky peněz (výplaty, penzijní fondy) na přelomu měsíce; u FOMC prémie za nejistotu před oznámením.
- **Zdroj:** Ariel 1987; McConnell, Xu 2008 (přelom měsíce) **[z paměti]**; Lucca, Moench 2015, JF (pre-FOMC drift) **[z paměti]**.
- **Rizika:** jen ~8 FOMC a 12 přelomů ročně → málo obchodů, velký šum; pre-FOMC drift po roce 2015 slábl [z paměti]. Spíš jako filtr k 1–3.
- **Data:** data FOMC z federalreserve.gov (host zatím není povolen).

### 5. Carry měn
- **Pravidlo:** long měny s vyšší úrokovou sazbou proti měnám s nižší, koš 8–10 párů.
- **Kdo platí:** riziko náhlého krachu (carry se propadá v krizích), investoři za jeho nesení platí.
- **Zdroj:** Koijen, Moskowitz, Pedersen, Vrugt 2018, JFE („Carry“); Lustig, Verdelhan 2007 **[z paměti]**.
- **Rizika:** **u FTMO může swap s přirážkou carry úplně sníst** → nejdřív zjistit swapy z MT5. Krachové dny (2008, 2015 CHF).

### 6. Návrat po extrémním pohybu (fade ≥ 3σ)
- **Pravidlo:** po vnitrodenním pohybu ≥ 3σ za krátkou dobu vstup proti pohybu na 1–2 h.
- **Kdo platí:** nucené obchody (likvidace, stop-lossy) posunou cenu víc, než odpovídá informaci.
- **Zdroj:** De Nicola 2021 (BTC, hrubě 0,49–1,81 % na obchod) **[karta `v2H`]**; na indexech neověřeno.
- **Rizika:** prahy v původní studii libovolné; S2 na BTC jsme netestovali; může kolidovat s kandidátem 1 (momentum vs. návrat).

**Doporučení:** začít kandidátem 1 na NQ + ES (má nejsilnější důkaz včetně Nasdaqu, sedí Duyovu chuti na denní obchodování
a má hodně obchodů), souběžně 2 jako S9. Kandidáty 3–6 testovat až potom nebo jako filtry. Počítat všechny pokusy do N.

## Co nám chybí (seznam úkolů před testy)
**Data a přístup**
- [ ] Opravit rolování NQ (rolovat dřív, nebo `NQ.v.0`). `journal/chyby.md`.
- [ ] Ceny dat Databento (`get_cost`): 1m ES, zlato, ropa, dluhopisy, měny; denní data pro S9. **Souhlas Duye před stažením.**
- [ ] Klíč Databento v `.env` prostředí, kde poběží testy.
- [ ] Data FOMC (povolit host federalreserve.gov, nebo ruční seznam z oficiální stránky).
- [ ] Gamma (NGE) zdarma nemáme; Cboe zakazuje automatické stahování → kandidát 1 zatím bez gamma filtru.

**FTMO (ověřit ručně ve Free Trialu, MT5 → Specifikace symbolu)**
- [ ] US100, US500, XAUUSD, USOIL, hlavní měny: spread, komise, swap long/short, obchodní hodiny, velikost lotu.
- [ ] Platí pro nás nová pravidla Swing 2-Step od 17. 12. 2026 (fáze 2 6 %, denní 3 %)? Mění laťku (Sharpe ~2 místo ~1).
- [ ] Písemně u podpory: je AI, která jen doporučuje (Duy zadává ručně), v pořádku?

**Rozhodnutí Duye**
- [ ] Časový rámec: 6 měsíců (potřeba Sharpe ~1,0) nebo bez termínu (stačí ~0,5).
- [ ] Pokyn „testuj“ a pořadí kandidátů.

**Postup a nástroje**
- [ ] Jeden společný motor backtestu pro víc trhů (nová strategie = jen nová funkce signálu), aby test trval minuty.
- [ ] Zamknout poslední rok dat (12/2025–11/2026) jako finální kontrolu.
- [ ] Studie označené [z paměti] přečíst a zapsat karty dřív, než podle nich napíšeme pravidla.
