# Sprint 52 / 55 (2. 12. 2026): slaže paket za prijevod sadržaja „Lernen“ na novi jezik (Master 0: de + hr + en kao izvor).
#   python -I editor/scripts/prijevod_paket.py <jezik> <paket> [<paket> …] [--max N]      (iz B_App)
#   paket = ime paketa iz _tmp/lernen_saetze (npr. S_02_A1_1) – šifre pojmova redom
# Izlaz: _tmp/lernen_<jezik>/<ime>/paket.txt (riječi, rečenice s distraktorima, opisi na de/hr/en) i lex.txt (riječi svih šifri distraktora).
import csv, os, re, sys
sys.stdout.reconfigure(encoding="utf-8")
B = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
L = os.path.join(B, "content", "lernen")
R = lambda p: list(csv.reader(open(p, encoding="utf-8-sig"), delimiter="\t", quoting=csv.QUOTE_NONE))

argv = sys.argv[1:]
maxn = 10**9
if "--max" in argv:
    i = argv.index("--max")
    maxn = int(argv[i + 1])
    del argv[i : i + 2]
jezik, pakete = argv[0], argv[1:]
SP = ("de", "hr", "en")
Bg = {x[0]: x for x in R(os.path.join(L, "begriffe.tsv"))[1:]}
W = {sp: {x[0]: x for x in R(os.path.join(L, f"schreibweise_{sp}.tsv"))[1:]} for sp in SP}
S = {sp: {} for sp in SP}
for sp in SP:
    for x in R(os.path.join(L, f"saetze_{sp}.tsv"))[1:]:
        S[sp].setdefault(x[1], []).append(x)
F = {x[1]: x for x in R(os.path.join(L, "fragen.tsv"))[1:]}
FT = {sp: {x[0]: x for x in R(os.path.join(L, f"fragen_{sp}.tsv"))[1:]} for sp in SP}

kods = []
for p in pakete:
    kods += [l.split(" | ")[0] for l in open(os.path.join(B, "_tmp", "lernen_saetze", f"{p}.txt"), encoding="utf-8").read().splitlines() if l.strip()]
kods = [k for k in kods if all(k in W[sp] for sp in SP)][:maxn]

out = []
for k in kods:
    b = Bg[k]
    out.append(f"### {k} | {b[1]} | meaning: {b[5]}")
    for sp in SP:
        out.append(f"W {sp}: {W[sp][k][1]}")
    for s in S["de"].get(k, []):
        sid = s[0]
        for sp in SP:
            row = next((x for x in S[sp].get(k, []) if x[0] == sid), None)
            if row:
                out.append(f"S {sid} {sp}: {row[2]} | {row[4]}")
    if k in F:
        q = F[k][0]
        out.append(f"F {q} ablenker: {F[k][2]}")
        for sp in SP:
            if q in FT[sp]:
                out.append(f"F {q} {sp}: {FT[sp][q][1]}")
    out.append("")
refs = sorted({c for l in out for c in re.findall(r"W-\d{2}-\d{4}", l)} | set(kods))
lex = [f"{c} | {Bg[c][1]} | de: {W['de'][c][1]} | hr: {W['hr'][c][1]} | en: {W['en'][c][1]}" for c in refs if c in Bg and all(c in W[sp] for sp in SP)]
ime = "_".join(pakete) + (f"_{maxn}" if maxn < 10**9 else "")
ziel = os.path.join(B, "_tmp", f"lernen_{jezik}", ime)
os.makedirs(ziel, exist_ok=True)
open(os.path.join(ziel, "paket.txt"), "w", encoding="utf-8").write("\n".join(out))
open(os.path.join(ziel, "lex.txt"), "w", encoding="utf-8").write("\n".join(lex) + "\n")
print(f"{ziel}: {len(kods)} pojmova, {sum(1 for l in out if l.startswith('S '))} redaka rečenica, {sum(1 for k in kods if k in F)} opisa, rječnik {len(lex)}")
