---
tags: [mapa]
popis: "Obsah složky tests"
stav: "4d6bf05 24. 12. 2026"
---

# Kontroly kódu

Automatické kontroly, že skripty počítají správně. Složka `tests`, 25 souborů, 48 kB. Zpět na [[Mapa/Mapa složek|mapu]].

- [[tests/test_ai_rozhodnuti.py|test_ai_rozhodnuti.py]] (2 kB)
- [[tests/test_challenge_2026.py|test_challenge_2026.py]]: Přehrání challenge: cíl, brzda před cílem, denní stop a pevných −10 % na umělých dnech.
- [[tests/test_denik_paperu.py|test_denik_paperu.py]] (1 kB)
- [[tests/test_hlidac_osob.py|test_hlidac_osob.py]] (1 kB)
- [[tests/test_kr1_krypto.py|test_kr1_krypto.py]]: KR1 krypto: žádný pohled do budoucnosti u všech tří noh, ruční přepočet obchodu po likvidaci, placebo 10 signálů.
- [[tests/test_papir.py|test_papir.py]]: Hlídá výpočet paperu: nezávislý přepis S14f na umělých datech, náklad 0,975 bodu/stranu a velikost režimu challenge.
- [[tests/test_prognozy_bot.py|test_prognozy_bot.py]]: Zkouška AI prognostika bez internetu a bez klíčů: falešný model, skutečná knihovna Metaculus.
- [[tests/test_report_2026.py|test_report_2026.py]]: Report 2026: denní stop, challenge a součet dnů.
- [[tests/test_report_papir.py|test_report_papir.py]]: Report paperu: časy obchodů v grafu musí dát stejný výsledek jako výpočet deníku (náhodná data).
- [[tests/test_risk_challenge.py|test_risk_challenge.py]] (1 kB)
- [[tests/test_s27_motor.py|test_s27_motor.py]]: Umělá data: motor S27 musí najít vložený obrat, nenajít nic v šumu a počítat náklady ručně ověřitelně.
- [[tests/test_s28_motor.py|test_s28_motor.py]] (1 kB)
- [[tests/test_s29_motor.py|test_s29_motor.py]]: Umělá data pro motor S29/S30: kontrola plnění, nákladů, pohledu do budoucnosti a koše.
- [[tests/test_s30_papir.py|test_s30_papir.py]]: Stín S30: součet noh, násobek a denní stop na umělých datech.
- [[tests/test_s32.py|test_s32.py]]: S32: základ = S14f, žádný pohled do budoucnosti, ruční přepočet násobku, stín v paperu.
- [[tests/test_s43_papir.py|test_s43_papir.py]]: Stín S43 v paperu: umělá data, ruční výpočet výsledku.
- [[tests/test_strazce_dat.py|test_strazce_dat.py]] (4 kB)
- [[tests/test_test_n20.py|test_test_n20.py]]: Kontrola enginu N20: pravidla plnění a to, že vstup nevidí budoucnost.
- [[tests/test_test_n21.py|test_test_n21.py]]: N21: ruční den, na kterém musí průlom, stop, cíl a konec vyjít přesně.
- [[tests/test_test_n22.py|test_test_n22.py]]: N22: umělé dny s ručně spočítaným výsledkem.
- [[tests/test_test_n23.py|test_test_n23.py]]: N23: umělé minuty s ručně spočítaným výsledkem.
- [[tests/test_test_tym.py|test_test_tym.py]] (1 kB)
- [[tests/test_twin_papir.py|test_twin_papir.py]]: Stín Twin: umělé minuty, skončená a neskončená seance.
- [[tests/test_tym_papir.py|test_tym_papir.py]]: Společný účet stínů: podíly, čekání na Twin a začátek sledování.
- [[tests/test_vd1.py|test_vd1.py]] (2 kB)
