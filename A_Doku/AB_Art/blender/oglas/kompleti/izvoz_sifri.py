# Izvoz popisa animacija za Unity (LKU, sprint L3-20): kompleti/animacije3.json - šifra, ime u Blenderu, ime u Unityju,
# naziv iz kataloga, parametri i prvi red opisa. Unity ga kopira 1:1 u Assets/_Project/Resources/Likovi3/animacije3.json.
#   blender -b --factory-startup --python izvoz_sifri.py
# Pokrenuti nakon svake nove ili promijenjene animacije (uz provjeri_katalog.py).
import sys, re, json, inspect
D = r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/blender/oglas/kompleti/"
KAT = r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/blender/oglas/KATALOG_ANIMACIJA.md"
sys.path.insert(0, D); sys.path.append(r"C:/B_U_26/LKU/A_Tools/blender/AK/gradnja")
import animacije as AN

naziv = {}
for red in open(KAT, encoding="utf-8"):
    m = re.match(r"\|\s*(A\d+[a-z]?)\s*\|\s*([^|]+?)\s*\|", red)
    if m and m.group(1) not in naziv: naziv[m.group(1)] = m.group(2).replace("`", "").strip()


def unity_ime(sifra, ime):
    ostatak = ime[len(sifra) + 1:]
    return sifra + "_" + "".join(d[:1].upper() + d[1:] for d in ostatak.split("_") if d)


def kljuc(s):
    m = re.match(r"A(\d+)([a-z]?)", s); return (int(m.group(1)), m.group(2))


sve = []
for s in sorted(AN.ANIMACIJE, key=kljuc):
    fn = AN.ANIMACIJE[s]
    opis = (inspect.getdoc(fn) or "").split("\n")[0]
    sve.append({"sifra": s, "blender": fn.__name__, "unity": unity_ime(s, fn.__name__), "naziv": naziv.get(s, ""),
                "parametri": str(inspect.signature(fn)), "opis": opis})
izlaz = {"verzija": 1, "izvor": "wieweit-eu/A_Doku/AB_Art/blender/oglas/kompleti/animacije.py", "animacije": sve}
with open(D + "animacije3.json", "w", encoding="utf-8", newline="\n") as f:
    json.dump(izlaz, f, ensure_ascii=False, indent=1)
print("IZVOZ ŠIFRI:", len(sve), "animacija ->", D + "animacije3.json")
