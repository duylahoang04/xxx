# Hlídač důležitých osob (23. 12. 2026)
Upozorní Duye, když Trump, Fed nebo další lidé řeknou něco, co může pohnout trhem. **Není to signál k obchodu.**

- **Koho čte:** Trump (Truth Social přes archiv trumpstruth.org), Bílý dům (nařízení), Fed (rozhodnutí a projevy, šéf je Kevin Warsh),
  Musk, Jensen Huang a Bessent (jen titulky Reuters, Bloomberg, CNBC, WSJ, AP a FT přes Google News; X zdarma číst nejde).
- **Filtr:** pevná slova (cla, Fed, válka, burza, čipy, daně). Bez AI, takže nestojí nic a nepálí tokeny.
- **Kdy běží:** `.github/workflows/hlidac.yml`, všední dny asi 13:00–22:05, kontrola každé 2 minuty. První kontrola dne dožene noc a víkend.
- **Kam píše:** komentář s @zmínkou v GitHub issue „Hlídač důležitých osob“ → e-mail z GitHubu.
- **Zapnutí:** sloučením PR. **Vypnutí:** proměnná `HLIDAC_VYPNUTO = 1`. Ručně: `python3 scripts/hlidac_osob.py 24`.
- **Slabiny:** GitHub nezaručuje čas startu a u veřejných repozitářů plán po 60 dnech bez aktivity vypne; zpoždění archivu Trumpa nevíme;
  podmínky GitHub Actions počítají s prací na projektu, ne s obecným serverem, proto běží jen v obchodní době; filtr nerozumí smyslu (mine zprávu bez klíčových slov).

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
