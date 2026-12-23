"""Tým: S14f a modely, které po roce 2020 vydělávají, na jednom účtu minutu po minutě. Předregistrace docs/test-tym-prereg.md.
  python3 scripts/test_tym.py kontrola -> jen ověří, že minutový účet dává stejné denní výsledky jako dřívější testy (nic o týmu)
  python3 scripts/test_tym.py test     -> jeden společný běh -> vysledky/tym.json, vysledky/tym_dny.csv
  python3 scripts/test_tym.py dodatek  -> po testu, jen popis: challenge začatá každý měsíc a počet obchodů"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
from numba import njit
K = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(K / "scripts"))
import strazce_dat as SD, test_n20 as N, test_s14f as F, test_s43 as T  # noqa: E402
P = "docs/test-tym-prereg.md"; Z = N.Z; sh = Z.sh; M0 = N.RTH; VADER = ["Blackout", "Havoc", "Eclipse", "Tyrant X", "Revenant"]; PLUS = VADER + ["Reaper", "Bastion", "Sovereign", "Tyrant"]
A = ["S14f"] + VADER; B = A + ["S43"]


@njit
def cesta(T_, h, l, c, ND):
    """Obchody (den, směr, vstup, minuta vstupu, minuta konce, body, jednotek na bod, náklad v bodech) → účet po minutách při minimu, maximu a závěru + nominál. Minuty 0–389 = 9:30–15:59."""
    U = np.zeros((4, ND, 390), np.float32)
    for r in range(T_.shape[0]):
        i = int(T_[r, 0]); d, e, j, k, x, u, n = T_[r, 1], T_[r, 2], int(T_[r, 3]), int(T_[r, 4]), T_[r, 5], T_[r, 6], T_[r, 7]
        for q in range(j, 390):
            if q < k:
                U[0, i, q] += u * (d * (l[i, q] - e) - n); U[1, i, q] += u * (d * (h[i, q] - e) - n); U[2, i, q] += u * (d * (c[i, q] - e) - n); U[3, i, q] += u * d * c[i, q]
            else:
                for z in range(3): U[z, i, q] += u * (x - n)
    return U


def s14f(X):
    """Obchody S14f s časem vstupu a konce. Pravidla = test_s14f.den_obchody, výsledek se kontroluje proti s43_dny.csv."""
    S = F.S; S.OOS_END = pd.Timestamp("2026-11-30"); G = S.matice(S.nacti()); den = {d: i for i, d in enumerate(X["D"])}; ob = []; puv = S.den_obchody
    def zapis(o, h, l, c, v, cr, sig, pc, zp, cfd):
        ub = max(o[0], pc) * (1 + sig); lb = min(o[0], pc) * (1 - sig); cv = np.cumsum(v); vw = np.where(cv > 0, np.cumsum((h + l + c) / 3 * v) / np.maximum(cv, 1e-9), c); p = 0; r = []
        for t in S.DEC:
            k = t - 571; x = c[k]; ex = min(k + 1, 389); cil = 1 if x > max(ub[k], vw[k]) else (-1 if x < min(lb[k], vw[k]) else 0)
            if cil != p:
                if p: r.append((p, j, ex, o[j], o[ex], cr[j]))
                p, j = cil, ex
        if p: r.append((p, j, 389, o[j], c[389], cr[j]))
        ob.append(r); return puv(o, h, l, c, v, cr, sig, pc, zp, cfd)
    S.den_obchody = zapis
    try: d, _ = S.beh(G, naklad_x=.975 / (S.TICKY * S.TICK))
    finally: S.den_obchody = puv
    R = []
    for D, lev, r in zip(d.index, d.lev, ob):
        if D not in den: continue
        for p, j, k, e, x, cr in r: R.append((den[D], p, e, j, k, p * (x - e), lev / e, (N.BP * e if D < pd.Timestamp("2020") else 1.95 * e / cr)))
    return np.array(R, float), G, d


@njit
def _s43(o, h, l, A_, d):
    """S43: vstup 9:35, stop 0,25 A, cíl 1 A, po zisku 0,25 A stop na vstup, konec 15:55. Vrací výsledek a minutu konce."""
    e = o[5]; sl = e - d * .25 * A_; be = False
    for q in range(5, 385):
        a = l[q] if d > 0 else h[q]; b = h[q] if d > 0 else l[q]
        if d * (a - sl) <= 0: return d * ((sl if d * (o[q] - sl) > 0 else o[q]) - e), q
        if d * (b - e) >= A_: return A_, q
        if not be and d * (b - e) >= .25 * A_:
            be = True; sl = e
            if d * (a - e) <= 0: return 0., q
    return d * (o[385] - e), 385


def modely(X, jmena):
    """Účet každého modelu po minutách v jeho vlastních jednotkách: slovník jméno → pole [min, max, závěr, nominál] × den × minuta."""
    M = X["M"]; o, h, l, c = (M[k][:, M0:M0 + 390].copy() for k in range(4)); ND = len(X["D"]); nak = np.where(X["D"] < pd.Timestamp("2020"), N.BP * X["cena"], N.FTMO); V = json.loads((K / "vysledky/n20_otisk.json").read_text())["nejblizsi"]; U = {}
    for jm in jmena:
        if jm == "S14f": t, G, _ = s14f(X); g = {d: i for i, d in enumerate(G[0])}; ix = [g.get(d, 0) for d in X["D"]]; U[jm] = cesta(t, G[2][ix], G[3][ix], G[4][ix], ND); continue
        if jm == "S43":
            s = pd.read_csv(K / "vysledky/s43_dny.csv", index_col=0, parse_dates=True).smer.reindex(X["D"]).fillna(0).values; r = []; Ad = {v[0]: v[6] for v in T.dny("2010-06-01", "2026-11-30")}
            for i in np.flatnonzero(s): a = Ad[X["D"][i]]; x, k = _s43(o[i], h[i], l[i], a, s[i]); r.append((i, s[i], o[i, 5], 5, k, x, 1 / a, N.BP * o[i, 5] if X["D"][i] < pd.Timestamp("2020") else N.FTMO))
            U[jm] = cesta(np.array(r, float), l, h, c, ND); continue
        t = N.spust(X, jm, V[jm][0][4]); i = t[:, 0].astype(int); j = t[:, 5].astype(int) - M0; U[jm] = cesta(np.c_[i, t[:, 1], o[i, np.minimum(j, 389)], j, t[:, 6] - M0, t[:, 3], 1 / t[:, 2], nak[i]], l, h, c, ND)
    return U


def ucet(U, w):
    """Vážený součet modelů: denní výsledek, nejhorší okamžik dne, největší čistý a hrubý nominál (násobek účtu)."""
    S = sum(U[k][:3] * np.float32(v) for k, v in w.items()); d = S[2][:, -1].astype(float); m = np.minimum(np.minimum(S[0], S[1]).min(1), np.minimum(d, 0)).astype(float)
    n = sum(U[k][3] * np.float32(v) for k, v in w.items()); g = sum(abs(U[k][3]) * np.float32(v) for k, v in w.items()); return d, m, abs(n).max(1), g.max(1)


def kontrola(X, U):
    T_ = pd.read_csv(K / "vysledky/n20_dny.csv", index_col=0, parse_dates=True); s = pd.read_csv(K / "vysledky/s43_dny.csv", index_col=0, parse_dates=True); D = X["D"]; T_["S43"] = pd.concat([s.cbp[:"2019"], s.cist["2020":]]).reindex(D).fillna(0); o = {}
    for jm in U:
        r = U[jm][2][:, -1]; q = T_[jm].reindex(D).values; o[jm] = (round(float(np.corrcoef(r, q)[0, 1]), 5), int((abs(r - q) > .02 * q.std()).sum()))
    return o


@njit
def funded(r, w, v, paths, seed):
    """Rok na funded účtu bez výběrů, denní stop −2 %: podíl zrušených účtů (denní −3 %, celkem −10 %) a průměrný zisk přeživších i padlých v % (padlý = ztráta zisku, 0)."""
    np.random.seed(seed); nd = len(r); pad = 0; z = 0.
    for _ in range(paths):
        E = 1.; den = 0; ziv = True
        while den < 252 and ziv:
            s = np.random.randint(0, nd - 20)
            for j in range(s, s + 20):
                a, m = r[j] * v, w[j] * v
                if m <= -.02: a = m = -.0202
                if E * m <= -.03 or E + E * m <= .9: ziv = False; break
                E *= 1 + a; den += 1
                if den >= 252: break
        pad += not ziv; z += max(E - 1, 0.) if ziv else 0.
    return pad / paths, z / paths


def dd(x): e = 1 + np.cumsum(x); return float((e - np.maximum.accumulate(np.maximum(e, 1))).min())


def test():
    SD.zamek(P); [SD.otevri("nq_1m", z, P, "Tým " + t) for t in "AB" for z in ("OOS", "HOLDOUT")]
    X = N.data(); D = X["D"]; U = modely(X, ["S14f"] + PLUS + ["S43"]); kon = kontrola(X, U); print(kon); assert all(v[0] > .999 for v in kon.values()), kon
    od = np.asarray(D >= pd.Timestamp("2020")); sd = {k: float(U[k][2][od, -1].std()) for k in U}; ser = lambda x: pd.Series(x, D); o = {}; R = {}; rng = np.random.default_rng(51); nd = len(D)
    bl = [((rng.integers(0, nd, nd // 20 + 1)[:, None] + np.arange(20)).ravel()[:nd]) % nd for _ in range(2000)]; f = lambda x: x.mean() / x.std() * 252 ** .5
    por = sorted(VADER, key=lambda k: -sh(U[k][2][od, -1])); rov = lambda s: {k: 1 / sd[k] / len(s) for k in s}
    sest = {"S14f": rov(["S14f"]), "Tým A": rov(A), "Tým B": rov(B), "všech 9 v plusu + S14f + S43": rov(["S14f"] + PLUS + ["S43"]), "S14f polovina, 5 modelů polovina": {"S14f": .5 / sd["S14f"], **{k: .1 / sd[k] for k in VADER}}}
    for n in range(1, 5): sest["S14f + " + ", ".join(por[:n])] = rov(["S14f"] + por[:n])
    for k in U: sest.setdefault(k, rov([k]))
    za = None
    for nm, w in sest.items():
        d, m, net, gr = ucet(U, w); q = d[od].std(); d, m, net, gr = d / q, m / q, net / q, gr / q; R[nm] = (ser(d), ser(m)); x = R[nm][0]; y = x["2020":]; za = x if za is None else za; v = .0075
        p = np.array([f(d[i]) - f(za.values[i]) for i in bl]); ro = x.groupby(x.index.year).sum() * v * 100; me = y.groupby([y.index.year, y.index.month]).sum() * v * 100
        fu = {k: funded(R[nm][0][a:b].values, R[nm][1][a:b].values, v, 20000, 5) for k, a, b in (("2020-26", "2020", "2026"), ("2010-19", "2010", "2019"))}
        o[nm] = dict(sharpe_2010_19=sh(x[:"2019"]), sharpe_2020_26=sh(y), sharpe_2024_26=sh(x["2024":]), sharpe_2026_08_11=sh(x["2026-08":]), prinos_p=round(float((p <= 0).mean()), 3), korelace_s_S14f=round(float(y.corr(za["2020":])), 2), zisk_USD_rok_2020_26=round(float(y.mean()) * 252 * v * 1e5), zisk_USD_rok_2010_19=round(float(x[:"2019"].mean()) * 252 * v * 1e5),
                     propad_pct_2020_26=round(dd(y.values * v) * 100, 1), propad_pct_2010_19=round(dd(x[:"2019"].values * v) * 100, 1), nejhorsi_den_pct=round(float(y.min()) * v * 100, 2), nejhorsi_okamzik_pct=round(float(R[nm][1]["2020":].min()) * v * 100, 2), dnu_v_zisku=round(float((y > 0).mean()), 3), dnu_v_ztrate=round(float((y < 0).mean()), 3), mesicu_v_zisku=round(float((me > 0).mean()), 3), nejhorsi_mesic_pct=round(float(me.min()), 1),
                     roky_pct={int(k): round(float(z), 1) for k, z in ro.items()}, mesice_pct={f"{a}-{b:02d}": round(float(z), 2) for (a, b), z in me.items()}, ftmo_do_roka_pct={"2020-26": Z.sance(y.values, R[nm][1]["2020":].values), "2010-19": Z.sance(x[:"2019"].values, R[nm][1][:"2019"].values)},
                     funded_zrusen_do_roka_pct={k: round(z[0] * 100, 1) for k, z in fu.items()}, funded_prum_zisk_USD={k: round(z[1] * 1e5) for k, z in fu.items()}, nominal_max_cisty=round(float(np.max(net[od])) * .0125, 1), nominal_max_hruby=round(float(np.max(gr[od])) * .0125, 1), nominal_95pct_hruby=round(float(np.quantile(gr[od], .95)) * .0125, 1), bez_vyhody_ftmo_pct=Z.sance((y - y.mean()).values, (R[nm][1]["2020":] - y.mean()).values))
    # každý na plno: všechny modely týmu A ve velikosti, jakou má S14f sama
    d, m, *_ = ucet(U, {k: 1 / sd[k] for k in A}); y, w = d[od] * .0075, m[od] * .0075; fu = funded(d[od], m[od], .0075, 20000, 5)
    o["každý na plno (tým A)"] = dict(denni_vol_pct=round(float(y.std()) * 100, 2), zisk_USD_rok_na_papire=round(float(y.mean()) * 252e5), dnu_pod_minus3=int((w <= -.03).sum()), dnu_pod_minus2=int((w <= -.02).sum()), nejhorsi_den_pct=round(float(w.min()) * 100, 1), propad_pct=round(dd(y) * 100, 1), funded_zrusen_do_roka_pct=round(fu[0] * 100, 1), funded_prum_zisk_USD=round(fu[1] * 1e5))
    # srážka: modely mimo S14f mají poloviční výhodu
    J = pd.DataFrame({k: U[k][2][:, -1] / sd[k] for k in U}, D); Y = J["2020":]; H = Y.copy(); H[[k for k in H if k != "S14f"]] -= Y[[k for k in H if k != "S14f"]].mean() / 2; o["srážka na polovinu 2020-26"] = {n: sh(H[s].mean(axis=1)) for n, s in (("Tým A", A), ("Tým B", B))}
    # výběr bez znalosti budoucnosti
    T_ = pd.read_csv(K / "vysledky/n20_dny.csv", index_col=0, parse_dates=True).drop(columns="S14f"); T_ = T_.reindex(D).fillna(0); bez = []; kdo = {}
    for r in range(2014, 2027):
        L = T_[str(r - 3):str(r - 1)]; s = [k for k in T_ if sh(L[k]) > .3]; kdo[r] = s; a = J["S14f"][str(r - 3):str(r - 1)].std(); bez.append((J["S14f"][str(r)] / a + sum(T_[k][str(r)] / L[k].std() for k in s)) / (1 + len(s)))
    bez = pd.concat(bez); S = J["S14f"]["2014":]; o["výběr bez znalosti budoucnosti 2014-26"] = dict(kdo=kdo, tym=sh(bez), S14f=sh(S), tym_2020_26=sh(bez["2020":]), S14f_2020_26=sh(S["2020":]), tym_2014_19=sh(bez[:"2019"]), S14f_2014_19=sh(S[:"2019"]), roky_tym={int(k): sh(v) for k, v in bez.groupby(bez.index.year)}, roky_S14f={int(k): sh(v) for k, v in S.groupby(S.index.year)})
    o["korelace_2020_26"] = Y[B].corr().round(2).to_dict(); poz = {k: U[k][3] != 0 for k in B}; ps = sum(z.astype(int) for z in poz.values())[od]; o["soubeh"] = dict(kolik_naraz_prumer=round(float(ps[ps > 0].mean()), 2), minut_aspon_4=round(float((ps >= 4).mean()), 3), minut_nikdo=round(float((ps == 0).mean()), 3), nejhorsich_20_dnu_S14f={k: round(float(Y[k][Y.S14f.nsmallest(20).index].mean()), 2) for k in B}, nejlepsich_20_dnu_S14f={k: round(float(Y[k][Y.S14f.nlargest(20).index].mean()), 2) for k in B}, klidne_dny_S14f_0={k: round(float(Y[k][Y.S14f == 0].mean()), 3) for k in B})
    vb = o["výběr bez znalosti budoucnosti 2014-26"]; s0 = o["S14f"]
    SD.navrh("Tým", 8, "přehledové sestavy: přidávání po jednom 4, S14f polovina, všech 9, výběr po letech, každý na plno")
    for t in "AB":
        q = o["Tým " + t]; g = SD.zapis("Tým " + t, "nq_1m", "OOS", P, R["Tým " + t][0]["2019":"2025-11-30"]); q["strazce"] = {k: g[k] for k in ("n", "dsr", "verdikt")}
        q["latka"] = [bool(z) for z in (q["sharpe_2020_26"] >= s0["sharpe_2020_26"] + .1, q["sharpe_2010_19"] >= s0["sharpe_2010_19"] + .1, q["prinos_p"] < .1, all(q["ftmo_do_roka_pct"][k] >= s0["ftmo_do_roka_pct"][k] for k in s0["ftmo_do_roka_pct"]), vb["tym"] >= vb["S14f"], g["dsr"] >= .95)]
    pd.concat({**{k: v[0] for k, v in R.items() if k in ("S14f", "Tým A", "Tým B") or k in B}, "S14f nejhorší": R["S14f"][1], "Tým A nejhorší": R["Tým A"][1], "Tým B nejhorší": R["Tým B"][1], "bez budoucnosti": bez}, axis=1).round(5).to_csv(K / "vysledky/tym_dny.csv")
    o["poradi"] = por; (K / "vysledky/tym.json").write_text(json.dumps(o, ensure_ascii=False, indent=1)); print(json.dumps({k: {a: b for a, b in v.items() if a not in ("mesice_pct", "roky_pct")} if isinstance(v, dict) else v for k, v in o.items()}, ensure_ascii=False))



def start(r, w, i, rok=252):
    """První pokus o FTMO 2-Step od dne i ve skutečném pořadí dnů: 1,25 / 0,75 % denní vol, stop −2 %, denní −3 %, celkem −10 %, aspoň 4 dny. Vrací (stav, počet dnů)."""
    E = 1.; f = 0; n = 0
    for j in range(i, min(i + rok, len(r))):
        v = (.0125, .0075)[f]; a, m = r[j] * v, w[j] * v; n += r[j] != 0
        if m <= -.02: a = m = -.0202
        if E * m <= -.03 or E + E * m <= .9: return "padla", j - i + 1
        E *= 1 + a
        if E >= (1.10, 1.06)[f] and n >= 4:
            if f: return "prošla", j - i + 1
            f = 1; E = 1.; n = 0
    return ("nestihla rok" if i + rok <= len(r) else "běží"), 0


def dodatek():
    """Jen začátky, které mají před sebou celý rok dat (jinak by se počítaly jen rychlé konce)."""
    t = pd.read_csv(K / "vysledky/tym_dny.csv", index_col=0, parse_dates=True); p = np.flatnonzero(t.index.to_period("M") != np.r_[t.index.to_period("M")[:1], t.index.to_period("M")[:-1]]); o = json.loads((K / "vysledky/tym.json").read_text()); d = {}
    for k in ("S14f", "Tým A", "Tým B"):
        v = [(t.index[i].year, *start(t[k].values, t[k + " nejhorší"].values, i)) for i in p if i + 252 <= len(t)]; q = {}
        for nm, a, b in (("2020-26", 2020, 2026), ("2010-19", 2010, 2019)):
            z = [x for x in v if a <= x[0] <= b]; q[nm] = dict(startu=len(z), **{s_: sum(x[1] == s_ for x in z) for s_ in ("prošla", "padla", "nestihla rok")}, median_dnu=float(np.median([x[2] for x in z if x[1] == "prošla"])))
        d[k] = q
    X = N.data(); V = json.loads((K / "vysledky/n20_otisk.json").read_text())["nejblizsi"]; od = np.searchsorted(X["D"], pd.Timestamp("2020")); let = (len(X["D"]) - od) / 252; s = pd.read_csv(K / "vysledky/s43_dny.csv", index_col=0, parse_dates=True)["2020":]
    ob = {"S14f": round(s.n.sum() / let), "S43": round(int((s.smer != 0).sum()) / let), **{k: round(int((N.spust(X, k, V[k][0][4])[:, 0] >= od).sum()) / let) for k in VADER}}
    o["dodatek"] = dict(zacatky_kazdy_mesic=d, obchodu_rocne=ob); (K / "vysledky/tym.json").write_text(json.dumps(o, ensure_ascii=False, indent=1)); print(json.dumps(o["dodatek"], ensure_ascii=False, indent=1))

if __name__ == "__main__":
    if sys.argv[1:] in (["test"], ["dodatek"]): globals()[sys.argv[1]]()
    elif sys.argv[1:] == ["kontrola"]: X = N.data(); print(kontrola(X, modely(X, ["S14f"] + PLUS + ["S43"])))
    else: print(__doc__)
