"""Test S7 „trend + carry s cílovou volatilitou“ podle předregistrace docs/strategie-s7-prereg.md
(pravidla docs/quant-playbook-s7.md, část B). Fáze A (S7), B (1 080 variant, plató, PBO, DSR), C (miliony scénářů).

Implementační upřesnění (zapsaná PŘED výsledky; dokumenty je neurčují přesně, vše ODHAD):
- Den = UTC den. Rozhodnutí se dělá z dat do konce dne d-1, obchod na open první minuty dne d (taker; limit s
  fallbackem z pravidla B7 neumíme ověřit → konzervativně taker). Výnos horizontu h = close(d-1)/close(d-1-h) - 1.
- Signál = průměr sgn(výnosů) přes horizonty. σ_EWMA = EWMA rozptyl denních log výnosů (poločas H), do d-1.
- Cílová denní vol na trh = (úroveň / 2,33) / √2 (při 1 trhu samotném stejná, aby sleeve = část portfolia).
  Váha_i = signál_i × cíl / σ_i. Funding filtr: včerejší denní funding f_i(d-1) proti pozici
  (long: f > k × |průměr 90 d|, short: f < −k × |průměr 90 d|) → ×0,5.
- Strop hodiny: Σ|w_i| × nejhorší dosavadní 60min |pohyb|_i ≤ 5 % (denní limit). Páka Σ|w_i| ≤ 2.
- Rebalanc: na open dne d, jen když |w_cíl − w_drženo| > práh × |w_drženo| (při w_drženo = 0 vždy).
  Váhy se drží jako množství (kusy); w_drženo = kusy × open / equity.
- Každých 25 dní od otevření: vše zavřít a znovu otevřít (náklad 2 × (taker + skluz + 5 bp)).
- Denní stop: když vnitrodenní equity (long hodnocený na low, short na high minuty) ≤ equity v 00:00 × (1 − 2,5 %),
  vše se zavře na tomto (horším) ocenění + taker + skluz + 5 bp; do konce dne flat.
- Žebřík: propad equity (konec dne) od maxima ≥ 2 % → ×0,8, ≥ 4 % → ×0,6, ≥ 6 % → flat 1 den (jednou za epizodu), pak ×0,6.
- Uzavřený obchod (pravidlo 30 dní) = den, kdy se pozice zmenšila, zavřela nebo otočila. Obchodní den = den s obchodem nebo v pozici.
- Pravidla firem (docs/prop-firmy.md): Hyro 2-Step 10 % + 5 %, denní 5 % z počátku (statický), max 10 % statický, min 4 dny,
  30 dní bez uzavřeného obchodu = konec. FTMO 2-Step 10 % + 5 %, denní 5 % počátečního zůstatku od začátku dne, max 10 %
  statický, min 4 dny (den UTC místo CE(S)T, ODHAD; FTMO krypto je CFD, náklady jako Binance = ODHAD).
  Propr Classic 2-Step: fáze 1 5 %, fáze 2 10 %, denní 5 % ze zůstatku na začátku dne, max 8 % trailing od maxima
  (konec dne), bez min. dnů. Limit 730 dní na fázi.
- MC: blokový bootstrap 20 dní (citlivost 10/40), dny nesou (výnos, vnitrodenní minimum, uzavřeno, aktivní).
  Bez výhody = denní výnosy a minima posunuté o −průměr aktivních dnů (drift 0, stejné vnitrodenní chování).
  Stres: 1× za cestu ve fázi 1 v náhodný den 0–179 se vloží jeden ze 4 dnů (12. 3. 2020, 19. 5. 2021, 9. 11. 2022, 10. 10. 2025):
  BTC+ETH long s mediánem OOS vah, minutová cesta dne, denní stop 2,5 % se plní na horší ceně minuty.
- Plató pro fázi C = varianty se stejnou úrovní rizika a směrem jako S7 a IS Sharpe ≥ 0,5; „medián plató“ = varianta
  s mediánem IS Sharpe v této množině (výběr jen z IS).
- Sousedé S7 = varianty lišící se v jednom z parametrů horizont/poločas/funding/rebalanc o jeden krok (riziko a směr stejné).
- PBO: CSCV, S = 16 bloků denních výnosů celého období, všechny C(16,8) dělení, výkon = Sharpe.
- Efektivní N mřížky = (Σλ)² / Σλ² z korelační matice denních výnosů variant. N projektu = N_eff mřížky + 100 (ODHAD za
  ~9 250 předchozích silně korelovaných pokusů); pro úplnost i DSR s raw N = 10 330.
"""
import io, zipfile, json, math, itertools, time, sys
from pathlib import Path
import numpy as np
import pandas as pd
from numba import njit, prange
from scipy import stats

KOREN = Path(__file__).resolve().parent.parent
D = KOREN / "data"; OUT = KOREN / "vysledky"; OUT.mkdir(exist_ok=True)
TAKER, SLIP, STOPSLIP = 0.00055, 0.0001, 0.0005
DEN0 = "2021-01-01"; SPLIT = "2024-01-01"
rng = np.random.default_rng(777)
MAX_DNI = 730


def nacti_1m(sym, slozka, cache):
    if cache.exists():
        return pd.read_parquet(cache)
    dily = []
    for p in sorted(slozka.glob(f"{sym}-1m-*.zip")):
        with zipfile.ZipFile(p) as z:
            raw = z.read(z.namelist()[0]).decode()
        if raw.startswith("open_time"):
            raw = raw.split("\n", 1)[1]
        x = pd.read_csv(io.StringIO(raw), header=None, usecols=[0, 1, 2, 3, 4]); x.columns = ["t", "o", "h", "l", "c"]
        dily.append(x)
    df = pd.concat(dily).drop_duplicates("t").sort_values("t")
    df.index = pd.to_datetime(df.pop("t"), unit="ms", utc=True)
    plny = pd.date_range(df.index[0], df.index[-1], freq="1min")
    print(sym, "chybí minut", len(plny.difference(df.index)), flush=True)
    df = df.reindex(plny); df["c"] = df["c"].ffill()
    for k in "ohl":
        df[k] = df[k].fillna(df["c"])
    df.to_parquet(cache)
    return df


def nacti_funding(slozka, index):
    dily = []
    for p in sorted(slozka.glob("*.zip")):
        with zipfile.ZipFile(p) as z:
            raw = z.read(z.namelist()[0]).decode()
        if raw.startswith("calc_time"):
            raw = raw.split("\n", 1)[1]
        dily.append(pd.read_csv(io.StringIO(raw), header=None, usecols=[0, 2]))
    f = pd.concat(dily)
    t = pd.to_datetime(f[0] // 60000 * 60000, unit="ms", utc=True)
    return pd.Series(f[2].values, index=t).groupby(level=0).sum().reindex(index).fillna(0)


ZDROJE = {"BTC": ("BTCUSDT", "futures", "funding", "btcusdt_1m_perp.parquet"),
          "ETH": ("ETHUSDT", "eth_futures", "eth_funding", "ethusdt_1m_perp.parquet"),
          "SOL": ("SOLUSDT", "sol_futures", "sol_funding", "solusdt_1m_perp.parquet")}


def trh(jm):
    sym, kl, fu, cache = ZDROJE[jm]
    m = nacti_1m(sym, D / "raw" / kl, D / cache)
    m = m.loc[DEN0:"2026-11-30 23:59"]
    f = nacti_funding(D / "raw" / fu, m.index)
    return m, f


def priprav(trhy):
    """Společná minutová osa (průnik), denní rysy na trh."""
    ms = {j: trh(j) for j in trhy}
    idx = ms[trhy[0]][0].index
    for j in trhy[1:]:
        idx = idx.intersection(ms[j][0].index)
    A = {}
    for k in "ohlc":
        A[k] = np.stack([ms[j][0][k].reindex(idx).values for j in trhy], axis=1).astype(np.float64)
    A["fund"] = np.stack([ms[j][1].reindex(idx).values for j in trhy], axis=1).astype(np.float64)
    dny = idx.normalize()
    den_uniq = pd.DatetimeIndex(dny.unique())
    t_min = idx.values.astype("datetime64[m]").astype(np.int64)
    dstart = np.searchsorted(t_min, den_uniq.values.astype("datetime64[m]").astype(np.int64)).astype(np.int64)
    denni = {}
    for i, j in enumerate(trhy):
        s = pd.Series(A["c"][:, i], index=idx)
        denni[j] = dict(c=s.resample("1D").last().reindex(den_uniq).values,
                        f=pd.Series(A["fund"][:, i], index=idx).resample("1D").sum().reindex(den_uniq).values,
                        hod=pd.Series(A["c"][:, i], index=idx).pct_change(60).abs().values)
    # nejhorší dosavadní 60min pohyb do konce dne d-1
    worst = np.zeros((len(den_uniq), len(trhy)))
    for i, j in enumerate(trhy):
        h = pd.Series(denni[j]["hod"], index=idx).resample("1D").max().reindex(den_uniq).fillna(0).values
        worst[:, i] = np.maximum.accumulate(np.r_[0.0, h[:-1]])
    return dict(trhy=trhy, A=A, dstart=dstart, dny=den_uniq, denni=denni, worst=worst)


def cilove_vahy(P, horiz, polocas, fprah, uroven, jen_long, posun=0):
    """Cílové váhy w[d, i] (známé na open dne d) před žebříkem, + flag funding."""
    nd = len(P["dny"]); nt = len(P["trhy"])
    W = np.zeros((nd, nt))
    cil = (uroven / 2.33) / math.sqrt(2)
    lam = 1 - 0.5 ** (1 / polocas)
    for i, j in enumerate(P["trhy"]):
        c = pd.Series(P["denni"][j]["c"])
        sig = sum(np.sign(c / c.shift(h) - 1).fillna(0) for h in horiz) / len(horiz)
        lr = np.log(c).diff()
        sd = np.sqrt((lr ** 2).ewm(alpha=lam, adjust=False, min_periods=20).mean())
        w = sig * cil / sd
        f = pd.Series(P["denni"][j]["f"]); fm = f.rolling(90, min_periods=30).mean().abs()
        if fprah is not None:
            proti = ((w > 0) & (f > fprah * fm)) | ((w < 0) & (f < -fprah * fm))
            w = w.where(~proti, w * 0.5)
        if jen_long:
            w = w.clip(lower=0)
        w = w.shift(1)  # známé na open dne d
        ok = c.shift(1).notna() & (np.arange(nd) > max(horiz))
        w = w.where(ok, 0).fillna(0).values
        if posun:
            w = np.roll(w, posun)
        W[:, i] = w
    # strop hodiny a páky
    expo = (np.abs(W) * P["worst"]).sum(1)
    k1 = np.where(expo > 0.05, 0.05 / np.maximum(expo, 1e-12), 1.0)
    W *= k1[:, None]
    g = np.abs(W).sum(1); k2 = np.where(g > 2, 2 / np.maximum(g, 1e-12), 1.0)
    return W * k2[:, None]


@njit(cache=False)
def simuluj(o, h, l, c, fund, dstart, W, prah, zebrik_on, stop_on, reopen_dni, stopslip):
    nd = len(dstart); nmin = o.shape[0]; nt = o.shape[1]
    q = np.zeros(nt); cash = 1.0
    eqc = np.zeros(nd); eqmin = np.zeros(nd); zav = np.zeros(nd, np.bool_); akt = np.zeros(nd, np.bool_)
    peak = 1.0; spust6 = False; pauza = -1; otevreno = -1; obrat = 0.0
    for d in range(nd):
        s = dstart[d]; e = dstart[d + 1] if d + 1 < nd else nmin
        E0 = cash
        for i in range(nt):
            E0 += q[i] * o[s, i]
        # žebřík
        k = 1.0
        if zebrik_on:
            dd = 1 - E0 / peak
            if dd >= 0.04:
                k = 0.6
            elif dd >= 0.02:
                k = 0.8
            if d <= pauza:
                k = 0.0
        cil = np.zeros(nt)
        for i in range(nt):
            cil[i] = W[d, i] * k
        # vynucené zavření a znovuotevření
        drzi = False
        for i in range(nt):
            if q[i] != 0:
                drzi = True
        if drzi and otevreno >= 0 and d - otevreno >= reopen_dni:
            for i in range(nt):
                if q[i] != 0:
                    cash += q[i] * o[s, i] - abs(q[i]) * o[s, i] * (TAKER + SLIP + stopslip)
                    obrat += abs(q[i]) * o[s, i]
                    q[i] = 0.0
            zav[d] = True; otevreno = -1
        # rebalanc
        E = cash
        for i in range(nt):
            E += q[i] * o[s, i]
        zmena = False
        for i in range(nt):
            wd = q[i] * o[s, i] / E
            if abs(cil[i] - wd) > prah * abs(wd) or (wd == 0 and cil[i] != 0) or (cil[i] == 0 and wd != 0):
                if abs(cil[i] - wd) > 1e-9:
                    nq = cil[i] * E / o[s, i]
                    dq = nq - q[i]
                    if abs(nq) < abs(q[i]) or nq * q[i] < 0:
                        zav[d] = True
                    cash -= dq * o[s, i] + abs(dq) * o[s, i] * (TAKER + SLIP)
                    obrat += abs(dq) * o[s, i]
                    q[i] = nq; zmena = True
        drzi = False
        for i in range(nt):
            if q[i] != 0:
                drzi = True
        if drzi and otevreno < 0:
            otevreno = d
        if not drzi:
            otevreno = -1
        if zmena or drzi:
            akt[d] = True
        mn = E0
        # minuty
        if drzi:
            for m in range(s, e):
                for i in range(nt):
                    if fund[m, i] != 0.0:
                        cash -= q[i] * o[m, i] * fund[m, i]
                horsi = cash
                for i in range(nt):
                    px = l[m, i] if q[i] > 0 else h[m, i]
                    horsi += q[i] * px
                if horsi < mn:
                    mn = horsi
                if stop_on and horsi <= E0 * (1 - 0.025):
                    for i in range(nt):
                        if q[i] != 0:
                            px = l[m, i] if q[i] > 0 else h[m, i]
                            cash += q[i] * px - abs(q[i]) * px * (TAKER + SLIP + stopslip)
                            obrat += abs(q[i]) * px
                            q[i] = 0.0
                    zav[d] = True; otevreno = -1
                    if cash < mn:
                        mn = cash
                    break
        Ec = cash
        for i in range(nt):
            Ec += q[i] * c[e - 1, i]
        eqc[d] = Ec; eqmin[d] = min(mn, Ec)
        if Ec > peak:
            peak = Ec; spust6 = False
        if zebrik_on and (not spust6) and 1 - Ec / peak >= 0.06:
            spust6 = True; pauza = d + 1
            # flat: zavřít na close
            for i in range(nt):
                if q[i] != 0:
                    cash += q[i] * c[e - 1, i] - abs(q[i]) * c[e - 1, i] * (TAKER + SLIP)
                    q[i] = 0.0
            zav[d] = True; otevreno = -1
            eqc[d] = cash; eqmin[d] = min(eqmin[d], cash)
    return eqc, eqmin, zav, akt, obrat


def denni(eqc, eqm):
    prev = np.r_[1.0, eqc[:-1]]
    return eqc / prev - 1, eqm / prev - 1


def stat(r, rmin, mask):
    x = r[mask]; xm = rmin[mask]
    eq = np.cumprod(1 + x)
    pk = np.maximum.accumulate(np.r_[1.0, eq])[:-1]
    vnitro = pk * 0 + np.r_[1.0, eq[:-1]] * (1 + xm)
    dd = float(np.max(1 - np.minimum(eq, vnitro) / np.maximum(pk, 1e-12)))
    roky = len(x) / 365.25
    return dict(sharpe=float(x.mean() / x.std() * math.sqrt(365)) if x.std() > 0 else 0.0,
                cagr=float((eq[-1] ** (1 / roky) - 1) * 100), maxdd=dd * 100,
                vol_rok=float(x.std() * math.sqrt(365) * 100), nejhorsi_den=float(xm.min() * 100),
                nejlepsi_den=float(x.max() * 100))


def beh(P, horiz=(20, 60, 120), polocas=20, fprah=2.0, prah=0.10, uroven=0.01, jen_long=False, posun=0,
        zebrik=True, stop=True, trhy_idx=None, stopslip=STOPSLIP):
    W = cilove_vahy(P, horiz, polocas, fprah, uroven, jen_long, posun)
    A = P["A"]
    if trhy_idx is not None:
        W = W[:, trhy_idx]; A = {k: v[:, trhy_idx] for k, v in A.items()}
    eqc, eqm, zav, akt, obrat = simuluj(A["o"], A["h"], A["l"], A["c"], A["fund"], P["dstart"], np.ascontiguousarray(W),
                                        prah, zebrik, stop, 25, stopslip)
    r, rmin = denni(eqc, eqm)
    return r, rmin, zav, akt, W


# ---------------- Monte Carlo ----------------
FIRMY = {"HyroTrader": dict(cile=(0.10, 0.05), denni=0.05, denni_typ=0, maxz=0.10, trailing=False, min_dni=4, d30=True),
         "FTMO": dict(cile=(0.10, 0.05), denni=0.05, denni_typ=0, maxz=0.10, trailing=False, min_dni=4, d30=False),
         "Propr": dict(cile=(0.05, 0.10), denni=0.05, denni_typ=1, maxz=0.08, trailing=True, min_dni=0, d30=False)}


@njit(parallel=True, cache=False)
def mc(r, rmin, zav, akt, paths, blok, c1, c2, denni, denni_typ, maxz, trailing, min_dni, d30, stres, stres_on, seed,
       bez_denniho):
    nd = len(r)
    ok = np.zeros(paths, np.bool_); f1 = np.zeros(paths, np.bool_); dni1 = np.zeros(paths); duvod = np.zeros(paths, np.int8)
    for p in prange(paths):
        np.random.seed(seed + p)
        prosel = True
        for faze in range(2):
            cil = 1 + (c1 if faze == 0 else c2)
            E = 1.0; peak = 1.0; od = 0; bez = 0; den = 0; hotovo = False; selhal = False
            stres_den = np.random.randint(0, 180) if (stres_on and faze == 0) else -1
            stres_k = np.random.randint(0, len(stres))
            while den < MAX_DNI and not hotovo and not selhal:
                st = np.random.randint(0, nd - blok)
                for j in range(blok):
                    i = st + j
                    if den == stres_den:
                        x = stres[stres_k]; xm = stres[stres_k]; z = True; a = True
                    else:
                        x = r[i]; xm = rmin[i]; z = zav[i]; a = akt[i]
                    E0 = E
                    mn = E0 * (1 + xm)
                    lim = (E0 - denni) if denni_typ == 0 else E0 * (1 - denni)
                    if (not bez_denniho) and mn <= lim:
                        selhal = True; duvod[p] = 1
                        break
                    dno = (peak - maxz) if trailing else (1 - maxz)
                    if mn <= dno:
                        selhal = True; duvod[p] = 2
                        break
                    E = E0 * (1 + x)
                    if E > peak:
                        peak = E
                    if a or z:
                        od += 1
                    if z:
                        bez = 0
                    else:
                        bez += 1
                    if d30 and bez > 30:
                        selhal = True; duvod[p] = 3
                        break
                    den += 1
                    if E >= cil and od >= min_dni:
                        hotovo = True
                        break
                    if den >= MAX_DNI:
                        break
            if not hotovo:
                prosel = False
                if not selhal:
                    duvod[p] = 4
                break
            if faze == 0:
                f1[p] = True; dni1[p] = den
        ok[p] = prosel
    return ok, f1, dni1, duvod


def mc_souhrn(ok, f1, dni1, duvod):
    n = len(ok); p = ok.mean(); ci = 1.96 * math.sqrt(p * (1 - p) / n)
    return dict(p_projiti=float(p * 100), ci95=float(ci * 100), p_faze1=float(f1.mean() * 100),
                median_dni_faze1=float(np.median(dni1[f1])) if f1.any() else None,
                p_denni_limit=float((duvod == 1).mean() * 100), p_max_limit=float((duvod == 2).mean() * 100),
                p_30dni=float((duvod == 3).mean() * 100), p_cas=float((duvod == 4).mean() * 100))


def bariera(mu, sig, a, b):
    if abs(mu) < 1e-12:
        return a / (a + b)
    k = 2 * mu / sig ** 2
    return (1 - math.exp(k * a)) / (math.exp(-k * b) - math.exp(k * a))


def stres_dny(Wmed):
    """Ztráta 4 stres dnů pro long BTC+ETH s mediánem vah, denní stop 2,5 %."""
    out = {}
    dny = {"2020-03-12": "stres", "2021-05-19": None, "2022-11-09": None, "2025-10-10": None}
    for den in dny:
        cesty = []
        for k, sym in enumerate(("BTCUSDT", "ETHUSDT")):
            if den.startswith("2020"):
                with zipfile.ZipFile(D / "raw" / "stres" / f"{sym}-1m-2020-03.zip") as z:
                    raw = z.read(z.namelist()[0]).decode()
                if raw.startswith("open_time"):
                    raw = raw.split("\n", 1)[1]
                x = pd.read_csv(io.StringIO(raw), header=None, usecols=[0, 1, 2, 3, 4]); x.columns = ["t", "o", "h", "l", "c"]
                x.index = pd.to_datetime(x.pop("t"), unit="ms", utc=True)
            else:
                x = pd.read_parquet(D / ZDROJE[sym[:3]][3])
            x = x.loc[den:den + " 23:59"]
            cesty.append(x)
        o0 = np.array([cesty[0].o.iloc[0], cesty[1].o.iloc[0]])
        low = np.stack([cesty[0].l.values / o0[0] - 1, cesty[1].l.values / o0[1] - 1], 1)
        cl = np.stack([cesty[0].c.values / o0[0] - 1, cesty[1].c.values / o0[1] - 1], 1)
        p_low = low @ Wmed
        hit = np.flatnonzero(p_low <= -0.025)
        if len(hit):
            ztr = p_low[hit[0]] - np.abs(Wmed).sum() * (TAKER + SLIP + STOPSLIP)
        else:
            ztr = (cl[-1] @ Wmed)
        out[den] = float(ztr)
    return out


def pbo_cscv(R, S=16):
    T = R.shape[0] // S * S; R = R[:T]
    bl = np.array_split(np.arange(T), S)
    mu = np.stack([R[b].mean(0) for b in bl]); s2 = np.stack([(R[b] ** 2).mean(0) for b in bl])
    log = []
    for comb in itertools.combinations(range(S), S // 2):
        ins = np.zeros(S, bool); ins[list(comb)] = True
        def sh(mask):
            m = mu[mask].mean(0); v = s2[mask].mean(0) - m ** 2
            return m / np.sqrt(np.maximum(v, 1e-18))
        si, so = sh(ins), sh(~ins)
        n = int(np.argmax(si))
        rank = (so < so[n]).sum() + 0.5 * ((so == so[n]).sum() - 1)
        w = (rank + 1) / (len(so) + 1)
        log.append(math.log(w / (1 - w)))
    log = np.array(log)
    return float((log <= 0).mean()), log


def dsr(r, sr_var, N):
    T = len(r); sr = r.mean() / r.std()
    g3 = stats.skew(r); g4 = stats.kurtosis(r, fisher=False); em = 0.5772156649
    sr0 = math.sqrt(sr_var) * ((1 - em) * stats.norm.ppf(1 - 1 / N) + em * stats.norm.ppf(1 - 1 / (N * math.e)))
    return float(stats.norm.cdf((sr - sr0) * math.sqrt(T - 1) / math.sqrt(1 - g3 * sr + (g4 - 1) / 4 * sr * sr))), float(sr0 * math.sqrt(365))


def main():
    t0 = time.time()
    P = priprav(["BTC", "ETH"])
    dny = P["dny"]; is_m = np.asarray(dny < SPLIT); oos_m = ~is_m
    vys = {"fazeA": {}, "fazeB": {}, "fazeC": {}}
    # ---------- Fáze A ----------
    zaklad = {}
    for u in (0.01, 0.015, 0.02):
        r, rmin, zav, akt, W = beh(P, uroven=u)
        zaklad[u] = (r, rmin, zav, akt, W)
        rb = beh(P, uroven=u, trhy_idx=[0]); re = beh(P, uroven=u, trhy_idx=[1])
        vys["fazeA"][f"{u*100:g} %"] = dict(
            portfolio_IS=stat(r, rmin, is_m), portfolio_OOS=stat(r, rmin, oos_m),
            BTC_OOS=stat(rb[0], rb[1], oos_m), ETH_OOS=stat(re[0], re[1], oos_m),
            BTC_IS=stat(rb[0], rb[1], is_m), ETH_IS=stat(re[0], re[1], is_m),
            dni_v_pozici_pct=float(akt.mean() * 100), max_mezera_bez_uzavreni=int(np.diff(np.flatnonzero(zav)).max()))
        print("A", u, vys["fazeA"][f"{u*100:g} %"]["portfolio_OOS"], f"{time.time()-t0:.0f}s", flush=True)
    # SOL holdout
    try:
        PS = priprav(["BTC", "SOL"])
        rs = beh(PS, uroven=0.01, trhy_idx=[1])
        ms = np.asarray(PS["dny"] >= DEN0)
        vys["fazeA"]["SOL_holdout_celé"] = stat(rs[0], rs[1], ms)
        vys["fazeA"]["SOL_holdout_OOS"] = stat(rs[0], rs[1], np.asarray(PS["dny"] >= SPLIT))
    except Exception as e:
        vys["fazeA"]["SOL_holdout"] = f"chyba {e}"
    # stres náklady: skluz stopů a vynucených zavření 20 a 50 bp
    for ss in (0.002, 0.005):
        r, rmin, *_ = beh(P, uroven=0.01, stopslip=ss)
        vys["fazeA"][f"stres_skluz_{ss*1e4:g}bp_OOS"] = stat(r, rmin, oos_m)
    # permutace (portfolio 1 %)
    r1 = zaklad[0.01][0]; sh0 = stat(r1, zaklad[0.01][1], oos_m)["sharpe"]
    perm = []
    for _ in range(1000):
        sft = int(rng.integers(60, len(dny) - 60))
        rp = beh(P, uroven=0.01, posun=sft)
        perm.append(stat(rp[0], rp[1], oos_m)["sharpe"])
    vys["fazeA"]["p_permutace_OOS"] = float((np.array(perm) >= sh0).mean())
    print("perm", vys["fazeA"]["p_permutace_OOS"], f"{time.time()-t0:.0f}s", flush=True)
    # ---------- Fáze B ----------
    H = [(10, 40, 80), (20, 60, 120), (30, 90, 180), (20, 60), (60, 120, 240)]
    HL = [10, 20, 40]; FP = [None, 1.5, 2.0, 3.0]; TH = [0.0, 0.10, 0.25]; U = [0.01, 0.015, 0.02]; LS = [False, True]
    radky = []; Rmat = []
    for hz, hl, fp, th, u, jl in itertools.product(H, HL, FP, TH, U, LS):
        r, rmin, zav, akt, W = beh(P, hz, hl, fp, th, u, jl)
        a = stat(r, rmin, is_m); b = stat(r, rmin, oos_m)
        radky.append(dict(horiz="/".join(map(str, hz)), polocas=hl, funding=("žádný" if fp is None else fp), prah=th,
                          uroven=u, jen_long=jl, **{f"is_{k}": v for k, v in a.items()}, **{f"oos_{k}": v for k, v in b.items()}))
        Rmat.append(r)
    df = pd.DataFrame(radky); df.to_csv(OUT / "s7_mrizka.csv", index=False)
    Rmat = np.stack(Rmat, 1)
    print("B hotovo", f"{time.time()-t0:.0f}s", flush=True)
    pbo, logity = pbo_cscv(Rmat)
    C = np.corrcoef(Rmat[np.asarray(dny >= "2021-06-01")].T); lam = np.linalg.eigvalsh(np.nan_to_num(C))
    neff = float(lam.sum() ** 2 / (lam ** 2).sum())
    sr_var = float(np.var(df.is_sharpe / math.sqrt(365), ddof=1))
    rA, rminA = zaklad[0.01][0], zaklad[0.01][1]
    d_eff, prah_eff = dsr(rA[oos_m], sr_var, neff + 100)
    d_raw, prah_raw = dsr(rA[oos_m], sr_var, 10330)
    # sousedé S7
    def je_s7(x):
        return x.horiz == "20/60/120" and x.polocas == 20 and x.funding == 2.0 and x.prah == 0.10
    poradi = dict(horiz=["10/40/80", "20/60/120", "30/90/180", "20/60", "60/120/240"], polocas=HL,
                  funding=["žádný", 1.5, 2.0, 3.0], prah=TH)
    s7 = dict(horiz="20/60/120", polocas=20, funding=2.0, prah=0.10)
    sous = []
    for p, hod in poradi.items():
        ix = hod.index(s7[p])
        for j in (ix - 1, ix + 1):
            if 0 <= j < len(hod):
                q = dict(s7); q[p] = hod[j]; sous.append(q)
    sel = []
    for q in sous:
        m = (df.horiz == q["horiz"]) & (df.polocas == q["polocas"]) & (df.funding.astype(str) == str(q["funding"])) & \
            (df.prah == q["prah"]) & (df.uroven == 0.01) & (~df.jen_long)
        sel.append(float(df[m].oos_sharpe.iloc[0]))
    vys["fazeB"] = dict(variant=len(df), podil_oos_sharpe_kladny=float((df.oos_sharpe > 0).mean() * 100),
                        podil_oos_sharpe_0_7=float((df.oos_sharpe >= 0.7).mean() * 100), pbo=pbo,
                        n_eff_mrizky=neff, dsr_neff_plus100=d_eff, sharpe_prah_neff=prah_eff, dsr_raw_10330=d_raw,
                        sharpe_prah_raw=prah_raw, sousedu=len(sel), sousede_oos_sharpe=sel,
                        podil_sousedu_0_5=float(np.mean(np.array(sel) >= 0.5) * 100),
                        median_oos_sharpe=float(df.oos_sharpe.median()), median_is_sharpe=float(df.is_sharpe.median()))
    # heatmapy (tabulky) – průměr OOS Sharpe po dvojicích
    hm = {}
    for a_, b_ in (("horiz", "polocas"), ("horiz", "funding"), ("polocas", "prah"), ("horiz", "jen_long")):
        hm[f"{a_}×{b_}"] = df.assign(funding=df.funding.astype(str)).pivot_table(index=a_, columns=b_, values="oos_sharpe", aggfunc="mean").round(2)
    pd.concat(hm, names=["dvojice"]).to_csv(OUT / "s7_heatmapy.csv")
    print("B", vys["fazeB"], f"{time.time()-t0:.0f}s", flush=True)
    # medián plató (výběr jen z IS)
    plato = {}
    for u in U:
        m = (df.uroven == u) & (~df.jen_long) & (df.is_sharpe >= 0.5)
        sub = df[m].sort_values("is_sharpe")
        if len(sub):
            row = sub.iloc[len(sub) // 2]
            plato[u] = row
    # ---------- Fáze C ----------
    Wmed = np.median(np.abs(zaklad[0.01][4][oos_m]), 0)
    stres = stres_dny(Wmed)
    vys["fazeC"]["stres_dny_ztrata_pct_pri_1pct"] = {k: v * 100 for k, v in stres.items()}
    PATHS = 1_000_000
    for u in U:
        kandidati = {"S7": zaklad[u]}
        if u in plato:
            pr = plato[u]
            hz = tuple(int(x) for x in pr.horiz.split("/"))
            fp = None if pr.funding == "žádný" else float(pr.funding)
            kandidati["medián plató"] = beh(P, hz, int(pr.polocas), fp, float(pr.prah), u, False)
            vys["fazeC"][f"plato_{u*100:g}%"] = dict(horiz=pr.horiz, polocas=int(pr.polocas), funding=str(pr.funding), prah=float(pr.prah),
                                                    is_sharpe=float(pr.is_sharpe), oos_sharpe=float(pr.oos_sharpe))
        Wm = np.median(np.abs(zaklad[u][4][oos_m]), 0)
        st_u = np.array(list(stres_dny(Wm).values()))
        for kn, (r, rmin, zav, akt, W) in kandidati.items():
            ro, rmo, zo, ao = r[oos_m], rmin[oos_m], zav[oos_m], akt[oos_m]
            aktivni = ao | zo
            mu_a = ro[aktivni].mean()
            r0 = np.where(aktivni, ro - mu_a, ro); rm0 = np.where(aktivni, rmo - mu_a, rmo)
            for fn, F in FIRMY.items():
                for typ, (rr, rrm, st_on) in {"strategie": (ro, rmo, False), "bez výhody": (r0, rm0, False),
                                             "se stresem": (ro, rmo, True)}.items():
                    ok, f1, d1, du = mc(rr, rrm, zo, ao, PATHS, 20, F["cile"][0], F["cile"][1], F["denni"], F["denni_typ"],
                                        F["maxz"], F["trailing"], F["min_dni"], F["d30"], st_u, st_on, 12345, False)
                    vys["fazeC"][f"{kn} | riziko {u*100:g} % | {fn} | {typ}"] = mc_souhrn(ok, f1, d1, du)
                if fn == "HyroTrader" and kn == "S7":
                    for bl in (10, 40):
                        ok, f1, d1, du = mc(ro, rmo, zo, ao, PATHS, bl, 0.10, 0.05, 0.05, 0, 0.10, False, 4, True, st_u, False, 999, False)
                        vys["fazeC"][f"S7 | riziko {u*100:g} % | HyroTrader | blok {bl}"] = mc_souhrn(ok, f1, d1, du)
                    # kontrola bariérou: fáze 1, bez denního limitu a pravidla 30 dní
                    ok, f1, d1, du = mc(ro, rmo, zo, ao, 200_000, 20, 0.10, 0.05, 0.05, 0, 0.10, False, 0, False, st_u, False, 4242, True)
                    mu, sg = ro.mean(), ro.std()
                    vys["fazeC"][f"S7 | riziko {u*100:g} % | kontrola bariérou"] = dict(
                        vzorec_faze1=bariera(mu, sg, 0.10, 0.10) * 100, mc_faze1_bez_denniho_a_30d=float(f1.mean() * 100))
            print("C", u, kn, f"{time.time()-t0:.0f}s", flush=True)
    json.dump(vys, open(OUT / "s7_souhrn.json", "w"), indent=1, ensure_ascii=False, default=float)
    print("hotovo", f"{time.time()-t0:.0f}s")


if __name__ == "__main__":
    main()
