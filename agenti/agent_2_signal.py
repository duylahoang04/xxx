"""Agent 2, Signál: z cen a signálů od agenta 1 spočítá zadané strategie pevným kódem, bez AI. Nic neposílá a limity ztráty neřeší.

Rozhoduje se cenou poslední hotové minuty, na papíře se obchod plní na otevření další minuty.
Výstup: data/signal.json (dny k zapsání a co má být drženo teď) a obchody/<strategie>/signaly.csv.
"""
import bisect
import statistics
from datetime import timedelta

import spolecne as S

N = S.ZAVRENI - S.OTEVRENI
SL_SIG = ["den", "verze", "cas_ny", "akce", "cena", "zapsano"]


class Den:
    def __init__(self, den, radky):
        self.den = den
        m = {}
        for r in radky:
            x = [float(r[k]) for k in "ohlcv"]
            if min(x[:4]) <= 0:
                raise ValueError(f"neplatná cena {den} {r['cas']}")
            m[S.minuty(r["cas"]) - S.OTEVRENI] = x
        self.zacatek = 0 in m
        self.n = max(m) + 1 if m else 0  # kolik minut už známe
        self.o, self.h, self.l, self.c, self.v = [], [], [], [], []
        posl = None
        for i in range(self.n if self.zacatek else 0):
            if i in m:
                o, h, l, c, v = m[i]
            else:  # chybějící minuta: cena stojí
                o = h = l = c = posl; v = 0.0
            posl = c
            for s, x in zip((self.o, self.h, self.l, self.c, self.v), (o, h, l, c, v)):
                s.append(x)

    def dopln(self):
        while self.zacatek and len(self.c) < N:
            for s in (self.o, self.h, self.l):
                s.append(self.c[-1])
            self.c.append(self.c[-1]); self.v.append(0.0)
        self.n = len(self.c)
        return self


def nacti_dny(trh, uplne):
    sl = S.DATA / trh
    dny = []
    for c in sorted(sl.glob("20*.csv"))[-90:]:
        d = Den(c.stem, S.cti_csv(c))
        if c.stem in uplne:
            dny.append(d.dopln())
        elif d.zacatek:
            dny.append(d)
    return dny


def pred_volnem(den):
    d = S.date.fromisoformat(den)
    return d.weekday() == 4 or (d + timedelta(days=1)).isoformat() in S.SVATKY


def nacti_rady(s, stav, zive):
    """Signály a čísla ze zdrojů, které strategie používá: {jméno: (platnost v minutách, [(čas NY, hodnota)])}.
    Naživo platí až od chvíle, kdy dorazily. Na starších dnech (zpětně) se bere čas zveřejnění."""
    ven = {}
    for j in s["jmena"]:
        if j.startswith("zdroj_"):
            rady = []
            for r in S.cti_csv(S.DATA / "zdroje" / f"{j[6:]}.csv"):
                t = S.datetime.fromisoformat(r["cas_utc"])
                if zive:
                    t = max(t, S.datetime.fromisoformat(r["prijato_utc"]))
                rady.append((S.ny(t), float(r["hodnota"])))
            rady.sort(key=lambda x: x[0])
            ven[j] = (stav["zdroje"].get(j[6:], {}).get("platnost"), rady)
    return ven


def posledni_hodnota(rada, kdy):
    """Poslední hodnota známá v čase kdy. Bez zadané platnosti platí jen v den, kdy přišla."""
    platnost, r = rada
    i = bisect.bisect_right(r, kdy, key=lambda x: x[0]) - 1
    if i < 0 or (kdy - r[i][0] > timedelta(minutes=platnost) if platnost else r[i][0].date() != kdy.date()):
        return None
    return r[i][1]


def potreba_dni(s):
    p = [1]
    if s["velikost"]["typ"] == "volatilita":
        p.append(s["velikost"]["dni"] + 1)
    if s["jmena"] & {"pasmo_horni", "pasmo_dolni"}:
        p.append(s["pasmo"])
    p += [n for z, n in map(S.rozloz, s["jmena"]) if n and "prvnich" not in z]
    return max(p)


def paka(s, hist):
    v = s["velikost"]
    if v["typ"] == "pevna":
        return v["paka"]
    c = [d.c[-1] for d in hist[-v["dni"] - 1:]]
    sd = statistics.stdev(b / a - 1 for a, b in zip(c, c[1:]))
    return min(v["max_paka"], v["cil_denni"] / sd) * v["nasobek"] if sd > 0 else 0.0


def hodnoty(s, hist, d, k, vwap, rady):
    """Co je známé po minutě k."""
    vc = hist[-1].c[-1]
    h = {"cena": d.c[k], "otevreni": d.o[0], "vcera_zavreni": vc, "vwap": vwap[k]}
    if s["jmena"] & {"pasmo_horni", "pasmo_dolni"}:
        sig = sum(abs(x.c[k] / x.o[0] - 1) for x in hist[-s["pasmo"]:]) / s["pasmo"]
        h["pasmo_horni"] = max(d.o[0], vc) * (1 + sig)
        h["pasmo_dolni"] = min(d.o[0], vc) * (1 - sig)
    for j in s["jmena"] - S.JMENA:
        if j.startswith("zdroj_"):
            kdy = S.datetime.fromisoformat(d.den) + timedelta(minutes=S.OTEVRENI + k + 1)
            h[j] = posledni_hodnota(rady[j], kdy)
            continue
        z, n = S.rozloz(j)
        h[j] = {"prumer": lambda: sum(x.c[-1] for x in hist[-n:]) / n,
                "max": lambda: max(max(x.h) for x in hist[-n:]), "min": lambda: min(min(x.l) for x in hist[-n:]),
                "max_prvnich": lambda: max(d.h[:n]), "min_prvnich": lambda: min(d.l[:n])}[z]()
    return h


def prehraj(s, hist, d, rady=None):
    """Jeden den, i rozběhnutý. Vrací obchody, signály, otevřenou pozici a výsledek jako podíl (před pákou)."""
    vwap, sv, spv = [], 0.0, 0.0
    for i in range(d.n):
        sv += d.v[i]; spv += (d.h[i] + d.l[i] + d.c[i]) / 3 * d.v[i]
        vwap.append(spv / sv if sv > 0 else d.c[i])
    zakaz = s["pred_volnem"] if pred_volnem(d.den) else set()
    fomc = s["fomc"] if d.den in S.FOMC else set()
    st = dict(poz=0, vst=0.0, vi=0, kum=0.0, nejhorsi=0.0)
    obchody, signaly, ceka = [], [], None

    def dno(do):
        seg = d.l[st["vi"]:do + 1] if st["poz"] > 0 else d.h[st["vi"]:do + 1]
        st["nejhorsi"] = min(st["nejhorsi"], st["kum"] + min((x / st["vst"] - 1) * st["poz"] for x in seg) - s["naklad"] / d.c[st["vi"]])

    def zavri(i, cena, duvod):
        dno(i)
        g = (cena / st["vst"] - 1) * st["poz"] - 2 * s["naklad"] / d.c[st["vi"]]
        st["kum"] += g
        obchody.append(dict(smer="nákup" if st["poz"] > 0 else "prodej", vstup_ny=S.hhmm(S.OTEVRENI + st["vi"]), vstup=round(st["vst"], 2),
                            vystup_ny=S.hhmm(S.OTEVRENI + i), vystup=round(cena, 2), duvod=duvod, ciste_pct=round(g * 100, 4)))
        signaly.append(dict(cas_ny=S.hhmm(S.OTEVRENI + i), akce=f"zavřít ({duvod})", cena=round(cena, 2)))
        st["poz"] = 0

    def hlidej(od, do):
        """Stop a cíl obchodu po minutách. Když minuta protne oboje, platí stop."""
        if not st["poz"] or not (s["stop"] or s["cil"]):
            return
        p, v = st["poz"], st["vst"]
        for i in range(od, do):
            if s["stop"]:
                x = v * (1 - p * s["stop"] / 100)
                if (d.l[i] <= x) if p > 0 else (d.h[i] >= x):
                    return zavri(i, min(d.o[i], x) if p > 0 else max(d.o[i], x), "stop")
            if s["cil"]:
                x = v * (1 + p * s["cil"] / 100)
                if (d.h[i] >= x) if p > 0 else (d.l[i] <= x):
                    return zavri(i, x, "cíl")

    od = 0
    for T in s["casy"]:
        e = T - S.OTEVRENI  # minuta plnění; rozhoduje se cenou minuty před ní
        if e > d.n:
            break
        hlidej(od, e); od = e
        h = hodnoty(s, hist, d, e - 1, vwap, rady)
        nahoru = bool(s["nakup"]) and all(S.vyhodnot(p, h) for p, _ in s["nakup"])
        dolu = bool(s["prodej"]) and all(S.vyhodnot(p, h) for p, _ in s["prodej"])
        cil = 1 if nahoru and not dolu else -1 if dolu and not nahoru else st["poz"] if s["drz"] else 0
        if s["zavrit"] and all(S.vyhodnot(p, h) for p, _ in s["zavrit"]):
            cil = 0
        if T in fomc or (T in zakaz and cil != st["poz"]):
            cil = 0
        if e == d.n:  # rozhodnuto, ale minuta plnění ještě neproběhla: pro živý příkaz stačí
            if cil != st["poz"]:
                ceka = dict(smer=cil, vstup_ny=S.hhmm(T), cena=round(d.c[e - 1], 2))
            break
        if cil != st["poz"]:
            if st["poz"]:
                zavri(e, d.o[e], "pravidlo")
            if cil:
                st.update(poz=cil, vst=d.o[e], vi=e)
                signaly.append(dict(cas_ny=S.hhmm(T), akce="nákup" if cil > 0 else "prodej", cena=round(d.o[e], 2)))
    konec = s["konec"] - S.OTEVRENI
    hlidej(od, min(d.n, konec))
    if st["poz"] and d.n >= konec:
        zavri(konec - 1, d.c[konec - 1], "konec dne")
    otevrena = None
    prubezne = st["kum"]
    if st["poz"]:
        dno(d.n - 1)
        prubezne += (d.c[-1] / st["vst"] - 1) * st["poz"] - 2 * s["naklad"] / d.c[st["vi"]]
        otevrena = dict(smer="nákup" if st["poz"] > 0 else "prodej", vstup=round(st["vst"], 2), vstup_ny=S.hhmm(S.OTEVRENI + st["vi"]))
        ceka = ceka or dict(smer=st["poz"], vstup_ny=otevrena["vstup_ny"], cena=round(d.c[st["vi"] - 1], 2))
    return dict(cil=ceka, obchody=obchody, signaly=signaly, otevrena=otevrena, ciste=prubezne, nejhorsi=min(st["nejhorsi"], prubezne))


def dnesni_cil(v):
    """Co má být teď drženo: z posledního rozhodnutí, i když minuta plnění ještě neskončila."""
    if v["cil"]:
        return v["cil"]
    return dict(smer=0, vstup_ny="", cena=None)


def spust(s, stav, ted):
    sl = S.OBCHODY / s["jmeno"]
    zapsane, sig_csv = S.cti_csv(sl / "dny.csv"), S.cti_csv(sl / "signaly.csv")
    n = S.ny(ted); dnes = n.date().isoformat()
    beh = S.cti_json(sl / "stav.json", {})
    if beh.get("verze") != s["verze"]:  # nová nebo změněná pravidla = nové měření; staré řádky zůstávají
        start = n.date() + timedelta(days=0 if n.hour * 60 + n.minute < s["casy"][0] else 1)
        beh = dict(verze=s["verze"], start=start.isoformat())
    ven = dict(verze=s["verze"], trh=s["trh"], start=beh["start"], naklad=s["naklad"], konec=s["konec"], stop=s["stop"], cil=s["cil"],
               poznamka="", dny=[], dnes=None)
    data = stav["trhy"].get(s["trh"])
    if not data or not data.get("posledni_den"):
        ven["poznamka"] = f"čeká na ceny {s['trh']}" + (f" ({data['chyba']})" if data and data["chyba"] else "" if data else ", žádný zapnutý zdroj je nedává")
        return ven
    chybi = sorted(j[6:] for j in s["jmena"] if j.startswith("zdroj_") and stav["zdroje"].get(j[6:], {}).get("druh") not in ("signaly", "cisla"))
    if chybi:
        ven["poznamka"] = "chybí zapnutý zdroj: " + ", ".join(chybi)
        return ven
    rady = {zive: nacti_rady(s, stav, zive) for zive in (True, False)}
    dny = nacti_dny(s["trh"], set(data["uplne_dny"]))
    uplne = [d for d in dny if d.den in data["uplne_dny"]]
    potreba = potreba_dni(s)
    hotovo = {r["den"] for r in zapsane if r["verze"] == s["verze"]}

    def duvod_vynechat(hist, d):
        if len(hist) < potreba:
            return f"málo historie ({len(hist)} z {potreba} dnů)"
        if s["max_skok"] and abs(d.o[0] / hist[-1].c[-1] - 1) * 100 > s["max_skok"]:
            return "moc velký skok ceny přes noc, nejspíš vadná data"
        return "zkrácená seance" if d.den in S.ZKRACENE else ""

    def den(hist, d, rezim):
        r = dict(den=d.den, rezim=rezim, vynechat=duvod_vynechat(hist, d), zaver=d.c[-1])
        if not r["vynechat"]:
            v = prehraj(s, hist, d, rady[rezim == "naživo"])
            r |= dict(paka=paka(s, hist), obchody=v["obchody"], signaly=v["signaly"], otevrena=v["otevrena"], ciste=v["ciste"], nejhorsi=v["nejhorsi"], cil=dnesni_cil(v))
        return r

    for i, d in enumerate(uplne):
        if d.den not in hotovo and i >= potreba:
            ven["dny"].append(den(uplne[:i], d, "naživo" if d.den >= beh["start"] else "zpětně"))
    dnesni = next((d for d in dny if d.den == dnes), None)
    if dnesni and dnes >= beh["start"]:
        r = ven["dnes"] = den([d for d in uplne if d.den < dnes], dnesni, "naživo")
        # signál se zapíše, jen když byl vidět poprvé; později opravená data ho nepřepíšou
        zname = {(x["den"], x["verze"], x["cas_ny"], x["akce"]) for x in sig_csv}
        sig_csv += [dict(den=dnes, verze=s["verze"], zapsano=ted.astimezone().strftime("%Y-%m-%d %H:%M")) | x for x in r.get("signaly", [])
                    if (dnes, s["verze"], x["cas_ny"], x["akce"]) not in zname]
    if data["chyba"]:
        ven["poznamka"] = "nové ceny nedorazily, platí starší: " + data["chyba"]
    elif data["poznamka"]:
        ven["poznamka"] = data["poznamka"]
    S.zapis_csv(sl / "signaly.csv", SL_SIG, sig_csv)
    S.zapis_text(sl / "stav.json", S.json.dumps(beh, ensure_ascii=False))
    return ven


def main(ted=None):
    ted = ted or S.ted()
    strategie, chyby = S.vsechny_strategie()
    stav = S.cti_json(S.DATA / "stav.json", {"trhy": {}, "zdroje": {}})
    ven = {}
    for s in strategie:
        try:
            ven[s["jmeno"]] = spust(s, stav, ted)
        except Exception as e:  # jedna strategie nesmí zastavit ostatní
            chyby[s["jmeno"]] = f"{type(e).__name__}: {e}"[:200]
    S.zapis_text(S.DATA / "signal.json", S.json.dumps(dict(cas=ted.isoformat(timespec="seconds"), strategie=ven, chyby=chyby), ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
