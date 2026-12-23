import sys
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


def test_radek_bez_znacek():
    z = H.cti("Trump", rss("tariffs @someone #12"), "tema")[0]
    assert "@" not in H.radek(z) and "#" not in H.radek(z)
