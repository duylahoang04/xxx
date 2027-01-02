# Žalobce S14e, kolo 1
Největší riziko: základ už je bezpečný (nejhorší den −1,79 %, max DD 6,3 %, FTMO 3,0 %) → kritéria −25 % rel. v šumu; R3 jen snižuje projití.
Díry: (1) R1 z nejhoršího bodu obchodu – součet nejhorších bodů různých obchodů je pesimistický (test_s14c.py:130), gap/skluz;
(2) R2 jako r×0,5 lineární, bloky 20 dnů lámou dráhu propadu; (3) R3 ve financovaném účtu „do konce okna nic“ → k1 triviálně splněno, k4 padá; okno R3 v historii nedefinované;
(4) MC měří denní limit od aktuální E, ne od začátku dne; nový kód bez nezávislé reprodukce; (5) k3 ±1 p. b. uvnitř MC chyby, chybí interval; hodnoty „sladěné s rešerší“ nejsou nezávislé.
Zdroj peněz: jen odkaz; pojmenovat jako test pojistky, ne výhody.
Povinné úpravy: (1) přesné definice R1–R3 + druhá implementace na 30 dnech; (2) R2/R3 na historické řadě, delší bloky; (3) denní limit od začátku dne, stres skluzu, kritéria v absolutních p. b. s intervalem; (4) R3 ve financovaném účtu s návratem po N dnech; (5) nulová kontrola (strategie bez výhody).

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/S14e|S14e]]
- **Témata:** [[Mapa/Pojmy/Náklady a skluz|Náklady a skluz]]
- **Stejný soud:** [[runs/S14e-soud/1-obhajce|S14e-soud: 1-obhajce]] · [[runs/S14e-soud/audit-po-testu|S14e-soud: audit-po-testu]] · [[runs/S14e-soud/podklady|S14e-soud: podklady]] · [[runs/S14e-soud/verdikt|S14e-soud: verdikt]]
<!-- /souvisi -->
