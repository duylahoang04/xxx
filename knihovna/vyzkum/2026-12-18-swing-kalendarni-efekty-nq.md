# Swing / kalendářní efekty na NQ/ES (držení 1–10 dní) – 2026-12-18

## 1. Závěr pro Duye
Našel jsem jen čtyři známé efekty (pre-FOMC drift, turn-of-the-month, overnight drift, overnight vs. intraday) a **u všech tři zdroje říkají, že po zveřejnění zeslábly nebo zmizely**. Nejméně špatný kandidát je **turn-of-the-month (TOM) na ES/NQ**, protože drží několik dní (náklady 2 bp se rozloží), ale nemám žádné čerstvé číslo po nákladech mimo vzorek. Doporučuji jen levnou kontrolu TOM na našich NQ datech 2010–2026 (hrubý zisk vs. 2 bp) a pre-FOMC/overnight drift **nezkoušet**.

## 2. Co jsem hledal
- Dotazy: 4× `hledej_studie.py --arxiv` (TOM, pre-FOMC drift, overnight vs intraday, calendar anomalies decay); 6× WebSearch; 3× WebFetch (2 selhaly: viz výše).
- Nalezeno ~40 titulů, přečteno **0 celých studií**. Hloubka: **jen názvy a shrnutí z vyhledávače (sekundární zdroj), ne abstrakty z původních stránek**. Web odmítl: ideas.repec.org, libertystreeteconomics.newyorkfed.org, skidmore.edu (v session nepovolené domény) – primární texty tedy nečteny.
- Skript vypisuje jen rok, citace, časopis, název (bez odkazu); `knihovna/nalezene.jsonl` smazán.

## 3. Kandidáti
| Název | Zdroj | Kdo platí | Hrubý zisk vs. náklady | OOS | Data | FTMO | Verdikt |
|---|---|---|---|---|---|---|---|
| Pre-FOMC drift (Lucca & Moench, J. Finance 2015) | [EconPapers](https://econpapers.repec.org/RePEc:bla:jfinan:v:70:y:2015:i:1:p:329-371) | Nevysvětleno autory (teorie to těžko vysvětluje) | ~2,5 p.b. kumulativně do dne oznámení dle shrnutí CEPR (sekundární); okno a metodika neověřeny | **Zmizelo po 2011/2015** (Kurov, Wolfe, Gilbert, Fin. Res. Lett. 2020/21; [PDF](https://www.skidmore.edu/economics/documents/KurovWolfeGilbert-TheDisappearingPre-FOMC-Announce-Drift-200914.pdf) – nečteno, jen shrnutí vyhledávače; zdroje se rozcházejí 2011 vs. 2015) | NQ 1m ano | Jen ~8 obchodů/rok → na 6 měsíců málo | **ZAHODIT** (OOS + málo obchodů) |
| Overnight drift (Boyarchenko, Larsen, Whelan, RFS) | [NY Fed SR917](https://www.newyorkfed.org/medialibrary/media/research/staff_reports/sr917.pdf) | Zajištění/likvidita kolem evropského otevření (hypotéza autorů, neověřeno) | Max ~3,7 % ročně v hodině 2–3 ET (sekundárně) | **2021–25 plochý** (Liberty Street 2026, sekundárně); NightShares ETF zavřeny po 14 měs. | Máme 1m NQ | Intradenní/noční, HFT hranice? | **ZAHODIT** |
| Overnight vs. intraday (Lou, Polk, Skouras, JFE 2019) | [LSE](https://researchonline.lse.ac.uk/id/eprint/87481) | Heterogenita investorů (instituce vs. jednotlivci) | Jednotlivé akcie/faktory, ne index; bp pro NQ není | Neověřeno | Akcie – nemáme | – | **ZAHODIT pro NQ** (jiný objekt); idea „momentum jde přes noc“ jen jako hypotéza |
| Turn-of-the-month (Ariel 1987, Lakonishok & Smidt 1988 [Z PAMĚTI – ověřit]; Henzel & Ziemba 1996 sekundárně) | [Atlanta Fed WP 2000-11](https://fraser.stlouisfed.org//docs/historical/frbatl/wp/frbatl_wp_2000-11.pdf) | Toky z platů/důchodů/fondů na konci měsíce (ODHAD; ve zdrojích jsem to nepotvrdil) | Žádné bp pro NQ/ES nemám | Maberly & Waggoner (2000): TOTM na futures S&P **zmizel po 1990**; Liu (SPY 2001–11): efekt zůstal, ale posunul se dřív; CXO: sektorové ETF 0,6 % → 0,1 % → 0,0 % (sekundárně) | NQ 1m ano | ~12 obchodů/rok, držení 3–5 dní – sedí | **ZATÍM NEROZHODNUTO** – nejlepší z mála |
| Calendar/TOM 2026 (Borges, working project, NOVA, S&P 1975–2024) | [run.unl.pt](https://run.unl.pt/bitstreams/e4f74902-309f-431d-b4f7-17ea2d328e42/download) | ? | Nepřečteno | ? (výsledky jsem neviděl) | – | – | **K PŘEČTENÍ** |

## 4. Nejlepší kandidát: TOM na ES/NQ
- **Pravidlo dle studií:** [Z PAMĚTI – ověřit] long od posledního obchodního dne měsíce (někdy −1 až +3). Přesné okno nemám ze zdroje; Liu naznačuje posun dřív. **Nevymýšlím ho.**
- **Slabiny:** jediné měření po zveřejnění na futures (Maberly–Waggoner) říká „zmizelo po 1990“; kalendářní efekty mají velké riziko data miningu (okno −1…+3 se ladí).
- **Future work autorů:** neověřeno (nečteno).
- **Rozšíření:** zkoušet pevné okno bez ladění; porovnat s náhodnými 4denními okny (strategie „bez výhody“ dle MOZEK 5.5).
- **První výpočet:** průměrný výnos NQ v TOM okně v bp, kolik je vs. 2 bp (síto ≥ 3× = ≥ 6 bp/obchod), samostatně 2010–2018 vs. 2019–2026. Jen počítání, žádný backtest.

## 5. Zahozené
- Pre-FOMC drift: zmizel po 2011/2015, jen ~8 obchodů ročně.
- Overnight drift (hodina 2–3 ET): 2021–25 plochý, ETF zrušeny.
- Lou–Polk–Skouras: studie o akciových faktorech, ne indexu.
- Jiné TOM studie (Istanbul, Makedonie, Indie, Jakarta): jiné trhy, nepřínosné pro NQ.

## 6. Otevřené otázky
- Přesný popis a výsledky Borges 2026 (a zda testuje po nákladech).
- Přesné rozdělení Kurov et al.: rok vymizení (2011 vs. 2015), nutno z primárního PDF.
- Existuje 2020+ studie TOM přímo na NQ/ES futures po nákladech? Nenašel jsem (ne důkaz, že neexistuje).
- Pro hlubší čtení povolit domény ideas.repec.org, libertystreeteconomics.newyorkfed.org, skidmore.edu.

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/Nasdaq|Nasdaq]] · [[Mapa/Pojmy/SP500|SP500]] · [[Mapa/Pojmy/Swap a držení přes noc|Swap a držení přes noc]]
<!-- /souvisi -->
