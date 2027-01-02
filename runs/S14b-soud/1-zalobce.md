# Žalobce – 1. kolo, S14b

**Největší riziko:** NQ OOS jsme už viděli (Sharpe 1,21, `docs/test-s14.md`), takže S14b je ladění po pohledu na výsledky a „nezávislé“ ES to nespraví.

**Útoky a úpravy**
- **ES není nezávislé.** Korelace NQ/ES ODHAD ~0,9. Studie pokrývají 2007–2020, tedy celé IS i OOS 2019–2020 (`test-s14.md`: „překrývá“).
  → Uvést korelaci. Kritéria 1–2 hlásit zvlášť pro 06/2024+.
- **Kritéria 2 a 7 si odporují.** Laťka náhody při N=107 je Sharpe 0,99. DSR ≥ 0,95 chce Sharpe ≈ 1,6 (ODHAD), ne 1,0. ES má tick v bp ~4× dražší (ODHAD).
  → Předem napsat ekvivalentní Sharpe. DSR pro N=112 i 150. Rozptyl SR z reálných pokusů, ne ODHAD 1/T (`dsr()`).
- **Zdroj peněz je tvrzení, ne test.** Baltussen předpovídá poslední půlhodinu, my obchodujeme 10:00–16:00. Efekt je jen při záporné gamě (β 6,63 vs 0,82, t 1,03; karta), gamma data nemáme.
  Druhá strana: dealeři v záporné gamě a ETF s pákou. Rebalancují podle pravidla a platí dopad na trh, proto nemůžou přestat. Proti: 0DTE a kapitál po zveřejnění.
  → Testy mechanismu: P&L podle času vstupu, podle |r_ROD|, long vs short, dny opexu. Bez předpovězeného vzoru NEPROŠLA.
- **Falešný úspěch z trendu.** Win 40,5 %, zisk z pár dnů, NQ 2019–25 rostl.
  → Sharpe > 0 bez 10 nejlepších dní. Srovnání s intradenním long-only.
- **Slabá kritéria.** Půlky jen „>0“ (1. půlka t 1,6), zpoždění „>0“, permutace testuje jen směr, holdout „>0“ za 12 měsíců je mince.
  → Půlky ≥ 0,5, zpoždění ≥ 50 % Sharpe, blokový bootstrap t, holdout ≥ 0,5.
- **Velikost pro FTMO.** k z IS nezaručí OOS volatilitu (S14: 0,23 % místo 0,5 %). MC bere OOS Sharpe jako pravdu.
  → Pásmo OOS vol 0,3–0,5 % předem. MC i se Sharpe na polovinu, práh ≥ 30 %. Pravidla „od 17. 12. 2026“ s URL a datem ověření. „Velikost bodu 3“ definovat, spread CFD.
- **Data ES.** `.v.0` bez úpravy zkreslí σ_d a včerejší close; sloupec `kontrakt` chybí.
  → Definovat úpravu a rolování. Holdout je v souboru, filtr jen v kódu → samostatný soubor.

**Uznávám:** zjevný look-ahead v kódu jsem nenašel. Audit a holdout jsou správně.

**Přesvědčí mě:** ES samo Sharpe ≥ 0,7 a vzor P&L podle mechanismu.

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/S14b|S14b]]
- **Témata:** [[Mapa/Pojmy/SP500|SP500]] · [[Mapa/Pojmy/Holdout|Holdout]] · [[Mapa/Pojmy/Deflated Sharpe|Deflated Sharpe]]
- **Stejný soud:** [[runs/S14b-soud/1-obhajce|S14b-soud: 1-obhajce]] · [[runs/S14b-soud/verdikt|S14b-soud: verdikt]]
- **Zmiňuje:** [[docs/test-s14|Test S14: intradenní momentum „pásmo šumu“ na NQ – NEPROŠLA (6 z…]]
<!-- /souvisi -->
