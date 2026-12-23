# Tým: S14f a modely, které po roce 2020 vydělávají. Předregistrace (23. 12. 2026, před společným během)

Zadání (Duy 23. 12. 11:39): „čistě teoreticky“ spojit modely, které po roce 2020 vydělávají, s S14f, ukázat, kolik to přidá na zisku, a dát plný report.

## Kdo je v týmu
Pravidlo výběru: strategie Vader, která je v letech 2020–11/2026 v zisku i s **dvojnásobnými** náklady FTMO (`docs/test-n20.md`): Blackout, Havoc, Eclipse, Tyrant X, Revenant.
- **Tým A (hlavní):** S14f + těchto 5, každý se stejným rizikem (stejná denní volatilita).
- **Tým B:** A + S43 (upravený vantxr, dnes stín v paperu).
- Jen pro přehled: přidávání po jednom podle Sharpe 2020–2026, S14f polovina a zbytek půlka, všech 9 strategií v plusu + S14f + S43.

Výběr je udělaný **zpětně** z let 2020–2026, která už známe. Ta proto nejsou důkaz, jen odpověď na „jak by to vypadalo“. Zkouškou jsou roky 2010–2019 a výběr bez znalosti budoucnosti.

## Jak se to počítá
- Pravidla a nastavení modelů beze změny (N20, S14f, S43). Náklad 1,95 bodu na obchod, do roku 2019 0,7 bp z ceny.
- Společný účet po minutách 9:30–16:00: součet všech otevřených pozic, nejhorší okamžik dne podle minutového minima i maxima. Kontrola: denní součty musí sedět s `vysledky/n20_dny.csv` a `vysledky/s43_dny.csv`.
- Srovnání při **stejném riziku** jako S14f (stejná denní volatilita 2020–11/2026). Zvlášť varianta „každý na plno“.
- Zisk v USD: funded účet 100 000 USD, denní volatilita 0,75 %, před dělením zisku. Challenge: 1,25 / 0,75 %, denní stop −2 % (stejně jako S42, S43, N20).
- Výběr bez znalosti budoucnosti: na začátku každého roku 2014–2026 se z 15 strategií vezmou ty, které měly za předchozí 3 roky Sharpe nad 0,3, a přidají se k S14f se stejným rizikem.
- Srážka: výhoda všech modelů mimo S14f na polovinu (McLean & Pontiff 2016: po zveřejnění −58 %).

## Zdroj peněz
Stejný jako u S14f: opožděné reakce a nucené zajišťování ve dnech, kdy se Nasdaq rozjede jedním směrem. Tým tedy nemá nový zdroj, může jen vyhladit provedení.

## Laťka (zamčeno), platí pro tým A i B
1. Sharpe 2020–11/2026 aspoň o 0,10 vyšší než S14f;
2. Sharpe 2010–2019 aspoň o 0,10 vyšší než S14f;
3. p < 0,10 za celek (bloky 20 dnů);
4. šance na FTMO do roka není nižší než u S14f ani v jednom období;
5. výběr bez znalosti budoucnosti 2014–11/2026 má Sharpe aspoň jako S14f;
6. strážce dat: deflated Sharpe ≥ 0,95.

Kdo splní 1–5, může jako stín do paperu po pokusu o zabití. Jinak zůstává S14f a sestava se dál neladí.
N: tým A a B +2, přehledové sestavy +8 (přidávání po jednom 4, S14f polovina, všech 9, výběr po letech, každý na plno) = +10.
