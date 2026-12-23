"""Sestaví stránku reportu Twin z vysledky/report_twin.json. python3 reporty/twin_stranka.py SLOŽKA -> index.html a svicky.json"""
import json, shutil, sys
from pathlib import Path
K = Path(__file__).resolve().parent.parent; C = Path(sys.argv[1]); C.mkdir(parents=True, exist_ok=True); r = json.loads((K / "vysledky/report_twin.json").read_text())
f = lambda x: ("+" if x > 0 else "−") + f"{abs(x):.1f}".replace(".", ","); a, b, y = (r["ucty"]["Twin"]["obd"][k] for k in ("2018–2026", "2010–2017", "2026"))
P = ["Není to nový test. V testu Twin neprošel, splnil 1 podmínku z 5, hlavně kvůli rokům 2010 až 2017. Report ukazuje, jak by se choval na našem účtu.",
     "Lepší výsledky od roku 2018 mohou být tím, že pravidla vznikla právě na těchto letech. Rozhodnou až nové dny, sledování nanečisto začíná 24. prosince.",
     "Pravidla jsme vyčetli z kódu a obchodů ve videu. Kopie sedí na všech 13 jeho obchodů z měsíce, který ukázal, starší roky jen přibližně.",
     "Náklad je 1,95 bodu na obchod: spread FTMO 1,45 a skluz 0,50 (ODHAD). Vstup průlomu počítáme přesně na hladině. V rychlém trhu by byl horší.",
     "Denní stop −1,5 % se kontroluje po minutách a při zásahu počítáme ještě 0,02 % navíc. V noci může být skutečné plnění horší. Obchody v seznamu jsou před denním stopem.",
     "Riziko je nastavené tak, aby se každý účet hýbal o 0,75 % denně (měřeno od roku 2020). Zisky se nepřipisují k účtu, každý rok začíná se 100 000 USD.",
     "Pokusy o challenge po měsících se překrývají, proto to není 96 nezávislých pokusů a procenta berte jen orientačně.",
     "Data do listopadu 2026 jsou z burzy (Databento), prosinec do 22. 12. z Yahoo. S14f tu má za rok 2026 15,0 %, v minulém reportu 14,7 %, protože její velikost je tu přepočtená o 2 % jinak.",
     f"Korelace s S14f od roku 2018 je {str(r['korelace']['Twin']).replace('.', ',')}, takže velké dny mají zčásti společné."]
t = (K / "reporty/twin_sablona.html").read_text()
for k, v in {"__TITUL__": f"Twin od roku 2018 vydělává {f(a['rocne'])} % ročně, v letech předtím prodělával", "__UVOD__": f"Twin Continuation je strategie na Nasdaq z TikToku od @matfinaps. Přehráli jsme ji na minutových cenách od července 2010 do 22. prosince 2026, po nákladech FTMO a s tvým rizikem „Střed“. V letech 2010 až 2017 vychází {f(b['rocne'])} % ročně. Nejsou to skutečné obchody.", "__POZN__": "".join(f"<li>{x}</li>" for x in P), "__DATA__": json.dumps(r, ensure_ascii=False, separators=(",", ":"))}.items(): t = t.replace(k, v)
(C / "index.html").write_text(t); shutil.copy(K / "vysledky/report_twin_svicky.json", C / "svicky.json")
