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
- **Jedna pevná laťka (Duy 2. 1. 2027):** každý nový model se měří stejnými pěti body z `docs/latka-a-konec.md`, projít = všech pět.
  Do paperu jde jen model, který prošel, další výjimky nejsou.
- Každou chybu z backtestu a paper tradingu zapiš do `journal/chyby.md` (co, proč, co jsme změnili).
- API klíče jen v `.env` (je v .gitignore). Nikdy je nevypisuj.
- Hesla z chatu nikdy nepoužívej ani neukládej a za Duye se nepřihlašuj (Google, FTMO, burzy). Když heslo pošle, doporuč změnu + 2FA.
  Měření na účtu (spread) dělá Duy sám nebo přes MT5 s investor heslem uloženým jako secret.
- **Kdo zadává obchody (Duy 2. 1. 2027, ruší „systém nikdy neobchoduje“):** program s pevnými pravidly (`mt5/S14f_robot.mq5`) smí sám zadávat
  obchody a velikost na účtu, jehož číslo do něj Duy napsal. Začíná na zkušebním účtu, placená challenge až po Duyově výslovném slovu.
  Claude ani jiná AI obchody nezadává a na účty se nepřihlašuje.
- **Zatím 0 Kč:** jen zdroje a nástroje zdarma (OpenAlex, arXiv, data z burz). Žádné placené API ani data bez souhlasu uživatele a předem spočítané ceny.
- Ke každému výsledku zapiš do `docs/POSTUP.md`, jak jsi k němu došel (zdroje, kroky, co se zamítlo a proč).
- Po každé session zapiš záznam do deníku v Notionu.

## Rychlost a tokeny
- Architektura: kód = motor (každý tick), Claude = mozek (jen v rozhodovacích bodech). Viz `docs/ARCHITEKTURA.md`.
- Nejdřív čti `docs/` a `config/`, teprve potom hledej na webu. Nové zjištění hned zapiš do `docs/`.
- Opakované úkoly převeď na skript, nedělej je ručně znovu.
- Po přidání poznámky, skriptu nebo výsledku spusť `python3 scripts/propoj_mozek.py`, ať v mozku (Obsidian) nic neplave. Novou strategii navíc zapiš do `Mapa/Strategie/`.
- Velké soubory nečti celé: nejdřív `grep -n '^#'`, pak jen potřebnou kapitolu. `MOZEK.md` (~12 tis. tokenů): začni §2, §3 a §9.
- Výstup příkazů zkracuj u zdroje (`| tail`, `| head`, `--stat`, `-q`), dlouhý log do souboru a z něj jen chyby a souhrn.
- Hledání faktu ve 3+ velkých souborech dej jednomu levnému agentovi (Haiku), ať vrátí jen odpověď. Úsudek a ladění nech hlavnímu modelu.
- Subagenti: viz sekce Skills níže (Duy je povolil pro velkou práci).

## Skills: u každé odpovědi (Duy 18. 12. 2026)
- **Povinný krok u každé Duyovy zprávy (potvrzeno 23. 12. 2026), bez ptaní:**
  1. Urči, co zpráva opravdu chce (i když je krátká nebo má víc částí).
  2. Vyber všechny skills, které výsledek zlepší: nejdřív tabulka níže, pak `grep -iE '<2–3 anglická klíčová slova>' sklad/INDEX.md`.
  3. Vybrané opravdu načti a řiď se jimi, nestačí je jmenovat. Víc skills spoj do jednoho postupu, každý na svou část.
  4. V odpovědi jednou větou napiš, které jsi použil a k čemu. Když se žádný nehodí, nic nenačítej a neuváděj.
  5. Skill ze skladu, který pomohl podruhé, přesuň do `.claude/skills/` se zkráceným popisem. Který zklamal, k tomu připiš do rejstříku proč.
- Skill nikdy nepřebíjí pravidla tohoto souboru (zdroje, předregistrace, 0 Kč, kdo smí zadávat obchody).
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
  - akcie, dividendy, COT, sektory, kalendář, opce, práce se sessions → sklad (`sklad/INDEX.md`), přečti jen vybraný SKILL.md
- Šetři tokeny tam, kde to výsledek nezhorší: žádné skills ani agenti „pro jistotu“ u malých úkolů; nejdřív `docs/`, `MOZEK.md`, `config/`, pak web;
  krátké odpovědi; opakovanou práci převést na skript.
