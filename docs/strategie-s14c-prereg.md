# S14c předregistrace: S14 + velikost podle síly dne, dny zpráv, posun stopu do zisku (21. 12. 2026)

Soud proběhl (`runs/S14c-soud/`, 1 kolo + soudce), 7 povinných úprav zapracováno v sekci „Povinné úpravy ze soudu“, které mají přednost
před textem výše. Zamčeno commitem **před** spuštěním. Potom se nic nemění.
Zadal Duy 21. 12. 2026 1:05 („chci to zkusit… chci aby ses rozhodoval o size a risku na základě zpráv… posun stopu do zisku“).
Navazuje na S14 (`docs/test-s14.md`) a S14b (`docs/test-s14b.md`), audit `docs/audit-s14-podle-seznamu.md`, kontrolní seznam `docs/jak-backtest-lze.md`.

## Základ (beze změny jediného čísla)
S14 jen na **NQ**: σ ze 14 dnů, hranice max/min(open, včerejší close) × (1 ± σ_t), rozhodnutí 10:00–15:30 po 30 min, výstup pod/nad
max(UB, VWAP) / min(LB, VWAP), vše zavřít v 16:00, páka min(4, 2 % / σ_d), náklady 1,5 ticku/stranu, dny rolování vynechány.
Kód S14 se použije jako funkce. Data NQ 1m 2010-06..2025-11, **holdout 12/2025–11/2026 se odfiltruje už při čtení souboru** (oprava z auditu).

## Tři varianty (každá zvlášť proti základu, žádné kombinace, žádné ladění)
**A – velikost podle síly dne.** Při vstupu x = |cena vstupu / včerejší close − 1|. Hranice třetin x se spočítají **jen z obchodů IS 2010–2018**.
Násobek velikosti: horní třetina 1,5×, prostřední 1,0×, dolní 0,5× (průměrná expozice zůstane ~1×). Páka po násobku max. 4×.
  - **Varování (kontaminace):** nápad vznikl z mechanismu c) v S14b, který byl změřen na **OOS 2019–2025**. OOS proto pro A není nezávislé.
    **Rozhoduje IS 2010–2018** (na něm c) nikdo neměřil), OOS je jen pro informaci, poslední slovo má holdout.
**B – dny zpráv.** Dny z `config/kalendar_historie.csv` typu FOMC, CPI, NFP (FED_jine ne): velikost 1,5×, ostatní dny 1,0×.
  Kalendář je postaven před jakýmkoli pohledem na výsledky S14 v tyto dny (`docs/kalendar-zprav.md`).
**C – posun stopu do zisku (Duyovo pravidlo, čísla doslova od něj).** Když nerealizovaný zisk obchodu dosáhne **+1,0 %** (high minuty u longu,
  low u shortu), nastaví se stop na **vstup +0,5 %** (short zrcadlově). Kontrola každou minutu; plnění na ceně stopu −1 tick skluzu
  (při gapu přes stop na open minuty). Ostatní výstupy S14 platí dál.

## Zdroj peněz (kdo je na druhé straně, proč prodělává, proč nemůže přestat)
- **A (nucený účastník):** dealeři opcí v záporné gammě a pákové ETF musí obchodovat ve směru pohybu a objem jejich obchodů roste s velikostí
  pohybu dne (zajištění ∝ gamma × pohyb; rebalancování pákových ETF ∝ denní výnos – Cheng & Madhavan 2009, Baltussen a kol. 2021).
  Nemohou přestat: jejich obchod určuje pravidlo, ne cena. Typ: nucený účastník.
- **B (odměna za riziko):** ve dny makro zpráv akcie nesou nadprůměrný výnos za nesené riziko (Savor & Wilson 2013,
  https://doi.org/10.1017/s002210901300015x); pro momentum navíc vyšší pravděpodobnost trendového dne. Typ: odměna za riziko. **Proti:** S14 je
  long i short, prémie je hlavně long; zveřejněno 2013 → počítat se slábnutím.
- **C (žádná protistrana):** jen mění tvar rozdělení výsledků (víc malých výher, méně velkých). Předpověď předem: úspěšnost ↑, průměr ↓,
  Sharpe **nižší** než základ (S14 vydělává hlavně na velkých výhrách: úspěšnost 37,7 %, výhra/ztráta 1,94).

## Období a počet pokusů
IS 2010-06..2018-12, OOS 2019-01..2025-11, poloviny OOS 2019-01..2022-06 a 2022-07..2025-11, holdout 2025-12..2026-11 zamčený.
**N:** jednotná tabulka (oprava z auditu) – hrubé pokusy projektu > 9 300 (většina BTC kombinace 16. 12.), efektivní N = 113 do S14b
(`MOZEK.md` §5.2) + 3 varianty S14c = **N = 116**. DSR se počítá pro N = 116 i N = 150.

## Kritéria pro každou variantu (všechna, jinak varianta NEPROŠLA)
1. **Zlepšení proti základu na rozhodujícím vzorku** (A: IS; B, C: OOS): čistý Sharpe varianty > základu a párový test denních rozdílů
   (stacionární bootstrap 10 000×, bloky 20 dnů) p < 0,10.
2. Zlepšení má stejné znaménko i na druhém vzorku (A: OOS; B, C: IS).
3. Varianta při 2× nákladech > 0 na OOS; zátěž CFD jako **samostatná** přirážka +3 ticky na vstupu i výstupu (oprava z auditu) > 0.
4. Obě poloviny OOS > 0.
5. FTMO MC (metoda S14b, NQ samotný, k z IS na denní vol 0,40 %): pravděpodobnost projití do 12 měsíců ≥ základ + 10 p. b.
6. DSR ≥ 0,95 při N = 116 (laťka Sharpe ~1,6). **Očekávání předem: pravděpodobně neprojde** – hlásíme poctivě.
7. Pro C navíc: hlásí se úspěšnost, průměrná výhra/ztráta, počet spuštění stopu.
8. Regrese denních výsledků na intradenní long-only: alfa t (oprava z auditu), pro informaci.

**Holdout** se otevře jednou, jen pro variantu, která splní 1–6, a musí mít Sharpe > 0 a FTMO-velikostí max. propad < 10 %.
Výsledek zapsat do `docs/test-s14c.md`, `docs/POSTUP.md`, chyby do `journal/chyby.md`.

## Povinné úpravy ze soudu (mají přednost)
1. **A:** kritérium 1 s p < **0,05** na IS. Nové **kritérium 0**: na IS má horní třetina vyšší čistý bp/obchod než dolní; jinak A končí bez dalšího výpočtu.
2. **A:** násobky 1,5/1,0/0,5 se vynásobí konstantou c = 1 / (průměrný násobek obchodů IS), takže průměrná expozice na IS = 1,0.
   Hlásí se prahy třetin, podíl obchodů na stropu 4× (IS, OOS) a průměrná efektivní expozice proti základu; kritéria A platí jen při poměru 0,95–1,05.
3. **A a B:** náklady jsou úměrné velikosti (čistý výnos obchodu × expozice); hlásí se čistý bp/obchod.
4. **B:** FOMC před 2013 se nepočítají (čas jen ODHAD); neobchodní dny (např. neděle 2020-03-15) nemají obchody, takže nic nemění.
   Po zamčení a **před** výpočtem Sharpe se spočítá počet obchodů ve dnech zpráv na IS a OOS; pod 100 na rozhodujícím vzorku = „nevyhodnotitelné“.
   Jen 1,5×, žádné dodatečné varianty (filtr, 0,5×).
5. **C:** když jedna minuta dosáhne +1 % a zároveň ceny stopu, počítá se stop (konzervativní čtení; jinak stop platí od další minuty).
6. **A a B:** navíc kritéria 9) Sharpe OOS bez 10 nejlepších dnů > 0 a 10) zpoždění vstupu 1 a 5 min: OOS > 0.
7. **DSR** pro N = 116, 150, 500; kritérium 6 rozhoduje **N = 150**. Holdout jen při splnění všech kritérií.
C zůstává v N, testuje se jako odpověď na Duyovu otázku; hlásí se úspěšnost, výhra/ztráta, počet spuštění stopu a rozdíl FTMO.

## Co se tím nedokazuje
I když varianta projde, je to jedna strategie na jednom trhu. Před penězi platí: paper trading (běží od 21. 12., `paper/`), FTMO Free Trial,
změřený spread.
