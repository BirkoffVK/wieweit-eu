# Sprint 59-01 (odluke Kresimira 3. 12. 2026): odgovori bez izmjerene posjećenosti s de.wikipedia.
#   pv_hinweis: fehlt       → pv_monat: 1, pv_quelle: keine (u našoj procjeni vrlo rijedak pojam)
#   pv_hinweis: mehrdeutig  → poznati pojmovi: procjena Claudea u razgovoru (pv_quelle: claude), ostali → 1, pv_quelle: keine
# Pokretanje (iz B_App, samo stdlib):
#   python tools/pv59.py export GG [--edition e01]   ← sažetak za procjenu: po pitanju tekst, raspon izmjerenih pv i višeznačni nazivi
#   python tools/pv59.py apply [--edition e01] [--trocken]
#        ← čita _tmp/sprint59/pv_<edition>_GG.tsv (šifra odgovora <TAB> pv_monat, ili kratko „01.01.01: 060=3000 075=900“)
#          i upisuje u YAML; ostali fehlt/mehrdeutig → 1
# Retci odgovora su u YAML-u jednoredni ({ code: …, name: …, pv_monat: null, pv_hinweis: …, … }) – mijenja se samo taj redak.
import os
import re
import sys
import statistics

sys.stdout.reconfigure(encoding="utf-8")
KORIJEN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
args = sys.argv[1:]
edition = args[args.index("--edition") + 1] if "--edition" in args else "e01"
KAT = os.path.join(KORIJEN, "content", "katalog", edition)
TMP = os.path.join(KORIJEN, "_tmp", "sprint59")

RE_ANT = re.compile(r"^(\s*- \{ code: )(\S+?)(, name: )(.*?)(, aliase: .*)$")
RE_PV = re.compile(r"pv_monat: (\w+)")
RE_HINWEIS = re.compile(r"pv_hinweis: (\w+)")


def dateien(gruppe=None):
    for g in sorted(os.listdir(KAT)):
        if not re.fullmatch(r"\d\d", g) or (gruppe and g != gruppe):
            continue
        for f in sorted(os.listdir(os.path.join(KAT, g))):
            if f.endswith(".yaml"):
                yield os.path.join(KAT, g, f)


def lesen(p):
    with open(p, encoding="utf-8", newline="") as d:
        return d.read()


def export(gruppe):
    for p in dateien(gruppe):
        txt = lesen(p)
        frage = re.search(r"^frage: (.*)$", txt, re.M).group(1).strip()
        code = re.search(r"^code: (\S+)", txt, re.M).group(1)
        status = re.search(r"^status: (\S+)", txt, re.M).group(1)
        gemessen, mehr = [], []
        for z in txt.splitlines():
            m = RE_ANT.match(z)
            if not m:
                continue
            h = RE_HINWEIS.search(z)
            pv = RE_PV.search(z)
            if h and h.group(1) == "mehrdeutig":
                mehr.append(f"{m.group(2).split('_')[-1]} {m.group(4)}")
            elif pv and pv.group(1).isdigit() and "pv_quelle: wiki" in z:
                gemessen.append(int(pv.group(1)))
        if not mehr:
            continue
        g = sorted(gemessen)
        rng = f"max {g[-1]} · med {int(statistics.median(g))} · min {g[0]} (n={len(g)})" if g else "bez mjerenja"
        print(f"## {code} [{status}] {frage} | {rng}")
        print("; ".join(mehr))


def apply(trocken):
    procjene = {}
    for f in sorted(os.listdir(TMP)) if os.path.isdir(TMP) else []:
        if re.fullmatch(rf"pv_{edition}_\d\d\.tsv", f):
            for z in lesen(os.path.join(TMP, f)).splitlines():
                z = z.strip()
                if not z or z.startswith("#"):
                    continue
                if ":" in z.split()[0]:
                    # kratki oblik: „01.01.01: 060=3000 075=900“ (izostavljeni = nepoznati → 1)
                    frage, rest = z.split(":", 1)
                    for teil in rest.split():
                        nr, v = teil.split("=")
                        procjene[f"{frage.strip()}_{nr}"] = int(v)
                    continue
                k, v = z.split("\t")[:2]
                procjene[k.strip()] = int(v)
    n = {"fehlt": 0, "mehrdeutig_claude": 0, "mehrdeutig_1": 0, "datoteke": 0}
    nepoznato = set(procjene)
    for p in dateien():
        txt = lesen(p)
        nl = "\r\n" if "\r\n" in txt else "\n"
        redovi = txt.split(nl)
        promjena = False
        for i, z in enumerate(redovi):
            m = RE_ANT.match(z)
            if not m or "pv_monat: null" not in z:
                continue
            h = RE_HINWEIS.search(z)
            vrsta = h.group(1) if h else None
            if vrsta not in ("fehlt", "mehrdeutig"):
                continue
            kod = m.group(2)
            if vrsta == "mehrdeutig" and kod in procjene:
                novo = z.replace("pv_monat: null", f"pv_monat: {procjene[kod]}, pv_quelle: claude")
                n["mehrdeutig_claude"] += 1
                nepoznato.discard(kod)
            else:
                novo = z.replace("pv_monat: null", "pv_monat: 1, pv_quelle: keine")
                n["fehlt" if vrsta == "fehlt" else "mehrdeutig_1"] += 1
            redovi[i] = novo
            promjena = True
        if promjena:
            n["datoteke"] += 1
            if not trocken:
                with open(p, "w", encoding="utf-8", newline="") as d:
                    d.write(nl.join(redovi))
    print(("--trocken: " if trocken else "") + " · ".join(f"{k} {v}" for k, v in n.items()))
    if nepoznato:
        print("šifre iz procjene koje nisu nađene kao mehrdeutig:", " ".join(sorted(nepoznato)[:30]))


if __name__ == "__main__":
    if args and args[0] == "export":
        export(args[1] if len(args) > 1 and not args[1].startswith("--") else None)
    elif args and args[0] == "apply":
        apply("--trocken" in args)
    else:
        print(__doc__ or "upotreba: export GG | apply [--trocken]")
