"""Agent 4, Exekuce: provede, co agent 2 chce a agent 3 povolil.

Nanečisto zapíše schválené dny do obchody/<strategie>. Když je v nastaveni/Exekuce.md „mt5_demo“, posílá navíc příkazy
jedné strategie do MetaTraderu 5, a to jen na zadaný demo účet. Zápis příkazů: obchody/mt5_prikazy.csv.
"""
import math

import mt5_spojeni
import spolecne as S

SL_DNY = ["den", "verze", "rezim", "obchodu", "ciste_pct", "paka", "ucet_pct", "denni_stop", "poznamka"]
SL_OB = ["den", "verze", "rezim", "smer", "vstup_ny", "vstup", "vystup_ny", "vystup", "duvod", "ciste_pct"]
SL_PR = ["cas", "den_ny", "strategie", "akce", "duvod", "symbol", "objem", "cena_signal", "cena_stred", "cena_plneni", "zhorseni_bodu", "zpozdeni_s", "zisk", "ticket", "vysledek"]
MAX_POKUSU = 3


def zapis_papir(riz):
    for j, r in riz["strategie"].items():
        sl = S.OBCHODY / j
        dny, ob = S.cti_csv(sl / "dny.csv"), S.cti_csv(sl / "obchody.csv")
        mam = {(x["den"], x["verze"]) for x in dny}
        nove = [x for x in r["dny"] if (x["den"], x["verze"]) not in mam]
        if nove or not (sl / "dny.csv").exists():
            klice = {(x["den"], x["verze"]) for x in nove}
            S.zapis_csv(sl / "obchody.csv", SL_OB, ob + [o for o in r["obchody"] if (o["den"], o["verze"]) in klice])
            S.zapis_csv(sl / "dny.csv", SL_DNY, dny + nove)


class Mt5:
    """Jeden průchod nad demo účtem: srovná skutečnou pozici s cílem."""

    def __init__(self, ex, ted):
        self.ex, self.ted = ex, ted
        self.m = mt5_spojeni.pripoj(ex.get("terminal", ""))
        self.ucet = mt5_spojeni.demo_ucet(self.m, ex["ucet"])
        self.vedle = ex.get("vedle_robota", False)  # srovnávací zkouška: agenti i robot na jednom účtu, každý půlku
        if self.vedle and self.ucet.margin_mode != self.m.ACCOUNT_MARGIN_MODE_RETAIL_HEDGING:
            raise RuntimeError("účet slučuje pozice do jedné, agenti a robot na něm spolu běžet nemůžou")
        self.pamet = S.cti_json(S.DATA / "exekuce.json", {})
        if self.pamet.get("ucet") != ex["ucet"]:
            self.pamet = dict(ucet=ex["ucet"], pokusy={}, pozice={})
        self.radky = []

    def uloz(self):
        S.zapis_text(S.DATA / "exekuce.json", S.json.dumps(self.pamet, ensure_ascii=False, indent=1))

    def pozice(self):
        p = self.m.positions_get()
        if p is None:
            raise RuntimeError(f"MT5 nevrátil pozice: {self.m.last_error()}")
        return p

    def zapis(self, **k):
        self.radky.append(dict.fromkeys(SL_PR, "") | dict(cas=self.ted.astimezone().strftime("%Y-%m-%d %H:%M:%S"), den_ny=S.ny(self.ted).date().isoformat(),
                                                          strategie=self.ex["strategie"]) | k)

    def posli(self, symbol, smer, objem, **navic):
        """Tržní příkaz. Vrací (povedlo se, střed trhu před odesláním, cena plnění, text výsledku)."""
        m, info, t = self.m, self.m.symbol_info(symbol), self.m.symbol_info_tick(symbol)
        if info is None or t is None or min(t.bid, t.ask) <= 0:
            raise RuntimeError(f"MT5 nedává cenu {symbol}")
        plneni = m.ORDER_FILLING_FOK if info.filling_mode & 1 else m.ORDER_FILLING_IOC if info.filling_mode & 2 else m.ORDER_FILLING_RETURN
        cena = t.ask if smer > 0 else t.bid
        r = m.order_send(dict(action=m.TRADE_ACTION_DEAL, symbol=symbol, volume=objem, type=m.ORDER_TYPE_BUY if smer > 0 else m.ORDER_TYPE_SELL,
                              price=cena, deviation=max(20, round(cena * 0.0005 / info.point)), magic=mt5_spojeni.MAGIC, comment="agenti",
                              type_time=m.ORDER_TIME_GTC, type_filling=plneni) | navic)
        stred = (t.bid + t.ask) / 2
        if r is None:
            return False, stred, None, f"nic nevrátil: {m.last_error()}"
        ok = r.retcode in (m.TRADE_RETCODE_DONE, m.TRADE_RETCODE_DONE_PARTIAL)
        return ok, round(stred, 5), round(r.price or cena, 5), "ok" if ok else f"odmítnuto {r.retcode} {r.comment}"

    def zavri(self, p, duvod):
        smer = 1 if p.type == self.m.POSITION_TYPE_BUY else -1
        ok, stred, cena, text = self.posli(p.symbol, -smer, p.volume, position=p.ticket)
        self.zapis(akce="zavřít", duvod=duvod, symbol=p.symbol, objem=p.volume, cena_stred=stred, cena_plneni=cena or "",
                   zhorseni_bodu=round((stred - cena) * smer, 3) if ok else "", zisk=round(p.profit, 2), ticket=p.ticket, vysledek=text)
        if ok:
            self.pamet["pozice"].pop(str(p.ticket), None)
        return ok

    def otevri(self, cil, s, riz, d):
        smer, symbol = cil["smer"], self.ex["symbol"]
        klic = f"{d['den']} {cil['vstup_ny']} {smer}"
        pokusy = self.pamet["pokusy"].get(klic, 0)
        if pokusy >= MAX_POKUSU:
            return
        n = S.ny(self.ted)
        zpozdeni = (n - S.datetime.fromisoformat(f"{d['den']}T{cil['vstup_ny']}")).total_seconds()
        if zpozdeni > self.ex["max_zpozdeni_min"] * 60:
            self.pamet["pokusy"][klic] = MAX_POKUSU
            self.zapis(akce="neotevřeno", duvod=f"pozdě o {zpozdeni / 60:.0f} min", symbol=symbol, cena_signal=cil["cena"], vysledek="přeskočeno")
            return
        if not self.m.symbol_select(symbol, True):
            raise RuntimeError(f"symbol {symbol} v MT5 není")
        info, t = self.m.symbol_info(symbol), self.m.symbol_info_tick(symbol)
        if info is None or t is None or min(t.bid, t.ask) <= 0 or info.trade_tick_size <= 0 or info.trade_tick_value <= 0:
            raise RuntimeError(f"MT5 nedává cenu nebo hodnotu bodu {symbol}")
        cena = t.ask if smer > 0 else t.bid
        bod = info.trade_tick_value / info.trade_tick_size  # kolik měny účtu udělá 1 bod ceny na 1 lot
        cast = 0.5 if self.vedle else 1
        objem = riz["equity"] * min(d["paka"], riz["max_paka"]) * cast / (cena * bod)
        objem = round(math.floor(min(objem, info.volume_max) / info.volume_step + 1e-9) * info.volume_step, 8)
        if objem < info.volume_min:
            self.pamet["pokusy"][klic] = MAX_POKUSU
            self.zapis(akce="neotevřeno", duvod="účet je na nejmenší objem malý", symbol=symbol, cena_signal=cil["cena"], vysledek="přeskočeno")
            return
        # tvrdý stop přímo u brokera: nejdál tam, kde by došel denní limit; stop strategie, když je blíž
        dal = riz["zbyva_dnes"] * cast / (objem * bod)
        if s["stop"]:
            dal = min(dal, cena * s["stop"] / 100)
        dal = max(dal, info.trade_stops_level * info.point)
        navic = dict(sl=round(cena - smer * dal, info.digits))
        if s["cil"]:
            navic["tp"] = round(cena + smer * max(cena * s["cil"] / 100, info.trade_stops_level * info.point), info.digits)
        self.pamet["pokusy"][klic] = pokusy + 1
        self.uloz()  # dřív než příkaz odejde, ať ho po pádu programu nepošle víckrát, než smí
        ok, stred, plneni, text = self.posli(symbol, smer, objem, **navic)
        moje = [p for p in self.pozice() if p.magic == mt5_spojeni.MAGIC and p.symbol == symbol]
        if ok:
            self.pamet["pokusy"][klic] = MAX_POKUSU
        for p in moje:
            self.pamet["pozice"][str(p.ticket)] = dict(symbol=symbol, smer=smer, den=d["den"])
        self.zapis(akce="nákup" if smer > 0 else "prodej", duvod=f"signál {cil['vstup_ny']} NY", symbol=symbol, objem=objem, cena_signal=cil["cena"], cena_stred=stred,
                   cena_plneni=plneni or "", zhorseni_bodu=round((plneni - stred) * smer, 3) if ok else "", zpozdeni_s=round(zpozdeni), ticket=moje[0].ticket if moje else "", vysledek=text)

    def zavrene_u_brokera(self, moje):
        """Pozice, které zmizely bez nás: zasáhl stop, cíl nebo je někdo zavřel ručně."""
        for ticket, p in list(self.pamet["pozice"].items()):
            if int(ticket) in {x.ticket for x in moje}:
                continue
            obchody = self.m.history_deals_get(position=int(ticket)) or ()
            ven = [o for o in obchody if o.entry != self.m.DEAL_ENTRY_IN]
            if not ven:
                continue  # historie se ještě nestáhla, zkusí se příště
            duvod = {self.m.DEAL_REASON_SL: "stop u brokera", self.m.DEAL_REASON_TP: "cíl u brokera"}.get(ven[-1].reason, "zavřeno mimo agenta")
            self.zapis(akce="zavřít", duvod=duvod, symbol=p["symbol"], objem=sum(o.volume for o in ven), cena_plneni=ven[-1].price,
                       zisk=round(sum(o.profit + o.swap + o.commission for o in obchody), 2), ticket=ticket, vysledek="ok")
            del self.pamet["pozice"][ticket]

    def srovnej(self, sig, riz):
        ex = self.ex
        vse = self.pozice()
        moje = [p for p in vse if p.magic == mt5_spojeni.MAGIC]
        self.zavrene_u_brokera(moje)
        s = sig["strategie"].get(ex["strategie"])
        den, minuta = S.seance(self.ted)
        d = s and s["dnes"]
        cil = None  # None = nevím: nic neotvírat, otevřené nechat se stopem u brokera
        if d and d["den"] == den and not d["vynechat"]:
            cil = d["cil"]
        duvod = "pravidlo"
        if riz["zavrit_vse"]:
            cil, duvod = dict(smer=0), riz["duvod"]
        elif minuta is None or (s and minuta >= s["konec"]) or minuta >= S.ZAVRENI:
            cil, duvod = dict(smer=0), "konec dne"
        zbyva = []
        for p in moje:
            smer = 1 if p.type == self.m.POSITION_TYPE_BUY else -1
            stara = self.pamet["pozice"].get(str(p.ticket), {}).get("den", den) != den
            if p.symbol != ex["symbol"] or stara or (cil is not None and smer != cil["smer"]):
                if self.zavri(p, "zůstala z dřívějška" if stara else duvod):
                    continue
            zbyva.append(p)
        if cil and cil["smer"] and not zbyva and riz["povoleno"]:
            znam = {mt5_spojeni.MAGIC} | ({mt5_spojeni.MAGIC_ROBOTA} if self.vedle else set())
            if any(p.symbol == ex["symbol"] and p.magic not in znam for p in vse):
                raise RuntimeError(f"na {ex['symbol']} je cizí pozice, neotvírám")
            self.otevri(cil, s, riz, d)


def main(ted=None):
    ted = ted or S.ted()
    cerstve = lambda x: x.get("cas") == S.cti_json(S.DATA / "stav.json", {}).get("cas")
    riz = S.cti_json(S.DATA / "riziko.json", {})
    sig = S.cti_json(S.DATA / "signal.json", {})
    if riz.get("strategie"):
        zapis_papir(riz)
    chyba = ""
    try:
        ex = S.nacti_exekuci()
        if ex["kam"] == "mt5_demo":
            r, g = riz.get("mt5"), sig
            if not (cerstve(riz) and r):  # bez čerstvého slova od agenta 3 se nic neotvírá
                r = dict(povoleno=False, zavrit_vse=False, duvod="agent 3 neodpověděl")
            if not cerstve(sig):
                g = dict(strategie={})
            b = Mt5(ex, ted)
            try:
                b.srovnej(g, r)
            finally:
                b.uloz()
                if b.radky:
                    c = S.OBCHODY / "mt5_prikazy.csv"
                    S.zapis_csv(c, SL_PR, S.cti_csv(c) + b.radky)
    except Exception as e:
        chyba = str(e)[:200]
    S.zapis_text(S.DATA / "exekuce_stav.json", S.json.dumps(dict(chyba=chyba), ensure_ascii=False))


if __name__ == "__main__":
    main()
