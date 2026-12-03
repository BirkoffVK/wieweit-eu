# Sprint 55 (Master 0, 2. 12. 2026): spaja pitanja s opisom pojma iz agenata u content/lernen/.
#   python editor/scripts/fragen_spojiti.py            (iz B_App)
# Ulaz: _tmp/lernen_fragen/F_<paket>_de.tsv (id, kod, 3 distraktora, opis), F_<paket>_hr/en.tsv (id, kod, distraktori, prijevod, oznaka),
#       F_<paket>_fix.tsv (ispravci provjere: id, jezik, beschreibung|ablenker, nova vrijednost).
# Izlaz: content/lernen/fragen.tsv (frage_id, kod, ablenker – njemački master), fragen_<jezik>.tsv (frage_id, text, ablenker samo ako se razlikuje)
#        + _tmp/lernen_fragen/izvjestaj.tsv (skriptna provjera: riječ/korijen u opisu, nepoznata šifra, nedostaje jezik).
import csv, glob, os, re, sys
sys.stdout.reconfigure(encoding="utf-8")
B = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
FD, L = os.path.join(B, "_tmp", "lernen_fragen"), os.path.join(B, "content", "lernen")
R = lambda p: list(csv.reader(open(p, encoding="utf-8-sig"), delimiter="\t", quoting=csv.QUOTE_NONE))

kods = {x[0] for x in R(os.path.join(L, "begriffe.tsv"))[1:]}
wort = {sp: {x[0]: x[2] for x in R(os.path.join(L, f"schreibweise_{sp}.tsv"))[1:]} for sp in ("de", "hr", "en")}
F, T = {}, {"de": {}, "hr": {}, "en": {}}
for f in sorted(glob.glob(os.path.join(FD, "F_S_*_de.tsv"))):
    for p in (l.split("\t") for l in open(f, encoding="utf-8-sig").read().splitlines() if l.strip()):
        if len(p) >= 4:
            F[p[0]] = [p[1].strip(), p[2].strip()]
            T["de"][p[0]] = [p[3].strip(), ""]
for sp in ("hr", "en"):
    for f in sorted(glob.glob(os.path.join(FD, f"F_S_*_{sp}.tsv"))):
        for p in (l.split("\t") for l in open(f, encoding="utf-8-sig").read().splitlines() if l.strip()):
            if len(p) >= 4 and p[0] in F:
                abl = p[2].strip()
                T[sp][p[0]] = [p[3].strip(), abl if abl != F[p[0]][1] else ""]
n_fix = 0
for f in sorted(glob.glob(os.path.join(FD, "F_S_*_fix.tsv"))):
    for p in (l.split("\t") for l in open(f, encoding="utf-8-sig").read().splitlines() if l.strip()):
        if len(p) < 4 or p[0] not in F or p[1] not in T:
            continue
        qid, sp, feld, wert = p[0], p[1], p[2].strip(), p[3].strip()
        if feld == "beschreibung":
            T[sp].setdefault(qid, ["", ""])[0] = wert
        elif feld == "ablenker":
            if sp == "de":
                F[qid][1] = wert
            else:
                T[sp].setdefault(qid, ["", ""])[1] = wert
        n_fix += 1

def stamm(w):
    w = re.sub(r"^(der|die|das|the|a|to)\s+", "", w.lower())
    return w[: max(4, int(len(w) * 0.7))] if len(w) >= 5 else w

bericht = []
for qid, (kod, abl) in F.items():
    if kod not in kods:
        bericht.append([qid, "alle", "nepoznata šifra pojma", kod])
    for c in abl.split("|"):
        if c and c not in kods:
            bericht.append([qid, "alle", "nepoznata šifra distraktora", c])
    for sp in ("de", "hr", "en"):
        t = T[sp].get(qid)
        if not t or not t[0]:
            bericht.append([qid, sp, "nema teksta", ""])
            continue
        w = wort[sp].get(kod, "")
        if w and len(w) >= 3 and stamm(w) in t[0].lower():
            bericht.append([qid, sp, "riječ/korijen u opisu", f"{w} → {t[0]}"])

alle = [q for q in F if all(T[sp].get(q, [""])[0] for sp in ("de", "hr", "en"))]
with open(os.path.join(L, "fragen.tsv"), "w", encoding="utf-8", newline="") as o:
    o.write("frage_id\tkod\tablenker\n" + "".join(f"{q}\t{F[q][0]}\t{F[q][1]}\n" for q in sorted(alle)))
for sp in ("de", "hr", "en"):
    with open(os.path.join(L, f"fragen_{sp}.tsv"), "w", encoding="utf-8", newline="") as o:
        o.write("frage_id\ttext\tablenker\n" + "".join(f"{q}\t{T[sp][q][0]}\t{T[sp][q][1]}\n" for q in sorted(alle)))
with open(os.path.join(FD, "izvjestaj.tsv"), "w", encoding="utf-8", newline="") as o:
    o.write("frage_id\tjezik\tproblem\tdetalj\n" + "".join("\t".join(r) + "\n" for r in bericht))
probleme = {}
for r in bericht:
    probleme[r[2]] = probleme.get(r[2], 0) + 1
print(f"pitanja: {len(F)} (u sva tri jezika {len(alle)}), primijenjeno ispravaka: {n_fix}, skriptni nalazi: {probleme}")
