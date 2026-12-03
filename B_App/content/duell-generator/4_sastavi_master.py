# Slaže matičnu bazu duel-pitanja: 24 datoteke (jedna po području), jedno pitanje po retku, sve u jednom zapisu.
# Izvor se samo čita: odgovori_hydrogen/NN/odgovor_*.json (pitanje) + paket_*.json (točan odgovor = begriff).
# Ponovljivo: svako pokretanje iznova piše cijelu mapu duell-master.
import json, os, sys, glob, re, collections
G = "C:/B_U_26/wieweit-eu/B_App/content/duell-generator/"
Z = "C:/B_U_26/wieweit-eu/B_App/content/duell-master/"
EDITION = "ed_01"
sys.stdout.reconfigure(encoding="utf-8")

# zaštita: u matičnoj bazi se već ispravlja (dnevnik postoji) – novo slaganje iz izvora bi pregazilo ispravke
if os.path.exists(Z + "_qa/dnevnik.tsv") and "--neu" not in sys.argv:
    sys.exit("STOP: duell-master već ima ispravke (_qa/dnevnik.tsv). Novo slaganje iz izvora ih briše – samo namjerno, s --neu.")

# ---- točni odgovori: ulazni_paketi/NN imaju prednost, zatim ulazni_paketi/NN/done ----
begriff, sukob = {}, []
for muster in ["ulazni_paketi/*/paket_*.json", "ulazni_paketi/*/done/paket_*.json"]:
    for p in sorted(glob.glob(G + muster)):
        for it in json.load(open(p, encoding="utf-8"))["items"]:
            code, b = it[0], it[2]
            if code in begriff:
                if begriff[code] != b:
                    sukob.append((code, begriff[code], b))
                continue
            begriff[code] = b

RE_CODE = re.compile(r"^(\d\d)\.(\d\d)\.(\d\d)_(\d+)$")
z = collections.Counter()
gebiete = collections.defaultdict(dict)
auff = collections.defaultdict(list)
for p in sorted(glob.glob(G + "odgovori_hydrogen/[0-9][0-9]/odgovor_*.json")):
    ordner = os.path.basename(os.path.dirname(p))
    for q in json.load(open(p, encoding="utf-8")):
        z["pitanja u izvoru"] += 1
        m = RE_CODE.match(q[0]) if isinstance(q, list) and len(q) == 7 and isinstance(q[0], str) else None
        if not m:
            z["neispravan zapis"] += 1
            auff["neispravan zapis"].append((os.path.basename(p), str(q)[:80]))
            continue
        code = q[0]
        if m.group(1) != ordner:
            z["sifra u tudjoj mapi"] += 1
        b = begriff.get(code)
        if b is None or not str(b).strip():
            z["bez tocnog odgovora"] += 1
            auff["bez tocnog odgovora"].append((os.path.basename(p), code))
            continue
        if code in gebiete[m.group(1)]:
            z["dvostruka sifra"] += 1
            auff["dvostruka sifra"].append((os.path.basename(p), code))
            continue
        falsch = [{"antwort": n[0], "erklaerung": n[1]} for n in q[5]]
        rec = {
            "sifra": "DE-%s-%s-%s-%s" % m.groups(),
            "edition": EDITION,
            "typ": q[1],
            "schwierigkeit": q[2],
            "frage": q[3],
            "richtig": b,
            "erklaerung": q[4],
            "falsch": falsch,
        }
        if isinstance(q[6], str) and q[6].strip():
            rec["wiki"] = q[6].strip()
        gebiete[m.group(1)][code] = (tuple(int(x) for x in m.groups()), rec)
        # nalazi (pitanje ostaje u bazi)
        if len(falsch) != 3 or any(not f["antwort"].strip() for f in falsch):
            z["netocnih nije 3 / prazan"] += 1
            auff["netocnih nije 3 / prazan"].append((code,))
        if "(" in b or "/" in b:
            z["tocan odgovor sa zagradom ili kosom crtom"] += 1
            if len(auff["zagrada / kosa crta"]) < 25:
                auff["zagrada / kosa crta"].append((code, b))
        if q[1] not in ("dazu", "nicht_dazu"):
            z["typ: " + str(q[1])] += 1
        if q[2] not in ("leicht", "mittel", "schwer"):
            z["schwierigkeit: " + str(q[2])] += 1
        if not q[3].strip() or not q[4].strip():
            z["prazno pitanje / objasnjenje"] += 1

os.makedirs(Z, exist_ok=True)
print("%-6s %8s %8s %8s %8s %9s" % ("podr.", "pitanja", "leicht", "mittel", "schwer", "MB"))
ges = 0
for g in sorted(gebiete):
    recs = [r for _, r in sorted(gebiete[g].values(), key=lambda x: x[0])]
    text = "[\n" + ",\n".join(json.dumps(r, ensure_ascii=False) for r in recs) + "\n]\n"
    json.loads(text)
    name = "duell_de_%s.json" % g
    open(Z + name, "w", encoding="utf-8", newline="").write(text)
    c = collections.Counter(r["schwierigkeit"] for r in recs)
    ges += len(recs)
    print("%-6s %8d %8d %8d %8d %9.2f" % (g, len(recs), c["leicht"], c["mittel"], c["schwer"], len(text.encode("utf-8")) / 1e6))
print("ukupno upisano:", ges)
print()
for k, v in sorted(z.items()):
    print("   %-45s %d" % (k, v))
print("   sukob pojma izmedju paketa:", len(sukob), sukob[:5])
for k, v in auff.items():
    print("--", k, len(v))
    for x in v[:25]:
        print("     ", x)
