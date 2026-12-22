"""DAX 1 min z brokera FXOpen (bid i ask, GMT, 20. 2. 2020 – 30. 6. 2026) -> doplnění díry HistData 15. 6. 2020 – 31. 12. 2023. python3 scripts/data_dax_fxopen.py
Zdroj: huggingface.co/datasets/thomas819/eurusd-dax-calendar-data (stažené aplikací FXOpen QuotesDownloader; licence neuvedena, jen pro výzkum -> data nedávat do repa).
Výstup /mnt/project-files/data/s31: ger40_fxopen_1m_utc.parquet (bid + spread), ger40_plny_1m_utc.parquet (HistData, v díře FXOpen; stejný formát jako S29)."""
import sys
from pathlib import Path
import numpy as np, pandas as pd

K = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(K / "scripts"))
import data_indexy_cisti as DC  # noqa: E402

S31 = Path("/mnt/project-files/data/s31"); DIRA = (pd.Timestamp("2020-06-13"), pd.Timestamp("2023-12-31")); TZ, A, B = DC.TRHY["GER40"][2:]


def nacti(strana):
    d = pd.read_csv(S31 / f"zdroj_fxopen/dax_{strana}_m1.csv", sep=";", decimal=","); d.index = pd.to_datetime(d.pop("date_time"), format="%Y-%m-%d %H:%M:%S").dt.tz_localize("UTC")
    return d.rename(columns=dict(open="o", high="h", low="l", close="c", volume="tiky"))[["o", "h", "l", "c", "tiky"]].astype(float)


def den(x):
    return x.tz_convert(TZ).tz_localize(None).normalize()


def minuta(x):
    m = x.tz_convert(TZ); return m.hour * 60 + m.minute


def kontrola(f, hd):
    y = DC.yahoo("^GDAXI")
    for mn, nm in ((1049, "17:29"), (1055, "17:35")):
        z = f.c[minuta(f.index) == mn]; z.index = den(z.index); q = (z / y.reindex(z.index) - 1).dropna(); r = pd.concat([z.pct_change(), y.reindex(z.index).pct_change()], axis=1).dropna()
        print(f"Yahoo ^GDAXI vs zavření {nm}: dní {len(q)}, bez Yahoo {len(z) - len(q)}, medián |odchylky| {q.abs().median() * 1e4:.1f} bp, dní > 0,5 %: {int((q.abs() > .005).sum())}, > 3 %: {int((q.abs() > .03).sum())}, korelace výnosů {r.corr().iloc[0, 1]:.4f}; po letech medián bp",
              q.abs().groupby(q.index.year).median().mul(1e4).round(1).to_dict())
    k = (minuta(f.index) >= A - 10) & (minuta(f.index) < A + 3); g = f[k]; rz = (g.h / g.l - 1) * 1e4; ot = minuta(g.index) >= A; u = den(g.index)
    ny = pd.DatetimeIndex(u).tz_localize("UTC") + pd.Timedelta(hours=12); posun = (ny.tz_convert(TZ).tz_localize(None) - ny.tz_convert("America/New_York").tz_localize(None)).total_seconds() / 3600
    for nm, w in (("běžné týdny", posun == 6), ("týdny s jiným posunem", posun == 5)):
        p = (rz[ot & w].groupby(u[ot & w].year).mean() / rz[~ot & w].groupby(u[~ot & w].year).mean()).round(2); print(f"skok rozpětí v 9:00 Berlín, {nm}:", p.to_dict())
    j = f.join(hd[["o", "c"]], rsuffix="_hd", how="inner"); k = (minuta(j.index) >= A) & (minuta(j.index) < B); j = j[k]; o = (j.c / j.c_hd - 1) * 1e4; u = den(j.index)
    for nm, w in (("před dírou", u < DIRA[0]), ("po díře", u > DIRA[1])):
        x = j[w]; r = pd.concat([x.c.pct_change(), x.c_hd.pct_change()], axis=1)[pd.Series(u[w], x.index).duplicated().values].dropna()
        po = {s: round(float(r.iloc[:, 0].shift(s).corr(r.iloc[:, 1])), 2) for s in (-1, 0, 1)}
        print(f"HistData vs FXOpen {nm}: minut {len(x)}, medián rozdílu {o[w].median():.2f} bp, |rozdíl| medián {o[w].abs().median():.2f}, 99 % {o[w].abs().quantile(.99):.1f} bp, korelace minutových výnosů při posunu −1/0/+1 min {po}")


def main():
    b, a = nacti("bid"), nacti("ask"); f = b.copy(); f["spread"] = (a.c.reindex(b.index) - b.c); f["spread_o"] = (a.o.reindex(b.index) - b.o)
    vad = ~((f.h >= f[["o", "c"]].max(axis=1) - 1e-9) & (f.l <= f[["o", "c"]].min(axis=1) + 1e-9)); print("minut", len(f), "vadných OHLC", int(vad.sum()), "záporný spread", int((f.spread < 0).sum()))
    hd = pd.read_parquet(DC.S / "ger40_1m_utc.parquet"); kontrola(f, hd); f.to_parquet(S31 / "ger40_fxopen_1m_utc.parquet")
    u = den(f.index); x = f[(u >= DIRA[0]) & (u <= DIRA[1])][["o", "h", "l", "c"]].copy(); x["v"] = 1.0; x["c_raw"] = x.c; x["kontrakt"] = 1
    v = den(hd.index); d = pd.concat([hd[(v < DIRA[0]) | (v > DIRA[1])], x[hd.columns]]).sort_index(); d.index.name = "t"; assert not d.index.duplicated().any(); d.to_parquet(S31 / "ger40_plny_1m_utc.parquet")
    k = (minuta(d.index) >= A) & (minuta(d.index) < B); n = pd.Series(1, den(d.index[k])).groupby(level=0).sum(); n = n[n >= 459]; print("dny s ≥ 90 % minut seance po letech:", n.groupby(n.index.year).size().to_dict())


if __name__ == "__main__":
    main()
