# Sprint 52 / 55 (2. 12. 2026): provjera prijevoda paketa „Lernen“ na novi jezik (izlaz agenta prema PROMPT_prijevod_jezika.md).
#   python -I editor/scripts/prijevod_pruefen.py _tmp/lernen_<jezik>/<paket>/<jezik>.tsv      (iz B_App)
# Provjerava prema paket.txt iz iste mape: svi pojmovi / rečenice / opisi postoje, jedna praznina {…} od najviše 3 riječi, tri distraktora,
# distraktor ≠ oblik u praznini, šifre distraktora postoje (zamijenjene samo uz oznaku „ablenker“), krivi zapisi ≠ točna riječ,
# opis ne sadrži traženu riječ. Ispiše sažetak i zapiše <jezik>_nalazi.tsv.
import collections, csv, os, re, sys
sys.stdout.reconfigure(encoding="utf-8")
datei = os.path.abspath(sys.argv[1])
mapa = os.path.dirname(datei)
src = open(os.path.join(mapa, "paket.txt"), encoding="utf-8").read()
kods = re.findall(r"^### (W-\d{2}-\d{4})", src, re.M)
sids = re.findall(r"^S (W-\S+) de:", src, re.M)
de_abl = {m.group(1): [t.split(":")[0] for t in m.group(2).split("|")] for m in re.finditer(r"^S (W-\S+) de: .*? \| (.*)$", src, re.M)}
fids = re.findall(r"^F (F-\S+) ablenker", src, re.M)
B = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
alle = {x[0] for x in csv.reader(open(os.path.join(B, "content", "lernen", "begriffe.tsv"), encoding="utf-8-sig"), delimiter="\t", quoting=csv.QUOTE_NONE)}
ART = re.compile(r"^(el|la|los|las|le|les|l'|der|die|das|il|lo|gli|o|a|os|as|de|het|en|ett)\s+", re.I)

W, S, F = {}, {}, {}
nalazi, zbroj = [], collections.Counter()
def n(art, id_, opis):
    nalazi.append((art, id_, opis)); zbroj[art] += 1
for l in open(datei, encoding="utf-8-sig").read().splitlines():
    p = l.split("\t")
    if not p or not p[0].strip():
        continue
    if p[0] == "W" and len(p) >= 4:
        lemma = ART.sub("", p[2]).strip()
        f = [x.strip() for x in p[3].split("|") if x.strip()]
        W[p[1]] = (p[2], lemma)
        if len(set(f)) < 3: n("W manje od 3 kriva zapisa", p[1], p[3])
        if any(x.lower() == lemma.lower() for x in f): n("W krivi zapis = točan", p[1], p[3])
    elif p[0] == "S" and len(p) >= 5:
        sid, kod, satz, abl = p[1], p[2], p[3], p[4]
        flag = p[5].strip() if len(p) > 5 else ""
        S[sid] = 1
        g = re.findall(r"\{([^}]+)\}", satz)
        if len(g) != 1: n("S nije točno jedna praznina", sid, satz); continue
        if len(g[0].split()) > 3: n("S praznina dulja od 3 riječi", sid, satz)
        teile = [t for t in abl.split("|") if t.strip()]
        codes = [t.split(":")[0].strip() for t in teile]
        forms = [t.split(":", 1)[1].strip() if ":" in t else "" for t in teile]
        if len(teile) != 3: n("S nisu 3 distraktora", sid, abl)
        if any(f.lower() == g[0].lower() for f in forms): n("S distraktor = točan oblik", sid, satz + " | " + abl)
        if any(c not in alle for c in codes): n("S nepoznata šifra distraktora", sid, abl)
        if codes != de_abl.get(sid) and flag != "ablenker": n("S druge šifre bez oznake", sid, f"{codes} ≠ {de_abl.get(sid)}")
        if flag == "ablenker": zbroj["S zamijenjen distraktor (označeno)"] += 1
    elif p[0] == "F" and len(p) >= 3:
        F[p[1]] = p[2]
    else:
        n("krivi redak", "-", l[:60])
for q, t in F.items():
    lem = W.get(q[2:-2], ("", ""))[1].lower()
    if len(lem) >= 4 and re.search(r"(?<!\w)" + re.escape(lem) + r"(?!\w)", t.lower()): n("F opis sadrži riječ", q, t)
for k in set(kods) - set(W): n("nedostaje W", k, "")
for s in set(sids) - set(S): n("nedostaje S", s, "")
for f in set(fids) - set(F): n("nedostaje F", f, "")
jez = os.path.splitext(os.path.basename(datei))[0]
with open(os.path.join(mapa, f"{jez}_nalazi.tsv"), "w", encoding="utf-8") as o:
    o.write("".join("\t".join(x) + "\n" for x in nalazi))
print(f"W {len(W)}/{len(kods)}  S {len(S)}/{len(sids)}  F {len(F)}/{len(fids)}")
print("nalazi:", dict(zbroj) or "nema")
