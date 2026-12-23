"""Kdyby challenge začala v lednu 2026 (Duy 23. 12. 2026 3:33). Přehrání už viděných dat, ne nový test: nic se neladí ani nevybírá.
S14f = vysledky/rok_2026.json (nejdřív spusť scripts/rok_2026.py), S43 = zamčené pravidlo (docs/test-s43.md), leden–listopad Databento, prosinec Yahoo.
Pravidla FTMO 2-Step Swing: cíl 10 % a 6 %, denní ztráta 3 %, celková 10 % pevně, min. 4 dny. Velikosti a brzda: docs/pravidla-rizika-s30.md.
  python3 scripts/challenge_2026.py  -> vysledky/challenge_2026.json"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
K = Path(__file__).resolve().parent.parent; sys.path[:0] = [str(K / "scripts"), str(K / "paper")]
import test_s43 as T, s14_papir as P  # noqa: E402
sh = lambda x: round(float(np.mean(x) / np.std(x, ddof=1) * 252 ** .5), 2)


def s43_2026():
    n = T.Z.nacti("nq_1m", "2026-01-02", "2026-11-30"); hr = pd.Timestamp("2026-11-30 18:00", tz="America/New_York")
    y = P.bez_rolovani(pd.read_parquet(P.ARCHIV)).tz_convert("America/New_York"); y["kon"] = n.kon.iloc[-1]; sl = ["o", "h", "l", "c", "v", "kon"]
    t = T.beh(T.priprav(pd.concat([n.loc[n.index < hr, sl], y.loc[y.index >= hr, sl]]), "2026-01-02"), .3, .25, True)
    r = (t.hrube - t.nbody) * 4; return pd.DataFrame(dict(x=r, w=np.minimum((t.nejhorsi - t.nbody) * 4, r), n=(t.smer != 0).astype(int)))


def challenge(D, i, v1, v2, brzda=True, stop=2.0, pokusy=1):
    """D: x, w = výsledek a nejhorší okamžik dne v % při velikosti 1. Vrací seznam pokusů: (začátek, konec, stav, stav účtu v %)."""
    out = []; N = len(D); x, w, n = D.x.values, D.w.values, D.n.values; dny = D.index
    while i < N and len(out) < pokusy:
        z = i; faze = 1; E = 100.0; ob = 0; stav = "běží"; f1 = None
        while i < N:
            cil = 110 if faze == 1 else 106; v = (v1 if faze == 1 else v2) * (.5 if brzda and E >= cil - 2 else 1)
            a, m = v * x[i], v * w[i]
            if m <= -stop: a = m = -stop - .02
            den = i; i += 1
            if E * m / 100 <= -3: stav = "denní limit"; break
            if E * (1 + m / 100) <= 90: E *= 1 + m / 100; stav = "−10 %"; break
            E *= 1 + a / 100; ob += n[den] > 0
            if E >= cil and ob >= 4:
                if faze == 1: f1 = str(dny[den])[:10]; faze = 2; E = 100.0; ob = 0
                else: stav = "PROŠLA"; break
        out.append(dict(od=str(dny[z])[:10], do=str(dny[i - 1])[:10], faze=faze, stav=stav, ucet=round(E - 100, 1), faze1_hotova=f1))
        if stav == "PROŠLA": break
    return out


def main():
    d = pd.DataFrame(json.loads((K / "vysledky/rok_2026.json").read_text())["dny"]).set_index("d"); d.index = pd.to_datetime(d.index)
    A = pd.DataFrame(dict(x=d.nl, w=np.minimum(d.wl, d.nl), n=d.n)); B = s43_2026(); B.index = pd.to_datetime(B.index)
    h = pd.read_csv(K / "vysledky/s43_dny.csv", index_col=0, parse_dates=True); H = h["2019":"2025"]
    HA = pd.DataFrame(dict(x=100 * H.a, w=100 * H.aw, n=H.n)); HB = pd.DataFrame(dict(x=4 * H.b, w=4 * H.bw, n=(H.smer != 0).astype(int)))
    k = P.CH_K_DRIV; ks = k * HA.x.std() / HB.x.std()  # S43 na stejnou denní volatilitu jako S14f ve fázi 1, měřeno jen na 2019–2025
    def spoj(a, b):
        i = a.index.union(b.index); a, b = a.reindex(i).fillna(0), b.reindex(i).fillna(0); return pd.DataFrame(dict(x=a.x * k / 2 + b.x * ks / 2, w=a.w * k / 2 + b.w * ks / 2, n=a.n + b.n))
    s = 1.0 * k * HA.x.std() / spoj(HA, HB).x.std()
    mod = {"S14f": (A, HA, k), "S43 riziko 0,5 %": (B, HB, .5), "S43 stejně velká jako S14f": (B, HB, ks), "S14f + S43 napůl": (spoj(A, B), spoj(HA, HB), s)}
    o = dict(k_S14f=round(k, 3), riziko_S43_pct=round(float(ks), 2)); print(o)
    for nm, (x, hx, v) in mod.items():
        u = v * x.x; e = (1 + u.where(v * x.w > -2, -2.02) / 100).cumprod(); r = dict(rok_pct=round(float(e.iloc[-1] - 1) * 100, 1), propad=round(float((e / np.maximum(e.cummax(), 1) - 1).min()) * 100, 1), sharpe=sh(x.x), obchodu=int(x.n.sum()), nej5_dni_pct=round(float(u.nlargest(5).sum()), 1), soucet_pct=round(float(u.sum()), 1))
        r["mesice"] = {int(m): round(float(((1 + g / 100).prod() - 1) * 100), 1) for m, g in u.where(v * x.w > -2, -2.02).groupby(x.index.month)}
        r["od_ledna"] = challenge(x, 0, v, v * .8, pokusy=9)
        c = [challenge(x, i, v, v * .8)[0]["stav"] for i in range(len(x))]; r["podle_dne_zacatku"] = pd.Series(c).value_counts().to_dict()
        prv = x.index.month; r["zacatek_1_den_mesice"] = {int(m): (lambda q: f"{q['stav']} {q['do']} (fáze {q['faze']}, {q['ucet']:+})")(challenge(x, int(np.argmax(prv == m)), v, v * .8)[0]) for m in range(1, 13)}
        r["polovicni_velikost_od_ledna"] = challenge(x, 0, v / 2, v / 2 * .8, pokusy=9)
        r["leden_jinych_let"] = {y: (lambda q: f"{q['stav']} {q['do']} (fáze {q['faze']}, {q['ucet']:+})")(challenge(hx[str(y):], 0, v, v * .8)[0]) for y in range(2019, 2026)}
        r["roky_sharpe"] = {y: sh(hx.x[str(y)]) for y in range(2019, 2026)}; o[nm] = r
    (K / "vysledky/challenge_2026.json").write_text(json.dumps(o, ensure_ascii=False, indent=1)); print(json.dumps(o, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
