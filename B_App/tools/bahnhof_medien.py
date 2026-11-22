"""
Sprint 16 (O3/O4, odluke Kresimira 21. 11. 2026): slike i kratke činjenice za stranice kolodvora /de/bahnhof/<id>/.

Što radi (za sva mjesta iz content/routen/orte.yaml i orte_regio.yaml):
  1. de.wikipedia: naslov članka (polje wikipedia:, inače ime) → Wikidata ID
  2. Wikidata: P18 (slika), P1082 + P585 (stanovnici i datum), P2044 (nadmorska visina)
  3. Wikimedia Commons: autor i licenca slike (extmetadata), umanjena slika (širina 960 px)
     → web/public/bahnhof/<id>.jpg (samo JPEG; postojeće slike se ne preuzimaju ponovno)
  4. piše content/routen/bahnhof_medien.yaml – sve stavke s freigabe: false.
     Ako datoteka već postoji, piše bahnhof_medien.neu.yaml (ništa odobreno se ne pregazi);
     razlike usporedi u VS Codeu i prenesi ručno.

Objava: Worker (scripts/vorbereiten.mjs) uzima samo stavke s freigabe: true. Kresimir pregleda sliku
(prikladna? prepoznatljiva? nema ljudi u prvom planu?), autora i licencu, pa postavi freigabe: true.
Slika bez autora ili licence se ne objavljuje (vorbereiten.mjs i pruefen.mjs bacaju grešku).

Pokretanje (iz mape B_App, treba internet; samo standardna Python biblioteka):
    python tools/bahnhof_medien.py                 # sva mjesta (≈ 252), traje nekoliko minuta
    python tools/bahnhof_medien.py --nur kiel sylt # samo neka mjesta (piše .neu.yaml ako datoteka postoji)
    python tools/bahnhof_medien.py --ohne-bilder   # samo podaci, bez preuzimanja slika
    python tools/bahnhof_medien.py --nur hof cham --aktualisieren
                                                   # zamijeni samo ta mjesta u postojećoj bahnhof_medien.yaml
                                                   # (samo ako još nisu odobrena – freigabe: true se nikad ne dira)
    python tools/bahnhof_medien.py --orte          # samo ispiše koliko mjesta je pročitano (bez interneta)
"""

import argparse
import datetime as dt
import html
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

USER_AGENT = "wieweit-dev/0.1 (https://wieweit.com)"
WIKI_API = "https://de.wikipedia.org/w/api.php"
WD_API = "https://www.wikidata.org/w/api.php"
COMMONS_API = "https://commons.wikimedia.org/w/api.php"
BREITE = 960

APP = Path(__file__).resolve().parent.parent
ROUTEN = APP / "content" / "routen"
ZIEL_YAML = ROUTEN / "bahnhof_medien.yaml"
BILDER = APP / "web" / "public" / "bahnhof"


# ───────────────────────── mjesta ─────────────────────────
ORT_RE = re.compile(r'^\s*-\s*\{\s*id:\s*([a-z0-9_]+),\s*name:\s*"([^"]+)"(.*)\}\s*$')


def orte_lesen():
    """Čita jedan red po mjestu ({ id: …, name: "…", … wikipedia: "…" }) iz orte.yaml i orte_regio.yaml."""
    orte = {}
    for datei in ("orte.yaml", "orte_regio.yaml"):
        for zeile in (ROUTEN / datei).read_text(encoding="utf-8").splitlines():
            m = ORT_RE.match(zeile)
            if not m:
                continue
            w = re.search(r'wikipedia:\s*"([^"]+)"', m.group(3))
            orte[m.group(1)] = {"name": m.group(2), "wikipedia": w.group(1) if w else m.group(2)}
    return orte


# ───────────────────────── HTTP ─────────────────────────
def holen(url, params=None, roh=False):
    if params:
        url = url + "?" + urllib.parse.urlencode(params)
    for versuch in range(5):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
            with urllib.request.urlopen(req, timeout=60) as r:
                daten = r.read()
            time.sleep(0.2)  # pristojno prema Wikimediji
            return daten if roh else json.loads(daten.decode("utf-8"))
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 502, 503, 504) and versuch < 4:
                time.sleep(2 * (versuch + 1))
                continue
            raise
        except urllib.error.URLError:
            if versuch < 4:
                time.sleep(2 * (versuch + 1))
                continue
            raise


def gruppen(liste, n=50):
    for i in range(0, len(liste), n):
        yield liste[i : i + n]


# ───────────────────────── 1. Wikipedia → Wikidata ─────────────────────────
def wikidata_ids(titel):
    """{naslov: Qid}; prati preusmjeravanja."""
    erg = {}
    for g in gruppen(sorted(set(titel))):
        d = holen(WIKI_API, {"action": "query", "format": "json", "formatversion": 2, "redirects": 1,
                             "prop": "pageprops", "ppprop": "wikibase_item|disambiguation", "titles": "|".join(g)})
        q = d.get("query", {})
        weiter = {}
        for x in q.get("normalized", []) + q.get("redirects", []):
            weiter[x["from"]] = x["to"]
        seiten = {s["title"]: s.get("pageprops", {}) for s in q.get("pages", [])}
        for t in g:
            ziel = t
            for _ in range(3):
                ziel = weiter.get(ziel, ziel)
            pp = seiten.get(ziel, {})
            # višeznačna stranica (npr. „Hof“, „Cham“) – Wikidata stavka nije grad → ne koristiti
            mehrdeutig = "disambiguation" in pp
            erg[t] = {"qid": None if mehrdeutig else pp.get("wikibase_item"), "titel": ziel, "mehrdeutig": mehrdeutig}
    return erg


# ───────────────────────── 2. Wikidata ─────────────────────────
def wert(claim):
    return claim.get("mainsnak", {}).get("datavalue", {}).get("value")


def bester(claims):
    """Preferred rang ako postoji, inače svi normalni; deprecated nikad."""
    pref = [c for c in claims if c.get("rank") == "preferred"]
    return pref or [c for c in claims if c.get("rank") == "normal"]


def wikidata_lesen(qids):
    erg = {}
    for g in gruppen(sorted(set(qids))):
        d = holen(WD_API, {"action": "wbgetentities", "format": "json", "ids": "|".join(g), "props": "claims"})
        for qid, e in d.get("entities", {}).items():
            c = e.get("claims", {})
            info = {}
            bild = [wert(x) for x in bester(c.get("P18", [])) if wert(x)]
            if bild:
                info["datei"] = bild[0]
            # stanovnici: najnoviji podatak (P585 = vrijedi na datum)
            ew = []
            for x in bester(c.get("P1082", [])):
                v = wert(x)
                if not v:
                    continue
                datum = ""
                for q in x.get("qualifiers", {}).get("P585", []):
                    datum = (q.get("datavalue", {}).get("value", {}) or {}).get("time", "")
                ew.append((datum, int(float(v["amount"]))))
            if ew:
                datum, zahl = max(ew)
                info["einwohner"] = zahl
                info["einwohner_stand"] = datum[1:11] if datum else ""
            hoehe = [wert(x) for x in bester(c.get("P2044", [])) if wert(x)]
            if hoehe:
                einheit = hoehe[0].get("unit", "")
                if einheit.endswith("/Q11573"):  # metar
                    info["hoehe"] = round(float(hoehe[0]["amount"]))
            erg[qid] = info
    return erg


# ───────────────────────── 3. Commons ─────────────────────────
def text_ohne_html(s):
    s = re.sub(r"<[^>]+>", "", s or "")
    return re.sub(r"\s+", " ", html.unescape(s)).strip()


def commons_lesen(dateien):
    erg = {}
    for g in gruppen(sorted(set(dateien))):
        d = holen(COMMONS_API, {"action": "query", "format": "json", "formatversion": 2, "prop": "imageinfo",
                                "iiprop": "url|extmetadata|mime|user", "iiurlwidth": BREITE,
                                "titles": "|".join("File:" + x for x in g)})
        q = d.get("query", {})
        namen = {x["to"]: x["from"] for x in q.get("normalized", [])}
        for s in q.get("pages", []):
            ii = (s.get("imageinfo") or [None])[0]
            if not ii:
                continue
            m = ii.get("extmetadata", {})
            titel = namen.get(s["title"], s["title"])
            autor = text_ohne_html(m.get("Artist", {}).get("value"))
            autor_quelle = "artist"
            if not autor:
                credit = text_ohne_html(m.get("Credit", {}).get("value"))
                if credit and not re.search(r"(?i)own work|eigenes werk|selbst", credit):
                    autor, autor_quelle = credit, "credit"
                elif ii.get("user"):
                    # bez polja „Autor“: na Commonsu je autor tada u pravilu korisnik koji je sliku postavio – provjeriti
                    autor, autor_quelle = f"{ii['user']} (Wikimedia Commons)", "user"
            erg[titel[len("File:"):]] = {
                "autor": autor,
                "autor_quelle": autor_quelle,
                "lizenz": text_ohne_html(m.get("LicenseShortName", {}).get("value")),
                "lizenz_url": (m.get("LicenseUrl", {}) or {}).get("value", ""),
                "seite": ii.get("descriptionurl", ""),
                "thumb": ii.get("thumburl", ""),
                "mime": ii.get("mime", ""),
            }
    return erg


# ───────────────────────── 4. YAML ─────────────────────────
def zahl_de(n):
    return f"{n:,}".replace(",", ".")


def q(s):
    return json.dumps(s, ensure_ascii=False)  # JSON string = valjan YAML string u dvostrukim navodnicima


def block(oid, e):
    z = [f"  {oid}:"]
    if e.get("hinweis"):
        z.append(f"    # {e['hinweis']}")
    z.append(f"    wikipedia: {q(e['wikipedia'])}")
    if e.get("wikidata"):
        z.append(f"    wikidata: {e['wikidata']}")
    b = e.get("bild")
    if b:
        z.append("    bild:")
        for k in ("datei", "autor", "lizenz", "lizenz_url", "seite"):
            z.append(f"      {k}: {q(b.get(k, ''))}")
    if e.get("fakten"):
        z.append("    fakten:")
        for f in e["fakten"]:
            z.append(f"      - {{ text: {q(f['text'])}, quelle: {q(f['quelle'])}, stand: {q(f['stand'])} }}")
    z.append("    freigabe: false")
    return "\n".join(z)


def aktualisieren(pfad, eintraege):
    """Zamijeni blokove danih mjesta u postojećoj datoteci; odobrene (freigabe: true) ne dira."""
    t = pfad.read_text(encoding="utf-8")
    kopf, _, rest = t.partition("\norte:\n")
    teile = re.split(r"(?m)^(?=  [a-z0-9_]+:\s*$)", rest)
    bloecke = {}
    reihenfolge = []
    for teil in teile:
        m = re.match(r"  ([a-z0-9_]+):", teil)
        if not m:
            continue
        bloecke[m.group(1)] = teil.rstrip("\n")
        reihenfolge.append(m.group(1))
    ersetzt, uebersprungen = [], []
    for oid, e in eintraege.items():
        if oid in bloecke and re.search(r"(?m)^    freigabe: true", bloecke[oid]):
            uebersprungen.append(oid)
            continue
        if oid not in bloecke:
            reihenfolge.append(oid)
        bloecke[oid] = block(oid, e)
        ersetzt.append(oid)
    pfad.write_text(kopf + "\norte:\n" + "\n".join(bloecke[o] for o in reihenfolge) + "\n", encoding="utf-8")
    return ersetzt, uebersprungen


def yaml_schreiben(pfad, eintraege, heute):
    z = [
        "# Wie weit? – slike i činjenice za stranice kolodvora (Sprint 16, O3/O4).",
        f"# Napravio tools/bahnhof_medien.py {heute}. Izvori: Wikidata, Wikimedia Commons, de.wikipedia.",
        "# Objavljuje se samo stavka s freigabe: true (pregled: Kresimir). Slika bez autora ili licence se ne objavljuje.",
        "# Slika: web/public/bahnhof/<id>.jpg. Činjenice: kratko, s izvorom i datumom (stand).",
        "",
        "orte:",
    ]
    for oid, e in eintraege.items():
        z.append(block(oid, e))
    pfad.write_text("\n".join(z) + "\n", encoding="utf-8")


# ───────────────────────── glavni dio ─────────────────────────
def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--nur", nargs="+", help="samo ova mjesta (id)")
    ap.add_argument("--ohne-bilder", action="store_true", help="ne preuzimati slike")
    ap.add_argument("--orte", action="store_true", help="samo ispisati pročitana mjesta (bez interneta)")
    ap.add_argument("--aktualisieren", action="store_true",
                    help="zamijeni samo ova mjesta u postojećoj bahnhof_medien.yaml (odobrena ostaju)")
    a = ap.parse_args()

    orte = orte_lesen()
    if a.orte:
        print(f"{len(orte)} mjesta (orte.yaml + orte_regio.yaml)")
        return
    if a.nur:
        nepoznata = [x for x in a.nur if x not in orte]
        if nepoznata:
            sys.exit(f"nepoznata mjesta: {', '.join(nepoznata)}")
        orte = {k: v for k, v in orte.items() if k in a.nur}

    heute = dt.date.today().isoformat()
    print(f"{len(orte)} mjesta – Wikipedia → Wikidata …")
    ids = wikidata_ids([o["wikipedia"] for o in orte.values()])
    print("Wikidata …")
    wd = wikidata_lesen([x["qid"] for x in ids.values() if x["qid"]])
    print("Commons …")
    cm = commons_lesen([w["datei"] for w in wd.values() if w.get("datei")])

    BILDER.mkdir(parents=True, exist_ok=True)
    eintraege, ohne_bild, geladen = {}, [], 0
    for oid, o in sorted(orte.items()):
        i = ids.get(o["wikipedia"], {})
        qid = i.get("qid")
        e = {"wikipedia": i.get("titel") or o["wikipedia"], "wikidata": qid, "fakten": []}
        if not qid:
            e["hinweis"] = ("PROVJERITI: naslov je višeznačna stranica na Wikipediji – upisati točan naslov u polje wikipedia: u orte*.yaml"
                            if i.get("mehrdeutig") else "PROVJERITI: nema Wikidata stavke za ovaj naslov (polje wikipedia: u orte*.yaml?)")
            eintraege[oid] = e
            ohne_bild.append(oid)
            continue
        w = wd.get(qid, {})
        quelle = f"Wikidata {qid}"
        if w.get("einwohner"):
            stand = w.get("einwohner_stand") or heute
            e["fakten"].append({"text": f"{zahl_de(w['einwohner'])} Einwohner", "quelle": quelle, "stand": stand})
        if w.get("hoehe") is not None:
            e["fakten"].append({"text": f"{zahl_de(w['hoehe'])} m über dem Meer", "quelle": quelle, "stand": heute})
        c = cm.get(w.get("datei", ""))
        if c and c["mime"] == "image/jpeg" and c["thumb"]:
            e["bild"] = {"datei": w["datei"], "autor": c["autor"], "lizenz": c["lizenz"],
                         "lizenz_url": c["lizenz_url"], "seite": c["seite"]}
            if not c["autor"] or not c["lizenz"]:
                e["hinweis"] = "PROVJERITI: slika bez autora ili licence – dopuniti sa stranice na Commonsu ili ukloniti bild"
            elif c["autor_quelle"] == "user":
                e["hinweis"] = "PROVJERITI: na Commonsu nema polja Autor – upisan korisnik koji je sliku postavio (provjeriti na stranici slike)"
            elif c["autor_quelle"] == "credit":
                e["hinweis"] = "PROVJERITI: autor preuzet iz polja Credit (provjeriti na stranici slike)"
            ziel = BILDER / f"{oid}.jpg"
            if not a.ohne_bilder and not ziel.exists():
                ziel.write_bytes(holen(c["thumb"], roh=True))
                geladen += 1
        else:
            ohne_bild.append(oid)
            if c:
                e["hinweis"] = f"slika na Wikidati nije JPEG ({c['mime']}) – po želji ručno odabrati drugu"
        eintraege[oid] = e

    if a.aktualisieren and ZIEL_YAML.exists():
        ersetzt, uebersprungen = aktualisieren(ZIEL_YAML, eintraege)
        print(f"gotovo: {ZIEL_YAML.relative_to(APP)} – zamijenjeno {len(ersetzt)} mjesta, preuzeto slika: {geladen}, bez slike: {len(ohne_bild)}")
        if uebersprungen:
            print("već odobreno, nije dirano: " + ", ".join(uebersprungen))
    else:
        ziel = ZIEL_YAML if not ZIEL_YAML.exists() else ZIEL_YAML.with_name("bahnhof_medien.neu.yaml")
        yaml_schreiben(ziel, eintraege, heute)
        print(f"gotovo: {ziel.relative_to(APP)} ({len(eintraege)} mjesta), preuzeto slika: {geladen}, bez slike: {len(ohne_bild)}")
    if ohne_bild:
        print("bez slike: " + ", ".join(ohne_bild))


if __name__ == "__main__":
    main()
