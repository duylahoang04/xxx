# Verdikt S20 (soudce, 21. 12. 2026): upravit a pak testovat (jistota 75 %)
Ověřeno: NQ OOS 1,33 / zamčený rok 1,19; ES IS −1,10 / OOS 0,76; zlato −0,02 (p 0,52); mechanismus na NQ nepotvrzen (pozdě 3,6 vs ráno 3,8 bp);
17–36 % minut NKD v Tokiu bez obchodu.
## Povinné úpravy (žádný nový laditelný parametr)
1. k1: Sharpe celku ≥ 0,3 a obě poloviny > 0.
2. Likvidita: σ a VWAP jen z minut s obchodem; rozhodnutí jen v minutě s obchodem, jinak pozice zůstává; ffill jen pro ocenění.
   Výsledek po rocích a po třetinách objemu.
3. k3: korelace s NQ < 0,2 pro stejný den i NQ t−1 a t+1.
4. Citlivost seance do 15:30 povinně, N = 126; pokles Sharpe > 0,3 → „křehké“, nanejvýš KANDIDÁT.
5. Bez známé protistrany a bez DSR ≥ 0,95 (N 126) je S20 i po k1–5 jen KANDIDÁT. Holdout se otevře podle k1–5; náklady uvést i v bp po polovinách.
## Zdroj peněz
Chybí: typ „chyba lidí“ (ODHAD), protistrana neznámá, na NQ mechanismus nepotvrzen. Test přípustný jen díky 0 parametrům a čistým datům.

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/S20|S20]]
- **Témata:** [[Mapa/Pojmy/Nasdaq|Nasdaq]] · [[Mapa/Pojmy/Holdout|Holdout]]
- **Stejný soud:** [[runs/S20-soud/1-obhajce|S20-soud: 1-obhajce]] · [[runs/S20-soud/1-zalobce|S20-soud: 1-zalobce]] · [[runs/S20-soud/podklady|S20-soud: podklady]]
- **Zmiňuje ji:** [[docs/strategie-s20-prereg|S20 předregistrace: S14f na Nikkei 225 (NKD) v tokijských hodinách…]]
<!-- /souvisi -->
