# Pravidla pro Claude v tomto repozitáři

- S uživatelem mluv česky, jednoduše. Uživatel neprogramuje: kód píšeš a spouštíš ty.
- **Nevymýšlej si.** Každé obchodní pravidlo musí mít zdroj (studie, kniha, dokumentace
  burzy, oficiální pravidla prop firmy) s odkazem. Co je odhad, označ slovem ODHAD.
- **Zdroj peněz (Duy 20. 12. 2026):** před každou předregistrací a v soudu odpověz: *kdo je na druhé straně obchodu, proč prodělává
  a proč nemůže přestat?* Typ výhody: odměna za riziko / chyba lidí / nucený účastník. Bez odpovědi netestovat; „chyba lidí“ = počítat
  se slábnutím po zveřejnění (McLean & Pontiff 2016: −58 % po publikaci).
- **Jednoduchost (Duy 20. 12. 2026):** preferuj strategie s málo volnými parametry (ideálně ≤ 3–4). Každý parametr a každá varianta
  navíc je pokus do N a zvedá laťku deflated Sharpe (DeMiguel a kol. 2009: 1/N poráží optimalizace mimo vzorek; Bailey a kol. 2016).
  Složitost jen tehdy, když zlepší výsledek mimo vzorek po nákladech.
- Pravidla prop firem jen z oficiálních stránek firmy (FAQ, podmínky), s datem ověření.
- Backtest vždy s přesnými poplatky burzy/prop firmy, slippage, pravidly prop firmy a
  testem na datech, na kterých se strategie neladila.
- Každou chybu z backtestu a paper tradingu zapiš do `journal/chyby.md` (co, proč, co jsme změnili).
- API klíče jen v `.env` (je v .gitignore). Nikdy je nevypisuj.
- Hesla z chatu nikdy nepoužívej ani neukládej a za Duye se nepřihlašuj (Google, FTMO, burzy). Když heslo pošle, doporuč změnu + 2FA.
  Měření na účtu (spread) dělá Duy sám nebo přes MT5 s investor heslem uloženým jako secret.
- **Zatím 0 Kč:** jen zdroje a nástroje zdarma (OpenAlex, arXiv, data z burz). Žádné placené API ani data bez souhlasu uživatele a předem spočítané ceny.
- Ke každému výsledku zapiš do `docs/POSTUP.md`, jak jsi k němu došel (zdroje, kroky, co se zamítlo a proč).
- Po každé session zapiš záznam do deníku v Notionu.

## Rychlost a tokeny
- Architektura: kód = motor (každý tick), Claude = mozek (jen v rozhodovacích bodech). Viz `docs/ARCHITEKTURA.md`.
- Nejdřív čti `docs/` a `config/`, teprve potom hledej na webu. Nové zjištění hned zapiš do `docs/`.
- Opakované úkoly převeď na skript, nedělej je ručně znovu.
- Velké soubory nečti celé: nejdřív `grep -n '^#'`, pak jen potřebnou kapitolu. `MOZEK.md` (~12 tis. tokenů): začni §2, §3 a §9.
- Výstup příkazů zkracuj u zdroje (`| tail`, `| head`, `--stat`, `-q`), dlouhý log do souboru a z něj jen chyby a souhrn.
- Hledání faktu ve 3+ velkých souborech dej jednomu levnému agentovi (Haiku), ať vrátí jen odpověď. Úsudek a ladění nech hlavnímu modelu.
- Subagenti: viz sekce Skills níže (Duy je povolil pro velkou práci).

## Skills: u každé odpovědi (Duy 18. 12. 2026)
- Před každou odpovědí vyber **všechny** skills, které se k Duyově zprávě hodí, a rovnou je použij (bez ptaní).
  Jednou větou řekni, které jsi použil. Když se žádný nehodí, nenačítej žádný naslepo.
- Využij maximum svých schopností. Když je práce velká (víc nezávislých částí, např. víc trhů, víc studií,
  víc strategií), sám spusť agenty (subagenty) paralelně, každý na jednu část, a výsledky spoj. Pro každou část
  použij obecného agenta (general-purpose). Do zadání agenta předej pravidla tohoto souboru.
- Výběr (skills v `.claude/skills/`, přehled `docs/skills-prehled.md`):
  - výsledek backtestu, Sharpe/Sortino/Calmar → `performance-metrics` + `quant-formulas-trading` (deflated Sharpe)
  - propad, délka propadu, historické VaR → `historical-risk`
  - Monte Carlo, „co nejhoršího se stane“, zátěžové scénáře → `forward-risk`
  - velikost pozice, riziko na obchod, Kelly → `bet-sizing`
  - je to náhoda? bootstrap, testy, korelace → `statistics-fundamentals`
  - volatilita, GARCH, VIX, implikovaná vol → `volatility-modeling`
  - YouTube/video → `watch`; krypto/BTC základy → `digital-assets`; emoce, chyby v deníku → `finance-psychology`
  - korelace mezi trhy → `stock-correlation`
  - psaní nebo oprava kódu → `ponytail`; backtest prošel → `residual-edge-analyzer` (alfa vs. pouhé držení trhu)
  - skryté kvůli tokenům, přečti si jejich SKILL.md až při potřebě: `options-payoff`, `yfinance-data`, `reverse-api-engineer`, `find-skills`
  - text pro lidi (shrnutí, README, zpráva) → `humanizer`
  - nic z toho nesedí (akcie, dividendy, COT, sektory, kalendář, práce se sessions) → `grep -i <téma> sklad/INDEX.md`, pak přečti jen ten jeden SKILL.md
- Šetři tokeny tam, kde to výsledek nezhorší: žádné skills ani agenti „pro jistotu“ u malých úkolů; nejdřív `docs/`, `MOZEK.md`, `config/`, pak web;
  krátké odpovědi; opakovanou práci převést na skript.
