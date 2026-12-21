# Verdikt soudu S14e (před testem): upravit a pak testovat, jistota 75 %

Ověřeno: denní limit v MC odpovídá FTMO (stav na začátku dne − 3 % počátečního kapitálu; docs/ftmo-pravidla-2step-swing.md:8) → žalobce nemá pravdu.
R2 přes řadu s k/2 včetně stropu 4× a stav E/vrch v MC → v pořádku. R3 ve financovaném MC by k1 splnilo automaticky → žalobce má pravdu.
Kritéria −25 % rel. při základu 3,0 % a 0 dnech pod −3 % jsou slabá → žalobce má pravdu.

## Povinné úpravy
1. Financovaný MC: k1 a k4 s r3=False; R3 hodnotit jen v challenge (P(pauza), k3); ve financovaném jen vypsat.
2. Tvrdá kontrola reprodukce: projití OOS základu 3,0 % ± 0,3 p. b. a nejhorší den −1,79 %; jinak test bez výsledku.
3. k1 a k2 stejný směr v OOS_1 i OOS_2.
4. Vypisovat i absolutní rozdíly v p. b. a počet dnů pod −3 % v historii; když má základ v OOS historii < 1 takový den → verdikt „doplnit důkaz“, ne „prošla“.
5. R1, R2, R3 každé zvlášť jen informativně; dny_R1 z nr1.
6. Do předregistrace: „test pojistky, ne výhody“.

Verdikt rozhodne jen, zda pravidla sníží porušení a ztrátu účtu bez zničení výnosu. Neříká nic o vhodnosti S14 pro FTMO (projití 3 % je pod laťkou náhody 20–30 %). Holdout zavřený.
Zdroj peněz: překryv výhodu nevytváří; protistrana jako S14 (nucení zajišťovatelé, pákové ETF; Baltussen 2021).
