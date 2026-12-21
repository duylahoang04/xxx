---
name: soud
description: Soud nad nápadem nebo výsledkem strategie – Obhájce a Žalobce (Ďáblův advokát) se přou ve 2 kolech, Soudce rozhodne podle čísel. Použij před každým testem (útok na návrh) a po něm (útok na výsledek).
---
# /soud <cesta k podkladům>

Proč: hlavní relace má sklon věřit vlastním nápadům. Soud ji nutí obhájit nápad proti útoku.

## Kdy
- **Před testem:** podklad = předregistrace + karta studie. Cíl: najít díry v návrhu, než se spálí data.
- **Po testu:** podklad = výsledky + kód. Cíl: zjistit, jestli verdikt drží.

## Postup
0. **Už testováno?** Před založením soudu projdi tabulku výsledků v `MOZEK.md` (§5.2), `docs/rychle-kontroly-nq.md` a
   `grep -ril "<klíčové slovo>" docs/ knihovna/vyzkum/`. Když stejný efekt už padl, nápad netestuj (lekce S18, 21. 12. 2026).
   Simulace bez testu na neviděných datech (např. S17 NQ + zlato) není doporučení, jen hypotéza (lekce S19).
1. Založ `runs/<ID>/` a vypiš do `runs/<ID>/podklady.md` seznam souborů (stejný pro obě strany).
2. Do podkladů vždy přidej otázku **„zdroj peněz“**: kdo je na druhé straně, proč prodělává a proč nemůže přestat
   (odměna za riziko / chyba lidí / nucený účastník). Obě strany i soudce se k ní musí vyjádřit. Bez přesvědčivé odpovědi = netestovat.
3. **1. kolo paralelně:** spusť agenty `obhajce` a `zalobce` současně se stejnými podklady. Navzájem se nevidí.
   Ulož `runs/<ID>/1-obhajce.md`, `1-zalobce.md`.
4. **2. kolo paralelně:** každý dostane řeč druhého a odpoví bod po bodu → `2-obhajce.md`, `2-zalobce.md`.
5. **Soudce** (`soudce`) dostane podklady a všechny 4 řeči → `runs/<ID>/verdikt.md`.
6. Povinné úpravy od soudce zapracuj do předregistrace **před** zamčením (commit). Po testu nic dodatečně neměň.
7. Duyovi ukaž jen verdikt soudce, 3 věty + odkaz.

Agenti jsou v `.claude/agents/`. Když je relace nevidí (nový soubor), spusť obecného agenta s obsahem souboru jako zadáním.
Náklady: 5 běhů agentů na jeden soud – nepoužívat na drobnosti.

## Strážce dat (od 21. 12. 2026)
Každý nový test musí jít přes `scripts/strazce_dat.py` (`otevri` → test → `zapis`), viz `docs/strazce-dat.md`. Verdikt strážce (DSR s N z registru, viděná zóna = jen KANDIDÁT) má přednost před dojmem.
