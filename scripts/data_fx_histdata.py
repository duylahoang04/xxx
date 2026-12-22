"""Zipy HistData (M1 bid, čas −5 h S LETNÍM ČASEM, i když FAQ tvrdí opak; ověřeno proti CME 6J, zdarma) -> parquet v UTC. python3 scripts/data_fx_histdata.py <složka zipů>"""
import glob, sys, zipfile
import pandas as pd
CIL = "/mnt/project-files/data/s28/"


def main(slozka):
    for p in ("eurusd", "usdjpy", "gbpusd"):
        fr = []
        for f in sorted(glob.glob(f"{slozka}/{p}_M1_*.zip")):
            z = zipfile.ZipFile(f); n = [x for x in z.namelist() if x.endswith(".csv")][0]
            fr.append(pd.read_csv(z.open(n), sep=";", header=None, usecols=range(5), names=["t", "o", "h", "l", "c"]))
        d = pd.concat(fr); x = pd.DatetimeIndex(pd.to_datetime(d.pop("t"), format="%Y%m%d %H%M%S")); st = x < "2019-01-01"; k = dict(ambiguous="NaT", nonexistent="NaT")
        # do 2018 přepíná letní čas podle USA, od 2019 podle Evropy (= Londýn − 5 h)
        d.index = x[st].tz_localize("America/New_York", **k).tz_convert("UTC").append((x[~st] + pd.Timedelta(hours=5)).tz_localize("Europe/London", **k).tz_convert("UTC"))
        d = d[d.index.notna()]; d = d[~d.index.duplicated()].sort_index(); d.to_parquet(f"{CIL}{p}_1m_2012_2026.parquet"); print(p, len(d), d.index[0], d.index[-1])


if __name__ == "__main__":
    main(sys.argv[1])
