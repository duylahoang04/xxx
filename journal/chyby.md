# Deník chyb

Každá chyba: datum, co se stalo, proč, co jsme změnili, jak jsme to ověřili.

## 2026-12-18 – S10 (ORB + gap z videa QuantPad)
- Co: veřejný nález „velký gap zvyšuje úspěšnost ORB“ se na NQ zopakoval statisticky (p 0,00004), ale po nákladech ztrátový a v OOS filtr nepřidal nic (permutace p 0,53).
- Proč: video počítalo bez nákladů; statistická významnost ≠ obchodovatelná výhoda (stejné jako OFI, Cont 2011).
- Změna: u každého nápadu z videa nejdřív spočítat hrubé R vs. náklady v R, teprve pak testovat filtry.
