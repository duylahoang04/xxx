# Deník chyb

Každá chyba: datum, co se stalo, proč, co jsme změnili, jak jsme to ověřili.

## 18. 12. 2026 – S12: MAE z nesourodých cen
- Co: v prvním běhu S12 se denní propad (MAE) počítal z upravených high/low a neupravené close → falešně obří propady, FTMO MC 0 % i pro nulovou výhodu.
- Proč: S9 data mají o/h/l/c zpětně upravené a c_raw surové; smíchal jsem je.
- Změna: MAE z upravené close (`c`), ceny pro náklady z `c_raw`. Zjištěno kontrolou „nulová výhoda musí mít nenulovou šanci“. Kritéria ani parametry se neměnily.

## 19. 12. 2026 – S13 v2
- Co: v1 počítala náklad jako pevných 1,6 bp; 1 tick ES byl v letech 2010–16 (cena 1100–2200) 1,1–2,3 bp na stranu. Proč: náklad v bp ze současné ceny.
  Změna: v2 počítá náklad max(podlaha, body/cena). Průměr 2,6 bp/den místo 1,6 bp.
- Co: výběrové období 2010–16 dalo hrubý Sharpe 0,93, mimo něj 0,36. Lekce: silný IS u dávno zveřejněného efektu nic neslibuje; brána K0 nestačí.
## 2026-12-18 – S10 (ORB + gap z videa QuantPad)
- Co: veřejný nález „velký gap zvyšuje úspěšnost ORB“ se na NQ zopakoval statisticky (p 0,00004), ale po nákladech ztrátový a v OOS filtr nepřidal nic (permutace p 0,53).
- Proč: video počítalo bez nákladů; statistická významnost ≠ obchodovatelná výhoda (stejné jako OFI, Cont 2011).
- Změna: u každého nápadu z videa nejdřív spočítat hrubé R vs. náklady v R, teprve pak testovat filtry.

## 2026-12-18 – S11 (momentum poslední půlhodiny, Baltussen 2021)
- Co: recenzovaný efekt (NQ t 7,97 ve studii) je na NQ 2010–2025 hrubě 0,4 bp/obchod (IS) a −0,1 bp po 6/2020; náklad 0,5–2 bp.
- Proč: studie bez nákladů, koš trhů a delší historie; efekt po zveřejnění zmizel. Bez stopu by jeden obchod vzal až 6,8 % účtu.
- Změna: u intradenních nápadů nejdřív spočítat hrubý bp/obchod na našich datech (5 s skript) a porovnat s náklady; teprve pak soud a plný test.
