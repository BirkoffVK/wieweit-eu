"""Željeznička mreža između točaka (Koncept 2, Netzplan).

Gabrielov graf (veza a–b postoji ako nijedna druga točka ne leži u krugu nad promjerom a–b),
uz najveću duljinu veze i zabranjene veze iz orte*.yaml. Samo stdlib.
Piše content/routen/netz_<land>.yaml. Izmjene: verbotene_verbindungen u orte*.yaml, pa ponovno pokrenuti.

    python tools/netz.py de
"""
import math, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "content" / "routen"
MAX_KM = {"de": 170, "at": 140, "ch": 90}

def lies_orte(datei):
    orte, verboten, modus = [], set(), None
    for line in datei.read_text(encoding="utf-8").splitlines():
        s = line.strip()
        if s.startswith("verbotene_verbindungen:"): modus = "v"; continue
        if s.startswith("orte:"): modus = "o"; continue
        if modus == "v" and s.startswith("- ["):
            a, b = [x.strip() for x in s[3:].rstrip("]").split(",")]
            verboten.add(frozenset((a, b)))
        if modus == "o" and s.startswith("- {"):
            felder = {}
            for teil in s[3:].rstrip("}").split(","):
                if ":" in teil:
                    k, v = teil.split(":", 1)
                    felder[k.strip()] = v.strip().strip('"')
            orte.append({"id": felder["id"], "name": felder["name"], "lat": float(felder["lat"]), "lon": float(felder["lon"])})
    return orte, verboten

def hav(a, b):
    R = 6371.0
    p1, p2 = math.radians(a["lat"]), math.radians(b["lat"])
    dp, dl = p2 - p1, math.radians(b["lon"] - a["lon"])
    h = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * R * math.asin(math.sqrt(h))

def main(land):
    datei = ROOT / ("orte.yaml" if land == "de" else f"orte_{land}.yaml")
    orte, verboten = lies_orte(datei)
    c = math.cos(math.radians(51))
    xy = {o["id"]: (o["lon"] * c, o["lat"]) for o in orte}
    kanten = []
    for i, a in enumerate(orte):
        for b in orte[i + 1:]:
            if frozenset((a["id"], b["id"])) in verboten: continue
            km = hav(a, b)
            if km > MAX_KM[land]: continue
            (x1, y1), (x2, y2) = xy[a["id"]], xy[b["id"]]
            mx, my, r2 = (x1 + x2) / 2, (y1 + y2) / 2, ((x1 - x2) ** 2 + (y1 - y2) ** 2) / 4
            if any((xy[o["id"]][0] - mx) ** 2 + (xy[o["id"]][1] - my) ** 2 < r2 * 0.98
                   for o in orte if o["id"] not in (a["id"], b["id"])):
                continue
            kanten.append((a["id"], b["id"], round(km)))
    # povezanost
    nachbarn = {o["id"]: set() for o in orte}
    for a, b, _ in kanten: nachbarn[a].add(b); nachbarn[b].add(a)
    gesehen, stapel = set(), [orte[0]["id"]]
    while stapel:
        x = stapel.pop()
        if x in gesehen: continue
        gesehen.add(x); stapel.extend(nachbarn[x] - gesehen)
    ziel = ROOT / f"netz_{land}.yaml"
    zeilen = [f"# Željeznička mreža ({land.upper()}) – generirano s tools/netz.py (Gabrielov graf, ≤ {MAX_KM[land]} km).",
              "# km = zračna udaljenost između točaka. Ne uređivati ručno: mijenjaj orte*.yaml i pokreni ponovno.",
              f"# {len(orte)} točaka, {len(kanten)} veza, povezano: {'da' if len(gesehen) == len(orte) else 'NE'}",
              "kanten:"]
    zeilen += [f"  - [{a}, {b}, {km}]" for a, b, km in kanten]
    ziel.write_text("\n".join(zeilen) + "\n", encoding="utf-8")
    print(f"{ziel.name}: {len(kanten)} veza, povezano {len(gesehen)}/{len(orte)}")
    nicht = [o["id"] for o in orte if o["id"] not in gesehen]
    if nicht: print("nepovezano:", nicht)

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "de")
