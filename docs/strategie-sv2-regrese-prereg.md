# Předregistrace SV2: lineární regrese slabých signálů (22. 12. 2026, zámek před výpočtem)

Nápad: Duyovo video [The ULTIMATE Quant Model Tier List](https://youtu.be/HURDCdJNsgA) (R. Paolucci) dává lineární regresi do nejvyšší třídy: zkušení kvanti se k ní vracejí a stačí jim velmi malá
předpověditelnost, když ji spojí z víc signálů. Směr trhu jsme regresí ještě nepředpovídali. Jeden test, žádné varianty.

## Zdroj peněz
Odměna za riziko, protistrana = nucený účastník. Fondy s limitem volatility a účty na páku musí po poklesu a při vysokém VIX prodávat; kdo jim dodá likviditu, dostane zaplaceno a odměna roste s VIX
([Nagel 2012](https://www.nber.org/papers/w17653)). Druhá složka: prémie za nesení rizika, když je VIX nad skutečnou volatilitou (Bollerslev, Tauchen, Zhou 2009, RFS 22). Třetí: dlouhodobý trend (Moskowitz, Ooi, Pedersen 2012, JFE 104).
**Slabina předem:** SV1 už ukázal, že nákup propadu v USA je slabý (0,44) a mimo USA nefunguje. Můj odhad šance na úspěch ~5 % (ODHAD).

## Pravidlo (4 koeficienty včetně konstanty)
- Trhy: US500, US100, US30, US2000; denní Yahoo data jako SV1, VIX = Yahoo ^VIX, vždy **zavření předchozího dne** (VIX zavírá později než akcie).
- σ = směrodatná odchylka denních výnosů za 60 dní. Signály na zavření dne t:
  - x1 = −(výnos za 5 dní / (σ√5)) × VIX(t−1) / průměr VIX za 250 dní
  - x2 = (VIX(t−1)/100 − realizovaná volatilita 20 dní × √252) / (σ√252)
  - x3 = výnos za 250 dní / (σ√250)
- Cíl: výnos dalšího dne / σ. Obyčejné nejmenší čtverce, společné koeficienty pro všechny čtyři trhy, signály oříznuté na ±4.
- Učení na rostoucím okně od 1991: koeficienty pro rok R jen z dat do konce roku R−1. První předpověď rok 2000. Každá předpověď je tedy mimo vzorek.
- Pozice = předpověď / (odmocnina průměru čtverců předpovědí v učení), oříznutá na ±2, × 1 % / σ (nejvýš 3×). Long i short. Mění se jednou denně na zavření. Průměr přes 4 trhy.
- Náklady jako SV1 (spread + skluz tam i zpět 1,4 / 1,1 / 1,0 / 4,5 bp, swap long 2,47 / 2,57 / 2,53 / 1,92 bp za kalendářní noc), short swap 0,3 bp (ODHAD z rozdílu long/short u US500).

## Kritéria (stejná jako SV1, všech 7 = KANDIDÁT; strop, roky 2010+ už viděl SV1)
1. 2010–11/2026 čistý Sharpe, t ≥ 2. 2. 2019–11/2026 kladný. 3. 6/2023–11/2026 kladný. 4. Kladný součet ve dnech ztráty S14f.
5. S14f + SV2 se stejným rizikem má vyšší Sharpe než S14f, blokový bootstrap p < 0,10. 6. Kladný při 2× spreadu, při vstupu na dalším otevření a bez 10 nejlepších dnů. 7. FTMO do roka aspoň +3 p. b. proti S14f.
Hlásí se navíc: R² mimo vzorek, alfa proti S&P 500, koeficienty, výsledek bez konstanty (jen informace).

## Doplněk k Rotherovi (popis, ne kandidát)
Po zhlédnutí videa přes Gemini vyšel najevo jeho filtr: VIX kolem 16–18, nad 20 jiná pravidla; cíl 11 ticků, stop 10. Přidávám 3 varianty k testu SV1-VWAP: tři VWAP, cíl 11, stop 10, jen dny s předchozím zavřením VIX < 20.
Potvrzeno jen při úspěšnosti nad nulou po nákladech v pesimistickém čtení s t ≥ 2 od roku 2019.

Počet pokusů: +1 (regrese) +3 (Rother s VIX) = 4.
