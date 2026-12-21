# Strážce dat (od 21. 12. 2026)

Proč: Duy chce testovat různé strategie na stejných datech opakovaně a poctivě. Data, která jsme jednou viděli, „odvidět“ nejde. Jde ale
každé nahlédnutí počítat, laťku zamknout dopředu a podle počtu pokusů ji automaticky zvedat.

`scripts/strazce_dat.py` (testy `tests/test_strazce_dat.py`, zóny `config/zony_dat.json`, registr `vysledky/registr_pokusu.jsonl`):
1. **Zámek laťky:** OOS/HOLDOUT/PAPER se otevře jen s commitnutou předregistrací beze změn; hash se zapíše. Změna předregistrace
   po otevření dat → verdikt „NEPLATNÝ DŮKAZ“.
2. **Registr pokusů:** každé otevření a každý výsledek se připíše. N = historie (123) + každá nová strategie. Nikdo ho nezapomene.
3. **Automatická laťka:** rozhoduje deflated Sharpe ≥ 0,95 s N z registru (Bailey & López de Prado 2014). Čím víc pokusů, tím
   vyšší laťka náhody.
4. **Viděná zóna** (NQ: IS, OOS i HOLDOUT jsou už viděné) může dát nanejvýš **„KANDIDÁT“**. Potvrdit jde jen na čisté zóně:
   PAPER (paper trading od 12/2026) nebo nový trh/období, které jsme nikdy neotevřeli.

Postup pro každý nový test: předregistrace → (soud) → commit → `otevri()` → test → `zapis()` → u čisté zóny `oznac_videno()`.
Přehled: `python3 scripts/strazce_dat.py stav`.
