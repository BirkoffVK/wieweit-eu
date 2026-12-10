"""Popis mjesta s PLZ-om za Fahrgast → Heimat → Ort (Sprint 02e, odluka Kresimira 18. 11. 2026).

Izvor: GeoNames Postal Codes (CC BY 4.0, www.geonames.org).
Ulaz:  tools/.cache/geonames/<LAND>/<LAND>.txt  (skida se s download.geonames.org/export/zip/)
Izlaz (78-00k, Kresimir 10. 12. 2026: sadržaj bez builda): SQL za bazu – heimat_regionen + heimat_orte
       supabase/migrations/<vrijeme>_heimat_<land>_<n>.sql (≤ 7.000 mjesta po datoteci; izvodi se i premješta u Done/).
       Igra (Worker /daten/heimat/<LAND>.json) i Edge (provjera mjesta) čitaju bazu – bez builda i deploya.
Pokrajine: nazivi iz REGIONEN (DE, AT, CH – njemački); za ostale zemlje iz GeoNamesa (stupac admin name1, izvorni jezik).
PLZ služi samo za pretragu i razlikovanje istoimenih mjesta; sprema se samo mjesto + pokrajina.
Pokretanje (iz B_App): python tools/orte_plz.py HR GB   (bez argumenata: DE AT CH)
"""
import re
import sys
from datetime import datetime
from pathlib import Path

APP = Path(__file__).resolve().parent.parent
QUELLE = APP / "tools" / ".cache" / "geonames"

# Großkunden-PLZ (tvrtke, uredi …) u GeoNamesu nemaju točnost (stupac 12) – takve retke propuštamo samo ako izgledaju kao mjesto
SPERRE = re.compile(
    r"GmbH|mbH|\bAG\b|\bKG\b|\beG\b|e\.V|Agentur|Deutsche|Versicherung|Bank|[Kk]asse|Amt\b|[Aa]mt |Universit|Klinik|"
    r"Verwaltung|Verlag|Stadtwerke|Ministerium|Institut|Gericht|Bundes|Landes|Zentrale|Service|Post|Krankenhaus|"
    r"Hochschule|Behörde|Direktion|Werk|Versand|Center|Gruppe|Gesellschaft|Genossenschaft|Verband|Verein|Kreis\b|"
    r"Landkreis|Bezirk|Praxis|Radio|Fernseh|Zeitung|Lotterie|Gewerkschaft|Bistum|Kirche|Stiftung|Akademie|Schule|"
    r"Kaserne|Bundeswehr|Polizei|Messe|Flughafen|Hospital|Rundfunk|Dr\.|Fa\.|Firma|Aktiengesellschaft"
)
KLEIN_OK = {"am", "an", "der", "die", "den", "dem", "im", "in", "bei", "ob", "auf", "vor", "zum", "zur", "unter", "über",
            "a.", "d.", "i.", "b.", "v.", "u.", "a.d.", "i.d.", "und", "ober", "unter"}

REGIONEN = {
    "DE": {"BW": "Baden-Württemberg", "BY": "Bayern", "BE": "Berlin", "BB": "Brandenburg", "HB": "Bremen", "HH": "Hamburg",
           "HE": "Hessen", "MV": "Mecklenburg-Vorpommern", "NI": "Niedersachsen", "NW": "Nordrhein-Westfalen",
           "RP": "Rheinland-Pfalz", "SL": "Saarland", "SN": "Sachsen", "ST": "Sachsen-Anhalt", "SH": "Schleswig-Holstein",
           "TH": "Thüringen"},
    "AT": {"01": "Burgenland", "02": "Kärnten", "03": "Niederösterreich", "04": "Oberösterreich", "05": "Salzburg",
           "06": "Steiermark", "07": "Tirol", "08": "Vorarlberg", "09": "Wien"},
    "CH": {"AG": "Aargau", "AR": "Appenzell Ausserrhoden", "AI": "Appenzell Innerrhoden", "BL": "Basel-Landschaft",
           "BS": "Basel-Stadt", "BE": "Bern", "FR": "Freiburg", "GE": "Genf", "GL": "Glarus", "GR": "Graubünden",
           "JU": "Jura", "LU": "Luzern", "NE": "Neuenburg", "NW": "Nidwalden", "OW": "Obwalden", "SH": "Schaffhausen",
           "SZ": "Schwyz", "SO": "Solothurn", "SG": "St. Gallen", "TI": "Tessin", "TG": "Thurgau", "UR": "Uri",
           "VD": "Waadt", "VS": "Wallis", "ZG": "Zug", "ZH": "Zürich"},
}


# pokrajine zemalja izvan REGIONEN – iz GeoNamesa (popunjava lesen)
NAMEN: dict[str, dict[str, str]] = {}


def sieht_aus_wie_ort(name: str) -> bool:
    if SPERRE.search(name) or re.search(r"[0-9&+\"/@]", name) or len(name) > 40:
        return False
    teile = name.replace("(", " ").replace(")", " ").split()
    if not teile or len(teile) > 5:
        return False
    return all(t[0].isupper() or t.lower() in KLEIN_OK for t in teile)


def lesen(land: str):
    datei = QUELLE / land / f"{land}.txt"
    if not datei.exists():
        sys.exit(f"nema {datei}")
    zeilen = []
    for z in datei.read_text(encoding="utf-8").splitlines():
        f = z.split("\t")
        if len(f) < 12:
            continue
        plz, name, region, genau = f[1].strip(), f[2].strip(), f[4].strip(), f[11].strip()
        if land not in REGIONEN and region and f[3].strip():
            NAMEN.setdefault(land, {}).setdefault(region, f[3].strip())
        if region not in (REGIONEN.get(land) or NAMEN.get(land, {})) or not name or not plz:
            continue
        name = re.sub(r"\s+\d+$", "", name)  # CH: „Aarau 1“ (poštanski ured) → Aarau
        zeilen.append((plz, name, region, genau))
    return zeilen


def verarbeiten(land: str):
    zeilen = lesen(land)
    sicher = {(n, r) for _, n, r, g in zeilen if g}
    erste_woerter = {n for n, _ in sicher}
    orte: dict[tuple[str, str], set[str]] = {}
    verworfen = 0
    for plz, name, region, genau in zeilen:
        if not genau:
            if land == "CH" or not sieht_aus_wie_ort(name):
                verworfen += 1
                continue
            teile = name.split(" ", 1)
            # „Varel Büppel“, „Hamburg Sankt Pauli“ = mjesto + dio mjesta → ostaje samo mjesto (već postoji)
            if len(teile) == 2 and teile[0] in erste_woerter and teile[1].split()[0].lower() not in KLEIN_OK:
                verworfen += 1
                continue
        elif SPERRE.search(name):
            verworfen += 1
            continue
        orte.setdefault((name, region), set()).add(plz)
    liste = sorted(([n, r, " ".join(sorted(p))] for (n, r), p in orte.items()), key=lambda x: (x[0].casefold(), x[1]))
    return liste, verworfen


def q(s: str) -> str:
    return "'" + s.replace("'", "''") + "'"


def main():
    sys.stdout.reconfigure(encoding="utf-8")  # Windows konzola
    laender = [a.upper() for a in sys.argv[1:]] or ["DE", "AT", "CH"]
    stempel = datetime.now().strftime("%Y%m%d%H%M%S")
    mig = APP / "supabase" / "migrations"
    nl = "\n"
    for land in laender:
        liste, verworfen = verarbeiten(land)
        regionen = REGIONEN.get(land) or NAMEN.get(land, {})
        reg = ("," + nl).join(f"({q(land)}, {q(k)}, {q(v)})" for k, v in regionen.items())
        teile = [liste[i:i + 7000] for i in range(0, len(liste), 7000)] or [[]]
        for n, teil in enumerate(teile, 1):
            sql = f"-- tools/orte_plz.py: zavičaj {land} (GeoNames Postal Codes, CC BY 4.0), dio {n}/{len(teile)}{nl}begin;{nl}"
            if n == 1:
                sql += (f"insert into public.heimat_regionen (land, kod, naziv) values{nl}{reg}{nl}"
                        f"on conflict (land, kod) do update set naziv = excluded.naziv;{nl}")
            if teil:
                orte = ("," + nl).join(f"({q(land)}, {q(r)}, {q(o)}, {q(p)})" for o, r, p in teil)
                sql += (f"insert into public.heimat_orte (land, region, name, plz) values{nl}{orte}{nl}"
                        f"on conflict (land, region, name) do update set plz = excluded.plz;{nl}")
            sql += f"commit;{nl}"
            ziel = mig / f"{stempel}_heimat_{land.lower()}_{n}.sql"
            ziel.write_text(sql, encoding="utf-8")
            print(f"{land}: {len(teil)} mjesta → {ziel.relative_to(APP)} ({ziel.stat().st_size // 1024} KB)")
        print(f"{land}: ukupno {len(liste)} mjesta, {len(regionen)} pokrajina, odbačeno redaka {verworfen}")


if __name__ == "__main__":
    main()
