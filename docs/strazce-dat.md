# Strážce dat (od 21. 12. 2026)

Proč: Duy chce testovat různé strategie na stejných datech opakovaně a poctivě. Data, která jsme jednou viděli, „odvidět“ nejde. Jde ale
každé nahlédnutí počítat, laťku zamknout dopředu a podle počtu pokusů ji automaticky zvedat.

`scripts/strazce_dat.py` (testy `tests/test_strazce_dat.py`, zóny `config/zony_dat.json`, registr `vysledky/registr_pokusu.jsonl`):
1. **Zámek laťky:** OOS/HOLDOUT/PAPER se otevře jen s commitnutou předregistrací beze změn; hash se zapíše. Změna předregistrace
   po otevření dat → verdikt „NEPLATNÝ DŮKAZ“.
2. **Registr pokusů:** každé otevření a každý výsledek se připíše. N = historie (128) + každý různý výsledek (i opakovaný běh téže strategie)
   + varianty prohlédnuté při návrhu (`navrh()`). N nikdy neklesne pod dřív zapsanou hodnotu.
3. **Automatická laťka:** rozhoduje deflated Sharpe ≥ 0,95 s N z registru (Bailey & López de Prado 2014). Čím víc pokusů, tím
   vyšší laťka náhody.
4. **Viděná zóna** (NQ: IS, OOS i HOLDOUT jsou už viděné) může dát nanejvýš **„KANDIDÁT“**. Potvrdit jde jen na čisté zóně:
   PAPER (paper trading od 12/2026) nebo nový trh/období, které jsme nikdy neotevřeli.

Postup pro každý nový test: předregistrace → (soud) → commit → `otevri()` → test → `zapis()` → u čisté zóny `oznac_videno()`.
Přehled: `python3 scripts/strazce_dat.py stav`.

## Oprava 22. 12. 2026: laťka nikdy neklesá
Podnět: Gençay 2026 (arXiv 2611.14539) ukázal, že spousta podobných slabých pokusů umí laťku deflated Sharpe snížit. **Upřesnění:** přesně tahle díra u nás nebyla,
protože jsme rozptyl neodhadovali z pokusů, ale brali 1/T. Skutečné díry byly jiné a jsou zavřené:
- opakovaný běh pod stejným jménem N nezvedal (S28 běžela třikrát, počítala se jednou),
- varianty prohlédnuté na IS se nepočítaly automaticky,
- `n_historie` šlo snížit a delší vzorek laťku srážel.
Teď: rozptyl = max(1/T, 0,12 ročně) podle článku, laťka na stejném trhu a zóně je nejméně tak vysoká jako kdykoli dřív, N jen roste. Dřívější verdikty se nemění, nic předtím neprošlo.

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/Paper trading|Paper trading]] · [[Mapa/Pojmy/Deflated Sharpe|Deflated Sharpe]] · [[Mapa/Pojmy/Holdout|Holdout]]
- **Zmiňuje ji:** [[runs/KRONOS-soud/1-obhajce|KRONOS-soud: 1-obhajce]] · [[runs/KRONOS-soud/podklady|KRONOS-soud: podklady]] · [[runs/S20-soud/podklady|S20-soud: podklady]] · [[runs/S21-soud/podklady|S21-soud: podklady]] · [[runs/S27-soud/podklady|S27-soud: podklady]]
<!-- /souvisi -->
