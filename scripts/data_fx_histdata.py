"""Zipy HistData (M1 bid, čas New Yorku S LETNÍM ČASEM, i když FAQ tvrdí opak; ověřeno proti CME 6J, zdarma) -> parquet v UTC. python3 scripts/data_fx_histdata.py <složka zipů>"""
import glob, sys, zipfile
import pandas as pd
CIL = "/mnt/project-files/data/s28/"


def main(slozka):
    for p in ("eurusd", "usdjpy", "gbpusd"):
        fr = []
        for f in sorted(glob.glob(f"{slozka}/{p}_M1_*.zip")):
            z = zipfile.ZipFile(f); n = [x for x in z.namelist() if x.endswith(".csv")][0]
            fr.append(pd.read_csv(z.open(n), sep=";", header=None, usecols=range(5), names=["t", "o", "h", "l", "c"]))
        d = pd.concat(fr); d.index = pd.to_datetime(d.pop("t"), format="%Y%m%d %H%M%S").dt.tz_localize("America/New_York", ambiguous="NaT", nonexistent="NaT").dt.tz_convert("UTC").values
        d.index = pd.DatetimeIndex(d.index).tz_localize("UTC") if d.index.tz is None else d.index
        d = d[d.index.notna()]; d = d[~d.index.duplicated()].sort_index(); d.to_parquet(f"{CIL}{p}_1m_2012_2026.parquet"); print(p, len(d), d.index[0], d.index[-1])


if __name__ == "__main__":
    main(sys.argv[1])
