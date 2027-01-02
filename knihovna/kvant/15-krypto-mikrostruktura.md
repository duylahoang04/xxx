---
kapitola: 15
tema: Krypto mikrostruktura (perpetual futures, funding rate, basis/funding arbitráž, likvidační kaskády, auto-deleveraging, fragmentace a cenové objevování napříč burzami)
cyklus: 4
datum: 2026-12-17
navazuje_na: 01 (LOB, tvorba ceny), 02 (propagátor, dopad toku příkazů), 08 (fragmentace, latence, arbitráž)
---

# 15 Krypto mikrostruktura: perpetuals, likvidace, ADL a cenové objevování mezi burzami

> **Metodická poznámka.** Od cyklu 4 čtu arXiv PDF doslova (`curl` + `pdftotext -layout`, cílené `grep`/výřezy). Rovnice níže jsou
> přepsané z textu PDF; číslo rovnice a strana (číslo strany v PDF) je uvedeno u zdroje. Co jsem nečetl doslova, je **[Z PAMĚTI – ověřit]**.
> Moje vlastní odvození a přepočty jsou označeny „(vlastní)“. Makarov & Schoar (JFE 2020), Easley–O'Hara–Basu (2019) a Alexander a kol.
> (BitMEX) jsem **nečetl** (SSRN/časopis, ne arXiv; z tohoto prostředí nedostupné); o nich jen to, co o nich píší čtené práce.
> Mnoho „2026“ preprintů je nerecenzovaných; u každého uvádím stav.

## 0. Jaký problém řešíme
Na krypto trzích se většina objemu obchoduje v **perpetual futures** (bez expirace), na desítkách burz najednou, s pákou, nepřetržitě.
Kap. 01–02 popisují cenu a dopad v jedné knize příkazů; kap. 08 popisuje závod o rychlost napříč místy obchodování. Tady řešíme tři věci, které jsou pro krypto specifické:

1. **Kotva ceny.** Perpetual nemá expiraci, takže nic nenutí jeho cenu k ceně spotu. Kotvou je periodická platba (funding). Jaká je správná cena perpetualu a jak velké jsou odchylky od ní?
2. **Nucený prodej.** Páka + marginové požadavky = likvidace. Jak vznikají kaskády, co dělá burza, když pojistný fond nestačí (ADL), a je kaskáda „kritický" jev, nebo jen jednorázový náraz?
3. **Fragmentace.** Stejné aktivum se obchoduje na mnoha burzách bez společného clearingu a bez křížové marginy. Kde se tvoří cena a jak velké jsou arbitrážní meze?

Čtené zdroje (6): He–Manela–Ross–von Wachter (2022/2026, arXiv 2212.06888v7), Ackerer–Hugonnier–Jermann (2023/2024, arXiv 2310.11771v2),
Campbell–Hey–Moallemi–Nutz (2026, arXiv 2603.15963v2), Garcia Seuma (2026, arXiv 2608.03616v1), Hautsch–Scheuch–Voigt (arXiv 1812.00595v4),
Plazuelo Pascual a kol. (2025, arXiv 2506.08718v1).

---

## 1. Mechanika funding rate na Binance (He a kol., příloha B, s. 62–65; sekce 3, rov. (7), s. 19)
**Problém:** jak přesně se počítá platba, která má kotvit perpetual ke spotu.

**Postup (5 kroků podle Binance, popsáno v příloze B):**
1. *Impact bid/ask:* $\mathrm{IMN}=200/\text{(initial margin rate při max. páce)}$; IBP/IAP je průměrná cena vyplnění market příkazu o notionálu IMN
   na bid/ask straně knihy (tj. mělký odhad „ceny hloubky", ne last price).
2. *Premium index každých 5 s:*
$$P=\frac{\max(0,\,\mathrm{IBP}-\text{Index})-\max(0,\,\text{Index}-\mathrm{IAP})}{\text{Index}},$$
   kde „Price Index" je vážený průměr spotových cen z velkých burz.
3. *Časově vážený průměr za 8 h* s lineárními váhami: $\bar P=\sum_{t=1}^{T}w_tP_t\big/\sum_{t=1}^{T}w_t$, $w_t=t$. Pozdější pozorování mají větší váhu.
4. *Funding rate:* $\mathrm{fr}=\bar P+\operatorname{clamp}(\iota-\bar P,\,-0{,}05\%,\,0{,}05\%)$, kde $\iota$ je úrokový člen daný burzou (nyní 0,01 % za 8 h).
5. *Vnější strop:* u kontraktů s max. pákou $\le 25\times$ je fr omezen na $\pm3\%$; u $\ge30\times$ závisí na maintenance margin.

V notaci kap. (rov. (7) ve zdroji) s $p=(F-S)/F$: $\;\Phi(p)=\kappa p+\operatorname{clamp}(\iota-\kappa p,-\gamma,\gamma)$, $\kappa=1$, $\gamma=0{,}05\%$, $\iota=0{,}01\%$.
Důsledek (čteno z textu, s. 62): uvnitř pásma, kde $|\iota-\kappa p|<\gamma$, je $\Phi\equiv\iota$ (plochá část); mimo něj roste lineárně se sklonem $\kappa$.
Proto $\Phi=\iota$ pro $p\in[\iota-\gamma,\ \iota+\gamma]=[-0{,}04\%,\ 0{,}06\%]$ (vlastní dosazení). Funding se platí každých 8 h, tj. $3\times 365=1095$ krát ročně (z toho vychází anualizace 0,01 % → 10,95 % ročně; vlastní přepočet).

**Reálná omezení:** index závisí na spotových cenách vybraných burz (manipulovatelnost, srov. Cong a kol. o wash tradingu, cit. u He a kol. s. 9–10: >70 % objemu „není skutečných"; druhotně);
funding se určuje z impact cen v knize, ne z last price, takže tenká kniha = hlučný funding (viz He a kol. s. 11–12: efektivní spread BTC perpetualu na Bybit byl 2× až 10× větší než na Binance).

---

## 2. Cena perpetualu bez arbitráže: dva modely

### 2.1 Ackerer–Hugonnier–Jermann (2023/2024; arXiv 2310.11771v2; sekce 2–3, 5–6, příloha B čteno)
**Problém:** najít cenu $f_t$ kontraktu bez expirace, kde dlouhá strana platí „funding" úměrný odchylce od spotu.

**Proměnné.** Dvě měny $a$ (kotovací, např. USD) a $b$ (např. BTC); $x_t$ = cena 1 jednotky $b$ v $a$; $r^a_t,r^b_t$ bezrizikové sazby; $Q^a$ riziko-neutrální míra s martingalem $B^b_t x_t/B^a_t$ (rov. (1)).
$\kappa_t>0$ je intenzita ukotvení (premium rate), $\iota_t$ úrokový faktor.

**Peněžní tok dlouhé pozice** za periodu (rov. (6), s. 7):
$$ (f_{t+1}-f_t)-\kappa_t(f_t-x_t)-\iota_t x_t .$$
Vstup je zdarma, proto $E^{Q^a}_t[\cdot]=0$ a rekurze (rov. (7))
$$ f_t=\frac{1}{1+\kappa_t}E^{Q^a}_t[f_{t+1}]+\frac{\kappa_t-\iota_t}{1+\kappa_t}x_t .$$
Řešení není jednoznačné (lze přičíst $\beta\prod(1+\kappa_\tau)$), proto **podmínka bez bubliny** (8): $\lim_{T\to\infty}E_t^{Q^a}\big[\prod_{\tau=t}^{T-1}\frac{1}{1+\kappa_\tau}f_T\big]=0$.

**Věta 1 (rov. (10), s. 9):** při integrabilitě (9) je jediné řešení
$$ f_t=E^{Q^a}_t\Big[\sum_{\sigma=t}^{\infty}\prod_{\tau=t}^{\sigma}\frac{1}{1+\kappa_\tau}\,(\kappa_\sigma-\iota_\sigma)\,x_\sigma\Big], $$
a při $-1<\iota_t<\kappa_t$ platí $f_t=E^{Q^a}_t\big[\prod_{\tau=t}^{\theta_t-1}\frac{1}{1+\iota_\tau}\,x_{\theta_t}\big]$ s náhodným časem $\theta_t$ (rozdělení uvedeno ve větě). Pro konstantní $\kappa$ a $\iota=0$:
$f_t=E^{Q^a}_t[x_{t+\theta}]$, $\theta$ geometrické se střední hodnotou $1/\kappa$. **Tedy: cena perpetualu = riziko-neutrální očekávání spotu v náhodném čase, jehož délka je dána silou ukotvení.**

**Konstantní sazby, vlastní kontrola odvození.** Z (1): $E^{Q^a}[x_\sigma]=x_t\big(\tfrac{1+r^a}{1+r^b}\big)^{\sigma-t}$. Dosazení do (10) dá geometrickou řadu s kvocientem $q=\frac{1+r^a}{(1+r^b)(1+\kappa)}<1$ a
$$ f_t=\frac{\kappa-\iota}{1+\kappa}\cdot\frac{1}{1-q}\,x_t=\frac{(\kappa-\iota)(1+r^b)}{r^b-r^a+\kappa(1+r^b)}\,x_t, $$
což přesně odpovídá rov. (12) ve zdroji (s. 10). Ve spojitém čase (Věta 3, rov. (18), s. 19; Tvrzení 3):
$$ f_t=E^{Q^a}_t\!\int_t^\infty e^{-\int_t^s\kappa_u du}(\kappa_s-\iota_s)x_s\,ds\;\;\Longrightarrow\;\; f_t=\frac{\kappa-\iota}{\kappa+r^b-r^a}\,x_t \quad(\kappa+r^b-r^a>0). $$
Spojitý tvar mi vychází stejně i vlastním integrováním $\int_0^\infty e^{-\kappa u}\kappa\,e^{(r^a-r^b)u}du=\kappa/(\kappa-r^a+r^b)$ (pro $\iota=0$).

**Důsledek (Důsledek 1 / 3, s. 12 a 19):** pokud $\iota_t=\frac{r^a_t-r^b_t}{1+r^b_t}<\kappa_t$ (diskrétně; spojitě $\iota\equiv r^a-r^b$), pak $f_t=x_t$ a perpetual se dá **replikovat** půjčkou $a$ a investicí do $b$. Cena je rostoucí v $r^a$, klesající v $r^b$ a $\iota$ a konverguje ke spotu pro $\kappa\to\infty$.

**Předpoklady a omezení:** žádné transakční náklady, žádné marginové limity, žádný default burzy, konstantní sazby pro uzavřené tvary; **nezahrnuje clamp** (flat část funding funkce), který majoritně používají velké burzy (viz 2.2). Zdroj dále řeší inverzní a quanto kontrakty a everlasting opce; ty jsem nečetl (sekce 4, 7, 8).

### 2.2 He–Manela–Ross–von Wachter (arXiv 2212.06888v7, sekce 3, s. 12–22; důkazy v příloze E nečteny)
**Problém:** stejný objekt, ale s clampem a s transakčními náklady; cíl je odvodit i **obchodní pravidlo** pro odchylky.

**Definice 1 (s. 13).** Premium index $p_s=(F_s-S_s)/F_s$ (ověřeno v PDF, s. 13); funding platba $\Phi(p_s)F_s\,ds$, $\Phi$ = funding funkce (kladná: dlouhá platí krátké).
**Definice 3 (s. 14):** *random-maturity arbitráž* = strategie s nepositivní počáteční cenou a stopping time $\tau\le\bar T<\infty$ takový, že $X_\tau\ge0$ s. j. a $P(X_\tau>0)>0$. (Klasická arbitráž je případ $\tau\equiv T$.)
Předpoklady 1–3: konstantní $r$; $0<\underline R\le F_t/S_t\le\bar R<\infty$; $\Phi$ slabě rostoucí a množina $\Phi^{-1}(r)=[x^-,x^+]$ neprázdná, kompaktní, $x^+<1$.

**Tvrzení 1 (rov. (1), s. 15).** Při $\Phi^{-1}(r)$ jednobodové: žádná random-maturity arbitráž $\iff F_t=(1-\Phi^{-1}(r))^{-1}S_t$.
**Klíčová rovnováha (rov. (3)):** $\Phi\big(\frac{F_t-S_t}{F_t}\big)=r$, tj. v rovnováze se funding rovná bezrizikové sazbě.
**Odvození (Tabulka 1 a rov. (2), s. 15–16):** pro $F=\lambda S$ je platba strategie „dlouhá $\lambda$ spotu, krátká 1 perp" rovna
$$ -\!\int_0^t e^{-rs}d(F_s-\lambda S_s)+\int_0^t e^{-rs}\big(\Phi(p_s)F_s-r\lambda S_s\big)ds=\int_0^t e^{-rs}(\Phi(p_s)-r)F_s\,ds=0 $$
právě když platí (3). Při odchylce $F_0>\lambda S_0$ strategie nevydělá okamžitě, ale (rov. (5)) $F_0-\lambda S_0+\int_0^te^{-rs}(\Phi-r)F_s\,ds\le e^{-rt}(F_t-\lambda S_t)$ nelze držet donekonečna, protože kumulované funding platby rostou s odchylkou a vždy převýší každou konečnou ztrátu při uzavření.

**Binance (Důsledek 2, rov. (8)–(9), s. 19):**
$$ F_t=\frac{\kappa}{\kappa+\operatorname{sgn}(\iota-r)\gamma-r}\,S_t\ \ (r\ne\iota),\qquad F_t\in\Big[\frac{\kappa}{\kappa+\gamma-r}S_t,\ \frac{\kappa}{\kappa-\gamma-r}S_t\Big]\ \ (r=\iota). $$
**S náklady (Tvrzení 3, rov. (10), s. 20):** s round-trip náklady $C$ leží $F_t\in\big(\lambda^LS_t-C,\ \lambda^US_t+C\big)$, kde $\lambda^L=(1-x^-)^{-1}$, $\lambda^U=(1-x^+)^{-1}$.

**Vlastní interpretace clampu (z rov. (7), (8), (17)).** Protože na Binance je $\iota=0{,}01\%<\gamma$ a v 93 % hodin $r<\iota$ (He a kol., s. 36), je rovnovážná podmínka $\Phi(p)=r<\iota$ splněna až na větvi s $\iota-\kappa p>\gamma$, kde $\Phi=\kappa p+\gamma$. Tedy $p^\ast=(r-\gamma)/\kappa$, tj. **teoretický perpetual leží o ≈ γ ≈ 5 bp (za 8 h) POD spotem**, anualizovaně $\gamma\cdot1095=54{,}75$ procentního bodu (shoduje se s hodnotou „$\rho=\pm54{,}75$ pp" v textu na s. 36). Intuice: dokud je premium v pásmu $[\iota-\gamma,\iota+\gamma]$, platí krátká strana $\iota>r$, takže short perp + long spot má kladný carry; arbitrážní tlak ho tlačí dolů až k $p^\ast$. Tohle je důležité pro čtení empirie v sekci 3: „odchylka $\rho$" je měřena právě od tohoto (záporného) cíle.

### 2.3 Srovnání obou modelů
| | Ackerer–Hugonnier–Jermann | He a kol. (v7) |
|---|---|---|
| metoda | riziko-neutrální míra, podmínka bez bubliny | random-maturity arbitráž, omezený poměr $F/S$ |
| funding | lineární $\kappa(f-x)+\iota x$ | libovolná rostoucí $\Phi$ včetně clampu |
| výsledek (konst. sazby, $\iota=r^b=0$) | $f=\frac{\kappa}{\kappa-r^a}x$ | $F=\frac{\kappa}{\kappa-r}S$ (rov. (15) u He) |
| náklady | ne | ano (Tvrzení 3) |
| předpoklad omezení | transversalita (9) | omezený poměr (Př. 2) |
He a kol. na s. 21–22 uvádějí, že v1 jejich práce (prosinec 2022) měla $F=(1+r/\kappa)S$ (rov. (14)), a že Ackerer a kol. upozornili na chybu ve specifikaci peněžního toku; opravený výsledek se shoduje s Ackerer (rov. (15)). Ackerer a kol. (příloha B, s. 35–36) dokládají, že původní tok (32) $e^{-r^a\sigma}(F_\sigma-F_\tau)-\int e^{-r^as}\kappa(F_s-x_s)ds$ je **nekonzistentní se zdarma vstupem**, pokud $r^a\neq0$.
Z řad $1/(1-x)=1+x+x^2+\dots$ plyne, že oba tvary se liší až od řádu $(r/\kappa)^2$ (vlastní poznámka).

---

## 3. Empirika odchylek a funding/basis arbitráž (He a kol., sekce 4–5, tab. 3–12)
**Data:** Binance, hodinové ceny perp a spot, 5 mincí (BTC, ETH, BNB, DOGE, ADA), BTC/ETH od 2020-01-08 do 2024-03-11 (N = 36 578 hodin); sazba $r$ z Aave (DeFi); poplatky z Binance; Kaiko snapshoty knihy po 30 s za **jeden měsíc** (s. 24–25).
**Odchylka:** $\rho=\kappa\frac{F-S}{F}+\operatorname{sgn}(\iota-r)\gamma-r$ (rov. (17), s. 27), vykázaná anualizovaně.

**Náklady a prahy (Tab. 3, s. 25).** Round-trip $c=2(c_S+c_F)$ (maker poplatky spot + futures), práh $\rho=\kappa c$ (rov. (19)):
| úroveň | spot | futures | práh $\rho_u$ |
|---|---|---|---|
| žádná | 0 | 0 | 0 |
| nízká | 0,0225 % | 0,0018 % | 53,2 % |
| střední | 0,0450 % | 0,0072 % | 114,3 % |
| vysoká | 0,0675 % | 0,0144 % | 179,4 % |
Kontrola (vlastní): $2(0{,}0225+0{,}0018)\%\times1095=53{,}2\%$; $2(0{,}0675+0{,}0144)\%\times1095=179{,}4\%$. Tabulka tedy sedí s $\kappa$ anualizovaným na 1095. „Vysoká" úroveň = měsíční objem >1 mil. USD spot a >15 mil. USD futures (individuální trader).
Nepřímé náklady z Kaiko: průměrný spread perpetualu <0,05 bp, dopad obchodu 0,5 mil. USD <0,3 bp (jen jeden měsíc dat).

**Velikost odchylek (Tab. 4, s. 30).** Průměr $\rho$ za celý vzorek: BTC 0,42, ETH 0,52, BNB 0,38, DOGE 0,50, ADA 0,51 (tj. 38–52 pp ročně); $|\rho|$: 0,52 (BTC) až 0,90 (BNB). Před rokem 2022 průměr BTC 0,69, po roce 2022 0,17 (pokles asi o 75 %; text tvrdí „téměř 80 %" pro průměr přes měny). Korelace $\rho$ mezi mincemi je vysoká (BTC–ETH 0,88; Tab. 5), ale korelace $\rho$ s výnosy spotu je malá (−0,02 až 0,11 u BTC) → společný faktor je spíše **omezení arbitrážního kapitálu**, ne směr trhu (interpretace autorů, s. 31–33).

**Strategie „random-maturity" (sekce 4.3–4.4).** Otevřít při překročení prahu nákladů, zavřít při $\rho=0$. Tab. 6 (nulové náklady), BTC, vše: Sharpe 11,65, výnos 52,55 %/rok, volatilita 4,51 %, max. drawdown −3,82 %, průměrná doba otevření 4,92 h.
S poplatky (Tab. 9, s. 44), BTC: nulové 11,65; nízké 4,30; střední 3,38; **vysoké 3,35**; po přidání efektivního spreadu 3,27 (vysoké), v abstraktu 10,46 pro nulové poplatky + spread. Tab. 7 (s. 37): „správný" cíl $\rho=0$ vs. cíl bez clampu (podle Ackerer): BTC Sharpe 11,65 vs. 6,06; long-only 8,20; prosté držení carry 2,24.
Drawdowny při strategii nepřekročí 3,90 % (BTC), 2,67 % (ETH), ale 13,90 % (DOGE) a 5,69 % (ADA) (s. 44).

**Mechanismus omezeného kapitálu (sekce 5.3–5.4).**
- *Portfolio margining* zavedený na Binance 2022-04-20 (spot a futures nad jedním účtem): $|\bar\rho|$ klesla o 3,3–7,8 pp z úrovně 23–27 pp; HAC t-statistiky od −1,71 (okno 30 d) do −4,09 (okno 20 d) (Tab. 11, s. 50). Pouze jedna událost, překrývající se okna.
- *Cenový dopad závisí na stavu* (rov. (26), Tab. 12, s. 52): změna premia na 1 procentní bod nerovnováhy taker příkazů je 0,031 bp při malé počáteční odchylce (průměr 2,47 bp) a 0,094 bp při velké (12,05 bp); rozdíl 0,062 bp (s. e. 0,023). Platí spíše jen v horním ocasu.

**Výhrady k interpretaci (vlastní, ne autorů).**
1. Sharpe 11,65 je **hypotetický** výpočet z hodinových výnosů strategie s nulovými náklady a bez nákladu kapitálu na marginu; u prahových strategií se Sharpe anualizuje přes „aktivní hodiny" ($SR=\mu/\sigma\sqrt{N_a}$, s. 42–43, Lucca–Moench), což škáluje čísla jinak než u strategie vždy v trhu. Čísla nejsou srovnatelná s denními Sharpe v kap. 09.
2. Cíl $\rho=0$ je **záporné premium** (sekce 2.2), takže „vždy aktivní" strategie (Active 100 %, Tab. 7) je v podstatě trvalý carry s dynamickým uzavíráním; výsledek tedy závisí na tom, že clamp-specifický benchmark je správný (a ten se testuje právě tímto Sharpe, tj. není nezávislý test).
3. Poplatky počítány jen pro maker příkazy; efektivní spread z Roll (1984) odhadu (kap. 02, 3.1) na denních datech.
4. Trvání: pokles odchylek po 2022 je pozorování, ne model; vzorek končí 2024-03.

---

## 4. Fragmentace a arbitrážní meze mezi burzami

### 4.1 Settlement latence jako mez arbitráže (Hautsch–Scheuch–Voigt; arXiv 1812.00595v4; sekce 1, 2.1–2.2, 4.3, tab. 4 čteno; Lemmata 1–5 nečtena)
**Problém:** proč se cena BTC mezi burzami liší, i když je arbitráž „jednoduchá"? Převod aktiva mezi burzami čeká na potvrzení v blockchainu (settlement latence $\tau$); mezitím cena na „drahé" burze driftuje.

**Model (rov. (2)–(3), s. 9).** Výnos převodní arbitráže: $r_{(t:t+\tau)}=\delta_t+\sqrt\tau\,z$, $z\sim N(0,\sigma^2)$, kde $\delta_t$ je okamžitý cenový rozdíl (po poplatcích). Arbitrér s mean–variance užitkem a averzí $\gamma$:
$$ CE=\delta_t-\tfrac{\gamma}{2}\sigma^2\tau\ \ge 0\iff \delta_t\ge\frac{\gamma\sigma^2\tau}{2}. $$
**Alternativa — inventář:** držet aktivum i hotovost na obou burzách a obchodovat okamžitě; latenci eliminuje, ale zavádí **default riziko burzy** (ztráta podílu $c$ vkladů, výnos $\delta_t-E(c)$). Optimální alokace (rov. (4)): $\max CE=(x_\tau+x_c)(\delta_t-r_f)-x_cE(c)-\frac{\gamma}{2}(x_\tau^2\sigma^2\tau+x_c^2\sigma_c^2)$.

**Empirika:** minutová data z 16 burz BTC/USD, leden 2018 – říjen 2019, 120 párů; průměrná minutová volatilita ≈0,09 % (≈3,4 % denně; kontrola: $0{,}09\%\sqrt{1440}=3{,}42\%$). Průměrné čekání na potvrzení transakce ≈41 min, medián ≈8,8 min (s. 22). Odhadnuté arbitrážní meze (Tab. 4, s. 30): medián 55–118 bp podle burzy (nejnižší Poloniex 55,5 bp, nejvyšší Gatecoin 118,3 bp, typicky 63–92 bp), z toho **průměrně 41 %** připadá na nejistotu latence a ≈23 % na bezpečnostní počet potvrzení. Autoři také uvádějí, že rozdíly cen jsou menší mezi burzami s větším objemem BTC v úschově (proxy důvěry), a že toky aktiv chodí za cenovými rozdíly (3,9 mil. převodů, průměr 72 mil. USD/den).
**Omezení:** vzorek je spot BTC 2018–2019 (dnes jsou řádově levnější inventářní arbitráže, stablecoiny, jiná likvidita); model předpokládá Brownův pohyb bez driftu a nezahrnuje perpetuals. Capital controls a regionální segmentaci (Makarov & Schoar 2020; Choi a kol. 2023) zde zmiňují jako konkurenční vysvětlení; **konkrétní čísla těchto prací nemám [Z PAMĚTI – ověřit]**.

### 4.2 Cenové objevování (Plazuelo Pascual a kol., arXiv 2506.08718v1; kap. 3.2–3.5 a výřezy z kap. 1–2 čteno; kap. 2 metodika jen částečně)
**Data:** ETH Binance (sekundová data) vs. Uniswap v2 (Etherscan) na pěti dnech 2024 (5. 3., 30. 4., 20. 5., 5. 8., 6. 9.); BTC spot Binance (tick) vs. CME Micro Bitcoin Futures (MBT) pro stejné dny.
**Metody:** Hasbrouckův information share (horní/dolní mez podle pořadí Choleského rozkladu), Gonzalo–Granger permanentně-přechodný rozklad (VECM), Hayashi–Yoshida lead-lag poměr $\mathrm{LLR}=\sum_i\rho^2(\ell_i)/\sum_i\rho^2(-\ell_i)$ (>1 ⇒ první řada vede).

**Výsledky (Tab. 3.19, 3.35, s. 66, 84).**
| | centralizovaná Binance vs. Uniswap v2 (ETH) | CME futures vs. Binance spot (BTC) |
|---|---|---|
| IS centralizované/futures strany | 0,959 / 0,965 / 0,628 / 0,986 / 0,995 | 0,563 / 0,552 / 0,521 / **0,158** / 0,539 |
| vede | centralizovaná ve všech 5 dnech | futures ve 4 ze 5; 5. 8. 2024 spot |
| LLR | 1,86 / 1,47 / 1,22 / 1,20 / 1,11 | 1,11 / 1,15 / 1,36 / 0,97 / 1,94 |
Autoři shrnují: centrální burza dominuje DEX; futures vedou spot jen „těsně" (IS ≈ 0,52–0,56 blízko 0,5), olovo je slabší než v literatuře 2017–2020 ([35], [23] podle jejich citací); vysvětlení: přístup ETF a vyspělejší trh (jejich hypotéza, nikoli test).
**Omezení:** pět dní, ne průměr přes dlouhý vzorek; Hasbrouckův IS závisí na pořadí (proto dvě meze); u dne 5. 8. 2024 (yen carry unwind, viz též tab. 1 u Garcia Seuma) vedl spot; CME má obchodní přestávky a Binance ne; sekundová granularita zakrývá latence pod 1 s (autoři sami uvádějí lead-lag čas „0 sekund", protože analýza nebyla na tick datech, s. 52 v textu u ETH 1 rok). **Perpetuals nejsou ve studii vůbec**, takže přenos na naši otázku (perp vs. spot) je jen nepřímý.

---

## 5. Likvidace a kaskády (Garcia Seuma, arXiv 2608.03616v1, čteno celé; preprint z fyziky soc-ph, jediný autor, nerecenzovaný)
**Problém:** jsou likvidační kaskády kritické jevy (přibližování ke kritickému bodu s varovnými signály), nebo skokové a vnější?

**Data (s. 2–3):** panel 22–30 nejlikvidnějších USDT-perp Binance v 5min kroku kolem 7 událostí (LUNA 2022-05-11, FTX 2022-11-08, yen carry 2024-08-05, prosincový flush 2024-12-09, tarify 2025-02-03 a 2025-04-07, 2025-10-10); pro říjen 2025 navíc fill log Hyperliquid (log začíná 2025-05-25).

**Větvící model (rov. (1), s. 6).** Nucený prodej notionálu $V$ pohne cenou o $dp/p=kV$; pohyb o relativní $\delta$ zasáhne likvidační hustotu $\rho(p)$ na intervalu šířky $p\delta$ a vynutí další $\rho(p)p\delta$ notionálu. Průměrný počet „potomků":
$$ \lambda=k\,\rho(p)\,p=k\tilde\rho,\qquad \text{zesílení počátečního šoku }V_0:\ V_0/(1-\lambda), $$
$k$ [USD$^{-1}$] = dopad na dolar nuceného toku, $\tilde\rho$ [USD] = nucený notionál na jednotku relativního pohybu. Kaskáda = $\lambda\to1$. Dvě testovatelné předpovědi: (i) $\lambda$ roste před kaskádou víc než před srovnatelnými poklesy bez kaskády; (ii) realizované zesílení $A$ má jednotkový sklon vůči $-\log(1-\lambda)$.

**Výsledky.**
- Obě předpovědi **selhaly** (s. 6–7): (i) jen 4 ze 7 událostí nad mediánem odpovídajících placeb (Fisher $p=0{,}062$); (ii) sklon $-0{,}244$ [−0,767; +0,279] (n=157) a $-0{,}152$ [−0,703; +0,400] (n=158), simulovaná síla testu 0,958 a 0,970; příčina: $k$ a $\rho$ se vzájemně ruší, $\mathrm{corr}(\log k,\log\rho)=-0{,}72$. Při přímo měřeném $k$ (Hyperliquid impact ceny) sklony $+0{,}015$ a $+0{,}376$, opět nesignifikantní.
- *Struktura korelací* (s. 4–5): střední párová vazba $\bar c$ skočí při začátku o +1,6 až +4,4 směrodatných odchylek (6 ze 7 událostí) na $\bar c\approx0{,}85$–$0{,}90$, ale susceptibilita $\chi=N\,\mathrm{Var}(c_{ij})$ **klesá** (5 ze 7) a nikdy nediverguje; skok je neměnný při podvýběru $N=8$–$28$ → autor to klasifikuje jako „prvního řádu" (skokový), ne kritický. Před-náběhové trendy po blokovém bootstrapu platí jen u února 2025 a (u $\bar c$) listopadu 2022 (Tab. 2).
- *Likvidita:* Kyleův dopad $k$ na Binance vzroste ×1,2–3,5, kotované impact spready na Hyperliquid ×3,2–9,1 v průměru; open interest klesne na 0,30–0,55 základu (−45 až −70 %) na Hyperliquid a −24,6 % u BTC na Binance (s. 5).
- ***Říjen 2025 uvnitř Hyperliquid (Tab. 4, s. 11):*** strukturální poměr $\hat\lambda=\hat k\hat\rho$: 0,031 (základ) → 0,097 (pozdní před-fáze) → **0,195 (nukleace 20:50–21:20)** → 0,140 (vrchol) → 0,032; vždy hluboko pod 1. Kontrola součinu (vlastní): $3{,}33\cdot10^{-11}\times5{,}87\cdot10^{9}=0{,}195$; $2{,}06\cdot10^{-10}\times6{,}76\cdot10^{8}=0{,}139$. Přímé zesílení: $V_0=644$ mil. USD v nukleačním okně, celkem 733 mil. USD za 15,7 h ⇒ $A=1{,}14$, implikované $\lambda=0{,}122$ ($1-1/1{,}138=0{,}121$, vlastní). **87,8 %** nucených prodejů do 30 min po začátku; **62,6 %** pohltil off-book záložní mechanismus burzy (backstop vault; v nejhorší minutě 21:19 UTC z 641 mil. USD pohltil 576 mil. a 64 mil. šlo do knihy).

**Interpretace autora a její meze.** Závažnost určuje „šok × mapa likvidačních hladin na dráze × stažení likvidity", ne divergující násobič; „páka je palivo, ne poplašný alarm". Autor sám uvádí: pouze jedna událost s přímým měřením, $\lambda$ je **uvnitř jedné burzy** (systémový cross-venue násobič neměřen), $\rho$ pro starší události jen z open interest (proxy), lineární korelace podceňuje ocasní závislost, 7 událostí, BTC-centrické testy závažnosti. Navíc lze tvrdit jen to, co tato konstrukce dokáže vyloučit (skalární představy), ne obecně.

---

## 6. Auto-deleveraging (Campbell–Hey–Moallemi–Nutz, arXiv 2603.15963v2; nerecenzovaný, čteno: abstrakt, úvod, sekce 2.1–2.3 včetně Věty 2.4, sekce 3.5 a 4; důkazy a sekce 2.4–2.6, 3.1–3.4 jen podle shrnutí v úvodu)
**Problém:** když účet zbankrotuje a pojistný fond nestačí, burza nuceně zavírá pozice **solventních** protistran (ADL). Dnešní praxe je „fronta" podle priority = (% zisk) × (páka) (BitMEX, Hyperliquid, Binance; autoři podle Chitra 2025 odhadují, že 95 % objemu perpetualů je na burzách s touto frontou, druhotný údaj).

**Model (jednotlivé aktivum, izolovaná marže; s. 7–8).** Krátké účty $i=1,\dots,n$ s pozicí $q_i>0$, vstupní cenou $p^{(e)}_i$, marží $m_i$. Burza musí zpětně odkoupit celkem $Q$ při pevné ceně $p_\tau$: $\sum_ix_i=Q$, $0\le x_i\le q_i$. Kapitál po ADL a cena $p$:
$$ e_i(x_i,p)=q_i\big(p^{(e)}_i-p\big)-x_i(p_\tau-p)+m_i,\qquad E_i=q_i(p^{(e)}_i-p_\tau)+m_i\ \ (\text{rov. (1)}), $$
ztráta burzy $L(x,p)=\sum_i(-e_i(x_i,p))^+$ (rov. (2)), páka po ADL $\ell_i(x_i)=p_\tau(q_i-x_i)/E_i$ (rov. (4)). Cíl: $\min_{x\in X}\rho(L(x,p_T))$.

**Věta 2.4 (s. 10).** Při $\rho=E$ jsou ekvivalentní: (a) minimalizace očekávané ztráty; (b) minimalizace maximální páky po ADL, $\min_x\max_i\ell_i(x_i)$; (c) prahové pravidlo; (d) $x$ je současně bodový minimizér $L(x,p)\le L(y,p)\ \forall y,p$. Jednoznačné řešení („water-filling"):
$$ x_i^\star=\Big(q_i-\frac{E_i}{p_\tau}\,t^\star\Big)^+,\qquad \sum_{i=1}^n\Big(q_i-\frac{E_i}{p_\tau}t^\star\Big)^+=Q\ \ (\text{rov. (8)}). $$
Nejvíce zalevarované účty se snižují první, dokud páka nedosáhne společné hladiny $t^\star$. **Příklad (vlastní):** $p_\tau=100$, $q=(10,10,10)$, $E=(100,200,500)$ ⇒ páky $(10,5,2)$; pro $Q=8$ vychází $t^\star=4$ a $x^\star=(6,2,0)$, obě páky po ADL = 4. (Ověřeno dosazením do rov. (8).)
Autoři dále tvrdí, že pravidlo je **distribution-free, odolné proti wash tradingu a Sybil útokům, path-independent**, a že zůstává optimální i pro CVaR a obecné monotónní rizikové míry (nejednoznačně) (shrnutí v úvodu; důkazy nečteny).
**Více aktiv (cross-margin):** při jednofaktorovém modelu je optimální water-filling v „faktorové" páce, takže dobře zajištěné portfolio se snižuje méně; hrubá páka vede k chybnému pořadí (příklad v Tab. 2 a obr. 5 zdroje: účet 4 má největší hrubou páku 7,1, ale faktorovou jen 0,07).

**Empirie: Hyperliquid 2025-10-10 (s. 29–34).** Okno 21:16–21:21 UTC, 75 mincí, celkový realizovaný ADL notionál 2,047 mld. USD; první vlna $\tau_1$ (21:16:05) 1,769·10⁸ USD (HYPE, PUMP, FARTCOIN), třetí vlna 3,866·10⁸ (ETH, SOL, BTC, XRP). Tab. 3 (první vlna, 50 nezávislých sad po $S=128$ scénářích GBM): střední ztráta $L_{128}$: Hyperliquid $5{,}383\cdot10^8$, water-filling $5{,}322\cdot10^8$, risk-optimal $5{,}312\cdot10^8$; relativní redukce rizika RR = 0,325 / 0,901 / 1,000. Z těchto čísel plyne (vlastní): celé odstranitelné riziko je $D\approx1{,}05\cdot10^7$ USD (≈2 % ztráty), skutečný postup burzy ho nechal ≈ $7{,}1\cdot10^6$ USD (≈1,3 % očekávané ztráty) nad optimem. Distribuce: Hyperliquid často zavřel účet **celý** (frakce ≈1), zatímco modely redukují částečně a podle páky; největší jednotlivý uživatel nesl u water-filling 40,2 % celkové redukce (6,2·10⁷ USD), u risk-optimal 20,1 %, u Hyperliquid 10,6 %.
**Omezení (z textu):** statický model s fixní cenou $p_\tau$ bez zpětné vazby trhu, reálný ADL je dynamický; „očekávaná ztráta" je **modelová** (GBM scénáře), ne pozorovaná; risk-optimální řešení se optimalizuje na jedné sadě scénářů (sada 128), vyhodnocuje se na nezávislých; výpočetní čas 3,70 s (water-filling) vs. $1{,}15\cdot10^5$ s (ADMM); rekonstrukce stavu účtů z veřejných dat (příloha C.2, nečtena). Navíc: nezahrnuje rozdělení zisků (fairness) mezi účty.

---

## Nesrovnalosti a chyby ve zdrojích
- **N1 (vyřešeno, He v1 vs. Ackerer vs. He v7).** He a kol. v1 měli $F=(1+r/\kappa)S$; správně je $\kappa/(\kappa-r)\,S$ (Ackerer příloha B, s. 35–36; He v7 rov. (15)). Cash-flow v1 byl nekonzistentní s nulovou cenou vstupu.
- **N2 (ověřeno, není chyba).** Premium index má v def. 1 jmenovatel $F_s$ (kontrola v PDF), shodně s rov. (3), (7), (17). Pozor: výraz „$p=(F-S)/S$“ jinde neplatí.
- **N3 (He a kol., rozsah odchylek).** Úvod: „52 % až 90 %" (a v abstraktu zdroje číslo neuvádí); sekce 4.2: „60 % až 90 %"; Tab. 4: průměr $|\rho|$ = 0,52–0,90. Správné je 52–90 %; „60 %" v sekci 4.2 je překlep.
- **N4 (He a kol., příloha B).** „$T=12\times6\times8=5760$" je aritmetický překlep: $12\times6\times8=576$; správně je $12\times60\times8=5760$ (5s intervalů za 8 h).
- **N5 (He a kol., Tab. 4 vs. text).** Text říká „po roce 2022 klesla odchylka téměř o 80 %"; z Tab. 4 BTC: 0,69 → 0,17 (−75 %), ETH 0,92 → 0,16 (−83 %). Přibližně v pořádku, ale záleží na minci.
- **N6 (Plazuelo Pascual).** U 6. 9. 2024 text uvádí LLR = 1,08 (s. 65), souhrnná Tab. 3.19 uvádí 1,11. Test Gonzalo–Granger: „zamítáme $\alpha=[0,1]$, takže $\alpha_\perp=[1,0]$", ale uvedené $\chi^2(1)=0{,}789$, $p=0{,}374$ **nezamítá** $\alpha=[0,1]$ — formulace je matoucí (zřejmě záměna směru hypotézy). U 5. 8. (ETH) Gonzalo–Granger „žádný vůdce" vs. IS 0,986 centralizovaný: metody se v tomto dni rozcházejí.
- **N7 (Garcia Seuma, abstrakt vs. Tab. 4).** Abstrakt: $\hat\lambda\approx0{,}1$–$0{,}2$ „po celou dobu"; Tab. 4: 0,026–0,195, tj. mimo nukleaci a vrchol je 0,03–0,05. Údaj 63 % v abstraktu = 62,6 % v textu (zaokrouhlení). Kontrola Marčenkovy–Pasturovy hrany: $(1+\sqrt{30/288})^2=1{,}75$ a $0{,}11\,(1+\sqrt{29/288})^2=0{,}19$ — „faktor devět" sedí.
- **N8 (Campbell a kol.).** Očekávaná ztráta v Tab. 3 ($5{,}3\cdot10^8$ USD) je řádově větší než realizovaný ADL notionál první vlny ($1{,}769\cdot10^8$ USD). V přečteném textu to není vysvětleno (zřejmě ztráta zahrnuje všechny krátké účty aktivních aktiv pod GBM šokem). Rozdíl mezi alokacemi je malý vůči základně (≈1,3 %), zatímco RR (0,325 vs. 1) působí dramaticky; čtěte obě čísla.
- **N9 (rozdílné rozsahy).** Garcia Seuma: nucené prodeje BTC na Hyperliquid 0,96 mld. USD (okno 9.–11. 10.); Campbell a kol.: ADL 2,047 mld. USD přes 75 mincí. Jde o **různé veličiny** (book-hitting liquidations jen BTC vs. ADL všech mincí), nesrovnávat.
- **N10 (He, Sharpe vs. realita).** Sharpe 11,65 (BTC, nulové poplatky) vs. 3,35 (vysoké poplatky): škálování přes aktivní hodiny, ne přes celé období; čísla autoři přímo srovnávají s FX (Du–Tepper–Verdelhan), ale jde o jiný typ anualizace.

## Syntéza
1. **Perpetual není kotvený expirací, ale ekonomikou funding platby.** Teoretická cena je $F=\kappa/(\kappa+\dots-r)\,S$ (Binance s clampem: $\kappa/(\kappa+\operatorname{sgn}(\iota-r)\gamma-r)$). Oba modely (Ackerer; He) se shodují bez clampu a bez nákladů.
2. **Clamp posouvá benchmark.** Při $r<\iota$ je cíl perpetualu o ≈γ pod spotem (≈5 bp za 8 h; vlastní odvození). „Odchylka od no-arbitrage" tedy závisí na přesném tvaru funding funkce a sazby $r$ (Aave) — obojí je modelová volba.
3. **Odchylky jsou velké a klesají:** průměr $\rho$ BTC 0,69 (před 2022) → 0,17 (po 2022), společný faktor napříč mincemi; důsledek omezeného kapitálu (portfolio margining 2022-04-20 zmenšil $|\bar\rho|$ o 3,3–7,8 pp; dopad toku je ≈3× větší při velké odchylce). Hypotetické Sharpe poměry jsou vysoké, ale jejich anualizace a absence nákladu kapitálu je činí neporovnatelnými s běžnými.
4. **Mezi burzami je mez arbitráže tvořená latencí, nejistotou latence a default rizikem** (u BTC 2018–2019 medián 55–118 bp; ≈41 % z nejistoty latence). Je to jiný mechanismus než latence v kap. 08 (mikrosekundy; zde minuty).
5. **Cenové objevování:** centralizované místo vede nad DEX (IS 0,63–0,995); futures vs. spot BTC je téměř 50:50 (IS 0,52–0,56, jednou 0,16). Žádný z pěti dní nedává spolehlivý obecný závěr.
6. **Kaskády nejsou „kritické".** Měřené $\hat\lambda\le0{,}2$ a 62,6 % vynuceného toku pohltil backstop; síla kaskády je dána šokem, mapou hladin a stažením likvidity, ne diverzí násobiče; předvídání pomocí skalárních ukazatelů neuspělo (jediný zdroj, jedna událost přímého měření).
7. **ADL má hezkou strukturu, ale reálná praxe je jiná:** minimax-leverage (water-filling) je optimální v modelu; skutečný zásah burzy zavíral účty celé a nezávisle na páce; modelové zlepšení je ≈1,3 % očekávané ztráty (modelové, ne pozorované).
8. **Důvěra ve zdroje:** tři z šesti čtených zdrojů (Seuma, Campbell, částečně Pascual) jsou nerecenzované preprinty z let 2025–2026; jejich čísla považuji za podmíněná.

## Implikace pro náš projekt (jen poznámka, nic netestováno; BTC/ETH perp, denní horizont, prop firma, ~1e-6 denního objemu)
- Funding je pro držení přes noc **přímý náklad nebo výnos**: základní hodnota 0,01 % za 8 h ≈ 10,95 % ročně pro long, pokud premium zůstane v pásmu clampu (z rov. (7), vlastní přepočet). Při sizingu a při porovnání CFD u prop firmy vs. perp na burze nutno započítat (kap. 08, 12).
- Při naší velikosti ($\sim10^{-6}$ objemu) nejsme blízko arbitrážním mezím z oddílu 4 ani ADL; relevantní jsou **gapy a slippage při kaskádách** (impact ×1,2–9, OI −25 až −70 %) a **odlišnost cenového indexu** mezi burzami a brokerem prop firmy.
- Rozdíly cen mezi venues (Hautsch; Binance vs. Bybit u He) a stav „vede futures, nebo spot" určují, kde se dělá referenční cena; pro denní horizont je to druhořadé, pro vyhodnocení fillů ne.
- Žádné závěry o ziscích; výsledky v sekci 3 jsou hypotetické a bez nákladu kapitálu.

## Prostudované zdroje
| zdroj | URL | hloubka čtení |
|---|---|---|
| He, Manela, Ross, von Wachter: *Fundamentals of Perpetual Futures* (arXiv v7, 17. 9. 2026; verze 2022 měla chybnou rov. (14)) | https://arxiv.org/abs/2212.06888 | doslovně (pdftotext): abstrakt, sekce 1–5.4, tab. 1–12, příloha B; **nečteno:** příloha E (důkazy), F, G (model), C–D |
| Ackerer, Hugonnier, Jermann: *Perpetual Futures Pricing* (arXiv v2, 4. 9. 2024) | https://arxiv.org/abs/2310.11771 | doslovně: abstrakt, sekce 2–6, 9, příloha B; **nečteno:** sekce 4, 7, 8 (inverse/quanto/opce), důkazy |
| Hautsch, Scheuch, Voigt: *Building Trust Takes Time* (arXiv v4, 2023) | https://arxiv.org/abs/1812.00595 | doslovně: abstrakt, úvod, 2.1–2.2 (začátek), 4.3, tab. 4; **nečteno:** Lemmata 1–5, sekce 5–6 |
| Plazuelo Pascual, Tardón Rubio, Toro Cebada, Hernando Veciana: *Price Discovery in Cryptocurrency Markets* (arXiv v1, 2025) | https://arxiv.org/abs/2506.08718 | doslovně: úvod, kap. 3.2–3.5, definice LLR a IS (výřezy kap. 2); **nečteno:** kap. 1 (AMM), dlouhé části 3.1 a 3.3 |
| Garcia Seuma: *Measuring the engine of a liquidation cascade* (arXiv v1, 4. 8. 2026, physics.soc-ph) | https://arxiv.org/abs/2608.03616 | doslovně celé (13 s.) mimo reference |
| Campbell, Hey, Moallemi, Nutz: *Risk-Based Auto-Deleveraging* (arXiv v2, 16. 7. 2026, q-fin.RM) | https://arxiv.org/abs/2603.15963 | doslovně: abstrakt, úvod, 2.1–2.3, Věta 2.4, část 3.5, sekce 4.1–4.3; **nečteno:** důkazy (příloha A–C), 2.4–2.6, 3.1–3.4 |

## Otevřené otázky → další cyklus
1. **Makarov & Schoar (2020, JFE), „Trading and arbitrage in cryptocurrency markets"** a Choi, Lehar, Stauffer (2023), Borri & Shakhnov (2022): kvantifikovat regionální rozdíly cen a roli capital controls; dosud jen zmínka z Hautsch. Hledat SSRN/NBER verzi, kterou lze číst legálně (NBER blokován tímto prostředím).
2. **Alexander a kol. (BitMEX), cenové objevování na perpetualech vs. spot/CME** a He–Hyperliquid/Bybit funding diferenciály: **[Z PAMĚTI – ověřit]** — studie jsem nenašel ani nečetl; je potřeba zdroj pro perp vs. spot (Pascual to nepokrývá).
3. **Angeris a kol. (2022)** „inverzní problém" (funding vyplývající z no-arbitrage funkce): znám jen popis u He a kol. (s. 21); je třeba původní práci a její rovnice. [Z PAMĚTI – ověřit]
4. **Easley, O'Hara, Basu (2019)** o poplatcích a čekání v blockchainu (JFE): [Z PAMĚTI – ověřit], jen z citace u Hautsch; navázat na settlement latenci.
5. **He a kol. příloha E, G:** důkaz Tvrzení 1 a model „end users + arbitrageurs" (základ pro tab. 11–12); dále ověřit, zda je $\rho=0$ opravdu správný cíl (dnes testováno jen Sharpe v tab. 7).
6. **Garcia Seuma část I (EWS) a III**, Chitra (2025) „ADL trilemma": nečteno; cross-venue loop (Binance bez backstopu vs. Hyperliquid) je výslovně nevyřešená otázka. Test předpovědi, že burzy bez backstopu mají vyšší $\lambda$.
7. **Arxiv 2310.14973 (Reconciling Open Interest with Traded Volume in Perpetual Swaps)** a 2603.09164 (Slippage-at-Risk): nalezeno vyhledáváním, nečteno; relevantní pro kap. 05 a pro slippage v kaskádách.
8. **Likvidační engine Binance/BitMEX** (mark price, insurance fund, maintenance margin): v této kapitole jen zlomky z He (příloha B) a Campbell; podrobné popisy burz **[Z PAMĚTI – ověřit]** — v dalším cyklu číst oficiální dokumentaci burz.

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/Funding a perpetuals|Funding a perpetuals]] · [[Mapa/Pojmy/Bitcoin|Bitcoin]] · [[Mapa/Pojmy/Gamma a dealeři|Gamma a dealeři]]
- **Vedlejší kapitoly:** [[knihovna/kvant/14-overeni|14 Ověření kapitol 02–13 proti originálním zdrojům]] · [[knihovna/kvant/16-rough-volatility|16 Rough volatility a mikrostrukturní základy volatility]] · [[knihovna/kvant/README|Kvantová znalostní báze („mozek“ – mikrostruktura, HFT,…]]
- **Zmiňuje ji:** [[knihovna/kvant/README|Kvantová znalostní báze („mozek“ – mikrostruktura, HFT,…]]
<!-- /souvisi -->
