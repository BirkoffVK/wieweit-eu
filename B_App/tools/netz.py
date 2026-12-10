"""Željeznička mreža između točaka (Koncept 2, Netzplan).

Gabrielov graf (veza a–b postoji ako nijedna druga točka ne leži u krugu nad promjerom a–b),
uz najveću duljinu veze i zabranjene veze iz orte*.yaml. Samo stdlib.
Piše content/routen/netz_<igra>.yaml. Izmjene: verbotene_verbindungen u orte*.yaml, pa ponovno pokrenuti.

    python tools/netz.py de                 ← glavna igra (orte.yaml), isto at / ch
    python tools/netz.py de-regio-nord      ← jedna Regio igra (Sprint 10b)
    python tools/netz.py regio              ← svih 5 Regio igara

Regio: kolodvori = orte.yaml sa `land` iz zemalja regije (content/spiele.yaml) + orte_regio.yaml s tim `regio`;
zabranjene veze iz obje datoteke; najdulja veza = regio_regeln.netz_max_km u spiele.yaml.
"""
import math, re, sys

FAEHREN = []  # 57-02: iz lies_orte (zadnja pročitana datoteka)
from pathlib import Path

CONTENT = Path(__file__).resolve().parents[1] / "content"
ROOT = CONTENT / "routen"
MAX_KM = {"de": 170, "at": 140, "ch": 90, "hr": 110, "gb": 150}  # 57-02: hr (gusta mreža, obala), gb (rijetka Škotska)

def lies_orte(datei):
    orte, verboten, modus = [], set(), None
    global FAEHREN
    FAEHREN = []
    for line in datei.read_text(encoding="utf-8").splitlines():
        s = line.strip()
        if s.startswith("verbotene_verbindungen:"): modus = "v"; continue
        if s.startswith("faehren:"): modus = "f"; continue  # 57-02: trajektne linije – uvijek u mreži
        if modus == "f" and s.startswith("- ["):
            a, b = [x.strip() for x in s[3:].split("]")[0].split(",")]
            FAEHREN.append((a, b))
        if s.startswith("orte:"): modus = "o"; continue
        if modus == "v" and s.startswith("- ["):
            a, b = [x.strip() for x in s[3:].split("]")[0].split(",")]
            verboten.add(frozenset((a, b)))
        if modus == "o" and s.startswith("- {"):
            felder = {}
            for teil in s[3:].rstrip("}").split(","):
                if ":" in teil:
                    k, v = teil.split(":", 1)
                    felder[k.strip()] = v.strip().strip('"')
            orte.append({"id": felder["id"], "name": felder["name"], "lat": float(felder["lat"]), "lon": float(felder["lon"]),
                         "land": felder.get("land", ""), "regio": felder.get("regio", "")})
    return orte, verboten

def lies_spiele():
    """content/spiele.yaml: igre (jedan redak po igri) i regio_regeln (ključ: vrijednost)."""
    spiele, regeln, modus = {}, {}, None
    for line in (CONTENT / "spiele.yaml").read_text(encoding="utf-8").splitlines():
        s = line.split("#")[0].rstrip()
        if not s.strip(): continue
        if s.startswith("spiele:"): modus = "s"; continue
        if s.startswith("regio_regeln:"): modus = "r"; continue
        if modus == "s" and s.strip().startswith("- {"):
            laender = re.search(r"laender:\s*\[([^\]]*)\]", s)
            rest = re.sub(r"laender:\s*\[[^\]]*\],?", "", s.strip()[3:].rstrip("}"))
            sp = {}
            for teil in rest.split(","):
                if ":" in teil:
                    k, v = teil.split(":", 1)
                    sp[k.strip()] = v.strip().strip('"')
            sp["laender"] = [x.strip() for x in laender.group(1).split(",")] if laender else []
            spiele[sp["id"]] = sp
        if modus == "r" and line.startswith("  ") and not line.startswith("   ") and ":" in s:
            k, v = s.strip().split(":", 1)
            v = v.strip()
            if re.fullmatch(r"-?\d+(\.\d+)?", v): regeln[k] = float(v)
    return spiele, regeln

def hav(a, b):
    R = 6371.0
    p1, p2 = math.radians(a["lat"]), math.radians(b["lat"])
    dp, dl = p2 - p1, math.radians(b["lon"] - a["lon"])
    h = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * R * math.asin(math.sqrt(h))

def bauen(name, orte, verboten, max_km):
    c = math.cos(math.radians(51))
    xy = {o["id"]: (o["lon"] * c, o["lat"]) for o in orte}
    kanten = []
    for i, a in enumerate(orte):
        for b in orte[i + 1:]:
            if frozenset((a["id"], b["id"])) in verboten: continue
            km = hav(a, b)
            if km > max_km: continue
            (x1, y1), (x2, y2) = xy[a["id"]], xy[b["id"]]
            mx, my, r2 = (x1 + x2) / 2, (y1 + y2) / 2, ((x1 - x2) ** 2 + (y1 - y2) ** 2) / 4
            if any((xy[o["id"]][0] - mx) ** 2 + (xy[o["id"]][1] - my) ** 2 < r2 * 0.98
                   for o in orte if o["id"] not in (a["id"], b["id"])):
                continue
            kanten.append((a["id"], b["id"], round(km)))
    # 57-02: trajekti (orte_<igra>.yaml › faehren) – veza bez obzira na graf i najdulju vezu
    po_id = {o["id"]: o for o in orte}
    imam = {frozenset((a, b)) for a, b, _ in kanten}
    for a, b in FAEHREN:
        if a not in po_id or b not in po_id: raise SystemExit(f"trajekt {a}–{b}: nepoznata točka")
        if frozenset((a, b)) not in imam: kanten.append((a, b, round(hav(po_id[a], po_id[b]))))
    # povezanost
    nachbarn = {o["id"]: set() for o in orte}
    for a, b, _ in kanten: nachbarn[a].add(b); nachbarn[b].add(a)
    gesehen, stapel = set(), [orte[0]["id"]]
    while stapel:
        x = stapel.pop()
        if x in gesehen: continue
        gesehen.add(x); stapel.extend(nachbarn[x] - gesehen)
    ziel = ROOT / f"netz_{name}.yaml"
    zeilen = [f"# Željeznička mreža ({name.upper() if name in MAX_KM else name}) – generirano s tools/netz.py (Gabrielov graf, ≤ {max_km:g} km).",
              "# km = zračna udaljenost između točaka. Ne uređivati ručno: mijenjaj orte*.yaml i pokreni ponovno.",
              f"# {len(orte)} točaka, {len(kanten)} veza, povezano: {'da' if len(gesehen) == len(orte) else 'NE'}",
              "kanten:"]
    zeilen += [f"  - [{a}, {b}, {km}]" for a, b, km in kanten]
    ziel.write_text("\n".join(zeilen) + "\n", encoding="utf-8")
    print(f"{ziel.name}: {len(orte)} točaka, {len(kanten)} veza, povezano {len(gesehen)}/{len(orte)}")
    nicht = [o["id"] for o in orte if o["id"] not in gesehen]
    if nicht: print("  nepovezano:", nicht)
    return kanten

def main(land):
    datei = ROOT / ("orte.yaml" if land == "de" else f"orte_{land}.yaml")
    orte, verboten = lies_orte(datei)
    bauen(land, orte, verboten, MAX_KM[land])

def regio_orte(sp):
    """kolodvori Regio igre: postojeći (orte.yaml) po zemlji + novi (orte_regio.yaml) po regiji"""
    alt, v1 = lies_orte(ROOT / "orte.yaml")
    neu, v2 = lies_orte(ROOT / "orte_regio.yaml")
    orte = [o for o in alt if o["land"] in sp["laender"]] + [o for o in neu if o["regio"] == sp["regio"]]
    ids = [o["id"] for o in orte]
    doppelt = {i for i in ids if ids.count(i) > 1}
    if doppelt: raise SystemExit(f"{sp['id']}: id dvaput: {sorted(doppelt)}")
    falsch = [o["id"] for o in orte if o["land"] not in sp["laender"]]
    if falsch: raise SystemExit(f"{sp['id']}: kolodvori izvan zemalja regije: {falsch}")
    return orte, v1 | v2

def regio(spiel_id):
    spiele, regeln = lies_spiele()
    sp = spiele.get(spiel_id)
    if not sp or sp.get("art") != "regio": raise SystemExit(f"nepoznata Regio igra {spiel_id} (content/spiele.yaml)")
    orte, verboten = regio_orte(sp)
    bauen(spiel_id, orte, verboten, regeln.get("netz_max_km", 75))

if __name__ == "__main__":
    arg = sys.argv[1] if len(sys.argv) > 1 else "de"
    if arg == "regio":
        for sid, sp in lies_spiele()[0].items():
            if sp.get("art") == "regio": regio(sid)
    elif arg.startswith("de-regio-"):
        regio(arg)
    else:
        main(arg)
