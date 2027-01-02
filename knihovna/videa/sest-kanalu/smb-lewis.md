# SMB Capital + Lewis Jackson: kritický výtah (výtahy Gemini, ne přepisy)

## 1) Autoři a důvěryhodnost
- **SMB Capital** (NY prop firma, Bellafiore): prodává knihy (One Good Trade, The Playbook), workshopy, mentoring, „SMB testing workshops“ za 99 USD/měs. Jde hlavně o diskreční daytrading jednotlivých akcií; skoro žádné video nemá statistiky. **Důvěryhodnost C**: firma je skutečná, ale vzdělávací a nábor; výsledky jsou jen příběhy jednotlivých obchodů.
- **Lewis Jackson**: AI/krypto YouTuber, prodává prompty, placenou komunitu, obchodní soutěže, affiliate odkazy (brokeři, úschova). **Důvěryhodnost D**: použitelné jako nápady na nástroje, výkonnostní čísla jsou slabá.

## 2) Kandidáti na 2. strategii
Přísně vzato žádný video nesplňuje „pravidla + důkaz“. Jen dva slabé podněty:

**A) Krypto „čtvrtek–neděle“ (Lewis, ULfzDlCh8tg, 02:49).** Pravidlo: ve čtvrtek nákup, pokud cena je nad průměrem posledních 20 zavíracích cen (denní graf); výstup v neděli; vybraná podskupina 19 kryptoměn, bez stopu. Zdroj zisku: „týdenní momentum anomálie“ (kdo platí, neřečeno). Důkaz: jen 8 týdnů na účtu 500 USD (+13,5 %) a vyběr z „4 milionů testovaných strategií“, tedy typický data mining (nutný deflated Sharpe). FTMO: krypto CFD ano, víkendy mají swapy a mezery. Máme BTC/ETH 1m, takže jde levně otestovat. Chybí: seznam 19 mincí, přesný čas vstupu/výstupu, náklady, OOS. Pozor: v kontextu už neprošel denní trend MA50 na BTC, tohle je jemná varianta téhož. Šance malá.

**B) VWAP + volatilitní filtr na SPY (SMB, BwX76CfqQAI 00:18, 02:45; GiaMrKrmDu8 01:30–05:35).** Pravidlo: 30min graf, close nad VWAP, filtr podle 50barového rozsahu; výstup/stop neuveden. „Backtest“ na VXX 7 let: 70 tis. → 170 tis. USD s VIX multiplikátorem, DD 5,4 → 10 tis., bez nákladů, Sharpe, počtu obchodů. VWAP odraz už neprošel. Použitelné jen jako filtr/škálování pro S14f, ne jako 2. strategie.

Jiné kandidáty jsem zamítl: 5denní průraz na futures s kreditními spready (q4iYjawfL58, jen „studie“, opce nemáme), 4h Donchian na BTC (vVT6vzpRB3o, DD 45 % = sám autor zamítl), SMA 275 na BTC (rtOSezgE9dg, 4 vybrané situace), 52týdenní maximum na akciích (J0WT9jAAjDM, autor sám říká „poor Sharpe“).

## 3) Užitečné poznatky
1. **Předem daná kill pravidla**: Lewis zamítl strategii s 384 % výnosem, protože DD 45 % překročil limit 40 % (vVT6vzpRB3o 05:35). Pro nás: limit DD pod 10 % a denní 3 % stanovit před testem.
2. **Hromadné AI hledání bez korekce = past** (4 mil. strategií, ULfzDlCh8tg). Do pipeline povinný počet testovaných variant + deflated Sharpe před Auditorem.
3. **Rizikový žebřík SMB**: risk se zvyšuje o pevné % po každých 10 ziskových dnech se schválením mentora (VvlFj_9U0Rk 05:50). Nápad pro naše škálování po challenge, ne důkaz.
4. **VIX škálování velikosti**: zisk ×2,4, ale DD ×1,85 (GiaMrKrmDu8). Test na S14f s našimi daty: zlepší Sharpe, nebo jen zvýší riziko?
5. **Poplatky a ocas**: u rychlých botů žerou poplatky až 2/3 zisku (LgarA3zdif4 13:25); Polymarket trader s 63 % výher ztratil 145 tis. USD za den. Vysoký win rate neříká nic o ocasu. Také TradingView MCP dostal výzvu k zastavení (FZaR0RNujy8): nescrapovat, používat oficiální API.

## 4) Marketing / neověřitelné
Většina videí SMB (cca 60 z ~95) je „NIC KONKRÉTNÍHO“ nebo rozbor jednoho obchodu; tvrzení „25 tis. USD za měsíc“ je ústní. Polymarket boti nejdou na FTMO. Lewisovy „32 agentů“, „self-improving agent“, Bittensor výzva (+20 %, vlastní token) a kopírovací prompty jsou bez ověřených výsledků. SMB kurz stojí na příbězích, ne datech; výtahy jsou od Gemini, ne přepisy.

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/Bitcoin|Bitcoin]] · [[Mapa/Pojmy/VWAP|VWAP]] · [[Mapa/Pojmy/Volatilita|Volatilita]]
<!-- /souvisi -->
