# S29 předregistrace: pásmo šumu (S14f beze změny) na DAX a dalších indexech v domácí seanci (22. 12. 2026)

Duy 22. 12. 1:27: „začni s tím, co se týče opravou strážce a DAXem“ a volná ruka pro nový model. Test běží **jednou**.
Otázka: je S14f vlastnost Nasdaqu, nebo obecná vlastnost akciových indexů v jejich domácí seanci? Když obecná, dostaneme druhou nohu,
která obchoduje v jiné hodiny a jinou zemi.

## Zdroj peněz (kdo je na druhé straně)
Drobní obchodníci s pákovými produkty na DAX, kteří během dne sázejí proti pohybu (Baule, Frijns, Schlie 2024; Farkas, Váradi 2021). Typ: **chyba lidí**,
ne prokázaný nucený účastník. Že platí zrovna nám, je hypotéza: prodělávají hlavně na spreadu emitenta a přestat mohou. Nucené toky na DAX jsou
nezměřené (knock-out certifikáty) nebo zanedbatelné (pákové ETF). Ostatní indexy: stejná hypotéza bez doloženého plátce. Počítáme se slábnutím
(−58 %, McLean & Pontiff 2016). Zdroje: `knihovna/vyzkum/2026-12-22-s29-zdroj-penez-a-skladani.md`. Síla důkazu předem: slabá.

## Pravidla (0 nových parametrů)
S14f: σ = průměr |C_t/O − 1| za 14 dní pro stejnou minutu; pásmo max/min(otevření, včerejší zavření)·(1 ± σ); každých 30 min long jen nad
max(horní pásmo, VWAP), short jen pod min(dolní pásmo, VWAP), jinak bez pozice; plnění za otevření další minuty; první rozhodnutí 30 min po otevření, poslední
30 min před koncem seance, na konci vždy zavřít. Páka min(4; 2 % / σ_d14). VWAP bez objemu (data ho nemají): na NQ 2010–2018 stejné výsledky (korelace 0,986).
Seance: GER40, FRA40, EU50 9:00–17:30 místního času, UK100 8:00–16:30, HK50 9:30–16:00 (oběd bez obchodu = beze změny pozice), AUS200 10:00–16:00.

## Data
HistData, minutový bid, zdarma. Čas převeden na UTC a ověřen na otevření burz; dny, kde se zavření liší od Yahoo o > 6 %, vyřazeny. **GRXEUR je
15. 6. 2020–3. 12. 2023 ve skutečnosti Euro Stoxx 50**, DAX má tedy díru 3,5 roku (`docs/data-dax-kontrola.md`). Po díře nový rozjezd (14 dní). Platná seance = ≥ 90 % minut
(HK50 75 % kvůli obědu) a start do 5 min po otevření. Nikkei nepatří do testu (už viděn v S20), Euro Stoxx má data 2010–1/2019 a 6/2020–12/2023.
Zóny čisté, nikdy neotevřené: OOS 12/2010–11/2025, HOLDOUT 12/2025–11/2026.

## Náklady na stranu (½ spreadu při dnešní ceně indexu + 0,1 bp skluz ODHAD)
GER40 1,23 b (propspread.com, FTMO, 22. 12.) = **0,34 bp**. ODHAD podle srovnatelných brokerů (Capital.com pro, Pepperstone): FRA40 1,1 b = 0,77 bp, UK100 1,0 b = 0,56 bp,
EU50 1,5 b = 1,33 bp, HK50 9 b = 2,12 bp, AUS200 3 b = 1,79 bp. Kontrola „body“: stejný spread v bodech po celou historii (přísnější, starší ceny byly nižší).

## Co se hodnotí (N: +2, a návrh +54, viz níže)
- **S29-GER40:** samotný DAX.
- **S29-EVROPA3:** koš tří nejlevnějších (GER40, FRA40, UK100; vybráno podle nákladů ≤ 0,8 bp, ne podle výsledku), stejné riziko, vol z minulých 60 dní.
- Kontrola mechanismu (bez verdiktu): hrubý Sharpe všech 6 indexů a jejich koše.

Kritéria pro každý ze dvou, všechna povinná:
1. Čistý Sharpe ≥ 0,4 a obě části (do 2018 / od 2019) > 0.
2. 2× náklady: Sharpe > 0.
3. Náklady v bodech: Sharpe > 0.
4. Stacionární bootstrap p < 0,05.
5. Korelace s S14f na NQ < 0,4.
DSR ≥ 0,95 hlásí strážce zvlášť (nutné pro „PROŠLO“, jinak nejvýš KANDIDÁT).
Holdout se otevře jednou, jen když projde aspoň jeden: Sharpe > 0.

## Co bude dál (rozhodnuto předem)
Projde koš → druhá noha nového modelu S30 je koš. Projde jen DAX → druhá noha je DAX. Neprojde nic → evropská noha není, žádné jiné hodiny, okna ani filtry se na
těchto datech nezkoušejí. Z ostatních indexů se nic nevybírá, i kdyby vyšly.

## Pokusy při návrhu (jen data do 2018, zapsáno strážcem jako +54)
NQ, ES a zlato × 6 složení (18), jiné seance a forex × 2 (20), denní obrat indexů podle Baltussen a kol. 2019 na NQ a ES (10), velikost podle HAR (6).
Závěr: nic nepřidalo proti S14f na NQ; forex nemá ani hrubý zisk; ES a NQ mimo domácí seanci prodělávají už hrubě.

## Předpověď předem (ODHAD)
Hrubý Sharpe DAX 0,3–0,8, čistý 0,1–0,6. Pravděpodobnost, že projde koš nebo DAX: 25 %.
