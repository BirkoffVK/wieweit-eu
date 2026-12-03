import csv, sys, io
base = r"C:\Users\novar\AppData\Local\Temp\claude\c--B-U-26-wieweit-eu\bdb28de7-6954-4205-9f86-25ac4d199da7\scratchpad\lern"
def load(p):
    rows = []
    with open(p, encoding="utf-8") as f:
        lines = f.read().splitlines()
    hdr = lines[0].split("\t")
    for l in lines[1:]:
        if not l.strip():
            continue
        parts = l.split("\t")
        parts += [""] * (len(hdr) - len(parts))
        rows.append(dict(zip(hdr, parts)))
    return rows
hr = load(base + r"\kod\01_hr.tsv")
de = load(base + r"\kod\01_de.tsv")
H = {r["nr"]: r for r in hr}
D = {r["nr"]: r for r in de}
mp = open(base + r"\skripte01\map01.txt", encoding="utf-8").read().splitlines()
sec = None
hrmap, demap = {}, {}
for l in mp:
    if not l.strip():
        continue
    if l.startswith("#"):
        sec = l[1:]
        continue
    p = l.split("|") + [""] * 5
    if sec == "HR":
        hrmap[p[0]] = p[1:5]
    else:
        demap[p[0]] = p[1:5]
out = []
used_hr, used_de = [], []
errs = []
for r in hr:
    n = r["nr"]
    if n in used_hr:
        continue
    if n not in hrmap:
        errs.append("hr nema mapu " + n); continue
    tgt, spoji, nap, zn = hrmap[n]
    used_hr.append(n)
    for s in [x for x in spoji.split(",") if x]:
        lang, k = s.split(":")
        (used_hr if lang == "hr" else used_de).append(k)
    znacenje = zn or r["znacenje"]
    if tgt.startswith("="):
        dl, do = tgt[1:], ""
        dnr = ""
    else:
        d = D[tgt]; dnr = tgt; dl, do = d["lema"], d["oblik"]
        used_de.append(tgt)
    out.append([n, dnr, r["lema"], r["oblik"], dl, do, r["vrsta"], r["en"], znacenje, spoji, nap])
for r in de:
    n = r["nr"]
    if n in used_de:
        continue
    if n not in demap:
        errs.append("de nema mapu " + n); continue
    hl, spoji, nap, zn = demap[n]
    used_de.append(n)
    for s in [x for x in spoji.split(",") if x]:
        lang, k = s.split(":")
        (used_hr if lang == "hr" else used_de).append(k)
    out.append(["", n, hl, "", r["lema"], r["oblik"], r["vrsta"], r["en"], zn or r["znacenje"], spoji, nap])
# provjere
from collections import Counter
for name, used, src in (("hr", used_hr, H), ("de", used_de, D)):
    c = Counter(used)
    for k, v in c.items():
        if v > 1: errs.append(f"{name} {k} x{v}")
        if k not in src: errs.append(f"{name} {k} ne postoji")
    for k in src:
        if k not in c: errs.append(f"{name} {k} nedostaje")
for k in hrmap:
    if k not in H: errs.append("mapa hr nepostojeći " + k)
print("\n".join(errs) or "bez gresaka")
with open(base + r"\kod\01_izlaz.tsv", "w", encoding="utf-8", newline="") as f:
    f.write("hr_nr\tde_nr\thr_lema\thr_oblik\tde_lema\tde_oblik\tvrsta\ten\tznacenje\tspoji_nr\tnapomena\n")
    for o in out:
        f.write("\t".join(x.replace("\t", " ").replace('"', "") for x in o) + "\n")
pairs = sum(1 for o in out if o[0] and o[1])
print("redaka", len(out), "parova", pairs, "dopisano hr", sum(1 for o in out if not o[0]), "dopisano de", sum(1 for o in out if not o[1]))
