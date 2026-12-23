"""Sestaví stránku reportu VD2 z vysledky/report_vd2.json. python3 reporty/vd2_stranka.py SLOŽKA -> index.html a svicky.json"""
import json, shutil, sys
from pathlib import Path
K = Path(__file__).resolve().parent.parent; C = Path(sys.argv[1]); C.mkdir(parents=True, exist_ok=True); r = json.loads((K / "vysledky/report_vd2.json").read_text())
P = ["<b>AI neprošla.</b> V jejích „klidných“ dnech bylo velkých dnů skoro stejně jako v ostatních (18 proti 22 %). Úprava podle ní dopadla hůř než S14f samotná a náhodné přeházení stejných zásahů ji porazilo v 63 % případů.",
     "<b>Výpočet bez AI vypadá lépe, ale laťku těsně netrefil.</b> Lepší než náhoda byl v 94 % případů, potřeba bylo 95 %. V samostatném testu předpovědi navíc na těchto měsících nebyl průkazně lepší než samotný VIX. Je to stopa k dalšímu testu, ne důvod měnit strategii.",
     "Osmnáct měsíců je málo. Rozdíl mezi účty dělá pár velkých dnů a denní stop. Účet s AI kvůli němu přišel o celý velký den 5. června 2026, takže zisk 0,3 % je zčásti smůla. Bez denního stopu je pořadí účtů stejné: Sharpe S14f 0,35, s AI 0,26, s výpočtem 0,70.",
     "Není to dnešní AI ani hotový bot na Metaculus. Dnešní AI roky 2025 a 2026 zná, takže by na nich podváděla. Použili jsme volně dostupnou Qwen3-30B z dubna 2025. Silnější AI se dá férově ověřit jen dopředu.",
     "Tahle AI dostala i údaj, kolik velkých dnů bylo za poslední rok, a její odhad se ho držel víc než zpráv. Jiné zadání by mohlo dopadnout jinak, ale zkoušet ho na stejných měsících by už nebylo férové.",
     "V první verzi vyhodnocení byla chyba: S14f v ní neměla vlastní řízení velikosti pozice. Opravili jsme ji a spočítali znovu, závěr o AI se nezměnil. U výpočtu bez AI se výsledek zlepšil, a proto ho bereme opatrněji.",
     "Náklad je 1,95 bodu na obchod: spread FTMO 1,45 a skluz 0,50 (ODHAD). Deset dnů bez zpráv se obchodovalo plnou velikostí. Pravidla pro pátky a dny Fedu tu nejsou, proto se rok 2026 trochu liší od dřívějších reportů."]
t = (K / "reporty/vd2_sablona.html").read_text().replace("__POZN__", "".join(f"<li>{x}</li>" for x in P)).replace("__DATA__", json.dumps(r, ensure_ascii=False, separators=(",", ":")))
(C / "index.html").write_text(t); shutil.copy(K / "vysledky/report_vd2_svicky.json", C / "svicky.json")
