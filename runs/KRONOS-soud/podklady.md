# Soud: máme doučit Kronos? A do jakého data? (23. 12. 2026, zadal Duy)

Duy: „Proč ho nedoučit do dneška, udělalo by to problém? A jsi si jistý?“ Hlavní relace předtím doporučila teď ho nedoučovat. Soud má toto doporučení přezkoumat.

**Varianty k rozhodnutí**
- A: nedoučovat, čas dát jinam.
- B: doučit mini na NQ do konce 2023, zkusit na 2024 až 11/2026 (období už jednou použité), jeden pokus, laťka předem.
- C: doučit rovnou do dneška (11/2026) a hodnotit jen na budoucích dnech.
- D: nejdřív B; když projde, stejným postupem doučit do dneška a potvrdit na budoucích dnech.

**Soubory (stejné pro obě strany)**
- `docs/test-kronos-volatilita.md`, `docs/kronos-volatilita-prereg.md`, `scripts/kronos_volatilita.py`, `scripts/kronos_diagnostika.py`
- `docs/vol-har-kontrola.md` (log-HAR proti dnešnímu σ14), `docs/test-s14f.md`, `docs/test-s32.md`, `docs/strazce-dat.md`, `config/zony_dat.json`, `MOZEK.md` §5.2
- `scripts/strop_predpovedi_vol.py` (výstup níže)

**Nová měření pro soud**
1. Strop užitku: S14f s velikostí pozice podle různých předpovědí výkyvů, náklady jako v paperu (0,975 b/stranu), Sharpe.
   | | 2012–2018 (1 554 dní) | 2019–11/2026 (1 907 dní) |
   |---|---|---|
   | σ14 (dnes) | −0,28 | 1,06 |
   | log-HAR + noc | −0,42 | neměřeno (byla by to varianta na viděných datech) |
   | HAR posunutý o 10 % k dokonalé předpovědi | −0,45 | neměřeno |
   | dokonalá předpověď (nemožná, zná budoucnost) | −0,52 | 1,21 |
   | dokonalá proti σ14, 90% interval rozdílu | −0,51 až +0,04 | −0,07 až +0,38 |
   Propad při stejné volatilitě 2019+: 19,1 % dnes, 20,6 % s dokonalou předpovědí. Šance na projití FTMO se neměřila.
2. Rychlost doučení mini na 4 jádrech cloudu: asi 1,35 s na krok (16 × 512 svíček). NQ 30min do 2023 je ODHAD 160 tis. svíček, tedy asi 20 kroků na jeden průchod.
   ODHAD: 2 000 kroků za 45 minut, cena 0 Kč. Riziko přeučení: 4,1 mil. parametrů.
3. Kolik budoucích dní potřebuje varianta C: podle rozptylu našeho testu (HAR + small, −1,8 %, t −1,48, 471 dní) je na odhalení skutečného zlepšení 5 %
   s jistotou 80 % potřeba ODHAD 230 obchodních dní, tedy asi 11 měsíců.

**Studie (jen výtahy z vyhledávače, celé nečteny):** Brini, arXiv 2607.05291: z devíti nedoučených modelů porazí Log-HAR při průměru po aktivech jen TTM, a těsně.
Goel a kol., arXiv 2505.11163: TimesFM po průběžném doučování na finančních datech porazil tradiční modely.

**Zdroj peněz (povinná otázka):** předpověď výkyvů sama nic neprodává ani nekupuje. Kdo by byl na druhé straně, proč prodělává a proč nemůže přestat? Jaký jiný užitek pro cíl (projít FTMO 2-Step) zbývá?
Kronos na směr trhu je samostatný nápad a tady se nerozhoduje; řekněte jen, zda by doučení mělo smysl kvůli němu.

**Soudce musí odpovědět:** 1) doučit ano/ne, 2) dělalo by doučení do dneška problém a jaký, 3) za jakých podmínek názor změnit.

## Doplněk po 1. kole: šance projít FTMO (na žádost obou stran)
`scripts/strop_predpovedi_vol.py`, dny 2019–11/2026, pravidla 10 % / 6 %, denní limit 3 %, velikost 1,25 % a 0,75 %, stop dne −2 %. Dokonalá předpověď zná budoucnost, je to strop.
| | σ14 dnes | dokonalá | 90% interval rozdílu |
|---|---|---|---|
| první pokus do roka, změřený Sharpe | 49,7 % | 57,7 % | −4,7 až +16,2 b. |
| do roka i s opakováním, změřený Sharpe | 56,5 % | 68,5 % | +0,4 až +18,3 b. |
| první pokus, oba Sharpe srovnané na 0,8 | 38,4 % | 40,8 % | −5,1 až +6,1 b. |
| do roka i s opakováním, srovnané na 0,8 | 45,0 % | 52,1 % | −1,3 až +9,9 b. |

Pro měřítko: HAR + noc dnes vysvětlí asi 40 % kolísání výkyvů (R² 0,395), dokonalá 100 %; laťka doučeného Kronosu je zlepšení QLIKE o 5 %.

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/Kronos|Kronos]]
- **Témata:** [[Mapa/Pojmy/Volatilita|Volatilita]] · [[Mapa/Pojmy/FTMO a challenge|FTMO a challenge]] · [[Mapa/Pojmy/Nasdaq|Nasdaq]]
- **Stejný soud:** [[runs/KRONOS-soud/1-obhajce|KRONOS-soud: 1-obhajce]] · [[runs/KRONOS-soud/1-zalobce|KRONOS-soud: 1-zalobce]] · [[runs/KRONOS-soud/2-obhajce|KRONOS-soud: 2-obhajce]] · [[runs/KRONOS-soud/2-zalobce|KRONOS-soud: 2-zalobce]] · [[runs/KRONOS-soud/verdikt|KRONOS-soud: verdikt]]
- **Zmiňuje:** [[docs/test-kronos-volatilita|Test: Kronos jako předpověď volatility Nasdaqu (23. 12. 2026)]] · [[docs/kronos-volatilita-prereg|Kronos na Nasdaqu: umí předpovědět volatilitu lépe než náš HAR?…]] · [[docs/vol-har-kontrola|Předpověď volatility seance NQ (9:30–16:00 NY), jen data do 31. 12.…]] · [[docs/test-s14f|Test S14f: S14 s opraveným vstupem podle studie (21. 12. 2026)]] · [[docs/test-s32|Test S32: S14f s velikostí podle síly dne a směru noci (22. 12. 2026)]] · [[docs/strazce-dat|Strážce dat (od 21. 12. 2026)]] · [[MOZEK|MOZEK]]
- **Zmiňuje ji:** [[runs/KRONOS-soud/1-obhajce|KRONOS-soud: 1-obhajce]] · [[runs/KRONOS-soud/1-zalobce|KRONOS-soud: 1-zalobce]] · [[runs/KRONOS-soud/2-obhajce|KRONOS-soud: 2-obhajce]] · [[runs/KRONOS-soud/2-zalobce|KRONOS-soud: 2-zalobce]] · [[runs/KRONOS-soud/verdikt|KRONOS-soud: verdikt]]
<!-- /souvisi -->
