# Sprint 57-02 (9. 12. 2026): Natural Earth (javna domena) -> data/karte_<igra>.json za nove glavne igre (hr, gb) – isti oblik kao karte_de.json
# (karte_ne.py ostaje za Njemačku). Regije = spojene jedinice admin_1 (hr: županije → 5 regija, gb: jedinice → 6 regija); spajanje bez vanjskih
# biblioteka: susjedne jedinice dijele iste točke granice, zajednički rubovi se ponište, ostatak se složi u obrise.
#   python -I karte_land.py <mapa s NE geojsonima> <hr|gb> <izlaz.json>
# Ulaz: ne_10m_admin_1_states_provinces, ne_10m_admin_0_countries, ne_10m_lakes (geojson).
import json, math, os, sys
from collections import defaultdict

NE, IGRA, OUT = sys.argv[1], sys.argv[2], sys.argv[3]

# po igri: država (adm0_a3), okvir (lon, lat), projekcija, regije (oznaka → naziv) i pripadnost jedinice regiji, jezera
KONFIG = {
    "hr": {
        "adm0": "HRV", "okvir": (13.0, 19.7, 42.1, 46.8), "lat0": 44.5, "k": 146.0, "eps": 0.12,  # obala: preciznost ~1 km
        "regije": {"SR": "Središnja Hrvatska i Zagreb", "SJ": "Sjeverna Hrvatska", "SL": "Slavonija", "IK": "Istra i Kvarner", "DA": "Dalmacija"},
        # ISO 3166-2 županije → regija (Lika uz Središnju, dogovor 9. 12.)
        "jedinica": lambda p: {"HR-01": "SR", "HR-21": "SR", "HR-03": "SR", "HR-04": "SR", "HR-09": "SR",
                               "HR-02": "SJ", "HR-05": "SJ", "HR-06": "SJ", "HR-07": "SJ", "HR-20": "SJ",
                               "HR-10": "SL", "HR-11": "SL", "HR-12": "SL", "HR-14": "SL", "HR-16": "SL",
                               "HR-18": "IK", "HR-08": "IK",
                               "HR-13": "DA", "HR-15": "DA", "HR-17": "DA", "HR-19": "DA"}.get(p.get("iso_3166_2")),
        "jezera": [],
        "ime_susjeda": "NAME_HR",
    },
    "gb": {
        "adm0": "GBR", "okvir": (-8.4, 2.0, 49.8, 59.4), "lat0": 54.6, "k": 100.0, "eps": 0.2,
        "regije": {"SC": "Scotland", "NE": "North of England", "MW": "Midlands & Wales", "SW": "South West",
                   "LS": "London & South East", "NI": "Northern Ireland"},
        "jedinica": lambda p: ("SC" if p.get("geonunit") == "Scotland" else
                               "NI" if p.get("geonunit") == "Northern Ireland" else
                               "MW" if p.get("geonunit") == "Wales" or p.get("region") in ("West Midlands", "East Midlands") else
                               "NE" if p.get("region") in ("North West", "North East", "Yorkshire and the Humber") else
                               "SW" if p.get("region") == "South West" else "LS"),
        "jezera": ["Neagh", "Lomond", "Ness", "Windermere", "Erne"],
        "ime_susjeda": "NAME_EN",
    },
}
KF = KONFIG[IGRA]
LON_MIN, LON_MAX, LAT_MIN, LAT_MAX = KF["okvir"]
LON0, LAT0, TOP, K = LON_MIN, KF["lat0"], LAT_MAX, KF["k"]
C = math.cos(math.radians(LAT0))
W = round((LON_MAX - LON0) * C * K)
H = round((TOP - LAT_MIN) * K)


def P(lon, lat):
    return ((lon - LON0) * C * K, (TOP - lat) * K)


def dp(pts, eps):
    if len(pts) < 3:
        return pts
    (x1, y1), (x2, y2) = pts[0], pts[-1]
    dx, dy = x2 - x1, y2 - y1
    L = math.hypot(dx, dy) or 1e-9
    i, dm = 0, 0
    for j in range(1, len(pts) - 1):
        d = abs(dy * pts[j][0] - dx * pts[j][1] + x2 * y1 - y2 * x1) / L if L > 1e-9 else math.hypot(pts[j][0] - x1, pts[j][1] - y1)
        if d > dm:
            i, dm = j, d
    if dm > eps:
        return dp(pts[: i + 1], eps)[:-1] + dp(pts[i:], eps)
    return [pts[0], pts[-1]]


def u_okviru(lon, lat, rub=0.6):
    return LON_MIN - rub < lon < LON_MAX + rub and LAT_MIN - rub < lat < LAT_MAX + rub


def ringpath(ring, eps):
    pts = dp([P(*c[:2]) for c in ring], eps)
    if len(pts) < 4:
        return ""
    return "M" + "L".join(f"{x:.1f},{y:.1f}" for x, y in pts) + "Z"


def ringovi(g):
    polys = g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]
    return [ring for poly in polys for ring in poly]


def geompath(g, eps):
    return "".join(ringpath(r, eps) for r in ringovi(g) if any(u_okviru(c[0], c[1]) for c in r))


def spoji(geometrije):
    """obrisi unije: rub (a→b) koji se pojavi i kao (b→a) je unutarnja granica i otpada; ostatak se slaže u zatvorene prstenove"""
    kljuc = lambda c: (round(c[0], 6), round(c[1], 6))
    broj = defaultdict(int)
    rubovi = []
    for g in geometrije:
        for r in ringovi(g):
            pts = [kljuc(c) for c in r]
            for a, b in zip(pts, pts[1:]):
                if a == b:
                    continue
                rubovi.append((a, b))
                broj[frozenset((a, b))] += 1
    vanjski = defaultdict(list)
    for a, b in rubovi:
        if broj[frozenset((a, b))] == 1:
            vanjski[a].append(b)
    out, labav = [], 0
    while vanjski:
        start = next(iter(vanjski))
        prsten, x = [start], start
        while True:
            nast = vanjski.get(x)
            if not nast:
                break
            y = nast.pop()
            if not nast:
                del vanjski[x]
            prsten.append(y)
            x = y
            if y == start:
                break
        if prsten[-1] == start and len(prsten) >= 4:
            out.append(prsten)
        else:
            labav += 1
    return out, labav


ld = json.load(open(os.path.join(NE, "ne_10m_admin_1_states_provinces.geojson"), encoding="utf-8"))
po_regiji = defaultdict(list)
for f in ld["features"]:
    p = f["properties"]
    if p.get("adm0_a3") == KF["adm0"]:
        reg = KF["jedinica"](p)
        if reg is None:
            raise SystemExit(f"jedinica bez regije: {p.get('name')} {p.get('iso_3166_2')}")
        po_regiji[reg].append(f["geometry"])

laender = []
for reg, ime in KF["regije"].items():
    prstenovi, labav = spoji(po_regiji[reg])
    d = "".join(ringpath(r, KF["eps"]) for r in prstenovi if any(u_okviru(lon, lat) for lon, lat in r))
    if labav:  # nepotpuno spajanje → sigurni put: jedinice jedna uz drugu
        d = "".join(geompath(g, KF["eps"]) for g in po_regiji[reg])
    laender.append({"name": ime, "iso": f"{IGRA.upper()}-{reg}", "d": d})
    print(reg, len(po_regiji[reg]), "jedinica,", len(prstenovi), "obrisa", "(rezerva: bez spajanja)" if labav else "")

cd = json.load(open(os.path.join(NE, "ne_10m_admin_0_countries.geojson"), encoding="utf-8"))
nachbarn = []
for f in cd["features"]:
    p = f["properties"]
    if p["ADM0_A3"] != KF["adm0"] and any(u_okviru(c[0], c[1], 0.0) for r in ringovi(f["geometry"]) for c in r):
        nachbarn.append({"name": p.get(KF["ime_susjeda"]) or p["NAME"], "d": geompath(f["geometry"], 0.6)})

lk = json.load(open(os.path.join(NE, "ne_10m_lakes.geojson"), encoding="utf-8"))
seen = []
for f in lk["features"]:
    n = f["properties"].get("name") or ""
    g = f["geometry"]
    if any(s in n for s in KF["jezera"]) and any(u_okviru(c[0], c[1], 0.0) for r in ringovi(g) for c in r):
        seen.append({"name": n, "d": geompath(g, 0.3)})

json.dump({"quelle": "Natural Earth (public domain), naturalearthdata.com", "w": W, "h": H,
           "proj": {"lon0": LON0, "lat0": LAT0, "top": TOP, "k": K}, "laender": laender, "nachbarn": nachbarn, "seen": seen},
          open(OUT, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
print(len(laender), "regija,", len(nachbarn), "susjeda,", [s["name"] for s in seen], W, H, os.path.getsize(OUT) // 1024, "kB")
