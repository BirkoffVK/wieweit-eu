#!/usr/bin/env python3
"""Slaže radne stavke za provjeru i ispravak primjedbi prvog Claudeova prolaza (claude_prvi_prolaz/claude1_duell_de_NN.tsv).
Stavka = jedna stvar za provjeriti:
  vrsta "objasnjenje": isti TEKST objašnjenja (točnog ili netočnog odgovora) – jedna stavka za sva pitanja područja u kojima taj tekst stoji,
                       i ona koja prolaz nije označio (generator isto objašnjenje ponavlja uz istu opciju);
  vrsta "pitanje":     primjedba na samo pitanje, točan odgovor ili jednoznačnost – jedna stavka po pitanju.
Izlaz: _qa/web/stavke_NN.json (lista stavki, poredana po prvom pitanju). Samo čita bazu; ponovno pokretanje iznova slaže popis."""
import json, os, sys, glob, collections

QA = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(QA)
OUT = os.path.join(QA, "web")
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
os.makedirs(OUT, exist_ok=True)

ges = collections.Counter()
for p in sorted(glob.glob(os.path.join(BASE, "duell_de_[0-9][0-9].json"))):
    nn = os.path.basename(p)[9:11]
    recs = json.load(open(p, encoding="utf-8"))
    by = {r["sifra"]: r for r in recs}
    pos = {r["sifra"]: i for i, r in enumerate(recs)}
    f = os.path.join(BASE, "claude_prvi_prolaz", "claude1_duell_de_%s.tsv" % nn)
    zeilen = [l.split("\t") for l in open(f, encoding="utf-8").read().splitlines()[1:] if l.strip()]
    # gdje se koji tekst objašnjenja pojavljuje u području
    wo = collections.defaultdict(list)
    for r in recs:
        wo[r["erklaerung"]].append((r["sifra"], "richtig", r["richtig"]))
        for k, w in enumerate(r["falsch"]):
            wo[w["erklaerung"]].append((r["sifra"], "falsch%d" % (k + 1), w["antwort"]))
    obj, pit = {}, []
    for z in zeilen:
        z = z + ["", "", ""]
        sifra, oznaka, sporno, nap = z[0], z[1], z[2], z[3]
        r = by.get(sifra)
        if not r:
            continue
        text = None
        if sporno == "objasnjenje_tocnog":
            text = r["erklaerung"]
        elif sporno in ("netocna_1", "netocna_2", "netocna_3"):
            text = r["falsch"][int(sporno[-1]) - 1]["erklaerung"]
        if text is not None:
            s = obj.setdefault(text, {"vrsta": "objasnjenje", "text": text, "primjedbe": [], "oznake": set()})
            s["primjedbe"].append({"sifra": sifra, "oznaka": oznaka, "sporno": sporno, "napomena": nap})
            s["oznake"].add(oznaka)
        else:
            pit.append({"vrsta": "pitanje", "sifra": sifra, "oznaka": oznaka, "sporno": sporno, "napomena": nap})
    stavke = []
    for text, s in obj.items():
        stellen = wo[text]
        s["stellen"] = [{"sifra": a, "feld": b, "antwort": c} for a, b, c in stellen]
        s["n_pitanja"] = len({a for a, _, _ in stellen})
        s["oznaka"] = "greska" if "greska" in s.pop("oznake") else "nesigurno"
        s["_pos"] = min(pos[x["sifra"]] for x in s["primjedbe"])
        stavke.append(s)
    for s in pit:
        s["_pos"] = pos[s["sifra"]]
        stavke.append(s)
    stavke.sort(key=lambda s: (s["_pos"], s["vrsta"]))
    for i, s in enumerate(stavke):
        s.pop("_pos")
        s["id"] = "%s-%04d" % (nn, i)
    json.dump(stavke, open(os.path.join(OUT, "stavke_%s.json" % nn), "w", encoding="utf-8", newline=""), ensure_ascii=False, indent=1)
    c = collections.Counter(s["vrsta"] for s in stavke)
    jez = sum(1 for s in stavke if all(x["sporno"] == "jezik" for x in (s.get("primjedbe") or [s])))
    mehr = sum(s["n_pitanja"] for s in stavke if s["vrsta"] == "objasnjenje")
    print("%s  primjedbi %4d -> stavki %4d (objasnjenje %4d u %5d pitanja, pitanje %4d; samo jezik %3d)" % (nn, len(zeilen), len(stavke), c["objasnjenje"], mehr, c["pitanje"], jez))
    ges["primjedbi"] += len(zeilen); ges["stavki"] += len(stavke); ges["objasnjenje"] += c["objasnjenje"]; ges["pitanje"] += c["pitanje"]; ges["jezik"] += jez; ges["pitanja_s_tekstom"] += mehr
print(dict(ges))
