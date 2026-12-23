# Předregistrace S43: upravený model vantxr (NQ, 9:35 podle VWAP, jen silné dny), 23. 12. 2026

Zadání: Duy 3:14 „zkus to projeď to na obě části období, zjisti, jak moc je to odlišné od S14f a kolik to vychází“. Soud S42 doporučil původní pravidlo netestovat
(`runs/S42-soud/verdikt.md`), Duy o úpravách rozhodl jinak. Nový soud před testem se nedělal, výhrady z S42 platí dál.

## Výběr na 2010–2018 (hotovo, `scripts/test_s43.py vyvoj`, `vysledky/s43_vyvoj.csv`)
24 variant (filtr síly 0/0,1/0,2/0,3 A × stop 0,25/0,5/0,75 A × posun stopu ano/ne). Pravidlo výběru bylo v kódu před během: u každého knoflíku úroveň s nejvyšším průměrem
přes ostatní kombinace, náklad 0,7 bp na obchod (dnešní poměr, jako S30). Širší stop ani zrušení posunu nepomohly, pomohl jen filtr.
**Vybráno: filtr 0,3 A, stop 0,25 A, posun stopu ano.** Na 2010–2018 čistě 0,76 (pevných 1,95 b: 0,31), 190 obchodů. Filtr 0,3 je na kraji mřížky, dál se nezkouší.

## Pravidlo
Jako S42 (`docs/strategie-s42-prereg.md`, přísná verze), navíc: v 9:34 NY musí být |cena − VWAP| ≥ 0,3 × A, jinak se ten den neobchoduje. A = průměrné rozpětí 9:30–16:00 za 14 dní.

## Zdroj peněz
Stejná slabina jako u S42: kdo ráno prodělává, doložené nemáme. Domněnka (ODHAD): velký noční pohyb nutí fondy a dealery dorovnávat pozice po otevření.

## Test
Jednou na NQ 2019–11/2026. Data jsou viděná (S14f i první pohled S42), takže nejvýš **KANDIDÁT**. N +24 za vývoj, +1 za test. Žádné další varianty po výsledku.
Náklad 1,95 b na obchod (pevně), S14f na stejných 0,975 b na stranu.

## Kritéria
1. Čistý Sharpe 2019–11/2026 ≥ 0,5 a obě části (do 2022, od 2023) > 0.
2. Čistý Sharpe vyšší než u neupraveného pravidla ve stejném běhu.
3. Při dvojnásobných nákladech ≥ 0,3.
4. Doplněk S14f: 50:50 (stejná volatilita podle 2010–2018) lepší než S14f samotná s p < 0,10 (párový blokový bootstrap) a šance na FTMO do roka aspoň o 3 p. b. vyšší.
5. Strážce dat: deflated Sharpe ≥ 0,95.

Informace: korelace s S14f, kolik dnů obchodují obě a stejným směrem, roky, USD na účtu 100 000, propad, vstup o minutu později, bez 5 nejlepších dnů.

## Předpověď předem (ODHAD)
Čistý Sharpe 0,3–0,9. Kritérium 1 ~60 %, 2 ~45 %, 4 ~15 %, 5 ~2 %.
