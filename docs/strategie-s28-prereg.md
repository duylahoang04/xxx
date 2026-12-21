# Předregistrace S28: návrat dolaru kolem denních fixingů (EUR/USD, USD/JPY, GBP/USD), 22. 12. 2026

Duy 22. 12. 2026 00:40: „hledej dál zdroj zisku, který by obchodoval častěji, pusť se do toho … pošli výsledky strategie za tento rok … zlepšíme ztrátové měsíce“.
Cíl: druhá strategie s jiným zdrojem peněz než S14f, stovky obchodů ročně, malá korelace.

## Zdroj peněz
- **Nucený účastník:** firmy a fondy se zajišťují přesně na denní fixing (Tokio 9:55, ECB, Londýn 16:00) a chtějí hlavně dolary. Dealeři dolary nakoupí předem,
  dolar do fixingu roste a potom se vrací. Klienti nemohou přestat, protože je na fixing vázané jejich účetnictví a smlouvy.
- Studie: Krohn, Mueller, Whelan, *Foreign Exchange Fixings and Returns around the Clock*, J. of Finance 2024 (https://doi.org/10.1111/jofi.13306, čtena pracovní verze
  https://www.bankofcanada.ca/wp-content/uploads/2021/10/swp2021-48.pdf). Data 1999–2019, t až 11,7. Obrat je větší při vysoké volatilitě a při nízké skoro nulový.
- **Varování ze studie:** efekt slábne (Tokio 2,9 → 0,8 bp, dolarový koš 2014–19) a obchodníkovi, který platí celý klientský spread, vyšel po nákladech záporně. Nucený klient
  platí hlavně dealerovi; my bereme jen zbytek, který přečnívá přes dnešní úzký spread. Kdo přesně obchoduje ve 14:00 po roce 2019, nemáme doložené.

## Data
HistData.com, minutové bid ceny zdarma, 1/2012–13. 11. 2026 (dál zdroj nemá). Do návrhu se díval jen rok 2012–2019. **2020–2026 nikdo v projektu neviděl.**

## Pravidla (pevná)
| Noha | Směr | Otevřít | Zavřít |
|---|---|---|---|
| USD/JPY po Tokiu | short | 9:55 Tokio | 2:00 New York |
| EUR/USD před ECB | short | 2:00 New York | bod obratu ECB (fixing 14:15 SEČ; od 7/2016 benchmark WM/Reuters 14:00) |
| USD/JPY před ECB | long | stejně | stejně |
| GBP/USD před ECB | short | stejně | stejně |
1. **Filtr (jediný):** noha se obchoduje jen když σ20 (směrodatná odchylka jejích výnosů za 20 dní, známá den předem) > medián σ20 za 250 dní.
2. **Velikost:** 0,25 % / σ20 na nohu, nejvýš 3× účet. Bez stopu; vše se zavírá tentýž den, žádný swap.
3. **Náklady na otevření + zavření (ODHAD):** EUR 0,80, JPY 0,85, GBP 0,85 bp = naměřený medián spreadu HistData 10/2026 (0,27/0,25/0,38 bp; v minutách vstupu a výstupu
   průměr 0,22–0,28 / 0,22–0,26 / 0,38–0,43) + komise FTMO 5 USD/lot
   (ftmo.com/wp-json/ftmo/symbols, 22. 12. 2026; braná jako za celý obchod) + skluz 0,1 bp.
4. **Výběr noh:** okna ze studie, zůstaly jen nohy, které na 2012–2019 při vysoké volatilitě daly hrubě ≥ 2× náklady. Vypadly EUR po Tokiu a nohy po Londýně.
   Prohlédnuté varianty na 2012–2019: bez filtru, obrat proti pohybu před fixem, filtr volatility, výběr noh (+4 do N).
IS 2013–2019: čistý Sharpe 1,26 (hrubě 1,85; 2× náklady 0,67), 476 obchodů/rok, ale 2018–19 jen +2 a +1,4 %/rok.

## Kritéria (OOS 2020–13. 11. 2026, všechna)
1. Čistý Sharpe ≥ 0,5 a obě poloviny (do 6/2023, od 7/2023) > 0.
2. Hrubý výnos t ≥ 2.
3. Při 2× nákladech Sharpe > 0.
4. **Mechanismus:** hrubý Sharpe je vyšší než při posunu všech oken o −120, −60, +60 i +120 minut a denní hrubý výnos mínus průměr posunů ±120 minut
   je kladný s p < 0,05 (bootstrap bloků 20 dní, 10 000×, seed 1).
5. Korelace s S14f |ρ| ≤ 0,2 a součet má vyšší Sharpe než S14f. V součtu má S28 poloviční volatilitu S14f, měřítko z let 2013–2019. S14f základní verze s náklady 0,975 bodu, bez pravidel gap/FOMC (jako u S27).
6. **Ztrátové měsíce:** součet má aspoň o 3 ztrátové měsíce méně než S14f a S28 je v ztrátových měsících S14f v průměru kladná.
7. FTMO (`mc` z `challenge_do_roka.py`, 20 000 cest, seed 1, 1,25 % / 0,75 %, bez pojistek): součet přeškálovaný na volatilitu S14f (činitel z 2013–2019), šance do roka neklesne a porušení nepřibude.
8. DSR ≥ 0,95 (strážce dat, N ze zápisů).
Prošlo vše = paper. Prošlo 1–7 = KANDIDÁT na stín v paperu, pokud Duy souhlasí; KANDIDÁT není důkaz.
Stín by běžel 12 měsíců s měřením skutečného spreadu FTMO a skončil by dřív, kdyby propad přesáhl 1,5násobek největšího propadu z OOS. Jinak konec, žádné varianty.
Rok 2026 (leden–13. 11.) se ukáže Duyovi po měsících v každém případě. Informace: jednotlivé roky, nohy, bez filtru, zpoždění 5 minut.

OOS spojuje zóny 2020–11/2025 a poslední rok; po testu se obě označí jako viděné.
Soud (1 kolo, `runs/S28-soud/`): připomínky žalobce 1–6 zapracované před zamčením.

## Předpověď předem (ODHAD)
OOS čistý Sharpe 0,0 až 0,8, šance na KANDIDÁTA asi 25 %.
