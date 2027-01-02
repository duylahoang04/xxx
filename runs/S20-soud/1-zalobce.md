# Žalobce S20, 1. kolo
Největší riziko: třetí přenos S14 na jiný trh (po ES a zlatě) na tenkých datech s drahou fixní cenou; kritéria slabá (Sharpe > 0, p < 0,10), DSR jen informace.

Útoky: ES IS −1,10 / OOS 0,76, zlato −0,02 (nízký prior). Doplňování prázdných minut snižuje σ a zvyšuje páku (17–36 % minut prázdných).
Fixní náklad v bodech při růstu ceny ×3–4 zkresluje poloviny. Volba seance 9:00–15:00 je rozvětvení (od 11/2024 do 15:30). Zdroj peněz bez
odpovědi. Korelace < 0,2 projde mechanicky. DSR není podmínkou (NQ 0,82).

Uznávám: 0 nových parametrů, čistá data ve strážci, holdout odložený, kontrola dat poctivá, předpověď slabá.

Povinné úpravy:
1. Likvidita: σ a VWAP jen z minut s obchodem; vstup jen když v minutě rozhodnutí byl obchod; dny < 150 obchodovaných minut vyřadit; výsledek po rocích a podle objemu.
2. Náklad max(1,5 ticku, 2,5 bp) na stranu; k2 = Sharpe > 0 při 3 tickech na stranu.
3. Citlivost seance do 15:30 povinně; pokles Sharpe max 0,3, jinak „křehké“; N +1.
4. Bez konkrétní protistrany nebo DSR ≥ 0,95 (N 126) nanejvýš KANDIDÁT, holdout se neotevře.
5. Korelace Tokio t s NQ t−1 a t+1; k1 Sharpe ≥ 0,3 v obou polovinách; k5 stejná laťka.

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/S20|S20]]
- **Témata:** [[Mapa/Pojmy/Deflated Sharpe|Deflated Sharpe]] · [[Mapa/Pojmy/Holdout|Holdout]] · [[Mapa/Pojmy/Korelace|Korelace]]
- **Stejný soud:** [[runs/S20-soud/1-obhajce|S20-soud: 1-obhajce]] · [[runs/S20-soud/podklady|S20-soud: podklady]] · [[runs/S20-soud/verdikt|S20-soud: verdikt]]
<!-- /souvisi -->
