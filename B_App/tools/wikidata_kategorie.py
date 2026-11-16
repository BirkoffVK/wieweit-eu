"""
Povlači zatvorene kategorije s Wikidate i računa početnu rijetkost.

Model:
  BASIS     = jedan Wikidata upit (npr. sve zemlje članice UN-a, svi elementi)
  KATEGORIE = varijanta baze: filtar u Pythonu (npr. samo Europa, samo plinovi)
Jedna baza se preuzima jednom, a iz nje nastaje više kategorija.
Rijetkost se računa unutar svake varijante posebno.

Pokretanje (iz mape B_App):
    python tools/wikidata_kategorie.py --liste
    python tools/wikidata_kategorie.py elemente_alle laender_europa
    python tools/wikidata_kategorie.py --basis elemente
    python tools/wikidata_kategorie.py --alle

Izlaz: content/kategorien/<bereich>/<id>.yaml
Ako datoteka već postoji, piše se <id>.neu.yaml (postojeće `schaetzung` se preuzimaju),
da se ručne izmjene ne pregaze. Razlike usporedi u VS Codeu.
S --ueberschreiben postojeća datoteka se prepisuje (procjene se i dalje preuzimaju,
ali ručno dopisani aliasi se gube).

Pregledi se pamte u tools/.cache/pageviews.json (isto razdoblje = bez ponovnog preuzimanja).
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
CACHE_FILE = Path(__file__).resolve().parent / ".cache" / "pageviews.json"

MONATE = 36                # razdoblje za preglede; dugo, da vijesti ne dominiraju
GEWICHT_SCHAETZUNG = 0.7   # udio procjene u seltenheit_start kad postoji
ALLE_ROUTEN = ["de", "at", "ch"]

# Wikidata kontinenti
EUROPA, ASIEN, AFRIKA, SUEDAMERIKA = "Q46", "Q48", "Q15", "Q18"

# ---------------------------------------------------------------------------
# BASEN: jedan upit po bazi.
#   where          SPARQL uzorak; ?item je odgovor. Može vezati dodatne varijable.
#   felder         ime → SPARQL varijabla; vrijednosti se skupljaju kao popis
#   info           koje polje ide u YAML kao `info` (pomoć pri pregledu), opcionalno
#   praefixe       skidaju se s naziva za kratki oblik i alias
#   alias_sprachen dodatni jezici čiji nazivi postaju aliasi
#   alias_felder   polja čije vrijednosti postaju aliasi (npr. kemijski simbol)
# ---------------------------------------------------------------------------
BASEN = {
    "bundeslaender_de": {
        "where": "?item p:P31 ?st . ?st ps:P31 wd:Q1221156 . "
                 "FILTER NOT EXISTS { ?st pq:P582 ?ende } "
                 "FILTER NOT EXISTS { ?item wdt:P576 ?aufgeloest }",
        "praefixe": ["Freie und Hansestadt ", "Freie Hansestadt ", "Freistaat ", "Land "],
        "alias_sprachen": ["en"],
    },
    "bundeslaender_at": {
        "where": "?item p:P31 ?st . ?st ps:P31 wd:Q261543 . "
                 "FILTER NOT EXISTS { ?st pq:P582 ?ende } "
                 "FILTER NOT EXISTS { ?item wdt:P576 ?aufgeloest }",
        "praefixe": ["Land "],
        "alias_sprachen": ["en"],
    },
    "kantone": {
        "where": "?item p:P31 ?st . ?st ps:P31 wd:Q23058 . "
                 "FILTER NOT EXISTS { ?st pq:P582 ?ende } "
                 "FILTER NOT EXISTS { ?item wdt:P576 ?aufgeloest }",
        "praefixe": ["Kanton ", "Canton of ", "canton de ", "canton du ", "canton d'",
                     "Cantone di ", "Cantone dei ", "Cantone del ", "Chantun "],
        "alias_sprachen": ["fr", "it", "rm", "en"],
    },
    "elemente": {
        # samo atomski brojevi 1–118 (Wikidata vodi i hipotetske elemente 119+)
        "where": "?item wdt:P31 wd:Q11344 . "
                 "?item wdt:P1086 ?z . FILTER(?z >= 1 && ?z <= 118) "
                 "OPTIONAL { ?item wdt:P246 ?symbol }",
        "felder": {"z": "?z", "symbol": "?symbol"},
        "eindeutig": "z",   # po atomskom broju samo jedna stavka
        "info": "symbol",
        "alias_felder": ["symbol"],
    },
    "laender": {
        # članice UN-a: jasna granica, nema sporova oko Kosova, Tajvana itd.
        "where": "?item p:P463 ?un . ?un ps:P463 wd:Q1065 . "
                 "FILTER NOT EXISTS { ?un pq:P582 ?unende } "
                 "FILTER NOT EXISTS { ?item wdt:P576 ?aufgeloest } "
                 "OPTIONAL { ?item wdt:P30 ?kontinent } "
                 "OPTIONAL { ?item wdt:P47 ?nachbar_de . FILTER(?nachbar_de = wd:Q183) } "
                 "OPTIONAL { ?item wdt:P31 ?insel . FILTER(?insel = wd:Q112099) }",
        "felder": {"kontinent": "?kontinent", "nachbar_de": "?nachbar_de", "insel": "?insel"},
        "praefixe": ["Republik ", "Königreich der ", "Königreich ", "Fürstentum ", "Großherzogtum "],
    },
    "hauptstaedte": {
        # glavni grad svake članice UN-a (bez isteklih izjava)
        "where": "?land p:P463 ?un . ?un ps:P463 wd:Q1065 . "
                 "FILTER NOT EXISTS { ?un pq:P582 ?unende } "
                 "FILTER NOT EXISTS { ?land wdt:P576 ?aufgeloest } "
                 "?land p:P36 ?hs . ?hs ps:P36 ?item . "
                 "FILTER NOT EXISTS { ?hs pq:P582 ?ende } "
                 "OPTIONAL { ?land rdfs:label ?land_name . FILTER(LANG(?land_name) = \"de\") } "
                 "OPTIONAL { ?land wdt:P30 ?kontinent }",
        "felder": {"land": "?land", "land_name": "?land_name", "kontinent": "?kontinent"},
        "info": "land_name",
    },
}


def hat(feld, wert):
    return lambda a: wert in a["felder"].get(feld, [])


def z_in(menge):
    return lambda a: any(int(float(z)) in menge for z in a["felder"].get("z", []))


NICHTMETALLE = {1, 2, 6, 7, 8, 9, 10, 15, 16, 17, 18, 34, 35, 36, 53, 54, 86}
HALBMETALLE = {5, 14, 32, 33, 51, 52}
UNKLAR = {85, 117, 118}   # astat, tenesin, oganeson: svojstva nisu sigurno poznata
GASE_RAUMTEMP = {1, 2, 7, 8, 9, 10, 17, 18, 36, 54, 86}
EDELGASE = {2, 10, 18, 36, 54, 86, 118}
# 27 članica EU. Nizozemska i Danska su u UN-u upisane kao kraljevstva (Q29999, Q756617),
# u EU kao zemlje (Q55, Q35), pa su navedene obje stavke.
EU_LAENDER = {"Q183", "Q40", "Q31", "Q219", "Q224", "Q229", "Q213", "Q35", "Q756617",
              "Q191", "Q33", "Q142", "Q41", "Q28", "Q27", "Q38", "Q211", "Q37", "Q32",
              "Q233", "Q55", "Q29999", "Q36", "Q45", "Q218", "Q214", "Q215", "Q29", "Q34"}
DONAULAENDER = {"Q183", "Q40", "Q214", "Q28", "Q224", "Q403", "Q218", "Q219", "Q217", "Q212"}

# ---------------------------------------------------------------------------
# KATEGORIEN: varijante. Bez "filter" = cijela baza.
#   erwartet  (min, max) broj odgovora; izvan raspona = upozorenje
# ---------------------------------------------------------------------------
KATEGORIEN = {
    # Geografie: Bundesländer, Kantone
    "bundeslaender_de": {
        "basis": "bundeslaender_de", "bereich": "geografie", "routen": ["de"],
        "frage": "Nenne ein deutsches Bundesland",
        "grenzen": "Alle 16 Länder der Bundesrepublik, Stadtstaaten zählen. "
                   "Keine Regierungsbezirke, keine historischen Länder.",
        "erwartet": (16, 16),
    },
    "bundeslaender_at": {
        "basis": "bundeslaender_at", "bereich": "geografie", "routen": ["at"],
        "frage": "Nenne ein österreichisches Bundesland",
        "grenzen": "Alle 9 Bundesländer Österreichs. Keine Bezirke.",
        "erwartet": (9, 9),
    },
    "kantone_ch": {
        "basis": "kantone", "bereich": "geografie", "routen": ["ch"],
        "frage": "Nenne einen Schweizer Kanton",
        "grenzen": "Alle 26 Kantone, Halbkantone zählen einzeln. "
                   "Kantonskürzel (ZH, BE …) zählen auch.",
        "erwartet": (26, 26),
    },
    # Wissenschaft: chemische Elemente
    "elemente_alle": {
        "basis": "elemente", "bereich": "wissenschaft", "routen": ALLE_ROUTEN,
        "frage": "Nenne ein chemisches Element",
        "grenzen": "Alle 118 Elemente des Periodensystems. Das Elementsymbol zählt auch (Fe, Au …).",
        "erwartet": (118, 118),
    },
    "elemente_metall": {
        "basis": "elemente", "bereich": "wissenschaft", "routen": ALLE_ROUTEN,
        "frage": "Nenne ein Metall (chemisches Element)",
        "grenzen": "Elemente, die als Metall gelten. Keine Halbmetalle wie Silizium oder Bor, "
                   "keine Legierungen wie Stahl oder Messing.",
        "filter": lambda a: bool(a["felder"].get("z"))
                            and not z_in(NICHTMETALLE | HALBMETALLE | UNKLAR)(a),
        "erwartet": (90, 96),
    },
    "elemente_gas": {
        "basis": "elemente", "bereich": "wissenschaft", "routen": ALLE_ROUTEN,
        "frage": "Nenne ein Element, das bei Raumtemperatur gasförmig ist",
        "grenzen": "Elemente, die bei 20 °C und Normaldruck ein Gas sind (11 Stück).",
        "filter": z_in(GASE_RAUMTEMP),
        "erwartet": (11, 11),
    },
    "elemente_symbol1": {
        "basis": "elemente", "bereich": "wissenschaft", "routen": ALLE_ROUTEN,
        "frage": "Nenne ein Element, dessen Symbol nur ein Buchstabe ist",
        "grenzen": "Elementsymbol aus genau einem Buchstaben, z. B. H oder C. "
                   "Name oder Symbol zählen.",
        "filter": lambda a: any(len(s) == 1 for s in a["felder"].get("symbol", [])),
        "erwartet": (14, 14),
    },
    "elemente_edelgas": {
        "basis": "elemente", "bereich": "wissenschaft", "routen": ALLE_ROUTEN,
        "frage": "Nenne ein Edelgas",
        "grenzen": "Die Elemente der 18. Gruppe des Periodensystems.",
        "filter": z_in(EDELGASE),
        "erwartet": (7, 7),
    },
    # Geografie: Länder (UN-Mitglieder)
    "laender_europa": {
        "basis": "laender", "bereich": "geografie", "routen": ALLE_ROUTEN,
        "frage": "Nenne ein Land in Europa",
        "grenzen": "Mitgliedstaaten der UNO, die ganz oder teilweise in Europa liegen "
                   "(auch Russland, Türkei, Kasachstan).",
        "filter": hat("kontinent", EUROPA),
        "erwartet": (44, 52),
    },
    "laender_afrika": {
        "basis": "laender", "bereich": "geografie", "routen": ALLE_ROUTEN,
        "frage": "Nenne ein Land in Afrika",
        "grenzen": "Mitgliedstaaten der UNO in Afrika.",
        "filter": hat("kontinent", AFRIKA),
        "erwartet": (53, 56),
    },
    "laender_asien": {
        "basis": "laender", "bereich": "geografie", "routen": ALLE_ROUTEN,
        "frage": "Nenne ein Land in Asien",
        "grenzen": "Mitgliedstaaten der UNO, die ganz oder teilweise in Asien liegen.",
        "filter": hat("kontinent", ASIEN),
        "erwartet": (44, 56),
    },
    "laender_suedamerika": {
        "basis": "laender", "bereich": "geografie", "routen": ALLE_ROUTEN,
        "frage": "Nenne ein Land in Südamerika",
        "grenzen": "Die 12 unabhängigen Staaten Südamerikas (kein Französisch-Guayana).",
        "filter": hat("kontinent", SUEDAMERIKA),
        "erwartet": (12, 12),
    },
    "laender_nachbarn_de": {
        "basis": "laender", "bereich": "geografie", "routen": ALLE_ROUTEN,
        "frage": "Nenne ein Nachbarland Deutschlands",
        "grenzen": "Staaten mit gemeinsamer Landgrenze mit Deutschland (9 Stück).",
        "filter": hat("nachbar_de", "Q183"),
        "erwartet": (9, 9),
    },
    "laender_donau": {
        "basis": "laender", "bereich": "geografie", "routen": ALLE_ROUTEN,
        "frage": "Nenne ein Land, durch das oder an dem die Donau fließt",
        "grenzen": "Die 10 Staaten, durch die die Donau fließt oder deren Grenze sie bildet.",
        "filter": lambda a: a["qid"] in DONAULAENDER,
        "erwartet": (10, 10),
    },
    "laender_inselstaat": {
        "basis": "laender", "bereich": "geografie", "routen": ALLE_ROUTEN,
        "frage": "Nenne einen Inselstaat",
        "grenzen": "UNO-Mitgliedstaaten, die vollständig auf einer oder mehreren Inseln liegen.",
        "filter": hat("insel", "Q112099"),
        "erwartet": (40, 55),
    },
    # Geografie: Hauptstädte
    "hauptstaedte_europa": {
        "basis": "hauptstaedte", "bereich": "geografie", "routen": ALLE_ROUTEN,
        "frage": "Nenne eine Hauptstadt in Europa",
        "grenzen": "Hauptstädte der UNO-Mitgliedstaaten, die ganz oder teilweise in Europa liegen.",
        "filter": hat("kontinent", EUROPA),
        "erwartet": (44, 55),
    },
    "hauptstaedte_eu": {
        "basis": "hauptstaedte", "bereich": "geografie", "routen": ALLE_ROUTEN,
        "frage": "Nenne die Hauptstadt eines EU-Landes",
        "grenzen": "Hauptstädte der 27 Mitgliedstaaten der Europäischen Union.",
        "filter": lambda a: any(l in EU_LAENDER for l in a["felder"].get("land", [])),
        "erwartet": (27, 28),
    },
    "hauptstaedte_afrika": {
        "basis": "hauptstaedte", "bereich": "geografie", "routen": ALLE_ROUTEN,
        "frage": "Nenne eine Hauptstadt in Afrika",
        "grenzen": "Hauptstädte der UNO-Mitgliedstaaten in Afrika. "
                   "Bei mehreren Hauptstädten zählt jede (z. B. Pretoria, Kapstadt).",
        "filter": hat("kontinent", AFRIKA),
        "erwartet": (53, 60),
    },
    "hauptstaedte_asien": {
        "basis": "hauptstaedte", "bereich": "geografie", "routen": ALLE_ROUTEN,
        "frage": "Nenne eine Hauptstadt in Asien",
        "grenzen": "Hauptstädte der UNO-Mitgliedstaaten, die ganz oder teilweise in Asien liegen.",
        "filter": hat("kontinent", ASIEN),
        "erwartet": (44, 55),
    },
    "hauptstaedte_suedamerika": {
        "basis": "hauptstaedte", "bereich": "geografie", "routen": ALLE_ROUTEN,
        "frage": "Nenne eine Hauptstadt in Südamerika",
        "grenzen": "Hauptstädte der 12 Staaten Südamerikas; bei Bolivien zählen La Paz und Sucre.",
        "filter": hat("kontinent", SUEDAMERIKA),
        "erwartet": (12, 14),
    },
}


# ---------------------------------------------------------------------------
# Wikidata
# ---------------------------------------------------------------------------

def http_get_json(url, retries=3):
    req = urllib.request.Request(url, headers={
        "User-Agent": USER_AGENT,
        "Accept": "application/sparql-results+json, application/json",
    })
    for attempt in range(retries):
        try:
            with urllib.request.urlopen(req, timeout=90) as r:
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


def sparql_query(basis):
    sprachen = basis.get("alias_sprachen", [])
    felder = basis.get("felder", {})
    lang_filter = ", ".join(f'"{l}"' for l in ["de"] + sprachen)
    feld_select = " ".join(
        f'(GROUP_CONCAT(DISTINCT STR({var}); separator="|") AS ?f_{name})'
        for name, var in felder.items())
    other_block = ""
    if sprachen:
        other_block = (f"OPTIONAL {{ ?item rdfs:label ?other . "
                       f"FILTER(LANG(?other) IN ({lang_filter}) && LANG(?other) != \"de\") }}")
    return f"""
SELECT ?item ?label ?article
       (GROUP_CONCAT(DISTINCT ?alt; separator="|") AS ?aliases)
       (GROUP_CONCAT(DISTINCT ?other; separator="|") AS ?others)
       {feld_select}
WHERE {{
  {basis["where"]}
  ?item rdfs:label ?label . FILTER(LANG(?label) = "de")
  OPTIONAL {{ ?item skos:altLabel ?alt . FILTER(LANG(?alt) = "de") }}
  {other_block}
  OPTIONAL {{ ?article schema:about ?item ;
                       schema:isPartOf <https://de.wikipedia.org/> . }}
}}
GROUP BY ?item ?label ?article
ORDER BY ?label
"""


def eindeutig(rows, feld):
    """Po vrijednosti polja zadrži jednu stavku: prednost ima ona s člankom
    na de.wikipedia, zatim kraći naziv. Stavke bez vrijednosti otpadaju."""
    best = {}
    for r in rows:
        vals = r["felder"].get(feld, [])
        if not vals:
            continue
        key = vals[0]
        cur = best.get(key)
        rang = (r["article"] is None, len(r["label"]))
        if cur is None or rang < (cur["article"] is None, len(cur["label"])):
            best[key] = r
    return list(best.values())


def split_vals(binding, key):
    raw = binding.get(key, {}).get("value", "")
    return [v for v in raw.split("|") if v]


def fetch_wikidata(basis):
    url = SPARQL_URL + "?" + urllib.parse.urlencode(
        {"query": sparql_query(basis), "format": "json"})
    data = http_get_json(url)
    rows = {}
    for b in data["results"]["bindings"]:
        qid = b["item"]["value"].rsplit("/", 1)[-1]
        row = rows.setdefault(qid, {
            "qid": qid, "label": b["label"]["value"], "article": None,
            "aliases": [], "others": [],
            "felder": {k: [] for k in basis.get("felder", {})},
        })
        # isti item može doći u više redaka (npr. više članaka); spoji vrijednosti
        row["article"] = row["article"] or b.get("article", {}).get("value")
        for key in ("aliases", "others"):
            for v in split_vals(b, key):
                if v not in row[key]:
                    row[key].append(v)
        for name in basis.get("felder", {}):
            for v in split_vals(b, f"f_{name}"):
                v = v.rsplit("/", 1)[-1] if v.startswith("http") else v
                if v not in row["felder"][name]:
                    row["felder"][name].append(v)
    return list(rows.values())


# ---------------------------------------------------------------------------
# Pregledi
# ---------------------------------------------------------------------------

def zeitraum(heute=None, monate=MONATE):
    """Zadnjih `monate` punih mjeseci kao (start, ende) u formatu YYYYMMDD."""
    heute = heute or dt.date.today()
    erster_dieser_monat = heute.replace(day=1)
    ende = erster_dieser_monat - dt.timedelta(days=1)
    m = erster_dieser_monat.year * 12 + (erster_dieser_monat.month - 1) - monate
    start = dt.date(m // 12, m % 12 + 1, 1)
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
    monthly = sorted(item.get("views", 0) for item in data.get("items", []))
    if not monthly:
        return 0
    # Medijan mjeseca × 12: godišnja procjena otporna na skokove zbog vijesti.
    n = len(monthly)
    median = monthly[n // 2] if n % 2 else (monthly[n // 2 - 1] + monthly[n // 2]) / 2
    return int(median * 12)


class PageviewCache:
    """Pamti preglede po naslovu i razdoblju u tools/.cache/pageviews.json."""

    def __init__(self, path=None):
        self.path = path or CACHE_FILE
        try:
            self.data = json.loads(self.path.read_text(encoding="utf-8"))
        except (FileNotFoundError, ValueError):
            self.data = {}

    def get(self, title, start, end):
        if not title:
            return 0
        key = f"{start}-{end}|{title}"
        if key not in self.data:
            self.data[key] = fetch_pageviews(title, start, end)
            time.sleep(0.1)
        return self.data[key]

    def save(self):
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.path.write_text(json.dumps(self.data, ensure_ascii=False, indent=0), encoding="utf-8")


# ---------------------------------------------------------------------------
# Izgradnja kategorije
# ---------------------------------------------------------------------------

def strip_praefix(name, praefixe):
    """Skida najduži odgovarajući prefiks, bez obzira na velika/mala slova."""
    for p in sorted(praefixe, key=len, reverse=True):
        if name.lower().startswith(p.lower()):
            return name[len(p):].strip()
    return name


def mischen(schaetzung, pv_score):
    """seltenheit_start: procjena (koliko se ljudi sjeti) + pregledi.
    Bez procjene vrijedi samo pv_score."""
    if schaetzung is None:
        return pv_score
    return round(GEWICHT_SCHAETZUNG * schaetzung + (1 - GEWICHT_SCHAETZUNG) * pv_score, 2)


def alte_felder(path):
    """Ručno dodano u postojeću datoteku što skripta ne zna sama: jackpot oznake i dodatni aliasi.
    Vraća id → {"jackpot": bool, "aliase": [...]}."""
    import json
    if not path.exists():
        return {}
    out, current = {}, None
    for line in path.read_text(encoding="utf-8").splitlines():
        s = line.strip()
        if s.startswith("- id:"):
            current = s.split(":", 1)[1].strip()
            out[current] = {"jackpot": False, "aliase": []}
        elif current and s == "jackpot: true":
            out[current]["jackpot"] = True
        elif current and s.startswith("aliase:"):
            try:
                out[current]["aliase"] = json.loads(s.split(":", 1)[1].strip())
            except ValueError:
                pass
    return out


def alte_schaetzungen(path):
    """Iz postojeće YAML datoteke izvuci id → schaetzung, da se ne izgube
    pri ponovnom pokretanju. Čita samo format koji ova skripta piše."""
    if not path.exists():
        return {}
    out, current = {}, None
    for line in path.read_text(encoding="utf-8").splitlines():
        s = line.strip()
        if s.startswith("- id:"):
            current = s.split(":", 1)[1].strip()
        elif s.startswith("schaetzung:") and current:
            v = s.split(":", 1)[1].split("#")[0].strip()
            if v not in ("", "null", "~"):
                try:
                    out[current] = float(v)
                except ValueError:
                    pass
    return out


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
    repl = {"ä": "ae", "ö": "oe", "ü": "ue", "ß": "ss", "é": "e", "è": "e", "ê": "e",
            "â": "a", "ô": "o", "à": "a", "á": "a", "ì": "i", "í": "i", "ò": "o",
            "ó": "o", "ù": "u", "ú": "u", "ç": "c", "ñ": "n", "ã": "a", "õ": "o"}
    t = "".join(repl.get(c, c) for c in text.lower())
    t = "".join(c if c.isalnum() else "-" for c in t)
    while "--" in t:
        t = t.replace("--", "-")
    return t.strip("-")


def antwort_aus_row(row, basis):
    praefixe = basis.get("praefixe", [])
    name = strip_praefix(row["label"], praefixe)
    kandidaten = [row["label"]] + row["aliases"] + row["others"]
    for feld in basis.get("alias_felder", []):
        kandidaten += row["felder"].get(feld, [])
    aliase = []
    for a in kandidaten:
        for variant in (a, strip_praefix(a, praefixe)):
            if variant and variant != name and variant not in aliase:
                aliase.append(variant)
    info_feld = basis.get("info")
    info = ", ".join(row["felder"].get(info_feld, [])) if info_feld else None
    return {
        "id": slug(name),
        "name": name,
        "aliase": aliase,
        "info": info or None,
        "wikidata": row["qid"],
        "artikel": article_title(row["article"]),
        "felder": row["felder"],
        "qid": row["qid"],
    }


def build_kategorie(kid, cfg, antworten, pageviews, schaetzungen=None, felder=None):
    schaetzungen = schaetzungen or {}
    felder = felder or {}
    # jedinstveni id-ovi (dva odgovora istog naziva → dodaj qid)
    seen = {}
    for a in antworten:
        seen[a["id"]] = seen.get(a["id"], 0) + 1
    for a in antworten:
        if seen[a["id"]] > 1:
            a["id"] = f"{a['id']}-{a['wikidata'].lower()}"
    for a, pv in zip(antworten, pageviews):
        a["pageviews_365"] = pv
    for a, s in zip(antworten, seltenheit(pageviews)):
        a["pv_score"] = s
        a["schaetzung"] = schaetzungen.get(a["id"])
        alt = felder.get(a["id"], {})
        a["jackpot"] = alt.get("jackpot", False)
        a["aliase"] = a["aliase"] + [x for x in alt.get("aliase", []) if x not in a["aliase"]]
        a["seltenheit_start"] = mischen(a["schaetzung"], s)
    antworten.sort(key=lambda a: (a["seltenheit_start"], a["name"]))
    return {
        "id": kid,
        "frage": cfg["frage"],
        "grenzen": cfg["grenzen"],
        "bereich": cfg["bereich"],
        "basis": cfg["basis"],
        "typ": "geschlossen",
        "routen": cfg["routen"],
        "quelle": f"wikidata:{cfg['basis']}",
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
        f"bereich: {k['bereich']}",
        f"basis: {k['basis']}",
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
        ]
        if a.get("info"):
            lines.append(f"    info: {q(a['info'])}")
        lines += [
            f"    wikidata: {a['wikidata']}",
            f"    artikel: {q(a['artikel']) if a['artikel'] else 'null'}",
            f"    pageviews_365: {a['pageviews_365']}",
            f"    pv_score: {a['pv_score']}",
            f"    schaetzung: {'null' if a['schaetzung'] is None else a['schaetzung']}",
            f"    seltenheit_start: {a['seltenheit_start']}",
        ]
        if a.get("jackpot"):
            lines.append("    jackpot: true")
    return "\n".join(lines) + "\n"


# ---------------------------------------------------------------------------
# Pokretanje
# ---------------------------------------------------------------------------

def run(ids, ueberschreiben=False):
    cache = PageviewCache()
    start, end = zeitraum()
    basis_rows = {}
    try:
        for kid in ids:
            cfg = KATEGORIEN[kid]
            bname = cfg["basis"]
            basis = BASEN[bname]
            if bname not in basis_rows:
                print(f"[{bname}] Wikidata …")
                rows = fetch_wikidata(basis)
                if basis.get("eindeutig"):
                    vorher = len(rows)
                    rows = eindeutig(rows, basis["eindeutig"])
                    if len(rows) != vorher:
                        print(f"  {vorher - len(rows)} duplikata uklonjeno (po polju {basis['eindeutig']})")
                basis_rows[bname] = rows
                print(f"  {len(rows)} stavki u bazi")
            antworten = [antwort_aus_row(r, basis) for r in basis_rows[bname]]
            flt = cfg.get("filter")
            if flt:
                antworten = [a for a in antworten if flt(a)]
            lo, hi = cfg["erwartet"]
            warn = "" if lo <= len(antworten) <= hi else f"  UPOZORENJE: očekivano {lo}–{hi}"
            print(f"[{kid}] {len(antworten)} odgovora{warn}")
            if not antworten:
                print("  preskočeno: nema odgovora, ništa nije zapisano")
                continue
            pageviews = [cache.get(a["artikel"], start, end) for a in antworten]
            ordner = OUT_DIR / cfg["bereich"]          # jedna mapa po području
            ordner.mkdir(parents=True, exist_ok=True)
            path = ordner / f"{kid}.yaml"
            k = build_kategorie(kid, cfg, antworten, pageviews, alte_schaetzungen(path), alte_felder(path))
            if path.exists() and not ueberschreiben:
                path = ordner / f"{kid}.neu.yaml"
            path.write_text(to_yaml(k), encoding="utf-8")
            top = ", ".join(a["name"] for a in k["antworten"][:3])
            rare = ", ".join(a["name"] for a in k["antworten"][-3:])
            print(f"  → {path.relative_to(ROOT)} | najčešći: {top} | najrjeđi: {rare}")
    finally:
        cache.save()


def main():
    ap = argparse.ArgumentParser(description="Kategorije s Wikidate")
    ap.add_argument("ids", nargs="*", help="ID kategorije, npr. elemente_gas")
    ap.add_argument("--basis", action="append", help="sve varijante jedne baze")
    ap.add_argument("--alle", action="store_true", help="sve definirane kategorije")
    ap.add_argument("--liste", action="store_true", help="ispiši baze i varijante")
    ap.add_argument("--ueberschreiben", action="store_true",
                    help="prepiši postojeće datoteke umjesto .neu.yaml (schaetzung ostaje)")
    args = ap.parse_args()
    if args.liste or (not args.ids and not args.alle and not args.basis):
        for bname in BASEN:
            print(f"{bname}:")
            for kid, cfg in KATEGORIEN.items():
                if cfg["basis"] == bname:
                    print(f"  {kid:26} {cfg['frage']}")
        return
    if args.alle:
        ids = list(KATEGORIEN)
    else:
        ids = list(args.ids)
        for b in args.basis or []:
            if b not in BASEN:
                sys.exit(f"Nepoznata baza: {b}")
            ids += [k for k, c in KATEGORIEN.items() if c["basis"] == b and k not in ids]
    for kid in ids:
        if kid not in KATEGORIEN:
            sys.exit(f"Nepoznata kategorija: {kid}")
    run(ids, ueberschreiben=args.ueberschreiben)


if __name__ == "__main__":
    main()
