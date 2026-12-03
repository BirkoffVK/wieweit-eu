import os, sys, collections
S = os.path.dirname(os.path.abspath(__file__))
Z = sys.argv[1]; PISI = "--upis" in sys.argv
SKUP = ["01", "G1", "G2", "04", "05", "06", "07", "08", "09", "10"]

def lies(p):
    L = open(p, encoding="utf-8-sig").read().splitlines()
    h = L[0].split("\t")
    return [dict(zip(h, (r.split("\t") + [""] * len(h))[:len(h)])) for r in L[1:] if r.strip()]

src = {j: {str(i): d for i, d in enumerate(lies(f"{Z}/wortliste_{j}.tsv"), 1)} for j in ("hr", "de")}
pojmovi, greske = [], []
for sk in SKUP:
    for r in lies(f"{S}/kod/{sk}_izlaz.tsv"):
        p = {"skupina": sk, "vrsta": r["vrsta"], "en": r["en"], "znacenje": r["znacenje"], "napomena": r["napomena"]}
        for j in ("hr", "de"):
            nr = r[f"{j}_nr"].strip()
            if nr:
                if nr not in src[j]: greske.append(f"{sk}: {j}_nr {nr} ne postoji"); continue
                d = src[j][nr]
                p[j] = {"lema": d["lema"], "oblik": d["oblik"], "razina": d["razina"], "cestoca": d["cestoca"], "znacenje": d["znacenje"],
                        "vidski_par": d.get("vidski_par", ""), "podrucje": d["podrucje"], "nr": nr, "sinonimi": [], "dopisano": ""}
            else:
                p[j] = {"lema": r[f"{j}_lema"], "oblik": r[f"{j}_oblik"], "razina": "", "cestoca": "", "znacenje": "", "vidski_par": "",
                        "podrucje": "", "nr": "", "sinonimi": [], "dopisano": "1"}
        for x in filter(None, (s.strip() for s in r["spoji_nr"].split(","))):
            j, _, nr = x.partition(":")
            if j in src and nr in src[j]: p[j]["sinonimi"].append(src[j][nr]["lema"])
            else: greske.append(f"{sk}: spoji_nr {x}")
        pojmovi.append(p)

# međuskupinski parovi: A (hr dopisan, de s popisa) + B (hr s popisa, de dopisan), iste leme i vrste → jedan pojam
kljuc = lambda p: (p["hr"]["lema"].lower(), p["de"]["lema"].lower(), p["vrsta"])
B = collections.defaultdict(list)
for p in pojmovi:
    if p["de"]["dopisano"] and not p["hr"]["dopisano"]: B[kljuc(p)].append(p)
spojeno = 0
for a in pojmovi:
    if a.get("x") or not (a["hr"]["dopisano"] and not a["de"]["dopisano"]): continue
    kand = [b for b in B.get(kljuc(a), []) if not b.get("x")]
    if kand:
        b = kand[0]; b["de"] = a["de"]; a["x"] = 1; spojeno += 1
pojmovi = [p for p in pojmovi if not p.get("x")]

# isti par hr+de i isto englesko značenje (barem jedna ista stavka engleskog) → jedan pojam (duplikati iz različitih područja)
import re
def en_skup(e): return {re.sub(r"^\(be\)\s*|^to\s+", "", x.strip().lower()) for x in e.split(",") if x.strip()}
grupe = collections.defaultdict(list)
for p in pojmovi:
    if p["hr"]["lema"] and p["de"]["lema"]: grupe[kljuc(p)].append(p)
dupli = 0
for g in grupe.values():
    for i, a in enumerate(g):
        if a.get("x"): continue
        for b in g[i + 1:]:
            if b.get("x") or not (en_skup(a["en"]) & en_skup(b["en"])): continue
            for j in ("hr", "de"):
                if a[j]["dopisano"] and not b[j]["dopisano"]: a[j] = b[j]
                elif not b[j]["dopisano"] and b[j]["nr"] != a[j]["nr"]:
                    a[j]["sinonimi"] += [x for x in b[j]["sinonimi"] if x not in a[j]["sinonimi"]]
                    if b[j]["cestoca"] and (not a[j]["cestoca"] or b[j]["cestoca"] < a[j]["cestoca"]): a[j]["cestoca"] = b[j]["cestoca"]
            b["x"] = 1; dupli += 1
pojmovi = [p for p in pojmovi if not p.get("x")]
print("duplikata istog značenja spojeno:", dupli)

# šifre W-PP-NNNN: PP = područje podrijetla (hr s popisa, inače de), redom po čestoći
def pp(p): return p["hr"]["podrucje"] or p["de"]["podrucje"]
def ces(p): return min([int(p[j]["cestoca"]) for j in ("hr", "de") if p[j]["cestoca"]] or [9])
red = sorted(range(len(pojmovi)), key=lambda i: (pp(pojmovi[i]), ces(pojmovi[i]), i))
brojac = collections.Counter()
for i in red:
    p = pojmovi[i]; brojac[pp(p)] += 1; p["kod"] = f"W-{pp(p)}-{brojac[pp(p)]:04d}"
pojmovi = [pojmovi[i] for i in red]

# vidski par → šifra para (hr)
po_lemi = collections.defaultdict(list)
for p in pojmovi:
    if p["vrsta"] == "glagol" and not p["hr"]["dopisano"]: po_lemi[p["hr"]["lema"]].append(p["kod"])
vp_bez = 0
for p in pojmovi:
    v = p["hr"]["vidski_par"]
    if v:
        k = po_lemi.get(v, [])
        p["hr"]["vidski_par"] = k[0] if k else ""
        vp_bez += not k

# isti zapis za više šifri (ne nuditi zajedno) – po jeziku
isto = {j: sum(1 for n in collections.Counter(p[j]["lema"].lower() for p in pojmovi if p[j]["lema"]).values() if n > 1) for j in ("hr", "de")}
pokriv = {j: set() for j in ("hr", "de")}
for p in pojmovi:
    for j in ("hr", "de"):
        if p[j]["nr"]: pokriv[j].add(p[j]["nr"])
print(f"pojmova (šifri): {len(pojmovi)}; međuskupinski spojeno: {spojeno}; greške: {len(greske)} {greske[:5]}")
for j in ("hr", "de"):
    s_pop = sum(1 for p in pojmovi if not p[j]["dopisano"]); dop = sum(1 for p in pojmovi if p[j]["dopisano"] and p[j]["lema"])
    nema = sum(1 for p in pojmovi if not p[j]["lema"]); sin = sum(len(p[j]["sinonimi"]) for p in pojmovi)
    nepokr = len(set(src[j]) - pokriv[j] - {nr for p in pojmovi for nr in []})
    print(f"  {j}: s popisa {s_pop}, dopisano {dop}, bez riječi {nema}, sinonima {sin}, istih zapisa za više šifri {isto[j]}")
print("  po području:", dict(sorted(brojac.items())), "| vidski par bez šifre:", vp_bez)
both = sum(1 for p in pojmovi if not p["hr"]["dopisano"] and not p["de"]["dopisano"])
print(f"  u oba popisa: {both}, samo hr popis: {sum(1 for p in pojmovi if p['de']['dopisano'])}, samo de popis: {sum(1 for p in pojmovi if p['hr']['dopisano'])}")

if PISI:
    with open(f"{Z}/begriffe.tsv", "w", encoding="utf-8", newline="\n") as o:
        o.write("kod\tvrsta\tpodrucje\ten\tznacenje\tnapomena\n")
        for p in pojmovi:
            zn = p["znacenje"] or p["hr"]["znacenje"] or p["de"]["znacenje"]
            o.write("\t".join([p["kod"], p["vrsta"], pp(p), p["en"], zn, p["napomena"]]) + "\n")
    for j in ("hr", "de"):
        with open(f"{Z}/wortliste_{j}.tsv", "w", encoding="utf-8", newline="\n") as o:
            pol = ["kod", "lema", "oblik", "razina", "cestoca", "sinonimi", "dopisano"] + (["vidski_par"] if j == "hr" else [])
            o.write("\t".join(pol) + "\n")
            for p in pojmovi:
                d = p[j]
                if not d["lema"]: continue
                v = [p["kod"], d["lema"], d["oblik"], d["razina"], d["cestoca"], ", ".join(d["sinonimi"]), d["dopisano"]] + ([d["vidski_par"]] if j == "hr" else [])
                o.write("\t".join(v) + "\n")
    print("upisano:", Z)

if "--dupli" in sys.argv:
    c = collections.defaultdict(list)
    for p in pojmovi: c[(p["hr"]["lema"].lower(), p["de"]["lema"].lower(), p["vrsta"])].append(p)
    d = {k: v for k, v in c.items() if len(v) > 1 and k[0] and k[1]}
    print("isti par hr+de pod više šifri:", len(d))
    for k, v in list(d.items())[:30]:
        print("  ", k[0], "|", k[1], "|", " / ".join(f'{p["kod"]} {p["en"]} [{"d" if p["hr"]["dopisano"] else "p"}{"d" if p["de"]["dopisano"] else "p"}]' for p in v))
