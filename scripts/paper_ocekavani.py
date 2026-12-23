"""Srovnávací čísla a velikost režimu challenge pro paper (audit 21. 12. 2026, body 1 a 4). Není nový test: S14f + pravidla FTMO, jen náklad 0,975 bodu/stranu
(změřený spread 1,45/2 + skluz 0,25 ODHAD). Období 2019–11/2026. Zapíše paper/konfigurace.json."""
import json
import numpy as np, pandas as pd
import ftmo_soulad_s14f as fs
S = fs.S; NAKLAD = 0.975

D = S.matice(S.nacti()); dl = [pd.Timestamp(x).date() for x in D[0]]
for d in dl:
    fs.ZAKAZ[d] = fs.zakaz_dne(d)
idx = {(float(D[1][i][0]), float(D[4][i][-1]), float(np.nanmax(D[2][i]))): dl[i] for i in range(len(dl))}


def wrap(o, h, l, c, *a):
    fs.STAV["den"] = idx[(float(o[0]), float(c[-1]), float(np.nanmax(h)))]
    return fs.den_obchody(o, h, l, c, *a)


S.den_obchody = wrap
d, t = S.beh(D, naklad_x=NAKLAD / (S.TICKY * S.TICK))
d = d[d.index >= "2019-01-01"]; t = t[t.den >= "2019-01-01"]; r = d.lev * d.ciste
sh = r.mean() / r.std() * np.sqrt(252)
k_ch = 0.0075 / r.std()
p = S.K / "paper/konfigurace.json"; k = json.loads(p.read_text())
k["naklad_bodu_na_stranu"] = NAKLAD
k["naklad"] = "0,975 bodu NQ na stranu = polovina změřeného spreadu FTMO 1,45 (docs/ftmo-spready.md) + skluz 0,25 (ODHAD)"
k["k_challenge"] = round(float(k_ch), 4)
k["k_challenge_poznamka"] = "páka S14f × k dá denní vol 0,75 % na 2019–11/2026 při nákladu 0,975 (docs/risk-plan-challenge.md, „Střed“, obě fáze), strop 4× jen před násobením"
k["backtest"] = dict(ciste_bp_obchod=round(float(t.ciste.mean() * 1e4), 1), win_pct=round(float((t.ciste > 0).mean() * 100), 1), sharpe=round(float(sh), 2),
                     zdroj=f"scripts/paper_ocekavani.py: S14f + pravidla FTMO, 2019–11/2026, {len(t)} obchodů, náklad {NAKLAD}")
p.write_text(json.dumps(k, ensure_ascii=False, indent=1) + "\n")
print(k); print("Sharpe", sh, "max expozice challenge", (d.lev * k_ch).max(), "podíl dní > 4×", (d.lev * k_ch > 4).mean(), "vol paper k", (r * k["k_ftmo"]).std())
