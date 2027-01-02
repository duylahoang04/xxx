---
name: 2-mbt-gym
description: Jerome et al. 2022 (arXiv 2209.07823) – knihovna simulátorů pro market making a exekuci v knize příkazů + učení agenta (RL). Pro nás hlavně poznatky o simulaci a testování, ne strategie.
---
# mbt_gym – Model-based gym environments for limit order book trading
Zdroj: Jerome, Sánchez-Betancourt, Savani, Herdegen, arXiv 2209.07823v1 (16. 9. 2022). Čteno celé (499 řádků textu). Odkazy „§“ = sekce studie.

## 1) O čem to je (jednoduše)
- Článek **není strategie ani výsledek na reálných datech**. Je to software (Python, open source, github.com/JJJerome/mbt_gym; §1) se **simulovaným trhem**, na kterém se učí RL agent dělat market making (nabízet nákup i prodej limitkami) a optimální exekuci (§1, §2).
- Trh se nenahrává z historie, ale **generuje z matematického modelu** (ceny, příchody příkazů, pravděpodobnost vyplnění). Cíl: umět řešit modely, na které klasická matematika (HJB/PDE) nestačí (§1).

## 2) Klíčové modely a vzorce (všechny ze studie)
- Cena: aritmetický Brown. pohyb $S_t=S_0+\mu t+\sigma W_t$ (rov. 2); geometrický (rov. 3); s trvalým dopadem vlastních obchodů $S_t=S_0+\sigma W_t-\xi^-M^-_t+\xi^+M^+_t$ (rov. 4, §2.2).
- Cena s krátkodobým „alfa“ signálem: $dS=\alpha_t dt+\sigma_S dW$, $d\alpha=\kappa_\alpha(\bar\alpha-\alpha)dt+\sigma_\alpha dW$ (rov. 5–6; mean-reverting OU).
- Příchody příkazů: Poisson s intenzitou $\lambda^\pm$, nebo Hawkes (samobuzení) $d\lambda=\kappa(\bar\lambda-\lambda)dt+\gamma dM$ (rov. 1, §2.1).
- Vyplnění limitky v hloubce $\delta$ od středu: $P=e^{-\kappa\delta}$ (§2.3); mocninná $1/(1+(\kappa\delta)^\alpha)$ (rov. 8); trojúhelníková $1-\delta/\delta_{max}$.
- Odměna: zisk $Y_T-Y_0$, kde $Y=X+QS$ (cash + zásoby × cena); **s trestem za zásoby** $Y_T-Y_0-aQ_T^2-\phi\int Q_t^2dt$ (rov. 9); nebo exponenciální užitek $-e^{-\gamma(Y_T-Y_0)}$ (§2.5).
- Akce: limitky v hloubkách, limitky + 1 jednotka market orderu, nebo jen „být/nebýt u nejlepší ceny“ (§2.4).
- **Avellaneda–Stoikov** je jen jmenován jako referenční agent „optimální pro [5]“ (§3, Tab. 1) – **vzorec ve studii není**. **Almgren–Chriss** je jen citován [3] (§1.1.1), **nic z něj ve studii není spočítáno**; „trading_speed“ akce je jen plán do budoucna (§5).

## 3) Výsledky / čísla
- Rychlost: 1000 trajektorií simulace = 5 min 30 s (multiprocessing) vs **0,2 s** (NumPy vektorizace) (§2.7, Obr. 1).
- RL (PPO) se naučil politiku market makingu z [16, §10.2] „docela dobře“; Obr. 3 ukazuje shodu s optimem **jen graficky, bez čísel** (§4).
- Moc paralelních trajektorií: n=10 → učení nestabilní; n=100 a 1000 podobné (1000 o trochu lepší, menší rozptyl); n=10 000 → pomalejší konvergence (§4, Obr. 2). Naučený agent posouvá kotace tak, aby se zásoby vracely k nule (§4).
- **Žádný zisk, Sharpe ani test na reálných datech v článku není.**

## 4) Předpoklady a slabiny
- Vše je simulace s předpokládanými parametry; model „vyplnění = $e^{-\kappa\delta}$“ a Poisson příchody jsou zjednodušení (§2.1, §2.3). Nic se nekalibruje na reálná data.
- Neřeší latenci (jen v plánu, §5), poplatky ani slippage; v kódu jen minimální tick u market orderu (§2.4). Žádné vícenásobné agenty (§5).
- Test jen na problému se známým řešením (§4) – neověřuje, že RL funguje na reálném trhu.
- Malý dopad vlastních obchodů je v modelech zjednodušen (trvalý dopad $\xi$, rov. 4).

## 5) UŽITEČNÉ PRO NÁS
- **Market making nedoporučeno:** studie sama zdůrazňuje, že optimum závisí na latenci a vyplnění (§5); retail bez nízké latence to nezvládne (náš kontext). Neimplementovat.
- **Zásoby = riziko:** trest $\phi Q^2$ (rov. 9) je užitečná myšlenka i pro nás: u FTMO trestat v odměně/rozhodování držení velké otevřené pozice (denní limit 3 %, max. ztráta 10 %). ODHAD: lze přidat jako penalizaci do hodnocení strategie; ve studii to testováno pro FTMO není.
- **Limitka vs market order:** limitka vydělá spread, ale nemusí se vyplnit ($P=e^{-\kappa\delta}$); market order se vyplní jistě, ale platí spread (§2.3–2.4). Pro naše 1m/1h strategie: u každého backtestu modelovat **nevyplnění limitek** (ne předpokládat 100 % fill), jinak backtest nadhodnotí zisk.
- **Jeden obchod = tisíce simulací:** jedna trajektorie má „velmi vysoký rozptyl“ (§2.7). Náš závěr: z jedné historie nelze soudit – dělat **Monte Carlo/bootstrap tisíců variant** (vektorizovaně NumPy, 0,2 s/1000 – §2.7 Obr. 1) a hodnotit rozložení, ne jeden výsledek. Souvisí s „náhoda“ jako hlavním zabijákem.
- **RL bez přeučení (poučení, ne z textu přímo):** studie učí na simulaci se **známým optimem** a porovnává (§4) – dobrý vzor: nejdřív ověřit metodu na syntetických datech s předem známou pravdou (např. generované řady bez hrany – očekávaný zisk má vyjít ≤ 0 po nákladech), až pak na reálných. ODHAD: tak odhalíme přeučení dřív, než sáhneme na NQ/ES.
- **Syntetický stres test pro FTMO simulátor:** z modelu ceny (rov. 2–6) generovat tisíce cest, spočítat pravděpodobnost porušení 3 %/10 % limitu při dané velikosti pozice. Bez placených dat.
- **Alfa signál jako OU proces (rov. 5–6):** pěkný rámec pro mean-reversion – ale parametry bychom museli odhadnout z dat; ve studii nejsou.
- **Náklady:** studie náklady (poplatky) vůbec nemodeluje – proto nelze z ní brát žádné očekávání zisku.

## 6) Míra přečtení (poctivě)
Přečteno **celé** (všech 499 řádků: abstrakt, sekce 1–6, kód, tabulky, Obr. 1–3, literatura). Obrázky jen jako text (osy/popisky), ne vizuálně. Matematické odvození A–S a Almgren–Chriss ve studii **není**, tj. nic z nich jsem z ní nemohl převzít. Body označené ODHAD jsou moje úvahy, ne tvrzení autorů.

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/AI agenti|AI agenti]] · [[Mapa/Pojmy/Market making|Market making]] · [[Mapa/Pojmy/Latence|Latence]]
<!-- /souvisi -->
