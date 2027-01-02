# S14f s cílem zisku: předregistrace (2. 1. 2027, zamčeno před výpočtem)

Zadání: Duy 2. 1. 2027 17:58 v komentáři k pravidlům: chybí nám nastavitelný výstup, výsledek bude jiný při zavření na +1 % a na +10 %.
Už zkoušeno: posun stopu do zisku (S14c C, nic nezměnil) a S14 bez stopu (S14d D, horší). **Pevný cíl zisku na S14f nikdy.**
Výjimka z pravidla „žádné další ladění S14f na viděných datech“: je to Duyovo zadání a otázka na výstup, ne filtr vstupu. Data jsou viděná, nejvýš KANDIDÁT. Soud se nekoná.

## Zdroj peněz
Stejný jako u S14f. Předpověď: S14f žije z několika velkých dnů, malý cíl je odřízne. Obchod ukončený cílem nikdo nedoplácí navíc, takže nový zdroj zisku tu není.

## Pravidlo
S14f přesně jako v paperu (pátek, svátek, Fed), velikost „Střed“ (páka × 0,8564), denní stop −1,5 % po minutách. Navíc cíl zisku obchodu, 16 verzí:
- **v ceně Nasdaqu:** 0,25 / 0,5 / 0,75 / 1 / 1,5 / 2 / 3 / 5 / 10 % od vstupu,
- **v účtu:** +0,5 / 1 / 1,5 / 2 / 3 / 5 / 10 % účtu z jednoho obchodu.

Cíl je limitní příkaz: plní se na ceně cíle, jen když ji trh překročí aspoň o 1 tick. V jedné minutě má stop přednost. Po zásahu cíle se ten den už neobchoduje. Náklad obchodu se nemění.
Náklad: do roku 2018 0,78 bp z ceny tam i zpět, od 2019 pevných 1,95 bodu.

## Výběr a test
Výběr jen na 6/2010–2018: nejvyšší průměr Sharpe verze a jejích sousedů v řadě. Když není vyšší než S14f bez cíle, **neprošlo** a na 2019+ se ukáže jen popis.
Vybraná verze na 2019–11/2026 musí splnit všech pět:
1. Sharpe aspoň o 0,10 vyšší než S14f bez cíle, párový blokový bootstrap (20 dnů, 4 000×) p < 0,10.
2. Lepší než S14f i při dvojnásobných nákladech.
3. Sousední verze jsou také lepší než S14f.
4. Šance prvního pokusu o FTMO 2-Step do 3 let aspoň o 3 p. b. vyšší.
5. Strážce dat: deflated Sharpe ≥ 0,95.

Jen popis: všech 16 verzí v obou obdobích, kolik obchodů cíle dosáhne, úspěšnost, propad, roky, rok 2026 po dnech. Podle popisu se nic nevybírá.
Do N +16 verzí a +1 výsledek. Kontrola kódu: bez cíle a bez denního stopu musí dny sedět s `scripts/ftmo_soulad_s14f.py`.

Předpověď (ODHAD): cíle do 1 % Sharpe sníží, 5 a 10 % nic nezmění. Projde s pravděpodobností asi 5 %.
