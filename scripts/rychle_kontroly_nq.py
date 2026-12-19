"""4 hrubé kontroly na denních datech NQ (zadání Duye 18. 12. 2026, z rešerše knihovna/vyzkum/2026-12-18-prehled-5-temat.md).
Žádné ladění: jedno předem dané okno pro každou kontrolu. Poslední rok (od 2025-12-01) je ZAMČENÝ, nepoužívá se.
Náklad NQ ~2 bp round-trip. Výstup: tisk + docs/rychle-kontroly-nq.md píše hlavní relace.
Použití: python3 scripts/rychle_kontroly_nq.py [cesta k nq_1m parquet]"""
import sys, numpy as np, pandas as pd
CESTA = sys.argv[1] if len(sys.argv) > 1 else "/mnt/project-files/data/nq_1m_2010-2026_adj.parquet"
NAKLAD = 2.0
d = pd.read_parquet(CESTA, columns=["c", "kontrakt", "rth"])
d = d[d.rth]
d["den"] = d.index.tz_convert("America/New_York").date
den = d.groupby("den").agg(c=("c", "last"), k=("kontrakt", "last"))
den.index = pd.to_datetime(den.index)
den = den[den.index < "2025-12-01"]                      # zamčený poslední rok
den["r"] = np.log(den.c).diff() * 1e4                    # bp
den.loc[den.k != den.k.shift(), "r"] = np.nan            # den rolování vynechat
den = den.dropna()
r = den.r
print(f"Dní: {len(r)}, {r.index[0].date()}–{r.index[-1].date()}, průměr {r.mean():.2f} bp/den")

def t(x): x = pd.Series(x).dropna(); return x.mean() / (x.std(ddof=1) / np.sqrt(len(x))) if len(x) > 2 else np.nan
def obdobi(s): return {"2010–19": s[s.index < "2020"], "2020–25": s[s.index >= "2020"]}

mes = r.index.to_period("M")
pos_v_mes = r.groupby(mes).cumcount()
od_konce = r.groupby(mes).cumcount(ascending=False)      # 0 = poslední den měsíce

# A) Přelom měsíce: dny −1 (poslední) až +3 (Lakonishok–Smidt 1988 [Z PAMĚTI – ověřit]) = 4 dny
tom = (od_konce == 0) | (pos_v_mes <= 2)
okno = r[tom].groupby(mes[tom].map(lambda p: p if True else p)).sum()
# přiřaď den −1 k následujícímu měsíci
klic = [(p + 1) if o == 0 else p for p, o in zip(mes[tom], od_konce[tom])]
tom_obchod = r[tom].groupby(klic).sum()
tom_obchod.index = tom_obchod.index.to_timestamp()
nahodne = r.rolling(4).sum().dropna()
print("\nA) Přelom měsíce (long dny −1..+3), bp na obchod")
for k, s in obdobi(tom_obchod).items():
    base = obdobi(nahodne)[k].mean()
    print(f"  {k}: n={len(s)} průměr {s.mean():.1f} (nad drift 4 dnů {s.mean()-base:+.1f}), t={t(s):.2f}, po nákladech {s.mean()-NAKLAD:.1f}")

# B) Převažování fondů (proxy bez dluhopisů): výnos měsíce do dne −3 vs. výnos dnů −2..0 a dne +1
mtd = r[od_konce >= 3].groupby(mes[od_konce >= 3]).sum()
konec = r[od_konce <= 2].groupby(mes[od_konce <= 2]).sum()
dalsi = r[pos_v_mes == 0].groupby(mes[pos_v_mes == 0]).sum()
dalsi.index = dalsi.index - 1
B = pd.DataFrame({"mtd": mtd, "konec": konec, "dalsi": dalsi}).dropna()
B.index = B.index.to_timestamp()
B["ctvrtleti"] = B.index.month.isin([3, 6, 9, 12])
B["poz"] = -np.sign(B.mtd)                               # silný měsíc → short, slabý → long
print("\nB) Převažování: obchod proti směru měsíce, bp na obchod")
for okno_nm in ["konec", "dalsi"]:
    for k, s in obdobi(B).items():
        for nm, ss in [("vše", s), ("čtvrtletí", s[s.ctvrtleti])]:
            p = ss.poz * ss[okno_nm]
            print(f"  {okno_nm:6} {k} {nm:9}: n={len(p)} průměr {p.mean():.1f}, t={t(p):.2f}, korelace mtd {ss.mtd.corr(ss[okno_nm]):+.2f}")

# C) Návrat po propadu: den ≤ −2σ (σ = 20denní sm. odchylka do včera), long 1/3/5 dní od close
sig = r.rolling(20).std().shift(1)
udal = r.index[(r <= -2 * sig).values]
# jen první den v shluku (5 dní)
ep, posl = [], None
for x in udal:
    i = r.index.get_loc(x)
    if posl is None or i - posl > 5: ep.append(i)
    posl = i
print(f"\nC) Návrat po dni ≤ −2σ: {len(udal)} dní, {len(ep)} nezávislých epizod")
for h in (1, 3, 5):
    fw = pd.Series([r.iloc[i + 1:i + 1 + h].sum() for i in ep if i + h < len(r)], index=[r.index[i] for i in ep if i + h < len(r)])
    base = r.rolling(h).sum().mean()
    for k, s in obdobi(fw).items():
        print(f"  {h} d {k}: n={len(s)} průměr {s.mean():.1f} (nad drift {s.mean()-obdobi(r.rolling(h).sum())[k].mean():+.1f}), t={t(s):.2f}")

# D) Korelace denních výnosů tří signálů (pozice × výnos dne)
pA = pd.Series(0.0, index=r.index); pA[tom] = 1
pB = pd.Series(0.0, index=r.index)
for m, row in B.iterrows():
    pB[(mes == pd.Period(m, "M")) & (od_konce <= 2)] = row.poz
pC = pd.Series(0.0, index=r.index)
for i in ep: pC.iloc[i + 1:i + 6] = 1
D = pd.DataFrame({"A_prelom": pA * r, "B_prevazovani": pB * r, "C_navrat": pC * r, "NQ_drzeni": r})
print("\nD) Korelace denních výnosů (jen dny, kdy aspoň jeden signál drží)")
aktiv = D[(pA != 0) | (pB != 0) | (pC != 0)]
print(D.corr().round(2).to_string())
print("Sharpe ročně (hrubě, celé období):", (D.mean() / D.std() * np.sqrt(252)).round(2).to_dict())
