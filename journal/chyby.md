# Deník chyb

Každá chyba: datum, co se stalo, proč, co jsme změnili, jak jsme to ověřili.

## 2026-12-16 – nulové náklady v cache numba (test kombinací)
- **Co:** vyhodnocení top 10 kombinací ukázalo kladný průměr výnosu u kombinace, která měla po nákladech záporný zisk.
- **Proč:** funkce `simuluj` brala náklady z globálních konstant a numba je při `cache=True` „zapekla“ do uložené verze.
  Diagnostický běh bez nákladů (BEZ_NAKLADU=1) uložil verzi s nulovými poplatky a další skript ji použil.
- **Co jsme změnili:** náklady se předávají jako argument (`NAKLADY`), cache vypnutá. Vše přepočítáno.
- **Ověření:** hlavní tabulka (medián −9,8 bps) je stejná před i po opravě; finále teď sedí s hlavní tabulkou
  (K13765 −3,6 bps i v permutaci a challenge). Kontrola challenge na syntetických datech: nulová hrana projde fází 1 v 38 %.
