---
kapitola: 12
tema: Architektura nízkolatenčních obchodních systémů (paměť, lock-free, síť, jádro OS, jazyk)
cyklus: 2
datum: 2026-12-17
overeno: cyklus 4 (2026-12-17)
navazuje_na: 08 latence a HFT, 07 fronty a priorita
---

# 12 Architektura nízkolatenčních obchodních systémů

> **Cyklus 4 (2026-12-17), rozsah ověření:** z relace šel stáhnout jen arXiv. Všechny zdroje této kapitoly (LMAX, LWN/Drepper, Chips and Cheese, Cook, Real World OCaml, Jane Street, Nasdaq ITCH, Solarflare, Cloudflare) leží mimo povolené domény, takže **čísla latencí, tabulky a citace z nich se v cyklu 4 nepodařilo ověřit proti originálu** a zůstávají na úrovni výtahu. Ověřena byla jen aritmetika a identity (vlastním výpočtem), viz značky níže. K latencím jsem na arXiv primární zdroj nehledal, protože nejde o akademická měření.

Poznámka k poctivosti: kapitola je o architektuře, ne o matematice. Místo odvozování rovnic uvádí **měřená čísla se zdrojem,
datem a hardwarem** a mechanismy. Co jsem skutečně četl, je označeno; co znám jen z paměti, nese
**[Z PAMĚTI – ověřit]**. Čtení stránek šlo přes nástroj WebFetch, který vrací výtah (ne doslovný text celé stránky);
„doslovně“ proto níže znamená „číslo/citace byla ve výtahu uvedena výslovně“. Jane Street ani Citadel nezveřejňují
své interní latence ani architekturu; veřejné jsou jen blogy, přednášky a obecné technické zdroje níže. **Nic z toho
není popis jejich produkčních systémů**, jen to, co o svých nástrojích říkají veřejně.

## 0. Jaký problém řešíme
Systém, který reaguje na tržní událost (tick) odesláním příkazu (trade), má latenci
$$T_{t2t} = T_{\text{propagace}} + T_{\text{serializace}} + T_{\text{zpracování}} + T_{\text{fronty}}$$
(tvar rozkladu je obecný inženýrský; složky přiřazuji sám).
- **Propagace:** čas šíření signálem. Cook (CppCon 2017, sl. 13) uvádí řádově „1 stopa na 1 ns“ (světlo ve vakuu). Ve vláknu
  je signál pomalejší [OVĚŘENO cyklus 4: vlastní výpočet $n_g/c$ s grupovým indexem lomu ≈ 1,468, tj. ≈ 4,9 ns/m; samotný index lomu je z paměti, bez zdroje]; Cookova „1 stopa na 1 ns“ je v souladu: $c=0{,}984$ ft/ns. Proto kolokace.
- **Serializace:** čas vložení bitů na drát $= \text{bity}/\text{rychlost linky}$. Příklad z přečtených čísel: ITCH zpráva Add Order má
  36 B (Nasdaq spec 5.0) = 288 bitů, na lince 10 Gb/s ≈ 28,8 ns (jen payload; hlavičky Ethernet/IP/UDP/MoldUDP64
  nejsou ve čteném výtahu, počítáno bez nich → ODHAD).
- **Zpracování:** paměť, jádro OS, kód aplikace. To je předmět většiny kapitoly.
- **Fronty:** čekání, když příchozí tok překročí propustnost. **Littleův zákon** [OVĚŘENO cyklus 4: vlastní odvození, plocha pod křivkou počtu položek $N(t)$ = součet dob pobytu, tedy $L=\lambda W$; původní Littleův článek není na arXiv]:
  $L=\lambda W$ (průměrný počet položek v systému = intenzita příchodů × průměrná doba v systému). Důsledek: při
  mikroburstu (λ krátce vysoké) roste $L$ i $W$; proto se řeší i propustnost, ne jen latence jedné zprávy.
- **Amdahlův zákon** [OVĚŘENO cyklus 4: vlastní odvození $T(n)=T[(1-p)+p/n]$, $S=T/T(n)$]: zrychlení $S=1/\big((1-p)+p/n\big)$; sériová část (např. sekvenční zpracování
  jedné knihy příkazů) omezuje přínos paralelizace. Proto se v HFT jedna kniha zpracovává jedním vláknem a paralelizuje
  se po instrumentech (viz 8).

Kontext: **ve skutečném HFT rozhoduje chvost latence (p99, p99.99), ne průměr**, protože ztráta priority ve frontě nebo
zastaralá kotace stojí víc než průměrná rychlost (kap. 07, 08).

---

## 1. Hierarchie paměti a latence
**Problém:** procesor je o řády rychlejší než DRAM; výkon je dán tím, kolik přístupů padne do cache.

### 1.1 Čísla a jejich zdroje
| Úroveň | Hodnota | Zdroj, hardware, datum |
|---|---|---|
| Registr | ≤ 1 cyklus | Drepper, „What every programmer should know about memory“, díl na LWN (lwn.net/Articles/252125), čísla Intel pro **Pentium M** (CPU z doby kolem 2003–2007) |
| L1d | ~3 cykly | tamtéž |
| L2 | ~14 cyklů | tamtéž |
| DRAM | ~240 cyklů | tamtéž |
| L2 (Sapphire Rapids) | 16 cyklů (o 1 víc než klientský Golden Cove, o 2 víc než server Ice Lake) | Chips and Cheese, C. Lam, 12. 3. 2023, Xeon Platinum 8480 |
| L3 (Sapphire Rapids) | „kolem 33 ns“; 125 cyklů (Intel DevCloud) vs. 88 cyklů (Google Cloud), rozdíl částečně dán taktem; zhoršení ~33 % proti Ice Lake SP | tamtéž |
| L3 efektivně se stránkami 4 KB | ~39 ns uvnitř pokrytí L2 TLB, 48,5 ns za ním | tamtéž |
| DRAM (Sapphire Rapids) | „těsně nad 107 ns“ (pole 1 GB, stránky 2 MB); EPYC 7763 112,34 ns; EPYC 7V73X 96,57 ns; Graviton 3 118 ns | tamtéž |

- Test SPR: free instance Intel Developer Cloud (turbo do 3,8 GHz na sdíleném serveru) a Google Cloud (zamčeno na 3 GHz).
  Jde o **cloudové stroje, ne o obchodní hardware**; hodnoty ukazují řád.
- **Nesouměřitelnost zdrojů:** Drepper je v cyklech starého CPU, Chips and Cheese v ns/cyklech nové architektury. Přímé srovnání je jen hrubé.
  ODHAD: 107 ns při ~3 GHz ≈ 320 cyklů, tedy DRAM v cyklech **nezlevnila** (latence DRAM v ns se za ~20 let téměř nezměnila, zatímco
  jádro zrychlilo). Pozor: takt DRAM testu není ve výtahu výslovně uveden, takže výpočet je jen orientační. **Cyklus 4, kontrola aritmetiky [OVĚŘENO: vlastní výpočet]:** 107 ns × 3 GHz = 321 cyklů; L3 125 cyklů při 3,8 GHz = 32,9 ns (sedí na „kolem 33 ns“) a 88 cyklů při 3,0 GHz = 29,3 ns (rozdíl cyklů je tedy z velké části takt); poměry Cook 14/7 = 2,0 a 24/9 = 2,7; ITCH 288 b / 10 Gb/s = 28,8 ns; 1/1,4 M pps = 714 ns. Samotná vstupní čísla jsou stále z výtahů.
- Chybí mi primární měření L1 pro SPR (zdroj ho neuvádí). Číslo L1 ≈ 4–5 cyklů pro moderní jádra je [Z PAMĚTI – ověřit; v cyklu 4 neověřitelné, zdroje (Chips and Cheese, Intel, Agner Fog) nejsou na arXiv].
- Velikost cache linky: dnes 64 B (Drepper/LWN: „now the norm is 64 bytes“; Disruptor paper: linky 32–256 B, nejčastěji 64 B).

### 1.2 Mechanismy
- **Cache locality:** prostorová (sousední data na stejné lince) a časová (opakovaný přístup). Dolan (Jane Street, talk
  „Unboxed Types for OCaml“): „things will be much faster if they're smaller“, protože menší data se vejdou do rychlejších úrovní cache.
- **TLB a stránky:** SPR test výše ukazuje jen, že mimo pokrytí L2 TLB roste efektivní latence L3 z ~39 na 48,5 ns (4KB stránky).
  Proto **huge pages** (2 MB; DRAM test výše je s nimi). Důvod je tedy podložený; konkrétní zisk pro obchodní kód ne.
- **False sharing:** dvě vlákna zapisují nezávislé proměnné ležící na **jedné cache lince** → linka mezi jádry „pinká“
  (koherenční protokol). Disruptor paper (sekce 2.4): nezávislé proměnné zapisované různými vlákny nemají sdílet linku (výslovně pojmenováno „false sharing“).
  Cook sl. 26 varuje, že zápis více vláken do téže linky je drahý. Řešení: padding/zarovnání na 64 B [Z PAMĚTI – ověřit: v Javě @Contended, v C++ `alignas(64)`].
- **Datově orientované struktury (data-oriented design):** pole struktur vs. struktura polí; držet „horká“ pole pohromadě. Cook sl. 28:
  *denormalizovaná data*, potřebná pole ve stejné lince. Cook sl. 31–35 (měření hash map): `unordered_map` find 14 ns (10 prvků) a 24 ns (10 000 prvků);
  `array_map` (open addressing / hybrid) 7 ns a 9 ns. Tedy ~2–2,7× rychlejší a téměř nezávislé na velikosti; hardware ve čteném výtahu uveden není.
- **Cache warming** (Cook sl. 38): hot path se téměř nikdy nespouští („0,01 % času“, sl. 8), takže jeho kód a data jsou studená; řešení je
  posílat „falešné“ příkazy celým systémem, aby zůstaly v cache a trénoval se branch predictor.

---

## 2. Lock-free struktury a LMAX Disruptor
**Zdroj:** Thompson, Farley, Barker, Gee, Stewart, „Disruptor: High performance alternative to bounded queues for exchanging data between
concurrent threads“, LMAX, květen 2011 (hlavička verze 4.0.0-SNAPSHOT; patička stránky „last updated 2025-04-02“).
Hloubka: výtah stránky přes WebFetch (sekce 2.2–2.4, 3, tabulky 2–4); ne doslovně celé.

### 2.1 Problém
Fronta mezi vlákny (např. `ArrayBlockingQueue`) se zamyká a/nebo používá CAS na sdílených proměnných; náklady: přepnutí kontextu v kernelu,
bariéry paměti, kolize na cache lince.

### 2.2 Stavební prvky (co říká paper, co z paměti)
- **CAS (compare-and-swap):** atomická podmíněná aktualizace; na x86 `lock cmpxchg`. Paper: CAS se vyhne přepnutí do kernelu, ale
  procesor musí uzamknout pipeline a použít paměťovou bariéru.
- **Paměťové bariéry:** paper: „A full memory barrier orders both loads and stores but only on the CPU that executes it“;
  v Java memory modelu čtení/zápis `volatile` implementuje čtecí/zápisovou bariéru.
- **Memory ordering:** že x86 má relativně silný model (TSO: jediné povolené přeuspořádání je store → pozdější load) a ARM slabý, vyžadující acquire/release
  nebo explicitní bariéry, je [Z PAMĚTI – ověřit]. Pro SPSC ring stačí acquire/release (zápis dat před zveřejněním indexu se
  „release“, čtení indexu s „acquire“) [Z PAMĚTI – ověřit].
- **ABA problém:** u CAS na ukazatelích může vlákno vidět hodnotu A, jiné ji změní na B a zpět na A; CAS pak uspěje, i když se struktura mezitím změnila.
  Řešení: čítač verzí v rámci jednoho slova (tagged pointer), hazard pointers, epoch-based reclamation [Z PAMĚTI – ověřit; ve čteném paperu ABA není].
  Ring buffer s monotónními sekvenčními čísly ABA obchází, protože sekvence se nevrací.

### 2.3 Ring buffer (paper, sekce 3)
- Předalokované, omezené pole (žádná alokace za běhu → žádný tlak na GC).
- Velikost mocnina 2: zbytek po dělení nahradí bitová maska, tj. $\text{index}= \text{seq}\ \&\ (N-1)$ (paper: mocnina 2 snižuje cenu výpočtu zbytku).
- Sekvenční čísla rostou monotónně; producent čeká, dokud kurzor neodpovídá očekávané sekvenci (`while (cursor != expectedSequence)` pro více producentů).
- Každý spotřebitel má vlastní sekvenci; producent nesmí předběhnout nejpomalejšího o více než $N$. Plnost: $\text{volné}=N-(\text{head}-\text{tail})$ [OVĚŘENO cyklus 4: vlastní odvození, triviální identita pro monotónní sekvence;
  obecný tvar SPSC fronty; v paperu v této podobě nečteno].
- **SPSC** (single-producer single-consumer): nejjednodušší případ, nepotřebuje CAS, jen dvě sekvence, každá s jediným zapisovatelem (idea z Lamportova
  článku z 1977 [Z PAMĚTI – ověřit; v cyklu 4 neověřitelné, přesná citace Lamporta (CACM 1977 vs. pozdější práce) mi není jistá]). Disruptor jej zobecňuje na více spotřebitelů a závislé stupně (pipeline).

### 2.4 Empirie z paperu (Tab. 4: tříkroková pipeline, ns)
| Metrika | ArrayBlockingQueue | Disruptor |
|---|---|---|
| min | 145 | 29 |
| průměr | 32 757 | 52 |
| 99 % | 2 097 152 | 128 |
| 99,99 % | 4 194 304 | 8 192 |
| max | 5 069 086 | 175 567 |

Hardware: 2,2 GHz Core i7-2720QM, Java 1.6.0_25 (64 bit), Ubuntu 11.04; vstřik 1 µs, 50 milionů opakování.
Propustnost (ops/s, ArrayBlockingQueue vs Disruptor; Tab. 2–3): unicast 1P–1C Nehalem 2,8 GHz: 5 339 256 vs 25 998 336;
Sandy Bridge 2,2 GHz: 4 057 453 vs 22 381 378; novější tabulka (AMD EPYC 9374F, OpenJDK 11.0.24, Disruptor 3/4): 20 895 148 vs 134 553 283 / 160 359 204.
**Omezení:** je to srovnání autorů Disruptoru proti jedné konkrétní implementaci; Java 6 na notebookovém CPU; hodnoty
99,99 % (8 192 ns) a max (175 567 ns) ukazují, že i Disruptor má chvost řádu desítek až stovek µs (GC, plánovač OS, přerušení).

---

## 3. Síť: kernel bypass, multicast, protokoly, FPGA
### 3.1 Proč obejít jádro
Cloudflare (M. Majkowski, 7. 9. 2015): „vanilla Linux“ zvládne ~1 M paketů/s (pps); 10Gb NIC ≥ 10 M pps. Test s pravidlem DROP v iptables:
NIC přijímá ~12 M pps, jedna RX fronta na jednom jádru zpracuje ~1,4 M pps; při 4 RX frontách ~450–480 k pps na frontu, tj. stack se
neškáluje. Z 1,4 M pps plyne rozpočet ≈ 714 ns/paket/jádro jen na stack (vlastní výpočet).
Popsané možnosti: PF_RING, Snabbswitch, **DPDK** (C framework, UIO, převezme NIC), Netmap (moduly jádra), **Solarflare OpenOnload / EF_VI**
(stack v uživatelském prostoru přes LD_PRELOAD, proprietární, jen Solarflare NIC), PACKET_MMAP (nevyjímá pakety z jádra).
Většina variant vyžaduje vyhradit celou NIC.

### 3.2 OpenOnload – číslo (pozor na interpretaci)
Solarflare/Red Hat performance brief (rev. 1.0, 12. 6. 2012): Dell R510, Xeon X5650 2,67 GHz, SFN5122F, RHEL 6.2, OpenOnload 201109-u2.
Průměrné **RTT** z `qpid-latency-test` (TCP, ne UDP): 8 B/10 k zpráv/s: jádro 0,1440 ms vs Onload 0,0867 ms; 8 B/100 k/s: 0,4006 vs 0,1912 ms;
1024 B/100 k/s: 0,8448 vs 0,2191 ms. To je **latence messaging aplikace (Qpid) v ms**, ne holá latence NIC; brief neobsahuje UDP latence ani
„half-round-trip v µs“. Čísla ~1 µs pro bypass, která se běžně citují, jsem **nenašel ve čteném zdroji** [Z PAMĚTI – ověřit].
Brief říká, že Onload dělá zpracování „na úrovni uživatele a obchází jádro po datové cestě“ s BSD sockets API bez změn aplikace.

### 3.3 RDMA
Přímý přístup do paměti vzdáleného stroje bez zásahu CPU/jádra; v HFT se uplatňuje spíše uvnitř datacentra (clustery, výpočty) než na burzovním okraji.
Čteno jsem k tomu nic; vše **[Z PAMĚTI – ověřit]**.

### 3.4 Multicast a UDP vs TCP
- Tržní data (feed) se šíří **multicastem přes UDP** [Z PAMĚTI – ověřit obecně]: jeden odesílatel, mnoho příjemců se stejnou latencí, bez per-klient stavu.
  Cena: UDP negarantuje doručení ani pořadí → potřeba vlastní sekvencování a obnova mezer (gap recovery).
- ITCH 5.0 (Nasdaq, rev. 28. 4. 2023, čteno): transporty **SoupBinTCP**, komprimovaný SoupBinTCP a **MoldUDP64**; FPGA feed je jen MoldUDP64 z Carteret, NJ.
  Spec výslovně říká, že zprávy se „typicky doručují protokolem vyšší vrstvy, který řeší sekvencování a garance doručení“.
  Software feed – popis detekce mezer a retransmisí ve specifikaci nenalezen. FPGA firmy mohou použít službu **GLIMPSE** pro stav knihy; FPGA feed
  „doručuje payload zprávy ve stejném pořadí“ jako softwarový.
- TCP: spolehlivost, ale head-of-line blocking a retransmisní timery; pro objednávky (entry) se přesto běžně používá (OUCH/FIX přes TCP) [Z PAMĚTI – ověřit].

### 3.5 Protokoly: FIX vs binární (ITCH/OUCH, SBE)
- **ITCH 5.0 (čteno):** všechna celá čísla big-endian binární, alfa pole ASCII zarovnaná doleva a doplněná mezerami, ceny celá čísla s implicitní
  desetinnou čárkou, **časové razítko 6 B = nanosekundy od půlnoci**. Délky zpráv (spočteno z offsetů specifikace): Add Order (A) 36 B,
  Add Order s MPID (F) 40 B, Order Executed (E) 31 B, Executed With Price (C) 36 B, Cancel (X) 23 B, Delete (D) 19 B, Replace (U) 35 B,
  Trade (P) 44 B, Cross Trade (Q) 40 B, Broken Trade (B) 19 B, System Event (S) 12 B. Zprávy jsou pevné podle typu, bez parsování textu
  → dekódování je v podstatě přetypování ukazatele (ten výklad je můj). Cyklus 4: součty polí z paměti (typ 1 + locate 2 + tracking 2 + časové razítko 6 + zbytek) dávají stejné délky 36/40/31/36/23/19/35/44/40/19/12 B; je to jen vnitřní konzistence, ne kontrola proti specifikaci (Nasdaq nedostupný).
- **OUCH** (vstup příkazů u Nasdaq, binární): [Z PAMĚTI – ověřit], specifikaci jsem nečetl.
- **FIX:** textový tag=value formát [Z PAMĚTI – ověřit]; parsování textu a alokace stojí řádově víc než přetypování binární zprávy. Číselné srovnání nemám.
- **SBE (Simple Binary Encoding, FIX Trading Community):** binární kódování s pevnými offsety pro nízkou latenci [Z PAMĚTI – ověřit], nečteno.

### 3.6 Tick-to-trade a FPGA
- Cook (CppCon 2017, sl. 14): „velmi dobré minimum (wire-to-wire) pro softwarový obchodní systém je kolem **2,5 µs**“. Zdroj je přednáška jedné firmy (Optiver)
  [Z PAMĚTI – ověřit, firma ve čteném výtahu neuvedena]. Měření: end-to-end hardwarové časové značky s přesností několik ns (sl. 52).
- **FPGA:** Nasdaq nabízí oddělený FPGA feed (viz výše), tedy infrastruktura pro firmy s logikou v hardwaru existuje. Konkrétní latence FPGA
  (zpravidla pod 1 µs) jsou [Z PAMĚTI – ověřit], žádný čtený zdroj je neuvádí. Rozumný pohled: FPGA nahrazuje softwarové zpracování pevnou logikou bez přerušení
  a plánovače, ale logika se těžko mění, takže v ní běží jen úzký rychlý filtr/„risk gate“ a složitější rozhodnutí zůstávají v softwaru [Z PAMĚTI – ověřit].

---

## 4. Ladění Linuxu (jádra, huge pages, NUMA, přerušení)
Ze čtených zdrojů:
- Cook sl. 40: **izolace jader**: nesdílet L3 s „hlučnými sousedy“ (vypnout ostatní jádra, nebo je přesunout na jiný fyzický CPU).
- Cook sl. 25–26: vyhnout se více vláknům na kritické cestě; pokud nutné, minimalizovat sdílená data, předávat kopie a použít jednoho zapisovatele/jednoho čtenáře lock-free frontu.
- SPR test (viz 1.1): DRAM latence měřena se stránkami 2 MB; za pokrytím L2 TLB rostou přístupy (L3 39 → 48,5 ns u 4KB stránek).
- Cloudflare (viz 3.1): jedna RX fronta ≈ jedno jádro; stack se na více jader škáluje špatně.
Bez čteného zdroje **[Z PAMĚTI – ověřit]**: parametry jádra `isolcpus`, `nohz_full`, `rcu_nocbs`; připnutí vláken (`taskset`, afinita); IRQ afinita
(přerušení NIC na jiné jádro než kritické vlákno); NUMA: paměť a NIC mají být na stejném uzlu (vzdálený uzel je dražší, faktor jsem nečetl);
vypnutí C-stavů a frekvenčního škálování; transparent huge pages (pozor na latenční špičky při defragmentaci).
Disruptor paper měřil na Ubuntu 11.04 bez těchto úprav (nejsou uvedeny), proto jeho chvost (max 175 567 ns) odráží i prostředí.

---

## 5. Jazyk: OCaml (Jane Street) vs C++
### 5.1 OCaml – co je podloženo
- **Reprezentace hodnot** (Real World OCaml, kap. „Memory Representation of Values“, dev.realworldocaml.org): hodnota = jedno slovo; nejnižší bit 1 → celé číslo (uložené posunuté o 1 bit), 0 → ukazatel.
  Float v samostatném bloku („boxed“) s jednou hodnotou double; n-tice, záznamy, pole = bloky; varianty s parametrem jsou boxed, konstantní konstruktory ne.
  Sčítání celých čísel = jedna instrukce `LEA` (x86). Každý blok má 1 slovo hlavičky; velikost 22 bitů na 32bitových platformách (řetězce do 16 MB), barva 2 bity pro GC.
- **GC** (Real World OCaml, kap. „Understanding the Garbage Collector“; čteno ve výtahu): generační (minor/major halda). Minor halda malá a pevná; alokace „pár instrukcí“, konstantní čas;
  minor kolekce kopíruje živé bloky, cena roste s počtem živých bloků; program během ní stojí. **Výchozí minor halda 2 MB** (64bit), Core ji zvyšuje na 8 MB;
  `minor_heap_size = 262144` slov v ukázce. Zápisná bariéra `caml_modify` ukládá ukazatele z major do minor haldy do „remembered set“. Major kolekce je **inkrementální** (řezy, před každým minor kolekce);
  kompakce je vzácná. Benchmark z knihy: mutabilní verze 5,06 ms (2,00 Mw minor), neměnná 3,95 ms (5,00 Mw) → mutace může být pomalejší než nová alokace, kvůli bariéře.
- **Nízkolatenční GC** (Minsky, „Building a lower-latency GC“, blog Jane Street, **10. 4. 2015**; autor práce Damien Doligez): problém „nepředvídatelné latence … od obchodních systémů po webové stacky“.
  Úpravy: profilovací sondy fází, **stárnutí (aging) v minor haldě** (méně falešných promocí), přerušitelné skenování polí a kořenů, oddělení major řezů od minor kolekcí,
  vyhlazené účtování práce přes kruhový buffer, segmentované free-listy (plánováno). Čísla: Java young generation „5–10 GiB“, minor halda v OCamlu „megabajty“;
  v produkční aplikaci **chvostové latence sníženy ~3×** bez ladění parametrů. Zdroj **neuvádí délky pauz** ani latence v ns.
- **Unboxed types** (S. Dolan, tech talk Jane Street, rok nenalezen): „some programs waste a lot of time converting back and forth to this uniform representation“; práce na rozšíření typového systému o další rozložení paměti.
  Důvod: „The only reason to want to unbox things is to make things go faster“, menší data = rychlejší cache.
- **Proč OCaml** (typový systém, čitelnost, bezpečnost, argumenty Minskyho): jeho článek v ACM Queue („OCaml for the Masses“, 2011) se mi **nepodařilo přečíst** (stránka vrátila jen komentáře čtenářů).
  Tvrzení typu „typový systém zachytí chyby při kompilaci, kód je čitelný pro obchodníky“ je proto [Z PAMĚTI – ověřit]. Komentář čtenáře ze stránky („Well expressed OCaml code is easy to grok“) není zdroj.
- **Reálné omezení:** i při zlepšeném GC zůstává u OCamlu pauzová složka a boxing (float v poli = ukazatele, `Double_array_tag` je výjimka pro pole floatů; tag 254 v RWO);
  k tomu pracuje Jane Street na unboxed types. Nulové náklady za abstrakci OCaml nemá.

### 5.2 C++ – co je podloženo (Cook, CppCon 2017; slajdy čteny ve výtahu)
- **Hot path je vzácný** (sl. 8): „horká cesta se provádí jen 0,01 % času“ → jde o to, aby byla rychlá i studená (cache warming).
- **Odstranění pomalé cesty:** jedna kontrola chybových příznaků, zpracování chyb nevkládat inline (sl. 16–17). Výjimky jako řízení toku: ≥ 1,5 µs (sl. 22).
- **Šablony místo virtuálních funkcí a runtime větvení** (sl. 17–19, 23–24); lambdy pro funkce známé při kompilaci (sl. 20).
- **Paměťové fondy:** předalokovat a znovu používat objekty; velké objekty uvolňovat z jiného vlákna (sl. 21). Alokace na hot path se vyhnout.
- **Malé optimalizace s čísly:** `std::pow` s exponentem 1,5: glibc 2.17 **478 195 ns**, glibc 2.21 **63 348 ns** (pro 1,4 shodně 53 ns) (sl. 48); statická lokální proměnná
  5–10 % režie (sl. 45); small string optimization: gcc ≥ 5.1 do 15 znaků bez alokace, clang do 22 (sl. 44); `inplace_function` s 32B bufferem místo heap alokace `std::function` (sl. 47).
- **Měření:** end-to-end časové značky hardwarem (sl. 52).
- „Nulová cena abstrakce“ (šablony, inlining, deterministická paměť bez GC) je můj souhrnný popis motivu; Cook ji takto výslovně nepojmenovává ve čteném výtahu.

### 5.3 Syntéza výběru
Jazyk s GC lze použít, pokud (a) se na hot path nealokuje, nebo (b) pauzy jsou ohraničené a chvost měřený (Minsky: ×3 zlepšení chvostu). C++ dává přímou kontrolu rozložení paměti a alokací,
cenou jsou chyby paměti a delší vývoj [Z PAMĚTI – ověřit jako obecné tvrzení]. Jane Street nepopisuje hot path jako „jen OCaml“; veřejné zdroje nepotvrzují detail (FPGA, C vrstvy).

---

## Nesrovnalosti a chyby ve zdrojích
1. **Četnost hot path u Cooka:** slajd 8 říká **0,01 %** (= 1 z 10 000). Často se cituje „1 z 100 000“ (z paměti); ve čteném zdroji to tak není. Držím 0,01 %.
2. **Real World OCaml, `space_overhead`:** text uvádí výchozí 100 (Core), ale ukázkový výstup `Gc.get` ukazuje **120** (nesoulad uvnitř kapitoly; 120 je výchozí v novějších verzích OCamlu [Z PAMĚTI – ověřit]).
3. **Disruptor paper:** hlavička „verze 4.0.0-SNAPSHOT, květen 2011“, patička „last updated 2025-04-02“; novější tabulka (EPYC 9374F, Disruptor 3 vs 4) není z roku 2011, takže paper je **živý dokument**, ne jednorázová studie. Čísla z Tab. 4 jsou z roku 2011 (Java 6, notebook CPU).
4. **Drepper vs. moderní měření:** cykly Pentium M (≈ 240 do DRAM) vs. SPR ~107 ns; zdroje jsou v různých jednotkách a různých architekturách (viz 1.1). Latence L3 u SPR kolísá 125 vs. 88 cyklů podle prostředí (částečně kvůli taktu).
5. **Solarflare brief** neobsahuje UDP latence ani µs „half RTT“, přestože se takové údaje o OpenOnload běžně citují; měřeno je RTT aplikace Qpid v ms na hardwaru z let 2011–2012.
6. **ITCH:** spec říká „variabilní délka podle typu“, nepopisuje délkový prefix (ten přidává MoldUDP64/SoupBinTCP [Z PAMĚTI – ověřit]); délky zpráv výše jsem dopočetl z offsetů výtahu, ne z jedné tabulky „velikostí“.
7. Cook `std::pow`: u 1,5 hodnota 478 195 ns vs 63 348 ns je podezřele velká (stovky µs na jedno volání); zdroj to uvádí tak, ověřit z původních slajdů (zde čteno přes výtah).

## Syntéza
1. Latence je součet propagace, serializace, zpracování a front; v kolokaci zůstává hlavně **zpracování a chvost**, ne průměr.
2. DRAM ≈ 100+ ns (SPR, 2023), L3 ≈ 33 ns, L2 ≈ 16 cyklů: dobře uspořádaná data (menší, na jedné lince) rozhodují víc než „chytřejší“ algoritmus.
3. Lock-free ring buffer s předalokací, mocninou 2 a monotónními sekvencemi snížil v paperu autorů průměr z 32 757 ns na 52 ns a p99 z ~2,1 ms na 128 ns (Java 6, 2011), ale chvost p99,99 a max zůstal v µs–100 µs.
4. Kernel bypass řeší prokázaný strop jádra (~1 M pps na jádro v Cloudflare 2015); cena = vyhrazená NIC a závislost na dodavateli. Konkrétní zisk v µs jsem ve čtených zdrojích nenašel.
5. Binární protokoly s pevnými offsety (ITCH 5.0: big-endian, nanosekundové značky 6 B, zprávy 12–44 B) odstraňují parsování; spolehlivost řeší vyšší vrstva (MoldUDP64) nebo GLIMPSE.
6. Jazyk: C++ = kontrola alokací; OCaml = GC, ale zpřísněný (Minsky 2015: chvost ÷3); boxing je skutečná cena (Dolan).
7. Většina veřejných čísel je **starší nebo marketingová/autorská**; Jane Street ani Citadel nezveřejňují vlastní latence.

## Implikace pro náš projekt (krátce)
Projekt: BTC/ETH perp, denní horizont, objemy ~1e-6 denního objemu, přes prop firmu. Rozhodovací horizont (hodiny až dny) je o ≥ 10 řádů delší než µs.
- **Nedává smysl:** kernel bypass, FPGA, lock-free fronty, izolace jader, huge pages; latence motoru (Python) je řádově zanedbatelná proti hodinovému horizontu a proti zpoždění brokera/prop platformy.
- **Dává smysl (levně):** (a) vyhnout se reálně škodlivým chybám: nealokovat v cyklech nad velkými daty, vektorizace (NumPy) = cache locality v malém;
  (b) **měřit end-to-end zpoždění** a chvost (p99), ne průměr, u rozhraní prop firmy – tj. dohledatelné časové značky; (c) deterministické zpracování dat a řádné časové značky (jako ITCH 6 B ns od půlnoci) pro reprodukovatelné backtesty;
  (d) při pozdějším přechodu na kratší horizont jsou limitem spíše poplatky a spread než latence motoru (kap. 04, 05, 08).
Nic z toho nebylo testováno.

## Prostudované zdroje
| Zdroj | URL | Hloubka čtení |
|---|---|---|
| Thompson, Farley, Barker, Gee, Stewart: Disruptor (LMAX, 2011, živý dokument) | https://lmax-exchange.github.io/disruptor/disruptor.html | výtah přes WebFetch: sekce 2.2–2.4, 3, Tab. 2–4 |
| Drepper: What every programmer should know about memory (díl na LWN, 2007) | https://lwn.net/Articles/252125/ | první ~100 000 znaků; jen tabulka cyklů, velikost linky (posledních 20 000 znaků nečteno) |
| Chips and Cheese (C. Lam, 12. 3. 2023): A peek at Sapphire Rapids | https://chipsandcheese.com/p/a-peek-at-sapphire-rapids | výtah: čísla L2/L3/DRAM |
| Cook: When a Microsecond Is an Eternity, CppCon 2017 (slajdy) | https://www.smallake.kr/wp-content/uploads/2023/04/When-a-Microsecond-Is-an-Eternity-Carl-Cook-CppCon-2017.pdf | výtah slajdů 8–52; video nesledováno |
| Real World OCaml: Memory Representation of Values; Understanding the Garbage Collector | https://dev.realworldocaml.org/runtime-memory-layout.html ; https://dev.realworldocaml.org/garbage-collector.html | výtah obou kapitol |
| Minsky: Building a lower-latency GC (Jane Street blog, 10. 4. 2015) | https://blog.janestreet.com/building-a-lower-latency-gc/ | výtah celého článku |
| Dolan: Unboxed Types for OCaml (Jane Street tech talk) | https://www.janestreet.com/tech-talks/unboxed-types-for-ocaml/ | jen abstrakt a citace na stránce; video nesledováno |
| Nasdaq TotalView-ITCH 5.0 (rev. 28. 4. 2023) | https://www.nasdaqtrader.com/content/technicalsupport/specifications/dataproducts/NQTVITCHspecification.pdf | výtah: transporty, kódování, tabulky zpráv |
| Solarflare OpenOnload Performance Brief (Red Hat, 12. 6. 2012) | https://access.redhat.com/sites/default/files/attachments/2012_solarflare_openonload_performance_brief_10.pdf | výtah: tabulky 3–4, hardware |
| Majkowski: Kernel bypass (Cloudflare blog, 7. 9. 2015) | https://blog.cloudflare.com/kernel-bypass | výtah celého článku |
| Minsky: OCaml for the Masses (ACM Queue 2011) | https://queue.acm.org/detail.cfm?id=2038036 | **nepřečteno** (stránka vrátila jen komentáře) |
| Drepper PDF (akkadia.org/drepper/cpumemory.pdf) | – | **zablokováno** (robots), použit LWN díl |

## Otevřené otázky → další cyklus
1. Primární měření latencí cache/DRAM/NUMA na serverových CPU (L1, vzdálený uzel): např. Molka, Hackenberg, Schöne, Müller, „Memory Performance and Cache Coherency Effects on an Intel Nehalem Multiprocessor System“ (PACT 2009) [Z PAMĚTI – ověřit citaci].
2. Kernel bypass s čísly v µs (UDP, half RTT) z nezávislého měření, ne od dodavatele; DPDK paper/dokumentace.
3. Reálná stavba Jane Street (OCaml + FPGA): Minsky/Jane Street přednášky a „Signals and Threads“ (např. epizoda o paměti), přečíst přepis.
4. Specifikace OUCH, SBE a MoldUDP64 (přímé čtení, vč. gap recovery).
5. Chvostové latence na OS: studie o přerušeních/plánovači (např. práce o jitteru Linuxu s PREEMPT_RT) [Z PAMĚTI – autoři neznámí; dohledat].
6. Lock-free: Herlihy & Shavit, *The Art of Multiprocessor Programming* (kniha, ne zdarma); volně dostupné články o ABA a hazard pointers (M. Michael 2004) [Z PAMĚTI – ověřit].

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/Latence|Latence]] · [[Mapa/Pojmy/Paper trading|Paper trading]] · [[Mapa/Pojmy/Zlato|Zlato]]
- **Vedlejší kapitoly:** [[knihovna/kvant/11-stochasticky-pocet|11 Stochastický počet a statistický aparát]] · [[knihovna/kvant/13-opce-vol-surface|13 Opce, volatilitní plocha, SABR/SVI a inventářové riziko opčního…]] · [[knihovna/kvant/README|Kvantová znalostní báze („mozek“ – mikrostruktura, HFT,…]]
- **Zmiňuje ji:** [[knihovna/kvant/README|Kvantová znalostní báze („mozek“ – mikrostruktura, HFT,…]]
<!-- /souvisi -->
