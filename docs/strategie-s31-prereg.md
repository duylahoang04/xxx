# S31 předregistrace: DAX a S30 znovu na úplných datech, bez díry 2020–2023 (22. 12. 2026)

Duy 22. 12. 9:43: „tak najdi spravne data pro dax at mame presnejsi vysledky ne“. Zamčeno po kontrole dat, **před** prvním výpočtem strategie na nich.

## Data
- Do 12. 6. 2020 a od 1. 1. 2024 HistData jako v S29. **Díru 13. 6. 2020–31. 12. 2023 doplní broker FXOpen** (1 min bid i ask, `scripts/data_dax_fxopen.py`).
- Kontrola hotová: zavření 17:35 proti Yahoo ^GDAXI korelace denních výnosů 0,9976, medián odchylky 4,7 bp, žádný den nad 3 %. Minutové výnosy proti HistData v překryvu
  (2–6/2020 a 2024–6/2026) korelace 0,99 při posunu 0, ±1 minuta 0,02 a méně. Otevření v 9:00 sedí i v týdnech s jiným posunem času USA a Evropy.
- Změřený spread FXOpen 9:00–17:30, medián po letech: 1,7 / 0,9 / 0,7 / 0,8 / 0,8 / 1,2 / 1,5 bodu (2020–2026). Náš náklad 1,23 bodu je rozumný. FTMO zůstává nezměřené.

## Model: nic se neladí
Pravidla, váhy 2 : 1, náklady i pravidla rizika jako S30 (`docs/strategie-s30-prereg.md`). Jediná změna je oprava zpráv CPI/NFP podle času New Yorku (už je v paperu, mění asi 10 dnů).
Zdroj peněz beze změny: na DAX drobní s pákovými certifikáty proti pohybu, na NQ zajišťování dealerů a pákových fondů.

## Otázky a kritéria (12/2010–11/2025, všechny dny, nic se nevynechává)
**A. Přežije samotný DAX?** Stejných 5 kritérií jako S29: 1. Sharpe po nákladech ≥ 0,40 a kladný do 2018 i od 2019; 2. kladný při 2× nákladech; 3. kladný při nákladech v bodech; 4. p < 0,05; 5. korelace s NQ < 0,40.
**B. Je S30 lepší než S14f?** Všechna: 1. vyšší Sharpe celé období i od 2019, při nákladech „dnes“ i „v bodech“ (4 srovnání); 2. propad při 1% denní vol není větší, celé i od 2019;
3. méně ztrátových měsíců, celé i od 2019; 4. šance projít do roka s opakováním, po srážce (S14f 0,86, DAX 0,27), aspoň o 2 p. b. vyšší než S14f se stejnými pravidly rizika.

**Rozhodnutí předem:** B projde → S30 je vážný kandidát na základ a běží v paperu rovnocenně. B neprojde → S30 končí jako návrh na základ, S14f + pravidla rizika zůstává, stín S30 běží dál jen pro kontrolu.
A neprojde → DAX se jako samostatná výhoda nepočítá a S30 se z paperu vyřadí. Žádné nové varianty (váhy, hodiny, okna).

**Jen informace:** roky, samotná doplněná léta, zpoždění 1/2/5 minut, náklady podle skutečného spreadu FXOpen v minutě obchodu, tatáž pravidla celá na FXOpen proti HistData ve společných dnech, rozdíl Sharpe s intervalem.

## Co víme předem a mluví proti
S14f měla v díře Sharpe 1,58, Francie, Británie a Euro Stoxx po nákladech DAX asi −0,4 až −0,9. Aby S30 vyhrála v B1, potřebuje DAX v díře asi ≥ 0,0 (celé) a ≥ 0,45 (od 2019).
Předpověď (ODHAD): DAX v díře −0,3 až 0,3; A projde s pravděpodobností 35 %, B 10 %. Data NQ i DAX mimo díru jsou viděná → nejvýš KANDIDÁT. N +2.
