# Pravidla pro Claude v tomto repozitáři

- S uživatelem mluv česky, jednoduše. Uživatel neprogramuje: kód píšeš a spouštíš ty.
- **Nevymýšlej si.** Každé obchodní pravidlo musí mít zdroj (studie, kniha, dokumentace
  burzy, oficiální pravidla prop firmy) s odkazem. Co je odhad, označ slovem ODHAD.
- Pravidla prop firem jen z oficiálních stránek firmy (FAQ, podmínky), s datem ověření.
- Backtest vždy s přesnými poplatky burzy/prop firmy, slippage, pravidly prop firmy a
  testem na datech, na kterých se strategie neladila.
- Každou chybu z backtestu a paper tradingu zapiš do `journal/chyby.md` (co, proč, co jsme změnili).
- API klíče jen v `.env` (je v .gitignore). Nikdy je nevypisuj.
- **Zatím 0 Kč:** jen zdroje a nástroje zdarma (OpenAlex, arXiv, data z burz). Žádné placené API ani data bez souhlasu uživatele a předem spočítané ceny.
- Ke každému výsledku zapiš do `docs/POSTUP.md`, jak jsi k němu došel (zdroje, kroky, co se zamítlo a proč).
- Po každé session zapiš záznam do deníku v Notionu.

## Rychlost a tokeny
- Architektura: kód = motor (každý tick), Claude = mozek (jen v rozhodovacích bodech). Viz `docs/ARCHITEKTURA.md`.
- Nejdřív čti `docs/` a `config/`, teprve potom hledej na webu. Nové zjištění hned zapiš do `docs/`.
- Opakované úkoly převeď na skript, nedělej je ručně znovu.
- Žádní subagenti ani hromadný průzkum bez důvodu.
