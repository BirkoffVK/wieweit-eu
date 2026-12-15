"""Obrisi država ciljanog tržišta iz Natural Eartha (javna domena) → baza (obrisi_zemalja) – Sprint 78-10 (Kresimir 10. 12. 2026).

Ciljano tržište: Europa + Turska, Azerbajdžan, Gruzija, Armenija, Kazahstan, Rusija + Sjeverna, Srednja i Južna Amerika (Karibi) + Australija, NZ.
Oblik = karte.obris (kao arhivirani web/scripts/karte_land.py): { quelle, w, h, proj: {lon0, lat0, top, k}, laender: [{name, iso, d}], nachbarn, seen }.
Regije = jedinice admin_1 (bez ručnog spajanja; za postojeće karte DE/HR/GB ostaju ručne regije). Udaljena područja se izostavljaju
(Aljaska, Havaji, Kanari, Azori, Madeira, prekomorska Francuska, Svalbard, karipska Nizozemska, Galápagos, Ceuta/Melilla) – po šifri i po udaljenosti
od glavnine države. Rusija: istok preko 180. meridijana pomaknut (+360°). Karta najviše 960 px.
Ulaz: mapa s ne_10m_admin_1_states_provinces, ne_10m_admin_0_countries, ne_10m_lakes (.geojson, github.com/nvkelso/natural-earth-vector).
Izlaz: SQL po državi u izlaznu mapu (upsert u public.obrisi_zemalja) – izvodi Claude (npx supabase db query --remote -f …).
Pokretanje:  py -I tools/obrisi_ne.py <ne mapa> <izlazna mapa> [ISO3 …] [ISO 3166-2 …]
87-04 (12. 12. 2026): argument s crticom (npr. US-AK, US-HI) = obris samo tog dijela (jedinica admin_1) kao zaseban redak
(land = šifra dijela) – za Interrail regije s dijelovima koje obris države namjerno izostavlja (OHNE). Dodani FRO i GIB (IR-NORD, IR-IBER).
"""
import json, math, os, sys
from collections import defaultdict

ZIEL = """ALB AND AUT BLR BEL BIH BGR HRV CYP CZE DNK EST FIN FRA DEU GRC HUN ISL IRL ITA KOS LVA LIE LTU LUX MLT MDA MCO MNE NLD MKD NOR POL PRT
ROU RUS SMR SRB SVK SVN ESP SWE CHE UKR GBR VAT TUR AZE GEO ARM KAZ
USA CAN MEX GTM BLZ HND SLV NIC CRI PAN CUB JAM HTI DOM BHS TTO BRB LCA VCT GRD ATG DMA KNA PRI
COL VEN GUY SUR ECU PER BOL BRA PRY URY ARG CHL AUS NZL FRO GIB""".split()
# udaljena područja (admin_1 iso_3166_2)
OHNE = {"US-AK", "US-HI", "ES-TF", "ES-GC", "ES-CE", "ES-ML", "PT-20", "PT-30", "FR-GF", "FR-GP", "FR-MQ", "FR-RE", "FR-YT",
        "NO-21", "NO-22", "NO-X01~", "NL-BQ1", "NL-BQ2", "NL-BQ3", "EC-W"}
ANTIMERIDIAN = {"RUS"}
MAX_PX = 960
EPS = 0.25  # pojednostavljenje u px


def dp(pts, eps):
    if len(pts) < 3:
        return pts
    (x1, y1), (x2, y2) = pts[0], pts[-1]
    dx, dy = x2 - x1, y2 - y1
    L = math.hypot(dx, dy)
    i, dm = 0, 0.0
    for j in range(1, len(pts) - 1):
        d = abs(dy * pts[j][0] - dx * pts[j][1] + x2 * y1 - y2 * x1) / L if L > 1e-9 else math.hypot(pts[j][0] - x1, pts[j][1] - y1)
        if d > dm:
            i, dm = j, d
    if dm > eps:
        return dp(pts[: i + 1], eps)[:-1] + dp(pts[i:], eps)
    return [pts[0], pts[-1]]


def polys(g):
    return g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]] if g["type"] == "Polygon" else []


def flaeche(ring):
    a = 0.0
    for (x1, y1), (x2, y2) in zip(ring, ring[1:]):
        a += x1 * y2 - x2 * y1
    return abs(a) / 2 * math.cos(math.radians(sum(p[1] for p in ring) / len(ring)))


def mitte(ring):
    return sum(p[0] for p in ring) / len(ring), sum(p[1] for p in ring) / len(ring)


def main():
    ne, out = sys.argv[1], sys.argv[2]
    dijelovi = [x for x in sys.argv[3:] if "-" in x]  # 87-04: pojedini dijelovi (US-AK …)
    nur = set(x for x in sys.argv[3:] if "-" not in x) or (set() if dijelovi else set(ZIEL))
    os.makedirs(out, exist_ok=True)
    a1 = json.load(open(os.path.join(ne, "ne_10m_admin_1_states_provinces.geojson"), encoding="utf-8"))["features"]
    a0 = json.load(open(os.path.join(ne, "ne_10m_admin_0_countries.geojson"), encoding="utf-8"))["features"]
    seen_all = json.load(open(os.path.join(ne, "ne_10m_lakes.geojson"), encoding="utf-8"))["features"]
    po_land = defaultdict(list)
    for f in a1:
        po_land[f["properties"]["adm0_a3"]].append(f)
    laender0 = {f["properties"]["ADM0_A3"]: f for f in a0}

    a1_po_kodu = {f["properties"].get("iso_3166_2"): f for f in a1}
    poslovi = [(x, None) for x in ZIEL if x in nur] + [(a1_po_kodu[d]["properties"]["adm0_a3"], d) for d in dijelovi if d in a1_po_kodu]
    for d in dijelovi:
        if d not in a1_po_kodu:
            print(d, "nema u admin_1")
    for iso3, dio in poslovi:
        c0 = laender0.get(iso3)
        if not c0:
            print(iso3, "nema u admin_0")
            continue
        p0 = c0["properties"]
        iso2 = p0.get("ISO_A2_EH") if p0.get("ISO_A2_EH") not in (None, "-99") else p0.get("ISO_A2")
        shift = (lambda lon: lon + 360 if lon < 0 else lon) if iso3 in ANTIMERIDIAN else (lambda lon: lon)
        if dio:
            # 87-04: jedan dio (admin_1) kao zaseban obris; Aljaska preko 180. meridijana (Aleuti) → zapadna duljina
            f1 = a1_po_kodu[dio]
            if dio == "US-AK":
                shift = lambda lon: lon - 360 if lon > 0 else lon
            einheiten = [(f1["properties"].get("name") or f1["properties"].get("name_en") or "?", dio, f1["geometry"])]
            p0 = {**p0, "NAME_EN": einheiten[0][0]}
            iso2 = dio
        else:
            # jedinice: admin_1 (bez udaljenih), inače cijela država kao jedna jedinica
            einheiten = [(f["properties"].get("name") or f["properties"].get("name_en") or "?", f["properties"].get("iso_3166_2") or "", f["geometry"])
                         for f in po_land.get(iso3, []) if (f["properties"].get("iso_3166_2") or "") not in OHNE]
        if not einheiten:
            einheiten = [(p0["NAME"], iso2, c0["geometry"])]
        # prstenovi s pomakom; glavnina = poligoni ≥ 2 % površine države
        alle = []  # (einheit_idx, ring)
        for i, (_, _, g) in enumerate(einheiten):
            for poly in polys(g):
                ring = [(shift(c[0]), c[1]) for c in poly[0]]
                if len(ring) >= 4:
                    alle.append((i, ring, [[(shift(c[0]), c[1]) for c in r] for r in poly[1:]]))
        if not alle:
            print(iso3, "bez geometrije")
            continue
        # glavnina: od najvećeg poligona dodaju se poligoni čije je središte u okviru (+15 % raspona + 1°), dok se okvir ne prestane širiti
        start = max((r for _, r, _ in alle), key=flaeche)
        x0, x1 = min(p[0] for p in start), max(p[0] for p in start)
        y0, y1 = min(p[1] for p in start), max(p[1] for p in start)
        drin = lambda r: x0 - rx <= mitte(r)[0] <= x1 + rx and y0 - ry <= mitte(r)[1] <= y1 + ry
        while True:
            rx, ry = (x1 - x0) * 0.15 + 1.0, (y1 - y0) * 0.15 + 1.0
            sel = [r for _, r, _ in alle if drin(r)]
            nx0, nx1 = min(p[0] for r in sel for p in r), max(p[0] for r in sel for p in r)
            ny0, ny1 = min(p[1] for r in sel for p in r), max(p[1] for r in sel for p in r)
            if (nx0, nx1, ny0, ny1) == (x0, x1, y0, y1):
                break
            x0, x1, y0, y1 = min(x0, nx0), max(x1, nx1), min(y0, ny0), max(y1, ny1)
        alle = [(i, r, h) for i, r, h in alle if drin(r)]
        lon_min = min(p[0] for _, r, _ in alle for p in r); lon_max = max(p[0] for _, r, _ in alle for p in r)
        lat_min = min(p[1] for _, r, _ in alle for p in r); lat_max = max(p[1] for _, r, _ in alle for p in r)
        rand = max(0.2, (lon_max - lon_min) * 0.02)
        lon_min -= rand; lon_max += rand; lat_min -= rand; lat_max += rand
        lat0 = round((lat_min + lat_max) / 2, 2)
        C = math.cos(math.radians(lat0))
        k = round(MAX_PX / max((lon_max - lon_min) * C, lat_max - lat_min), 3)
        lon0, top = round(lon_min, 3), round(lat_max, 3)
        W, H = round((lon_max - lon0) * C * k), round((top - lat_min) * k)
        P = lambda lon, lat: ((lon - lon0) * C * k, (top - lat) * k)

        def ringpath(ring, eps=EPS):
            pts = dp([P(*c) for c in ring], eps)
            return "M" + "L".join(f"{x:.1f},{y:.1f}" for x, y in pts) + "Z" if len(pts) >= 4 else ""

        d_po = defaultdict(str)
        for i, r, holes in alle:
            d_po[i] += ringpath(r) + "".join(ringpath(h) for h in holes)
        laender = [{"name": einheiten[i][0], "iso": einheiten[i][1] or f"{iso2}-{i + 1}", "d": d} for i, d in d_po.items() if d]

        def im_okvir(lon, lat):
            return lon_min < lon < lon_max and lat_min < lat < lat_max

        nachbarn = []
        for f in a0:
            q = f["properties"]
            if q["ADM0_A3"] == iso3:
                continue
            d = ""
            for poly in polys(f["geometry"]):
                ring = [(shift(c[0]) if iso3 in ANTIMERIDIAN else c[0], c[1]) for c in poly[0]]
                if any(im_okvir(*c) for c in ring):
                    d += ringpath(ring, 0.8)
            if d:
                nachbarn.append({"name": q.get("NAME_EN") or q["NAME"], "d": d})
        seen = []
        for f in seen_all:
            q = f["properties"]
            if (q.get("scalerank") or 9) > 3:
                continue
            d = ""
            for poly in polys(f["geometry"]):
                ring = [(shift(c[0]), c[1]) for c in poly[0]]
                if any(im_okvir(*c) for c in ring):
                    d += ringpath(ring, 0.5)
            if d:
                seen.append({"name": q.get("name") or "", "d": d})
        obris = {"quelle": "Natural Earth (public domain), naturalearthdata.com", "w": W, "h": H,
                 "proj": {"lon0": lon0, "lat0": lat0, "top": top, "k": k}, "laender": laender, "nachbarn": nachbarn, "seen": seen}
        js = json.dumps(obris, ensure_ascii=False, separators=(",", ":"))
        q = lambda s: "'" + s.replace("'", "''") + "'"
        sql = (f"-- tools/obrisi_ne.py: obris {iso2} ({iso3}) iz Natural Eartha\n"
               f"insert into public.obrisi_zemalja (land, iso3, naziv, obris) values ({q(iso2)}, {q(iso3)}, {q(p0.get('NAME_EN') or p0['NAME'])}, {q(js)}::jsonb)\n"
               "on conflict (land) do update set iso3 = excluded.iso3, naziv = excluded.naziv, obris = excluded.obris, geaendert = now();\n")
        open(os.path.join(out, f"obris_{iso2}.sql"), "w", encoding="utf-8").write(sql)
        print(f"{iso2} {iso3}: {len(laender)} regija, {len(nachbarn)} susjeda, {len(seen)} jezera, {W}×{H} px, {len(js) // 1024} KB")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
