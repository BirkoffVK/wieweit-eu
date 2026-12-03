# Sprint 59-02 (odluke Kresimira 3. 12. 2026): 23 nova šira pitanja iz Sprinta 54 kao izdanje e02.
# Ulaz: _tmp/sprint54/GG.tsv (NEU = nova formulacija, SIRE = odgovor samo za novo pitanje)
#       _tmp/sprint59/ed02_dopune.tsv (Claudeova provjera: SIRE = dodatni odgovor, OHNE = stari ili predloženi odgovor ne ide u novo pitanje)
# Izlaz: content/katalog/e02/GG/GG.PP.QQ.yaml + e02/gruppen.yaml (kopija e01) + e02/klassifizierung.tsv
# Šifra: sljedeća slobodna u podgrupi preko e01 i e02 (jedinstvena preko izdanja). Odgovori: aktivni stari (nove šifre, posjećenost
# ostaje – isti članak de.wikipedia) + SIRE (pv_monat: null → npm run pageviews -- --edition 02). Status pruefen do mjerenja.
# Pokretanje (iz B_App): python tools/ed02.py [--trocken]
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KAT = os.path.join(B, "content", "katalog")
E1, E2 = os.path.join(KAT, "e01"), os.path.join(KAT, "e02")
TROCKEN = "--trocken" in sys.argv
HEUTE = "2026-12-03"

# pripadnost novih pitanja (Sprint 54): Europa → kontinent:EU, ostalo opće znanje → welt; odgovori universal
EU = {"03.02.06", "04.03.11", "04.04.07", "09.01.13", "09.02.03", "09.03.01"}


def lesen(p):
    with open(p, encoding="utf-8", newline="") as d:
        return d.read()


def norm(s):
    return re.sub(r"[^0-9a-zäöüßàáâãåæçèéêëìíîïñòóôõøùúûýœšžčćđłńśźżőűăşţ]", "", s.casefold())


def yq(s):
    # YAML skalar: navodnici kad bi tekst inače bio dvosmislen
    if re.search(r'[:,\[\]{}#&*!|>\'"%@`]', s) or s[:1] in "-?" or s != s.strip():
        return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'
    return s


# --- ulaz ---
neu, sire, ohne = {}, {}, {}
for f in sorted(os.listdir(os.path.join(B, "_tmp", "sprint54"))):
    if f.endswith(".tsv"):
        for z in lesen(os.path.join(B, "_tmp", "sprint54", f)).splitlines():
            t = z.split("\t")
            if t[0] == "NEU":
                neu[t[1]] = (t[2].strip(), t[3].strip() if len(t) > 3 else "")
            elif t[0] == "SIRE":
                sire.setdefault(t[1], []).append((t[2].strip(), [a.strip() for a in (t[3] if len(t) > 3 else "").split("|") if a.strip()]))
for z in lesen(os.path.join(B, "_tmp", "sprint59", "ed02_dopune.tsv")).splitlines():
    if not z.strip() or z.startswith("#"):
        continue
    t = z.split("\t")
    if t[0] == "SIRE":
        sire.setdefault(t[1], []).append((t[2].strip(), [a.strip() for a in (t[3] if len(t) > 3 else "").split("|") if a.strip()]))
    elif t[0] == "OHNE":
        ohne.setdefault(t[1], set()).add(norm(t[2]))


vergeben = set()  # šifre dodijeljene u ovom pokretanju (dva nova pitanja iz iste podgrupe)


def belegt(untergruppe):
    nrs = {int(c[6:8]) for c in vergeben if c.startswith(untergruppe + ".")}
    for e in (E1, E2):
        d = os.path.join(e, untergruppe[:2])
        if os.path.isdir(d):
            nrs |= {int(f[6:8]) for f in os.listdir(d) if f.startswith(untergruppe + ".") and f.endswith(".yaml")}
    return nrs


RE_ANT = re.compile(r"^  - \{ code: (\S+?), name: (.*?), aliase: \[(.*?)\](.*)\}\s*$")
klass, bericht = [], []
for alt in sorted(neu):
    text, grenzen = neu[alt]
    src = lesen(os.path.join(E1, alt[:2], alt + ".yaml"))
    nl = "\r\n" if "\r\n" in src else "\n"
    kopf, rumpf = src.split(nl + "antworten:" + nl, 1)
    ug = alt[:5]
    nr = max(belegt(ug)) + 1
    code = f"{ug}.{nr:02d}"
    vergeben.add(code)
    # zaglavlje: kopija izvora s izmjenama; veroeffentlicht i entstanden se ne prenose
    zeilen, skip = [], False
    for z in kopf.split(nl):
        if skip and z.startswith("  "):
            continue
        skip = False
        k = z.split(":", 1)[0]
        if k in ("veroeffentlicht", "entstanden"):
            skip = True
            continue
        zeilen.append(
            {
                "code": f"code: {code}",
                "edition": 'edition: "02"',
                "frage": f"frage: {yq(text)}",
                "grenzen": f"grenzen: {yq(grenzen)}" if grenzen else z,
                "status": "status: pruefen",
                "freigabe": "freigabe: false",
                "stand": f"stand: {HEUTE}",
                "frage_quelle": f"frage_quelle: {yq(text)}",
            }.get(k, z)
        )
    zeilen += ["entstanden:", f"  aus: {alt}", "  prolaz: s54", "  edition_aus: \"01\""]
    # odgovori: aktivni stari bez OHNE, zatim SIRE (bez duplikata)
    ant, namen, n = [], set(), 0
    for z in rumpf.split(nl):
        m = RE_ANT.match(z)
        if not m or "status: Aktivno" not in m.group(4):
            continue
        name = m.group(2).strip('"')
        if norm(name) in ohne.get(alt, set()):
            continue
        n += 1
        ant.append(f"  - {{ code: {code}_{n:03d}, name: {m.group(2)}, aliase: [{m.group(3)}]{m.group(4)}}}")
        namen.add(norm(name))
        namen |= {norm(a.strip().strip('"')) for a in m.group(3).split(",") if a.strip()}
    alt_n, neu_n, dupl = n, 0, []
    for name, aliase in sire.get(alt, []):
        if norm(name) in namen or norm(name) in ohne.get(alt, set()):
            dupl.append(name)
            continue
        aliase = [a for a in aliase if norm(a) not in namen]
        n += 1
        neu_n += 1
        al = "[ " + ", ".join(yq(a) for a in aliase) + " ]" if aliase else "[]"
        ant.append(f"  - {{ code: {code}_{n:03d}, name: {yq(name)}, aliase: {al}, pv_monat: null, status: Aktivno, neu: s54 }}")
        namen.add(norm(name))
        namen |= {norm(a) for a in aliase}
    ziel = os.path.join(E2, alt[:2], code + ".yaml")
    bericht.append(f"{alt} → e02 {code}: {alt_n} starih + {neu_n} novih = {n} · {text}" + (f" · preskočeno (već postoji): {', '.join(dupl)}" if dupl else ""))
    klass.append(f"{code}\t{'kontinent:EU' if alt in EU else 'welt'}\tuniversal\t{text.removeprefix('Nenne ').rstrip('.')}")
    if not TROCKEN:
        os.makedirs(os.path.dirname(ziel), exist_ok=True)
        with open(ziel, "w", encoding="utf-8", newline="") as d:
            d.write(nl.join(zeilen + ["antworten:"] + ant) + nl)

if not TROCKEN:
    os.makedirs(E2, exist_ok=True)
    g = lesen(os.path.join(E1, "gruppen.yaml"))
    with open(os.path.join(E2, "gruppen.yaml"), "w", encoding="utf-8", newline="") as d:
        d.write(g)
    with open(os.path.join(E2, "klassifizierung.tsv"), "w", encoding="utf-8", newline="") as d:
        d.write("code\tgeltung\tantworten_art\tvorlage\n" + "\n".join(klass) + "\n")
print(("--trocken\n" if TROCKEN else "") + "\n".join(bericht))
