# Předregistrace SV1: strategie z videí, která poslal Duy 22. 12. 2026 (zámek před výpočtem na testovacích letech)

Zdroje: [8 Quant Trading Strategies](https://youtu.be/rlSkRMmycWo) (Quantified Strategies; video z cloudu nejde přehrát, pravidla čtena z textové verze téhož
článku, stav 1. 6. 2023, [Elite Trader](https://elitetrader.com/et/threads/374664/)) a [$150M Scalping Strategy](https://youtu.be/hxr27ckfOqA)
(Robert Rother; pravidla z našeho výtahu sesterského videa XWJlBBikUc0 a z kurzu na [Bookmap](https://bookmap.com/learning-center/vwap-avwap-mastery/vwap-avwap-mastery-with-robert-rother/the-black-hole-strategy-when-markets-return-to-avwap)).

## Zdroj peněz
- **Část A/B (nákup propadu amerických indexů, držení 1–5 dní):** odměna za riziko. Protistrana = kdo musí po poklesu snížit riziko (fondy s cílovou volatilitou, marže),
  platí za okamžitou likviditu. Přestat nemůže, protože má limity. Slabina: je to z velké části obyčejná sázka na růst akcií. Tu na účtu jinak nemáme, takže nevadí sama o sobě,
  ale v medvědím trhu bolí. Druhé vlákno zjistilo, že nákup po slabém zavření funguje jen v USA, ne ve světě → riziko náhody.
- **Část C (odraz od VWAP):** tvrzení „algoritmy považují VWAP za férovou cenu“. Protistrana nejasná → nejspíš nula. Test je ověření tvrzení, ne hledání kandidáta.

## A) Jednotlivá pravidla, přesně podle článku
Data: Yahoo denní ^GSPC, ^NDX, ^DJI, ^RUT (bez dividend). Vstup a výstup na zavření dne signálu.
- A1 Russell: koupit na zavření prvního obchodního dne po 23. 6., prodat na zavření prvního obchodního dne v červenci (^RUT).
- A2 Rubber Band: pásmo = max(High, 5 dní) − 2,5 × průměr(High−Low, 5 dní); zavření pod pásmem → koupit; prodat, když zavření > včerejší High.
- A3 MFI: MFI(2) < 10 → koupit; prodat, když zavření > včerejší High, nejpozději za 10 dní.
- A5 týdenní RSI(2) < 15 v pátek → koupit; prodat, když týdenní RSI(2) > 20 (v článku XLP, FTMO ho nemá, proto indexy).
- Netestuje se: rotace akcie/zlato/dluhopisy (FTMO nemá dluhopisy), přelom měsíce (už zamítnut), dvě placené bez pravidel.

## B) Kombinace
Signály A2, A3, A5 a IBS < 0,2 (IBS = (C−L)/(H−L); vstup na zavření, výstup zavření > včerejší High, max. 10 dní).
Váha indexu = počet aktivních signálů / 4, průměr přes 4 indexy, vážené 1/σ60 na denní vol 1 % při plné pozici. Varianty: každý signál sám a všechny dohromady, každé bez filtru
a s filtrem „zavření > průměr 200 dní“ = **10 variant**. **Vybírá se jen na letech 1993–2009** (nejvyšší čistý Sharpe). Potom jeden test na 2010–11/2026.

Náklady: dnešní FTMO v bp: spread a skluz tam i zpět US500 1,4, US100 1,1, US30 1,0, US2000 4,5 (naměřeno 22. 12. na ftmo.com/en/symbols + 0,5 bp skluz ODHAD),
swap long za každou kalendářní noc 2,47 / 2,57 / 2,53 / 1,92 bp. Pro minulost přísné (sazby byly nižší).

**Kandidát jen při splnění všech:** (1) 2010–11/2026 čistý Sharpe s t ≥ 2; (2) 2019–11/2026 kladný; (3) po zveřejnění 6/2023–11/2026 kladný; (4) kladný součet ve dnech, kdy S14f ztrácí;
(5) S14f + B se stejným rizikem má vyšší Sharpe než S14f a blokový bootstrap p < 0,10; (6) kladný při 2× spreadu a skluzu, při vstupu až na dalším otevření a bez 10 nejlepších dnů;
(7) šance projít FTMO do 12 měsíců aspoň o 3 p. b. vyšší než S14f sama. Kontrola navíc: alfa proti S&P 500 (jen se hlásí). Strop verdiktu = KANDIDÁT.

## C) Rother: odraz od VWAP na ES
ES 1m 6/2010–11/2026, jen 9:30–15:45 ET. Tři VWAP: den (od 18:00 ET), Londýn (od 3:00 ET), USA (od 9:30 ET). Když je cena aspoň 20 ticků od VWAP a vrátí se k němu, limitní příkaz na VWAP
(přišla shora → long, zdola → short). Stop 10 ticků, cíl 10 nebo 15 ticků. Jen první dotyk dne na každém VWAP. 3 × 2 = **6 variant**, žádná se nevybírá.
Minuta, ve které padne stop i cíl: hlásí se pesimisticky i optimisticky. Vstupní minuta: cíl v ní se nepočítá, stop ano (pesimisticky).
Náklady: futures 1,3 ticku tam i zpět, FTMO US500 0,6 b = 2,4 ticku. Potvrzeno, jen když je úspěšnost nad bodem nuly v pesimistickém čtení (t ≥ 2) i po roce 2019. Jeho tvrzení: 75–80 % výher.

Počet pokusů: +4 (A) +10 (B) +6 (C) = 20. Registr zapíše vlákno QUANT RESEARCHER / tento test přes strážce.
