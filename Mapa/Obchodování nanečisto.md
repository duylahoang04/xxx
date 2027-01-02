---
tags: [mapa]
popis: "Obsah složky paper"
stav: "4d6bf05 24. 12. 2026"
---

# Obchodování nanečisto

Modely, které teď běží nanečisto, a jejich nastavení. Složka `paper`, 14 souborů, 80 kB. Zpět na [[Mapa/Mapa složek|mapu]].

- [[paper/README|Paper trading S14 (bod 4 a 5 plánu, 21. 12. 2026)]]
- [[paper/ai_rozhodnuti.csv|ai_rozhodnuti.csv]] (1 kB)
- [[paper/ai_rozhodnuti.py|ai_rozhodnuti.py]]: Stínový zápis AI rozhodnutí před otevřením burzy (docs/ai-rozhoduje-prereg.md). Neobchoduje.
- [[paper/konfigurace.json|konfigurace.json]] (1 kB)
- [[paper/report_papir.py|report_papir.py]]: Denní report paper tradingu: obchody na svíčkách, křivka účtu a statistiky S14f, stínů S43 a Twin a jejich společného účtu (Tým). Neobchoduje, jen čte
- [[paper/report_sablona.html|report_sablona.html]] (23 kB)
- [[paper/s14_papir.py|s14_papir.py]]: Stínový paper trading S14 (pásmo šumu, NQ) – bod 4 plánu, 21. 12. 2026.
- [[paper/s30_papir.py|s30_papir.py]]: Stín S30 (NQ + DAX, rizika 2 : 1) v paperu, od 12/2026. Jen počítá, neobchoduje. Volá ho paper/s14_papir.py po svém deníku.
- [[paper/s32_papir.py|s32_papir.py]]: Stín S32 (S14f s velikostí podle síly dne a směru noci) v paperu vedle S14f. Jen počítá, neobchoduje. Volá ho paper/s14_papir.py po svém deníku.
- [[paper/s43_papir.py|s43_papir.py]]: Stín S43 (upravený model vantxr: 9:35 NY podle VWAP, jen silné dny) vedle S14f. Jen počítá, neobchoduje. Volá ho paper/s14_papir.py po svém deníku.
- [[paper/twin_ocekavani.json|twin_ocekavani.json]] (1 kB)
- [[paper/twin_papir.py|twin_papir.py]]: Stín „Twin“ (N23, TikTok @matfinaps) vedle S14f: průlom swingu + ranní momentum na NQ, dvě verze. Jen počítá, neobchoduje. Volá ho paper/s14_papir.py 
- [[paper/tym_ocekavani.json|tym_ocekavani.json]] (1 kB)
- [[paper/tym_papir.py|tym_papir.py]]: Stín „Tým“: S14f + Twin průlom (věrná kopie, bez ranní části) + S43 na jednom účtu. Jen skládá výsledky, které už zapsaly ostatní stíny. Neobchoduje.
- [[paper/ai_velky_den.csv|ai_velky_den.csv]]
