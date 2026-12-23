# S50: akciový model z více slabých signálů (plán před výpočtem, 23. 12. 2026)

**Zadání (Duy 3:19):** zkusit, jak by to vypadalo na akciích, a najít prop firmy, kde jdou akcie obchodovat levně.
**Vzor:** Blitz, Hanauer, Honarvar, Huisman, van Vliet 2023, „Beyond Fama-French: Alpha from Short-Term Signals“ ([FAJ 79/4](https://econpapers.repec.org/RePEc:taf:ufajxx:v:79:y:2023:i:4:p:96-117)): jednotlivé krátké signály náklady nepřežijí, jejich součet s pravidlem „nakup nejlepších 10 %, drž, dokud neklesnou pod polovinu“ ano. Přečten jen souhrn od Robeco a Alpha Architect, ne celá studie.

## Zdroj peněz
- **Obrat po pohybu a odměna za likviditu:** druhá strana je fond, který musí rychle koupit nebo prodat a platí za to. Přestat nemůže, dokud má vklady a výběry (nucený účastník).
- **Hybnost a reakce na zprávy:** druhá strana reaguje na informace pomalu (chyba lidí). Počítat se slábnutím po zveřejnění (McLean a Pontiff 2016: −58 %).
- **Příliš skákavé akcie:** lidé je přeplácejí jako los (Bali, Cakici, Whitelaw 2011). Chyba lidí a zákaz páky u fondů.

## Data
Minutové ceny všech US akcií včetně zaniklých (Hugging Face mito0o852/OHLCV-1m, licence neuvedena, jen výzkum), převod `scripts/data_akcie_denni.py`. Splity se očistí podle skoku ceny, dividendy chybí. Fondy (ETF) ven podle seznamu Nasdaq Trader.
**Výběr jen na 2005–2018. Roky 2019–3/2026 se neotevřou, dokud není zamčená předregistrace.**

## Pravidla (pevná, bez ladění čísel)
- Nabídka akcií: každých 5 obchodních dnů 500 akcií s nejvyšším mediánem denního obratu za 60 dní, cena nad 5 USD, aspoň 252 dní historie.
- Signál z cen do zavření dne t, obchod až za cenu v 10:00 dalšího dne.
- Každý signál se převede na pořadí 0–1, součet je prostý průměr. Žádné váhy se neučí.
- Koupit nejlepších 10 %, prodat nakrátko nejhorších 10 %, pozice končí, až akcie projde středem pořadí. Uvnitř strany stejné váhy, strany stejně velké, zbylá beta zajištěná přes SPY (beta z 252 dní).
- Účet na 10 % roční volatility podle posledních 60 dní, hrubá expozice nejvýš 4násobek (jen pro srovnání tvaru; prop firmy zvlášť).

| Signál | Směr | Zdroj |
|---|---|---|
| a obrat: 21denní výnos proti svému sektorovému ETF | nízký = koupit | Blitz a kol. 2013, 2023 |
| b hybnost sektoru: 21denní výnos sektorového ETF | vysoký = koupit | Moskowitz, Grinblatt 1999 |
| c skákavost: největší denní výnos za 21 dní | nízký = koupit | Bali a kol. 2011 |
| d sezonnost: průměr stejného 21denního okna v minulých letech (až 5) | vysoký = koupit | Heston, Sadka 2008 |
| e hybnost 12–1 měsíc | vysoký = koupit | Jegadeesh, Titman 1993 |
| f reakce na zprávu: výnos proti trhu v den největšího relativního objemu za 63 dní | vysoký = koupit | Chan, Jegadeesh, Lakonishok 1996 (náhrada za data výsledků) |

Sektor akcie = sektorové ETF (XLK, XLF, XLE, XLV, XLI, XLY, XLP, XLU, XLB) s nejvyšší korelací za 252 dní.

**Varianty (3 + 6 jednotlivých signálů pro rozbor, do N +9):** V1 = a+b+c+d (jako studie), V2 = všech šest, V3 = c+e+f (pomalé, málo obchodů).

## Náklady (ODHAD, zpřísněný)
Základ 5 bp na stranu (velké akcie: půl spreadu 1–2 bp, komise pod 1 bp, zbytek skluz) + půjčení akcií 0,5 % ročně. Kontrola 2× náklady.

## Kritéria výběru na 2005–2018
Čistý Sharpe ≥ 0,7; obě poloviny (2005–2011, 2012–2018) kladné; kladný i při 2× nákladech; korelace s S14f pod 0,3. Nejlepší splňující varianta jde do zamčeného testu 2019–3/2026.
**Když nesplní žádná, končíme a roky 2019+ zůstanou zavřené.** Předpověď (ODHAD): V1 a V2 hrubě 0,5–1,0, čistě kolem 0,3–0,6.
