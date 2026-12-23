# Tým 2: modely, které si navzájem kryjí mezery (23. 12. 2026, zamčeno před výpočtem)

Duy 23. 12. 19:47: žádnému modelu samotnému nevěří, trh se mění, chce sadu modelů, které se doplňují. Navazuje na `docs/test-tym.md` (S14f + 5× Vader neprošel 2/6).

**Kdo je v týmu (5):** každý model má jiný zdroj zisku. Vybrané podle druhu, ne podle výsledku společného účtu, ten nikdo neviděl.
| Model | Druh | Kdo platí |
|---|---|---|
| S14f | pokračování pohybu během dne, Nasdaq | dealeři a fondy, které se dorovnávají ve směru pohybu |
| Twin průlom (původní kopie, bez ranní části, ta je skoro S14f) | průlom vícedenního vrcholu nebo dna, i v noci | stop příkazy za hladinou |
| S43 | prudký začátek dne, vstup 9:35 NY | pomalá reakce na zprávy po otevření |
| S27 | obrat přes noc po dni se zápornou gammou | zajišťování dealerů, které pohyb přežene |
| DAX (S29/S31) | pokračování pohybu během dne, Německo | jako S14f, jiný trh a čas |

Vynechané: Vader (0 z 15, tým neprošel), S51 na klidné dny (2019+ neotevřeno, 2016–18 nula), krypto (FTMO drahé).

**Data:** hotové denní řady po nákladech, 2011–2018 (bez S27, řada začíná 2019) a 2019–11/2026. Všechno už viděné, **nejvyšší možný závěr je kandidát pro sledování nanečisto.**

**Dvě pravidla skládání (2 pokusy do N), váhy jen z minulosti:**
1. **Stejný díl:** každý model stejné riziko (dělí se směrodatnou odchylkou od začátku řady do minulého měsíce, aspoň 120 dní).
2. **Přizpůsobivý:** totéž, ale každý měsíc jen modely s kladným součtem za posledních 12 měsíců. Když žádný, tak jen S14f.

**Projde pravidlo, které splní všechno proti S14f:** a) Sharpe aspoň o 0,1 vyšší v 2011–2018 i 2019–11/2026; b) párový blokový bootstrap (20 dní) za celé období p < 0,05 (laťka 0,10 dělená dvěma pravidly); c) v obou obdobích méně ztrátových měsíců i menší propad při stejném riziku; d) v roce 2019–11/2026 víc zbude bez 5 nejlepších dnů v roce.

**Jen popis:** mapa mezer = průměrný výsledek každého modelu podle druhu dne na Nasdaqu: klid (|9:30→16:00| < 0,5 %), střední (0,5–1 %), velký růst a velký pokles (≥ 1 %), zvrat (rozpětí dne ≥ 1,5násobek průměru 20 dní, ale |pohyb| < třetina rozpětí). Měsíce, kdy S14f prodělala: kolik z nich tým otočil. Vliv vyřazení každého modelu.

**Předpověď (ODHAD):** stejný díl zvedne Sharpe 2019+ asi o 0,2–0,4, 2011–2018 kolem nuly. Přizpůsobivý nebude lepší než stejný díl. Podmínku a) v letech 2011–2018 spíš nesplní ani jeden, protože Twin tam prodělával.
