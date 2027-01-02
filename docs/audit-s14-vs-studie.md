# Audit S14: používáme VWAP a ostatní nástroje přesně podle studie? (21. 12. 2026)

**Zadání (Duy 21. 12. 10:04):** data nekupovat, zkontrolovat poslední výsledky S14 a ověřit, že VWAP a další nástroje používáme jako studie.
**Zdroj:** Zarattini, Aziz, Barbon (2024), *Beat the Market*, SFI RP 24-97, plný text zdarma z repozitáře Univ. St. Gallen
(https://www.alexandria.unisg.ch/handle/20.500.14171/122124), čteno str. 6–14 (pravidla, stopy, velikost, náklady).
Prereg S14 měl vzorec hranice a velikost jen ze sekundárních zdrojů (ODHAD) → teď ověřeno z PDF.
Kód: `scripts/test_s14_noise_area.py` (S14b–S14e i paper trading z něj přebírají logiku). Diagnostika: `scripts/audit_s14_vs_studie.py`.

## Pravidlo po pravidle

| Prvek | Studie (strana) | Náš kód | Stav |
|---|---|---|---|
| σ pásma | průměr \|Close_HH:MM / Open_9:30 − 1\| za 14 předchozích dnů, pro každý čas dne (s. 6) | `rel[i-14:i].mean(0)` | ✅ |
| Hranice | UB = max(Open, Close_t−1 16:00)·(1+σ), LB = min(...)·(1−σ) (s. 7) | stejně | ✅ (dřív ODHAD, teď z PDF) |
| Časy rozhodnutí | jen HH:00 a HH:30 (s. 9) | 10:00–15:30 po 30 min | ✅ |
| Stop jen v kontrolách | „stop lze spustit jen v půlhodinových intervalech“ (s. 9) | ano | ✅ |
| VWAP stop | long: max(UB, VWAP), short: min(LB, VWAP) (s. 13) | stejně | ✅ |
| VWAP výpočet | jen z obchodních hodin (pozn. 2, s. 13) | od 9:30, typická cena (H+L+C)/3 × objem | ✅ (close místo HLC/3: Sharpe beze změny) |
| Výstup | close 16:00 (s. 9) | close baru 15:59 = 16:00 | ✅ |
| Velikost | min(4, 2 % / σ), σ = sm. odchylka 14 denních výnosů, dělitel 13 (s. 14) | `min(4, 0.02/sd)`, ddof=1 | ✅ |
| Cena plnění | studie neříká jinak než cenu v čase rozhodnutí | open další minuty | ✅ přísnější |
| Náklady | 0,0035 + 0,001 USD/akcie SPY (s. 11) | 1,5 ticku/stranu NQ + zátěž 2× a CFD | ✅ jiný trh, přísné zátěže |
| **Vstup vs. stop** | vstup nad pásmem; pozice se zavře, jakmile cena „protne pásmo **nebo VWAP**“ (s. 13) | vstup jen nad UB, i když je cena **pod VWAP** (tedy už pod vlastním stopem) | ❌ |
| **Výstup + znovuvstup** | – | v jedné kontrole může long skončit (pod VWAP) a hned znovu vzniknout (nad UB) za stejnou cenu, jen se 2× platí náklady | ❌ (a v rozporu s naší prereg: „nový vstup v **dalším** rozhodnutí“) |

Rozdíl NQ místo SPY je záměrný (studie testuje SPY), ne chyba.

## Dopad chyby (NQ 2010-06..2025-11, holdout zamčený)

Ze 3 473 vstupů bylo 438 (13 %) pod VWAP (long) / nad VWAP (short) a 384 (11 %) byl okamžitý znovuvstup.
Oprava = **cílová pozice** v každé kontrole: long jen když cena > max(UB, VWAP), short jen když cena < min(LB, VWAP), jinak bez pozice; když se cíl nemění, nic se neobchoduje.

| Varianta | IS Sharpe | OOS hrubý | OOS čistý | t | obchodů OOS | bp/obchod čistě |
|---|---|---|---|---|---|---|
| Původní S14 (reprodukce) | 0,24 | 1,39 | 1,21 | 3,10 | 1 555 | 4,44 |
| Opravená (podle studie) | 0,46 | 1,49 | 1,33 | 3,41 | 1 418 | 5,27 |
| Opravená, VWAP z close | 0,45 | 1,49 | 1,32 | 3,40 | 1 419 | 5,24 |

Zlepšení je na IS i OOS (není to vybrání podle OOS) a nepřidává žádný parametr. Přesto je to **nový pokus** (N 120 → 121)
a výklad „vstup jen nad VWAP“ je náš výklad textu studie (ODHAD: studie výslovně nepíše pravidlo pro vstup pod VWAP;
vstoupit pod vlastním stopem je ale vnitřně rozporné). Plná kritéria (DSR, FTMO MC, zátěže) jsem na opravené verzi zatím **nespustil**.

## Co dál (doporučení)
1. Opravit logiku vstupu ve společné funkci (`den_obchody`) a v paper tradingu; S14b–e dědí stejnou chybu.
2. Opravenou S14 pustit plně podle původních 8 kritérií (bez ladění) a přepočítat N = 121. Dokud neproběhne, platí staré výsledky.
3. Data nekupovat (Duy).

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/S14|S14]] · [[Mapa/Strategie/S14f|S14f]]
- **Témata:** [[Mapa/Pojmy/VWAP|VWAP]] · [[Mapa/Pojmy/Stop-loss|Stop-loss]] · [[Mapa/Pojmy/SP500|SP500]]
- **Zmiňuje ji:** [[docs/strategie-s14f-prereg|S14f předregistrace: S14 s opravenou logikou vstupu podle studie…]] · [[docs/strategie-s14g-prereg|S14g předregistrace: walk-forward S14f – přelaďování po roce jen z…]] · [[runs/S14g-soud/podklady|S14g-soud: podklady]] · [[runs/S14g-soud/verdikt|S14g-soud: verdikt]]
<!-- /souvisi -->
