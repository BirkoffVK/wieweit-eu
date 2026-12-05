"""Popis mjesta s PLZ-om za Fahrgast → Heimat → Ort (Sprint 02e, odluka Kresimira 18. 11. 2026).

Izvor: GeoNames Postal Codes (CC BY 4.0, www.geonames.org) – DE, AT, CH.
Ulaz:  tools/.cache/geonames/{DE,AT,CH}/{DE,AT,CH}.txt  (Kresimir skida s download.geonames.org/export/zip/)
Izlaz: web/public/orte/{de,at,ch}.json           – igra (učitava se tek kad igrač traži Ort)
       supabase/functions/_shared/orte.ts         – server provjerava da Ort postoji
       web/lib/regionen.ts                        – imena pokrajina u igri
PLZ služi samo za pretragu i razlikovanje istoimenih mjesta; sprema se samo mjesto + pokrajina.
Pokretanje (iz B_App): python tools/orte_plz.py
"""
import json
import re
import sys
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
        if region not in REGIONEN[land] or not name or not plz:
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


def main():
    schluessel = []
    for land in ("DE", "AT", "CH"):
        liste, verworfen = verarbeiten(land)
        ziel = APP / "web" / "public" / "orte" / f"{land.lower()}.json"
        ziel.write_text(
            json.dumps(
                {"quelle": "GeoNames Postal Codes (CC BY 4.0), www.geonames.org", "land": land, "regionen": REGIONEN[land],
                 "orte": liste},
                ensure_ascii=False, separators=(",", ":")),
            encoding="utf-8")
        schluessel += [f"{land}|{r}|{n}" for n, r, _ in liste]
        print(f"{land}: {len(liste)} mjesta, odbačeno redaka {verworfen} → {ziel.relative_to(APP)} ({ziel.stat().st_size // 1024} KB)")
    ts = APP / "supabase" / "functions" / "_shared" / "orte.ts"
    ts.write_text(
        "// AUTOMATSKI GENERIRANO (python tools/orte_plz.py) iz GeoNames Postal Codes (CC BY 4.0) – ne uređivati ovdje.\n"
        "// Ključ: LAND|REGION|Ort – server provjerava da izabrani Ort postoji.\n"
        f"export const REGIONEN: Record<string, Record<string, string>> = {json.dumps(REGIONEN, ensure_ascii=False)};\n"
        f"export const ORTE = new Set<string>({json.dumps(schluessel, ensure_ascii=False)});\n",
        encoding="utf-8")
    print(f"server: {len(schluessel)} ključeva → {ts.relative_to(APP)} ({ts.stat().st_size // 1024} KB)")
    lib = APP / "web" / "lib" / "regionen.ts"
    lib.write_text(
        "// AUTOMATSKI GENERIRANO (python tools/orte_plz.py) – ne uređivati ovdje.\n"
        "// Pokrajine za Fahrgast → Heimat → Ort (DE Bundesland, AT Bundesland, CH Kanton); ključ u bazi „LAND|KOD“.\n"
        "import { tId } from \"./texte\";\n"
        f"export const REGIONEN: Record<string, Record<string, string>> = {json.dumps(REGIONEN, ensure_ascii=False)};\n"
        "export const LAENDER: Record<string, string> = { DE: \"Deutschland\", AT: \"Österreich\", CH: \"Schweiz\" };\n"
        "// 65-07a: naziv na jeziku igrača iz tekstova (region.<LAND>_<kod>, land.<LAND>); gornji popisi = rezerva i redoslijed\n"
        "export function regionName(code: string | null | undefined): string {\n"
        "  if (!code) return \"\";\n"
        "  const [land, r] = code.split(\"|\");\n"
        "  return tId(\"region.\", `${land}_${r}`, REGIONEN[land]?.[r] ?? \"\");\n"
        "}\n"
        "export const landName = (land: string): string => tId(\"land.\", land, LAENDER[land] ?? land);\n",
        encoding="utf-8")
    print(f"igra: {lib.relative_to(APP)}")


if __name__ == "__main__":
    main()
