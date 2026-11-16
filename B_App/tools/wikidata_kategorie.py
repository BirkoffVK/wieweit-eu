"""
Povlači zatvorene kategorije s Wikidate i računa početnu rijetkost
iz pregleda stranica na de.wikipedia (zadnjih 12 punih mjeseci).

Pokretanje (iz mape B_App):
    python tools/wikidata_kategorie.py --liste
    python tools/wikidata_kategorie.py bundeslaender_de
    python tools/wikidata_kategorie.py --alle

Izlaz: content/kategorien/<id>.yaml
Ako datoteka već postoji, piše se <id>.neu.yaml da se ručne izmjene
(aliasi, granice) ne pregaze. Razlike usporedi u VS Codeu.

Samo standardna Python biblioteka, ništa ne treba instalirati.
"""

import argparse
import datetime as dt
import json
import math
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

USER_AGENT = "wieweit-dev/0.1 (https://wieweit.com)"
SPARQL_URL = "https://query.wikidata.org/sparql"
PAGEVIEWS_URL = (
    "https://wikimedia.org/api/rest_v1/metrics/pageviews/per-article/"
    "de.wikipedia/all-access/user/{title}/monthly/{start}/{end}"
)

ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "content" / "kategorien"

# Definicije kategorija. Nova kategorija = novi zapis ovdje.
#   qid            Wikidata klasa (P31 = instance of), bez isteklih izjava
#   erwartet       očekivani broj odgovora; upozorenje ako se razlikuje
#   praefixe       skidaju se s naziva za kratki oblik i alias
#   alias_sprachen dodatni jezici čiji nazivi postaju aliasi
KATEGORIEN = {
    "bundeslaender_de": {
        "frage": "Nenne ein deutsches Bundesland",
        "grenzen": "Alle 16 Länder der Bundesrepublik, Stadtstaaten zählen. "
                   "Keine Regierungsbezirke, keine historischen Länder.",
        "routen": ["de"],
        "qid": "Q1221156",
        "erwartet": 16,
        "praefixe": ["Freie und Hansestadt ", "Freie Hansestadt ", "Freistaat ", "Land "],
        "alias_sprachen": ["en"],
    },
    "bundeslaender_at": {
        "frage": "Nenne ein österreichisches Bundesland",
        "grenzen": "Alle 9 Bundesländer Österreichs. Keine Bezirke.",
        "routen": ["at"],
        "qid": "Q261543",
        "erwartet": 9,
        "praefixe": ["Land "],
        "alias_sprachen": ["en"],
    },
    "kantone_ch": {
        "frage": "Nenne einen Schweizer Kanton",
        "grenzen": "Alle 26 Kantone, Halbkantone zählen einzeln. "
                   "Kantonskürzel (ZH, BE …) zählen auch.",
        "routen": ["ch"],
        "qid": "Q23058",
        "erwartet": 26,
        "praefixe": ["Kanton ", "Canton of ", "canton de ", "canton du ", "canton d'",
                     "Cantone di ", "Cantone dei ", "Cantone del ", "Chantun "],
        "alias_sprachen": ["fr", "it", "rm", "en"],
    },
}


def http_get_json(url, retries=3):
    req = urllib.request.Request(url, headers={
        "User-Agent": USER_AGENT,
        "Accept": "application/sparql-results+json, application/json",
    })
    for attempt in range(retries):
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                return json.loads(r.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return None
            if attempt == retries - 1:
                raise
        except urllib.error.URLError:
            if attempt == retries - 1:
                raise
        time.sleep(2 * (attempt + 1))
    return None


def sparql_query(qid, sprachen):
    lang_filter = ", ".join(f'"{l}"' for l in ["de"] + sprachen)
    return f"""
SELECT ?item ?label ?article
       (GROUP_CONCAT(DISTINCT ?alt; separator="|") AS ?aliases)
       (GROUP_CONCAT(DISTINCT ?other; separator="|") AS ?others)
WHERE {{
  ?item p:P31 ?st . ?st ps:P31 wd:{qid} .
  FILTER NOT EXISTS {{ ?st pq:P582 ?ende }}
  FILTER NOT EXISTS {{ ?item wdt:P576 ?aufgeloest }}
  ?item rdfs:label ?label . FILTER(LANG(?label) = "de")
  OPTIONAL {{ ?item skos:altLabel ?alt . FILTER(LANG(?alt) = "de") }}
  OPTIONAL {{ ?item rdfs:label ?other .
             FILTER(LANG(?other) IN ({lang_filter}) && LANG(?other) != "de") }}
  OPTIONAL {{ ?article schema:about ?item ;
                       schema:isPartOf <https://de.wikipedia.org/> . }}
}}
GROUP BY ?item ?label ?article
ORDER BY ?label
"""


def fetch_wikidata(cfg):
    q = sparql_query(cfg["qid"], cfg.get("alias_sprachen", []))
    url = SPARQL_URL + "?" + urllib.parse.urlencode({"query": q, "format": "json"})
    data = http_get_json(url)
    rows = []
    for b in data["results"]["bindings"]:
        rows.append({
            "qid": b["item"]["value"].rsplit("/", 1)[-1],
            "label": b["label"]["value"],
            "article": b.get("article", {}).get("value"),
            "aliases": [a for a in b.get("aliases", {}).get("value", "").split("|") if a],
            "others": [a for a in b.get("others", {}).get("value", "").split("|") if a],
        })
    return rows


def letzte_12_monate(heute=None):
    heute = heute or dt.date.today()
    erster_dieser_monat = heute.replace(day=1)
    ende = erster_dieser_monat - dt.timedelta(days=1)
    start_jahr = erster_dieser_monat.year - 1
    start = dt.date(start_jahr, erster_dieser_monat.month, 1)
    return start.strftime("%Y%m%d"), ende.strftime("%Y%m%d")


def article_title(article_url):
    if not article_url:
        return None
    return urllib.parse.unquote(article_url.rsplit("/wiki/", 1)[-1]).replace("_", " ")


def fetch_pageviews(title, start, end):
    if not title:
        return 0
    url = PAGEVIEWS_URL.format(
        title=urllib.parse.quote(title.replace(" ", "_"), safe=""),
        start=start, end=end)
    data = http_get_json(url)
    if not data:
        return 0
    return sum(item.get("views", 0) for item in data.get("items", []))


def strip_praefix(name, praefixe):
    """Skida najduži odgovarajući prefiks, bez obzira na velika/mala slova."""
    for p in sorted(praefixe, key=len, reverse=True):
        if name.lower().startswith(p.lower()):
            return name[len(p):].strip()
    return name


def seltenheit(pageviews_list):
    """Log-normalizacija unutar kategorije, raspon 0,05–0,95.
    Najviše pregleda = najčešći odgovor = najmanja rijetkost.
    Bez članka ili bez pregleda = 0,95."""
    logs = [math.log(pv + 1) for pv in pageviews_list if pv > 0]
    if not logs:
        return [0.95 for _ in pageviews_list]
    lo, hi = min(logs), max(logs)
    out = []
    for pv in pageviews_list:
        if pv <= 0:
            out.append(0.95)
            continue
        x = 0.5 if hi == lo else (hi - math.log(pv + 1)) / (hi - lo)
        out.append(round(0.05 + 0.9 * x, 2))
    return out


def slug(text):
    repl = {"ä": "ae", "ö": "oe", "ü": "ue", "ß": "ss", "é": "e", "è": "e",
            "â": "a", "ô": "o", "à": "a", "ì": "i", "ò": "o", "ù": "u"}
    t = "".join(repl.get(c, c) for c in text.lower())
    t = "".join(c if c.isalnum() else "-" for c in t)
    while "--" in t:
        t = t.replace("--", "-")
    return t.strip("-")


def build_kategorie(kid, cfg, rows, pageviews):
    praefixe = cfg.get("praefixe", [])
    antworten = []
    for row, pv in zip(rows, pageviews):
        name = strip_praefix(row["label"], praefixe)
        aliase = []
        for a in [row["label"]] + row["aliases"] + row["others"]:
            for variant in (a, strip_praefix(a, praefixe)):
                if variant and variant != name and variant not in aliase:
                    aliase.append(variant)
        antworten.append({
            "id": slug(name),
            "name": name,
            "aliase": aliase,
            "wikidata": row["qid"],
            "artikel": article_title(row["article"]),
            "pageviews_365": pv,
        })
    for a, s in zip(antworten, seltenheit([a["pageviews_365"] for a in antworten])):
        a["seltenheit_start"] = s
    antworten.sort(key=lambda a: a["seltenheit_start"])
    return {
        "id": kid,
        "frage": cfg["frage"],
        "grenzen": cfg["grenzen"],
        "typ": "geschlossen",
        "routen": cfg["routen"],
        "quelle": f"wikidata:{cfg['qid']}",
        "stand": dt.date.today().isoformat(),
        "antworten": antworten,
    }


def q(value):
    """YAML skalar: JSON-string je valjan YAML (double-quoted)."""
    return json.dumps(value, ensure_ascii=False)


def to_yaml(k):
    lines = [
        f"id: {k['id']}",
        f"frage: {q(k['frage'])}",
        f"grenzen: {q(k['grenzen'])}",
        f"typ: {k['typ']}",
        f"routen: [{', '.join(k['routen'])}]",
        f"quelle: {q(k['quelle'])}",
        f"stand: {q(k['stand'])}",
        "antworten:",
    ]
    for a in k["antworten"]:
        lines += [
            f"  - id: {a['id']}",
            f"    name: {q(a['name'])}",
            f"    aliase: [{', '.join(q(x) for x in a['aliase'])}]",
            f"    wikidata: {a['wikidata']}",
            f"    artikel: {q(a['artikel']) if a['artikel'] else 'null'}",
            f"    pageviews_365: {a['pageviews_365']}",
            f"    seltenheit_start: {a['seltenheit_start']}",
        ]
    return "\n".join(lines) + "\n"


def run(kid):
    cfg = KATEGORIEN[kid]
    print(f"[{kid}] Wikidata …")
    rows = fetch_wikidata(cfg)
    if len(rows) != cfg["erwartet"]:
        print(f"  UPOZORENJE: {len(rows)} odgovora, očekivano {cfg['erwartet']}. Provjeri popis.")
    start, end = letzte_12_monate()
    print(f"  pregledi de.wikipedia {start}–{end} za {len(rows)} članaka …")
    pageviews = []
    for row in rows:
        pageviews.append(fetch_pageviews(article_title(row["article"]), start, end))
        time.sleep(0.1)
    k = build_kategorie(kid, cfg, rows, pageviews)
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    path = OUT_DIR / f"{kid}.yaml"
    if path.exists():
        path = OUT_DIR / f"{kid}.neu.yaml"
    path.write_text(to_yaml(k), encoding="utf-8")
    print(f"  zapisano: {path.relative_to(ROOT)}")
    for a in k["antworten"][:3]:
        print(f"    najčešći: {a['name']} ({a['seltenheit_start']})")
    for a in k["antworten"][-3:]:
        print(f"    najrjeđi: {a['name']} ({a['seltenheit_start']})")


def main():
    ap = argparse.ArgumentParser(description="Kategorije s Wikidate")
    ap.add_argument("ids", nargs="*", help="ID kategorije, npr. bundeslaender_de")
    ap.add_argument("--alle", action="store_true", help="sve definirane kategorije")
    ap.add_argument("--liste", action="store_true", help="ispiši definirane kategorije")
    args = ap.parse_args()
    if args.liste or (not args.ids and not args.alle):
        for kid, cfg in KATEGORIEN.items():
            print(f"{kid:20} {cfg['frage']}")
        return
    ids = list(KATEGORIEN) if args.alle else args.ids
    for kid in ids:
        if kid not in KATEGORIEN:
            sys.exit(f"Nepoznata kategorija: {kid}")
        run(kid)


if __name__ == "__main__":
    main()
