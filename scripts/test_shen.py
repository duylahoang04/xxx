"""Test: přežil edge večerního momenta BTC (Shen, Urquhart, Wang 2022) po roce 2020?

Pravidla PŘEDEM pevně dané (pre-registrace v docs/nejlepsi-strategie.md, sekce 2 a 6):
  časy = New York (ET, s letním časem; Shen: "EST", konec obchodního dne 17:00 = pauza CME)
  ONFH = cena(10:00 ET) / cena(17:00 ET předchozího dne) - 1   (open 9:30 ET + 30 min; Shen open nedefinuje)
  SLH  = cena(16:30) / cena(16:00) - 1
  LH   = cena(17:00) / cena(16:30) - 1   (to, co obchodujeme)
  kombinace: long když ONFH > 0 a SLH < 0; short když ONFH <= 0 a SLH >= 0; jinak nic (Shen rov. 7-8)
  cena(t) = open 1min svíčky začínající v čase t.

Náklady (2 scénáře):
  MAKER: limit na cenu(16:30); plněno jen když cena do 5 min projde limitem aspoň o 1 tick
         (low < limit pro long, high > limit pro short), jinak obchod NENÍ (F11). Poplatek 0,02 %/stranu,
         výstup také maker 0,02 %, navíc 1 bp za nepříznivý výběr (Albers 2025). Pokud se vstup plní
         později, vstupní cena zůstává limit (to je smysl limitu).
  TAKER: vstup i výstup trhem, 0,055 %/stranu (Bybit perp taker) = 11 bps round-trip.
  Slippage: odmocninový zákon (Donier & Bonart 2015) impact = Y * sigma_den * sqrt(Q / V_den), Y = 1,
         Q = 100 000 USD, sigma a V z předchozích 30 dní. Účtuje se na vstupu i výstupu (u MAKER jen na výstupu? ne:
         maker nemá impact, ale konzervativně ho účtujeme na obou stranách v obou scénářích).

Rozdělení: in-sample 2021-01-01..2023-12-31, out-of-sample 2024-01-01..2026-11-30.
Použití: python -I scripts/test_shen.py spot|futures
"""
import io, sys, zipfile, json
from pathlib import Path
import numpy as np
import pandas as pd

KOREN = Path(__file__).resolve().parent.parent
TRH = sys.argv[1] if len(sys.argv) > 1 else "futures"
# druhý výklad Shenova "EST": pevný UTC-5 bez letního času (doplněno až po prvním výsledku -> počítá se jako další zkoušky)
TZ = {"et": "America/New_York", "est": "Etc/GMT+5"}[sys.argv[2] if len(sys.argv) > 2 else "et"]
TZJM = sys.argv[2] if len(sys.argv) > 2 else "et"
Q_USD = 100_000
MAKER, TAKER, ADVERSE = 0.0002, 0.00055, 0.0001


def nacti(trh):
    cache = KOREN / "data" / f"btc_1m_{trh}.parquet"
    if cache.exists():
        return pd.read_parquet(cache)
    dily = []
    for p in sorted((KOREN / "data" / "raw" / trh).glob("BTCUSDT-1m-*.zip")):
        with zipfile.ZipFile(p) as z:
            raw = z.read(z.namelist()[0]).decode()
        if raw.startswith("open_time"):
            raw = raw.split("\n", 1)[1]
        d = pd.read_csv(io.StringIO(raw), header=None, usecols=[0, 1, 2, 3, 4, 7])
        d.columns = ["t", "open", "high", "low", "close", "qvol"]
        d["t"] = np.where(d["t"] > 1e14, d["t"] // 1000, d["t"])  # od 2025 spot v mikrosekundách
        dily.append(d)
    df = pd.concat(dily).drop_duplicates("t").sort_values("t")
    df.index = pd.to_datetime(df.pop("t"), unit="ms", utc=True)
    df.to_parquet(cache)
    return df


def kontrola_dat(df):
    plny = pd.date_range(df.index[0], df.index[-1], freq="1min")
    chybi = plny.difference(df.index)
    return {"od": str(df.index[0]), "do": str(df.index[-1]), "svicek": len(df),
            "chybejicich_minut": len(chybi), "podil_chybejicich": round(len(chybi) / len(plny), 6)}


def dny(df):
    et = df.tz_convert(TZ)
    open_ = et["open"]
    dates = pd.Index(sorted(set(et.index.date)))
    rows = []
    # denní sigma a objem pro odmocninový model (z UTC dnů)
    den = df.resample("1D").agg({"close": "last", "qvol": "sum"})
    den["sig"] = np.log(den["close"]).diff().rolling(30).std().shift(1)
    den["vol"] = den["qvol"].rolling(30).mean().shift(1)
    # objem a volatilita 9:30–16:00 ET pro filtr F2
    for d in dates[1:]:
        dd = pd.Timestamp(d).tz_localize(TZ)
        prev = dd - pd.Timedelta(days=1)
        try:
            p_prev17 = open_[prev + pd.Timedelta(hours=17)]
            p10 = open_[dd + pd.Timedelta(hours=10)]
            p16 = open_[dd + pd.Timedelta(hours=16)]
            p1630 = open_[dd + pd.Timedelta(hours=16, minutes=30)]
            p17 = open_[dd + pd.Timedelta(hours=17)]
        except KeyError:
            continue
        okno = et.loc[dd + pd.Timedelta(hours=16, minutes=30): dd + pd.Timedelta(hours=16, minutes=34)]
        den_okno = et.loc[dd + pd.Timedelta(hours=9, minutes=30): dd + pd.Timedelta(hours=15, minutes=59)]
        u = dd.tz_convert("UTC").normalize().tz_localize(None).tz_localize("UTC")
        rows.append({
            "datum": pd.Timestamp(d), "onfh": p10 / p_prev17 - 1, "slh": p1630 / p16 - 1,
            "lh": p17 / p1630 - 1, "entry": p1630, "exit": p17,
            "low5": okno["low"].min(), "high5": okno["high"].max(),
            "den_qvol": den_okno["qvol"].sum(),
            "den_rv": np.sqrt((np.log(den_okno["close"]).diff() ** 2).sum()),
            "sig": den["sig"].get(u, np.nan), "vol30": den["vol"].get(u, np.nan),
        })
    t = pd.DataFrame(rows).set_index("datum")
    # F2: objem a RV dne v horní třetině za předchozích 60 dní (bez pohledu dopředu: včetně dneška do 16:00)
    t["f2"] = (t["den_qvol"] >= t["den_qvol"].rolling(60).quantile(2 / 3)) & \
              (t["den_rv"] >= t["den_rv"].rolling(60).quantile(2 / 3))
    return t


def signal(t, druh):
    if druh == "kombinace":
        return np.where((t.onfh > 0) & (t.slh < 0), 1, np.where((t.onfh <= 0) & (t.slh >= 0), -1, 0))
    if druh == "slh":
        return np.where(t.slh < 0, 1, np.where(t.slh > 0, -1, 0))
    if druh == "onfh":
        return np.where(t.onfh > 0, 1, -1)
    raise ValueError(druh)


def vynosy(t, s, naklady):
    impact = (t["sig"] * np.sqrt(Q_USD / t["vol30"])).fillna(0)  # odmocninový zákon, Y = 1
    hrube = s * t["lh"]
    if naklady == "zadne":
        return pd.Series(np.where(s != 0, hrube, np.nan), t.index)
    if naklady == "taker":
        net = hrube - 2 * TAKER - 2 * impact
        return pd.Series(np.where(s != 0, net, np.nan), t.index)
    # maker: plnění jen když cena projde limitem
    plneno = np.where(s == 1, t["low5"] < t["entry"], np.where(s == -1, t["high5"] > t["entry"], False))
    net = hrube - 2 * MAKER - ADVERSE - 2 * impact
    return pd.Series(np.where((s != 0) & plneno, net, np.nan), t.index)


def metriky(r):
    r_obch = r.dropna()
    denni = r.fillna(0)
    if len(r_obch) < 5:
        return {"obchodu": len(r_obch)}
    eq = (1 + denni).cumprod()
    dd = (eq / eq.cummax() - 1).min()
    sharpe = denni.mean() / denni.std() * np.sqrt(365) if denni.std() > 0 else 0
    t_stat = r_obch.mean() / r_obch.std() * np.sqrt(len(r_obch))
    return {"obchodu": len(r_obch), "podil_dnu": round(len(r_obch) / len(r), 3),
            "zisk_na_obchod_bps": round(r_obch.mean() * 1e4, 2),
            "uspesnost_pct": round((r_obch > 0).mean() * 100, 2),
            "rocni_vynos_pct": round(denni.mean() * 365 * 100, 2),
            "sharpe": round(sharpe, 3), "t_stat": round(t_stat, 2),
            "max_dd_pct": round(dd * 100, 2),
            "skew": round(float(r_obch.skew()), 2), "kurt": round(float(r_obch.kurt()), 2)}


def deflated_sharpe(sr_denni, n_obs, n_zkousek, skew, kurt, var_sr):
    """Bailey & López de Prado (2014): pravděpodobnost, že skutečný Sharpe > 0 po korekci na počet zkoušek."""
    from math import erf, sqrt, log, e
    from statistics import NormalDist
    N = NormalDist()
    g = 0.5772156649
    sr0 = sqrt(var_sr) * ((1 - g) * N.inv_cdf(1 - 1 / n_zkousek) + g * N.inv_cdf(1 - 1 / (n_zkousek * e)))
    z = (sr_denni - sr0) * sqrt(n_obs - 1) / sqrt(1 - skew * sr_denni + (kurt + 2) / 4 * sr_denni ** 2)
    return N.cdf(z), sr0


def regrese(t):
    import numpy.linalg as la
    X = np.column_stack([np.ones(len(t)), t.onfh, t.slh])
    y = t.lh.values
    b, *_ = la.lstsq(X, y, rcond=None)
    res = y - X @ b
    # Newey-West, 5 lagů
    L = 5
    S = (X * res[:, None]).T @ (X * res[:, None])
    for l in range(1, L + 1):
        w = 1 - l / (L + 1)
        G = (X[l:] * res[l:, None]).T @ (X[:-l] * res[:-l, None])
        S += w * (G + G.T)
    XtXi = la.inv(X.T @ X)
    se = np.sqrt(np.diag(XtXi @ S @ XtXi))
    r2 = 1 - res.var() / y.var()
    return {"beta_onfh": round(b[1], 4), "t_onfh": round(b[1] / se[1], 2),
            "beta_slh": round(b[2], 4), "t_slh": round(b[2] / se[2], 2), "r2_pct": round(r2 * 100, 3)}


def nahodne(t, s, n=2000, seed=1):
    """Kolik náhodných směrů (ve stejné dny) má vyšší hrubý zisk než strategie -> p-hodnota."""
    rng = np.random.default_rng(seed)
    aktivni = s != 0
    skut = (s[aktivni] * t.lh.values[aktivni]).mean()
    lh = t.lh.values[aktivni]
    sims = np.array([(rng.choice([-1, 1], aktivni.sum()) * lh).mean() for _ in range(n)])
    return round(float((sims >= skut).mean()), 4)


def main():
    df = nacti(TRH)
    vysl = {"trh": TRH, "casove_pasmo": TZ, "data": kontrola_dat(df)}
    t = dny(df)
    obdobi = {"cele_2021_2026": t, "in_sample_2021_2023": t.loc[:"2023-12-31"],
              "out_of_sample_2024_2026": t.loc["2024-01-01":]}
    zkousky = []
    for jm, tt in obdobi.items():
        vysl[jm] = {"regrese_jako_shen": regrese(tt)}
        for druh in ["kombinace", "slh", "onfh"]:
            s = signal(tt, druh)
            for f2 in [False, True]:
                ss = np.where(tt.f2, s, 0) if f2 else s
                klic = druh + ("+F2" if f2 else "")
                vysl[jm][klic] = {n: metriky(vynosy(tt, ss, n)) for n in ["zadne", "maker", "taker"]}
                vysl[jm][klic]["p_nahoda_hrube"] = nahodne(tt, ss)
                if jm == "in_sample_2021_2023":
                    zkousky.append(vynosy(tt, ss, "maker").fillna(0))
        # po letech (kombinace, maker)
        if jm == "cele_2021_2026":
            s = signal(tt, "kombinace")
            r = vynosy(tt, s, "maker")
            r0 = vynosy(tt, s, "zadne")
            vysl["po_letech_kombinace"] = {
                str(y): {"hrube": metriky(r0[r0.index.year == y]), "maker": metriky(r[r.index.year == y])}
                for y in sorted(set(r.index.year))}
    # Deflated Sharpe pro OOS hlavní variantu (kombinace, maker); zkoušky: 6 variant x 3 náklady x 2 časová pásma x 2 trhy = 72
    srs = [z.mean() / z.std() for z in zkousky if z.std() > 0]
    oos = vynosy(obdobi["out_of_sample_2024_2026"], signal(obdobi["out_of_sample_2024_2026"], "kombinace"), "maker").fillna(0)
    sr = oos.mean() / oos.std()
    p, sr0 = deflated_sharpe(sr, len(oos), 72, float(oos.skew()), float(oos.kurt()), max(np.var(srs), 1e-6))
    vysl["deflated_sharpe_oos_kombinace_maker"] = {"sharpe_denni": round(sr, 4), "prah_sr0_denni": round(sr0, 4),
                                                   "pst_skutecne_kladny": round(p, 4), "pocet_zkousek": 72}
    out = KOREN / "vysledky"; out.mkdir(exist_ok=True)
    (out / f"shen_test_{TRH}_{TZJM}.json").write_text(json.dumps(vysl, indent=1, ensure_ascii=False, default=str))
    print(json.dumps(vysl, indent=1, ensure_ascii=False, default=str))


if __name__ == "__main__":
    main()
