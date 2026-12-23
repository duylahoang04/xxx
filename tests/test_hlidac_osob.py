import datetime as dt, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import hlidac_osob as H


def rss(*polozky):
    d = H.email.utils.format_datetime(H.TED())
    return ("<rss><channel>" + "".join(f"<item><title>{t}</title><link>https://x/{i}</link><guid>{i}</guid><pubDate>{d}</pubDate></item>"
            for i, t in enumerate(polozky)) + "</channel></rss>").encode()


def test_filtr():
    assert [z["text"] for z in H.cti("Trump", rss("New TARIFFS on China", "Happy Birthday!"), "tema")] == ["New TARIFFS on China"]
    assert H.tema("https://cnbc.com/trump-tariffs-china") == [] and H.tema("intel on China") == []
    f = r"\bmusk\b"
    assert len(H.cti("Musk", rss("Musk warns on tariffs - Reuters", "Musk warns on tariffs - Blog", "Musk has a dog - Reuters"), f)) == 1


def test_zminky_se_nespusti():
    z = H.cti("Trump", rss("tariffs @someone #12"), "tema")[0]
    assert "@" not in H.radek(z) and "#" not in H.radek(z)


def test_neposila_dvakrat_a_hlasi_vypadek(monkeypatch):
    monkeypatch.setenv("GITHUB_REPOSITORY_OWNER", "o"); posl, kom = [], []
    def gh(cesta, data=None, metoda=None):
        if data is None: return [{"title": "Hlídač důležitých osob", "number": 1}] if cesta.startswith("issues?") else (kom if cesta.endswith("page=1") else [])
        posl.append(data["body"]); kom.append(data)
    monkeypatch.setattr(H, "github", gh)
    z = H.cti("Trump", rss("tariffs"), "tema"); monkeypatch.setattr(H, "stahni", lambda h: (z, ["Fed: projev: HTTPError"]))
    n = [0]; monkeypatch.setattr(H.time, "sleep", lambda s: n.__setitem__(0, n[0] + 1))
    zac = H.TED(); monkeypatch.setattr(H, "TED", lambda: zac + dt.timedelta(minutes=2 * n[0]))
    H.hlidej(zac + dt.timedelta(minutes=60)); H.hlidej(zac)
    assert sum("tariffs" in p for p in posl) == 1 and sum("nejde číst: Fed: projev" in p for p in posl) == 1
