# Deník chyb

Každá chyba: datum, co se stalo, proč, co jsme změnili, jak jsme to ověřili.

## 2026-12-16 – Test Shen 2022 na datech 2021–2026
- **Co:** hlavní strategie (večerní momentum BTC) po nákladech ztrácí −7 až −8 bps na obchod, hrubě ~0.
- **Proč:** edge ze studie (2013–2020) zmizel; slábl už v roce 2020. Nejde o chybu kódu (kontrola: 4 verze dat/pásem, regrese jako ve studii).
- **Změna:** strategie č. 1 v podobě ze studie končí. Pokračujeme dalším kandidátem.
- **Datová past:** Binance spot od 2025 ukládá čas v mikrosekundách místo milisekund → ošetřeno v `scripts/test_shen.py`.
- **Nejasnost studie:** „EST" může znamenat New York s letním časem i pevné UTC−5 → testováno obojí, započteno do počtu zkoušek.
