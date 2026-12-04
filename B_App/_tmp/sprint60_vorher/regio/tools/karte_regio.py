"""Karte Regio igara (Sprint 10b) iz karte Njemačke (web/data/karte_de.json, Natural Earth, javna domena).

Projekcija ostaje ista (ekvirektangularna), samo se pomakne i poveća na zemlje regije:
x' = (x - x0) · s, y' = (y - y0) · s  →  nova proj (lon0, top, k · s), lat0 isti. Zato build-data, polja i igra
rade bez izmjena. Zemlje regije = `laender` (crtaju se i režu polja), ostale zemlje Njemačke i susjedne države =
`nachbarn` (sivo), jezera = `seen`. Samo stdlib.

    python tools/karte_regio.py            ← svih 5 Regio igara (content/spiele.yaml)
    python tools/karte_regio.py de-regio-nord
Piše web/data/karte_<igra>.json.
"""
import json, re, sys
from pathlib import Path

B_APP = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(B_APP / "tools"))
from netz import lies_spiele  # noqa: E402

QUELLE = B_APP / "web" / "data" / "karte_de.json"
ZIEL_W, ZIEL_H = 640, 853   # okvir otprilike 3 : 4 (kao karta u igri)
RAND = 0.03                 # rub oko zemalja regije (udio širine/visine)
ZAHL = re.compile(r"(-?\d+(?:\.\d+)?),(-?\d+(?:\.\d+)?)")

def punkte(d):
    return [(float(x), float(y)) for x, y in ZAHL.findall(d)]

def umrechnen(d, x0, y0, s):
    return ZAHL.sub(lambda m: f"{(float(m.group(1)) - x0) * s:.1f},{(float(m.group(2)) - y0) * s:.1f}", d)

def im_bild(d, w, h, x0, y0, s):
    """barem jedna točka putanje u (proširenom) okviru – ostalo se ne sprema"""
    m = 0.25
    return any(-m * w <= (x - x0) * s <= (1 + m) * w and -m * h <= (y - y0) * s <= (1 + m) * h for x, y in punkte(d))

def karte(sp, de):
    iso = {f"DE-{c}" for c in sp["laender"]}
    eigene = [l for l in de["laender"] if l["iso"] in iso]
    if len(eigene) != len(iso): raise SystemExit(f"{sp['id']}: nisu nađene sve zemlje {sorted(iso)}")
    pts = [p for l in eigene for p in punkte(l["d"])]
    minx, maxx = min(p[0] for p in pts), max(p[0] for p in pts)
    miny, maxy = min(p[1] for p in pts), max(p[1] for p in pts)
    bw, bh = maxx - minx, maxy - miny
    minx, maxx, miny, maxy = minx - RAND * bw, maxx + RAND * bw, miny - RAND * bh, maxy + RAND * bh
    bw, bh = maxx - minx, maxy - miny
    s = min(ZIEL_W / bw, ZIEL_H / bh)
    w, h = round(bw * s), round(bh * s)
    p = de["proj"]
    import math
    C = math.cos(math.radians(p["lat0"]))
    proj = {"lon0": round(p["lon0"] + minx / (C * p["k"]), 6), "lat0": p["lat0"], "top": round(p["top"] - miny / p["k"], 6), "k": round(p["k"] * s, 4)}
    # ostale zemlje Njemačke kao susjedi (sivo), pa strane države
    nachbarn = [{"name": l["name"], "d": umrechnen(l["d"], minx, miny, s)} for l in de["laender"]
                if l["iso"] not in iso and im_bild(l["d"], w, h, minx, miny, s)]
    nachbarn += [{"name": n["name"], "d": umrechnen(n["d"], minx, miny, s)} for n in de["nachbarn"] if im_bild(n["d"], w, h, minx, miny, s)]
    out = {
        "quelle": de["quelle"] + " – izrez za " + sp["id"] + " (tools/karte_regio.py)",
        "spiel": sp["id"],
        "w": w, "h": h, "proj": proj,
        "laender": [{"name": l["name"], "iso": l["iso"], "d": umrechnen(l["d"], minx, miny, s)} for l in eigene],
        "nachbarn": nachbarn,
        "seen": [{"name": x["name"], "d": umrechnen(x["d"], minx, miny, s)} for x in de["seen"] if im_bild(x["d"], w, h, minx, miny, s)],
    }
    ziel = B_APP / "web" / "data" / f"karte_{sp['id']}.json"
    ziel.write_text(json.dumps(out, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print(f"{ziel.name}: {w}×{h}, povećanje {s:.2f}× (k {proj['k']}), {len(out['laender'])} zemalja, {len(nachbarn)} susjeda, {len(out['seen'])} jezera, {ziel.stat().st_size // 1024} kB")

if __name__ == "__main__":
    de = json.loads(QUELLE.read_text(encoding="utf-8"))
    spiele = lies_spiele()[0]
    ids = sys.argv[1:] or [i for i, sp in spiele.items() if sp.get("art") == "regio"]
    for i in ids:
        if spiele.get(i, {}).get("art") != "regio": raise SystemExit(f"nepoznata Regio igra {i}")
        karte(spiele[i], de)
