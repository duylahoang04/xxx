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
1. Založ `runs/<ID>/` a vypiš do `runs/<ID>/podklady.md` seznam souborů (stejný pro obě strany).
2. **1. kolo paralelně:** spusť agenty `obhajce` a `zalobce` současně se stejnými podklady. Navzájem se nevidí.
   Ulož `runs/<ID>/1-obhajce.md`, `1-zalobce.md`.
3. **2. kolo paralelně:** každý dostane řeč druhého a odpoví bod po bodu → `2-obhajce.md`, `2-zalobce.md`.
4. **Soudce** (`soudce`) dostane podklady a všechny 4 řeči → `runs/<ID>/verdikt.md`.
5. Povinné úpravy od soudce zapracuj do předregistrace **před** zamčením (commit). Po testu nic dodatečně neměň.
6. Duyovi ukaž jen verdikt soudce, 3 věty + odkaz.

Agenti jsou v `.claude/agents/`. Když je relace nevidí (nový soubor), spusť obecného agenta s obsahem souboru jako zadáním.
Náklady: 5 běhů agentů na jeden soud – nepoužívat na drobnosti.
