# 96-10 (Kresimir 17. 12. 2026): službene regije za popis „osvojeno po područjima“ na IR kartama. Korak 1: jedinice (netz_orte.land) IR karata
# iz baze + Wikidata (ISO 3166-2 P300 → NUTS P605, naziv). Izlaz: jedinice.json.   py -X utf8 dohvati.py
import json, subprocess, sys, urllib.parse, urllib.request
from pathlib import Path
D = Path(__file__).resolve().parent
B = D.parent.parent
UA = "wieweit-dev/0.1 (https://wieweit.com)"

def q(sql):
    f = D / "upit.sql"; f.write_text(sql, encoding="utf-8")
    r = subprocess.run(["npx", "supabase", "db", "query", "--remote", "--read-only", "-f", str(f)], capture_output=True, text=True, encoding="utf-8", cwd=B, shell=True)
    t = r.stdout; return json.loads(t[t.index("{"):])["rows"]

rows = q("select distinct karta, land from public.netz_orte where aktiv and karta like 'IR-%' and land is not null order by 1,2")
laender = sorted({r["land"] for r in rows})
wd = {}
import time
for i in range(0, len(laender), 40):
    dio = [x for x in laender[i:i+40] if "~" not in x]
    vals = " ".join(f'"{x}"' for x in dio)
    sparql = f"""SELECT ?iso ?item ?nuts ?label WHERE {{ VALUES ?iso {{ {vals} }} ?item wdt:P300 ?iso .
      OPTIONAL {{ ?item wdt:P605 ?nuts }} OPTIONAL {{ ?item rdfs:label ?label FILTER(lang(?label)="en") }} }}"""
    url = "https://query.wikidata.org/sparql?format=json&query=" + urllib.parse.quote(sparql)
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/sparql-results+json"})
    for pokusaj in range(4):
        try:
            odg = json.load(urllib.request.urlopen(req, timeout=90)); break
        except Exception as ex:
            print("ponovno", i, ex); time.sleep(5)
    else:
        raise SystemExit("Wikidata ne odgovara")
    for b in odg["results"]["bindings"]:
        e = wd.setdefault(b["iso"]["value"], {"item": b["item"]["value"].rsplit("/", 1)[1], "nuts": set(), "en": b.get("label", {}).get("value")})
        if "nuts" in b: e["nuts"].add(b["nuts"]["value"])
out = {"karte": {}, "jedinice": {}}
for r in rows: out["karte"].setdefault(r["karta"], []).append(r["land"])
for l in laender:
    e = wd.get(l)
    out["jedinice"][l] = {"item": e and e["item"], "en": e and e["en"], "nuts": sorted(e["nuts"]) if e else []}
(D / "jedinice.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
po = {}
for l, e in out["jedinice"].items():
    d = l[:2]; p = po.setdefault(d, [0, 0, 0]); p[0] += 1; p[1] += bool(e["item"]); p[2] += bool(e["nuts"])
print("država: jedinica / na Wikidati / s NUTS")
for d, p in sorted(po.items()): print(d, p)
