"""Strážce dat: aby šlo testovat různé strategie na stejných datech opakovaně a poctivě.

Tři pojistky:
1. Zámek laťky: do OOS/HOLDOUT se smí jen s předregistrací, která je commitnutá a beze změn (hash se zapíše).
2. Registr pokusů (vysledky/registr_pokusu.jsonl, jen připisovat): každé otevření dat i každý výsledek. Počet pokusů N
   se počítá sám, nikdo ho „nezapomene“.
3. Automatická laťka: verdikt jen přes deflated Sharpe s N z registru (Bailey & López de Prado 2014). Výsledek na zóně,
   která už byla viděná, může dát nanejvýš „KANDIDÁT“ – potvrdit se musí na čistých datech (paper, nový trh). Změna předregistrace po otevření dat = neplatné.
4. Laťka nikdy neklesá (22. 12. 2026, podle Gençay 2026, arXiv 2611.14539, rovnice 1 a oddíl 3.3):
   a) spodní mez rozptylu V_MEZ, takže delší vzorek nebo spousta podobných pokusů laťku nesrazí,
   b) high-water mark: N ani laťka na stejném trhu a zóně nesmí klesnout pod dřívější zapsanou hodnotu,
   c) opakovaný běh s jiným výsledkem = nový pokus; pokusy prohlédnuté při návrhu zapisuje navrh().

Použití v testu:
    import strazce_dat as SD
    od, do = SD.otevri("nq_1m", "OOS", "docs/strategie-sXX-prereg.md", "SXX")
    ... backtest jen na dnech od..do ...
    SD.zapis("SXX", "nq_1m", "OOS", "docs/strategie-sXX-prereg.md", denni_vynosy)
Přehled: python3 scripts/strazce_dat.py stav
"""
import datetime as dt
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
from scipy import stats

K = Path(__file__).resolve().parent.parent
CFG = K / "config" / "zony_dat.json"
REG = K / "vysledky" / "registr_pokusu.jsonl"
DSR_PRAH = 0.95
V_MEZ = 0.12  # spodní mez rozptylu ročního Sharpe mezi pokusy; hodnota z arXiv 2611.14539 (oddíl 4), pevná, neladí se


class Zakazano(Exception):
    pass


def _cfg():
    return json.loads(CFG.read_text())


def _git(*a):
    return subprocess.run(["git", "-C", str(K), *a], capture_output=True, text=True).stdout.strip()


def zamek(prereg):
    """Vrátí hash commitu, ve kterém je předregistrace zamčená. Chyba, když není v gitu nebo má necommitnuté změny."""
    p = str(prereg)
    if not (K / p).exists():
        raise Zakazano(f"Předregistrace {p} neexistuje.")
    h = _git("log", "-1", "--format=%H", "--", p)
    if not h:
        raise Zakazano(f"Předregistrace {p} není commitnutá – nejdřív zamknout (git commit).")
    if _git("status", "--porcelain", "--", p):
        raise Zakazano(f"Předregistrace {p} má necommitnuté změny – laťka by nebyla zamčená.")
    return h


def _zaznamy():
    if not REG.exists():
        return []
    return [json.loads(r) for r in REG.read_text().splitlines() if r.strip()]


def _pripis(z):
    REG.parent.mkdir(exist_ok=True)
    z["cas"] = dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")
    with REG.open("a") as f:
        f.write(json.dumps(z, ensure_ascii=False) + "\n")


def pocet_pokusu():
    """N = historie před strážcem + každý různý zapsaný výsledek + pokusy z návrhů. Nikdy neklesne pod dřív zapsané N."""
    r = _zaznamy(); v = [z for z in r if z["typ"] == "vysledek"]
    nove = {(z["strategie"], z["dataset"], z["zona"], z["sharpe"]) for z in v}
    n = _cfg()["n_historie"] + len(nove) + sum(z["pocet"] for z in r if z["typ"] == "navrh")
    return max([n] + [z["n"] for z in v])


def navrh(strategie, pocet, duvod):
    """Zapíše varianty prohlédnuté při návrhu (i na volné zóně IS). Každá zvedá N."""
    if pocet < 1:
        raise Zakazano("Počet prohlédnutých variant musí být aspoň 1.")
    _pripis(dict(typ="navrh", strategie=strategie, pocet=int(pocet), duvod=duvod))


def otevri(dataset, zona, prereg=None, strategie="?"):
    """Povolí přístup k zóně dat a zapíše to. IS je volná (ladění), OOS/HOLDOUT jen se zamčenou předregistrací."""
    c = _cfg()[dataset]
    if zona not in c["zony"]:
        raise Zakazano(f"Neznámá zóna {zona}.")
    h = None
    if zona != "IS":
        if not prereg:
            raise Zakazano(f"Zóna {zona} jen s předregistrací.")
        h = zamek(prereg)
    videno = zona in c.get("videno", {})
    _pripis(dict(typ="otevreni", dataset=dataset, zona=zona, strategie=strategie, prereg=str(prereg), commit=h,
                 uz_videno=videno))
    od, do = c["zony"][zona]
    return od, do


def dsr(x, n, latka_min=0.0):
    """Deflated Sharpe (Bailey & López de Prado 2014). Rozptyl Sharpe mezi pokusy = max(1/T, V_MEZ/252); laťka ≥ latka_min (roční)."""
    x = np.asarray(x, float); x = x[~np.isnan(x)]; T = len(x)
    sr = x.mean() / x.std(ddof=1)
    em = 0.5772156649
    sr0 = np.sqrt(max(1 / T, V_MEZ / 252)) * ((1 - em) * stats.norm.ppf(1 - 1 / n) + em * stats.norm.ppf(1 - 1 / (n * np.e)))
    sr0 = max(sr0, latka_min / np.sqrt(252))
    g3 = stats.skew(x); g4 = stats.kurtosis(x, fisher=False)
    z = (sr - sr0) * np.sqrt(T - 1) / np.sqrt(max(1e-12, 1 - g3 * sr + (g4 - 1) / 4 * sr ** 2))
    return float(stats.norm.cdf(z)), float(sr0 * np.sqrt(252)), float(sr * np.sqrt(252))


def zapis(strategie, dataset, zona, prereg, denni_vynosy):
    """Zapíše výsledek a vrátí verdikt strážce. Rozhoduje DSR s N z registru, ne pocit."""
    otevreni = [z for z in _zaznamy() if z["typ"] == "otevreni" and z["strategie"] == strategie
                and z["dataset"] == dataset and z["zona"] == zona]
    if not otevreni:
        raise Zakazano("Výsledek bez zapsaného otevření dat – nejdřív otevri().")
    problemy = []
    if zona != "IS":
        h = zamek(prereg)
        if h != otevreni[0]["commit"]:
            problemy.append("předregistrace změněna po otevření dat")
    if zona == "IS":
        problemy.append("IS = ladění, nic nepotvrzuje")
    x = np.asarray(denni_vynosy, float); x = x[~np.isnan(x)]; sr_nyni = round(float(x.mean() / x.std(ddof=1) * np.sqrt(252)), 3)
    drive = [z for z in _zaznamy() if z["typ"] == "vysledek"]
    stejny = any((z["strategie"], z["dataset"], z["zona"], z["sharpe"]) == (strategie, dataset, zona, sr_nyni) for z in drive)
    n = pocet_pokusu() + (0 if stejny else 1)
    hwm = max([z["latka_nahody"] for z in drive if z["dataset"] == dataset and z["zona"] == zona] + [0.0])
    p, latka, sr = dsr(x, n, hwm)
    if problemy:
        verdikt = "NEPLATNÝ DŮKAZ: " + "; ".join(problemy)
    else:
        verdikt = "PROŠLO" if p >= DSR_PRAH else "NEPROŠLO"
        if verdikt == "PROŠLO" and otevreni[0]["uz_videno"]:
            verdikt = f"KANDIDÁT: prošlo na viděné zóně {zona} – potvrdit na čistých datech (paper / nový trh)"
    z = dict(typ="vysledek", strategie=strategie, dataset=dataset, zona=zona, prereg=str(prereg), n=n, dni=len(x),
             sharpe=round(sr, 3), latka_nahody=round(latka, 3), dsr=round(p, 3), verdikt=verdikt)
    _pripis(z)
    return z


def oznac_videno(dataset, zona, duvod):
    """Po testu na čisté zóně ji označ jako viděnou (příště už jen informace)."""
    c = _cfg(); c[dataset].setdefault("videno", {})[zona] = duvod
    CFG.write_text(json.dumps(c, indent=1, ensure_ascii=False) + "\n")


def stav():
    c = _cfg(); r = _zaznamy()
    print(f"Počet pokusů N = {pocet_pokusu()} (historie {c['n_historie']} + nové ve strážci)")
    for ds, v in c.items():
        if isinstance(v, dict) and "zony" in v:
            for zn, (od, do) in v["zony"].items():
                print(f"  {ds} {zn} {od}..{do}: {'VIDĚNO – ' + v['videno'][zn] if zn in v.get('videno', {}) else 'čisté'}")
    for z in r[-10:]:
        print("  ", z["cas"], z["typ"], z["strategie"], z.get("zona", "návrh"), z.get("verdikt", ""))


if __name__ == "__main__":
    if sys.argv[1:] == ["stav"]:
        stav()
    else:
        print(__doc__)
