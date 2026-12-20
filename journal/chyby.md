# Deník chyb

Každá chyba: datum, co se stalo, proč, co jsme změnili, jak jsme to ověřili.

## 18. 12. 2026 – S12: MAE z nesourodých cen
- Co: v prvním běhu S12 se denní propad (MAE) počítal z upravených high/low a neupravené close → falešně obří propady, FTMO MC 0 % i pro nulovou výhodu.
- Proč: S9 data mají o/h/l/c zpětně upravené a c_raw surové; smíchal jsem je.
- Změna: MAE z upravené close (`c`), ceny pro náklady z `c_raw`. Zjištěno kontrolou „nulová výhoda musí mít nenulovou šanci“. Kritéria ani parametry se neměnily.

## 20. 12. 2026 – S14 (noise-area momentum NQ): kritérium FTMO špatně nastavené velikostí
- Co: v předregistraci jsem pro FTMO zvolil cíl 0,5 % denní vol; kvůli neaktivním dnům a stropu páky vyšlo jen 0,23 % denně (~4 %/rok),
  takže 6měsíční challenge nemohla projít ani se silnou výhodou (0 % vs 0 %).
- Proč: velikost se nezkontrolovala proti cíli 10 % + 6 % před zamčením.
- Změna: v předregistraci vždy spočítat, jakou roční vol/výnos velikost dá, a ověřit, že cíl challenge je v okně dosažitelný.

## 20. 12. 2026 – Instagram @danielbuilds.ai: „10 of 11 profitable years“ u všech 4 strategií
- Co tvrdili: 4 strategie (IBS, TT, zlato, USD/JPY), každá 10 z 11 let ziskových, „real costs“.
- Co vyšlo u nás: IBS a TT na NQ věrohodné (hlavně beta / malý výnos), zlato PF 1,00 a USD/JPY 1,08 (4/10 a 6/10 let).
- Poučení: stejné „10 z 11“ u všech strategií = známka výběru nejlepších výsledků. Ověřit vždy na vlastních datech s předregistrací.
