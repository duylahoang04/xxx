# S30 předregistrace: „Frankfurt + New York“ – jedno pravidlo na dvou burzách a řízení sázky jako hry s bariérou (22. 12. 2026)

Duy 22. 12. 1:27: volná ruka pro nový kvantový model s pravidly rizika, který má překonat S14f. Zamčeno **po** testu S29 a **před** otevřením roku 12/2025–11/2026 na DAX.

## Model
1. **Noha New York (⅔ rizika):** S14f na NQ beze změny + pravidla FTMO (pátek a před svátkem žádný nový vstup od 15:00 NY, den FOMC bez pozice 13:30–14:00 NY).
2. **Noha Frankfurt (⅓ rizika):** totéž pravidlo na DAX 9:00–17:30 (S29-GER40, prošlo 5/5) + v dny CPI a NFP žádný nový vstup ve 14:00 a 14:30 (zpráva 14:30).
3. **Váhy 2 : 1** nejsou z výsledku portfolia. Optimum nezávislých nohou je úměrné jejich Sharpe; počítám se srážkou 0,86 (S14f po zveřejnění) a 0,27 (DAX
   s dopočtenou dírou 2020–2023, viz níže), zaokrouhleno. Obě nohy: páka min(4; 2 % / σ14).
4. **Pravidla rizika** (`docs/pravidla-rizika-s30.md`, `scripts/politika_s30.py`): denní volatilita účtu 1,25 % ve fázi 1, 1,00 % ve fázi 2, posledních 2 % před cílem
   polovina, společný denní stop −2 % na obě nohy. Funded 0,75 %, pod −5 % polovina.

Nové volné parametry proti S14f: 0 ve vstupech, 1 váha, 2 čísla řízení sázky.

## Co víme předem a mluví proti
- DAX prošel těsně: Sharpe 0,48, p 0,033, DSR 0,05. Dva testy najednou, po korekci p 0,067.
- **Díra v datech lichotí.** V letech 6/2020–12/2023, kde DAX chybí, sousední Francie a Británie prodělávaly. Dopočet z nich dává DAX za celé období 0,27–0,38, ne 0,48.
- Francie (hrubě 0,15), Británie (0,25) a Euro Stoxx (−0,55) efekt nemají, přestože jdou s DAX. Může to být náhoda.
- Skládání nastavení a lepší odhad volatility (HAR) na datech do 2018 nic nepřidaly, proto v modelu nejsou.

## Zdroj peněz
NQ: zajišťování dealerů a pákových ETF ve směru pohybu (S14f). DAX: drobní s pákovými certifikáty sázejí proti pohybu (S29). Dvě země, dvě skupiny lidí, jiné hodiny; korelace nohou v S29 0,09.

## Test
Společné dny 12/2010–11/2025 mimo díru DAX; zvlášť od 2019. Náklady „dnes“ v bp (NQ 0,975 b při 27 800 = 0,35 bp, DAX 0,34 bp) a kontrola „v bodech“. Průběh dne po minutách na společné ose,
v každé minutě nejhorší cena obou nohou zároveň. Srovnání vždy s S14f na stejných dnech. Data NQ i DAX do 11/2025 už viděná → **nejlepší možný verdikt KANDIDÁT**. N +1.

Kritéria, všechna povinná:
1. Sharpe S30 > S14f v celém období i od 2019, při obou nákladech (4 srovnání).
2. Šance projít do roka: S30 s novými pravidly ≥ S14f se starým plánem + 5 p. b., v historii i po srážce (0,86 / 0,27); a S30 > S14f při stejných nových pravidlech.
3. Největší propad při stejné volatilitě (1 % denně) není větší než u S14f.
4. Podíl ztrátových měsíců není větší než u S14f.
Jen když 1–4: **rok 12/2025–11/2026 jednou.** 5. DAX (poprvé viděný) čistý Sharpe > 0 a S30 v plusu.

Projde → stín v paperu vedle S14f, nic jiného. Neprojde → vyhodnotit po částech, S14f zůstává základ; nová pravidla rizika se posuzují samostatně podle kritéria 2 pro S14f. Váhy se nepřelaďují.

## Předpověď předem (ODHAD)
Sharpe +0,03 až +0,10, šance do roka +5 až +10 p. b., z toho většina díky pravidlům rizika. Pravděpodobnost, že projde 1–4: 50 %, i s rokem 2026: 30 %.
