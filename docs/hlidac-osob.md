# Hlídač důležitých osob (23. 12. 2026)
Upozorní Duye, když Trump, Fed nebo další lidé řeknou něco, co může pohnout trhem. **Není to signál k obchodu.**

- **Koho čte:** Trump (Truth Social přes archiv trumpstruth.org), Bílý dům (nařízení), Fed (rozhodnutí a projevy, šéf je Kevin Warsh),
  Musk, Jensen Huang a Bessent (jen titulky Reuters, Bloomberg, CNBC, WSJ, AP a FT přes Google News; X zdarma číst nejde).
- **Filtr:** pevná slova (cla, Fed, válka, burza, čipy, daně). Bez AI, takže nestojí nic a nepálí tokeny.
- **Kdy běží:** Claude ho pouští sám ve všední dny v 15:12 (před otevřením burzy) a v 19:12, vyhodnotí zprávy a Duyovi napíše jen to důležité.
  Duy nechtěl e-maily (23. 12. 19:52), proto se odesílání přes GitHub zrušilo; okamžité doručení komentáře z GitHubu ke Claudovi při zkoušce nedošlo.
- **Ručně:** `python3 scripts/hlidac_osob.py 24` (hodin zpět).
- **Oprava 24. 12.:** filtr minul příměří USA a Číny a zprávu o podpisu zákona o čipech, protože je Trump nenapsal sám. Přibyl zdroj „Trump v médiích“ a slova truce, export curbs, rare earth.
- **Slabiny:** mezi kontrolami může velká zpráva počkat i hodiny; zpoždění archivu Trumpa nevíme; filtr mine zprávu bez klíčových slov.

## Hýbe se po upozornění Nasdaq? (`scripts/hlidac_osob_mereni.py`)
Trumpovy příspěvky 20. 1. – 20. 6. 2025 (dál archiv odmítl stahovat), 30 minut po příspěvku proti obvyklému pohybu ve stejnou minutu.
Slova i 30 minut byly zvolené předem. Popis, ne strategie, do N se nepočítá.

| | označené (67) | ostatní (552) |
|---|---|---|
| typický pohyb (medián) | 1,00× obvyklého | 0,98× |
| průměrný pohyb | 1,76× | 1,34× |
| více než 2× obvyklý pohyb | 24 % | 19 % |

- Rozdíl průměrů +0,41, 95% interval −0,18 až +1,22: **neprokázáno**. Bez dubna 2025 +0,11.
- Stejně velký pohyb byl i 30 minut **před** příspěvkem (1,75×): Trump často píše, když se trh už hýbe.
- Výjimky jsou obrovské: 9. 4. 2025 (pauza cel) 4,1 % za 30 minut.
- **Závěr:** hlídač slouží k přehledu a riziku, ne ke vstupům. S14f se podle něj nemění.
- Četnost: 1,3 označeného příspěvku denně, v obchodní době zhruba jeden za všední den.

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/Zprávy a události|Zprávy a události]]
<!-- /souvisi -->
