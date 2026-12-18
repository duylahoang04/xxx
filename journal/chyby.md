# Deník chyb

Každá chyba: datum, co se stalo, proč, co jsme změnili, jak jsme to ověřili.

## 18. 12. 2026 – S12: MAE z nesourodých cen
- Co: v prvním běhu S12 se denní propad (MAE) počítal z upravených high/low a neupravené close → falešně obří propady, FTMO MC 0 % i pro nulovou výhodu.
- Proč: S9 data mají o/h/l/c zpětně upravené a c_raw surové; smíchal jsem je.
- Změna: MAE z upravené close (`c`), ceny pro náklady z `c_raw`. Zjištěno kontrolou „nulová výhoda musí mít nenulovou šanci“. Kritéria ani parametry se neměnily.
