#!/usr/bin/env python3
"""QA alat za matičnu bazu duel-pitanja (duell-master/duell_de_NN.json, jedno pitanje po retku).
  python master_tool.py popis                    -> iznova slaže radne popise _qa/popis_NN.tsv (šifra + nalazi) i ispisuje brojke
  python master_tool.py show <NN> [start] [n]    -> ispis pitanja s popisa područja NN (zadano 30 po stranici), s nalazima
  python master_tool.py zeige <SIFRA> [SIFRA …]  -> ispis pojedinih pitanja (i onih bez nalaza)
  python master_tool.py export <NN> <start> <n> <datoteka.json> -> ista pitanja kao show, ali kao JSON lista cijelih zapisa (predložak za fix)
  python master_tool.py fix <datoteka.json>      -> upis ispravljenih pitanja (JSON lista cijelih zapisa), uz provjeru

Zapis: {"sifra", "edition", "typ", "schwierigkeit", "frage", "richtig", "erklaerung", "falsch": [{"antwort", "erklaerung"} ×3], "wiki"?}
ZAKLJUČANO (fix odbija izmjenu): sifra, edition, richtig. Polje wiki se zadržava iz postojećeg zapisa ako ga ispravak nema.
Prije prve izmjene datoteke sprema se kopija u _qa/backup/. Svaka izmjena ide u _qa/dnevnik.tsv.
Ista pitanja pod dvije šifre (isti pojam u dvije grupe Kataloga) su dopuštena – odluka 30. 11. 2026."""
import sys, os, json, re, glob, shutil, datetime, collections, importlib.util, time

QA = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(QA)
spec = importlib.util.spec_from_file_location("s2", os.path.join(os.path.dirname(BASE), "duell-generator", "2_sastavi_i_provjeri_excel.py"))
s2 = importlib.util.module_from_spec(spec); spec.loader.exec_module(s2)
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

# generički počeci objašnjenja (predložak umjesto konkretne činjenice) – nalaz „sablona“, ne blokira upis
SABLONE = ("Das ist es nicht:", "Passt hier nicht:", "Typisch ist, dass man", "Typisch für diese Tätigkeit", "Bei diesem Arbeitsschritt geht es",
           "Wer diesen Beruf ausübt,", "Damit hat man etwas", "Hier geht es um", "Dort geht es um", "Mit diesem Hilfsmittel kann man",
           "Damit bezeichnet man ein Profil")
FELDER = ("sifra", "edition", "typ", "schwierigkeit", "frage", "richtig", "erklaerung", "falsch", "wiki")


def pfad(nn):
    return os.path.join(BASE, "duell_de_%s.json" % nn)


def lies(nn):
    return json.load(open(pfad(nn), encoding="utf-8"))


def schreib(nn, recs):
    text = "[\n" + ",\n".join(json.dumps(r, ensure_ascii=False) for r in recs) + "\n]\n"
    json.loads(text)
    open(pfad(nn), "w", encoding="utf-8", newline="").write(text)


def gebiete():
    return sorted(os.path.basename(p)[9:11] for p in glob.glob(os.path.join(BASE, "duell_de_[0-9][0-9].json")))


def form_fehler(r):
    """Oblik zapisa; prazna lista = u redu."""
    f = []
    if not isinstance(r, dict):
        return ["zapis nije objekt"]
    if set(r) - set(FELDER):
        f.append("nepoznata polja: " + ", ".join(sorted(set(r) - set(FELDER))))
    for k in ("sifra", "edition", "typ", "schwierigkeit", "frage", "richtig", "erklaerung"):
        if not (isinstance(r.get(k), str) and r[k].strip()):
            f.append("nedostaje " + k)
    w = r.get("falsch")
    if not (isinstance(w, list) and len(w) == 3 and all(isinstance(x, dict) and set(x) == {"antwort", "erklaerung"}
                                                       and all(isinstance(v, str) and v.strip() for v in x.values()) for x in w)):
        f.append("falsch nije 3 × {antwort, erklaerung}")
    if not f:
        if r["typ"] not in ("dazu", "nicht_dazu"):
            f.append("typ")
        if r["schwierigkeit"] not in ("leicht", "mittel", "schwer"):
            f.append("schwierigkeit")
    return f


def nalazi(r):
    """Stroga pravila (ista kao pri pisanju pitanja) + šablone. Vraća listu (nalaz, detalj)."""
    n = []
    beg, frage, wr = r["richtig"], r["frage"], r["falsch"]
    # donja granica 40 (odluka 30. 11. 2026): kratko pitanje nije mana; izvorno 50–140
    if not (40 <= len(frage) <= 140):
        n.append(("duljina_pitanja", str(len(frage))))
    if not frage.rstrip().endswith("?"):
        n.append(("pitanje_bez_upitnika", ""))
    if s2.curenje_cijelo(beg, frage):
        n.append(("tocan_u_pitanju", beg))
    elif s2.provjeri_curenje(beg, frage):
        n.append(("dio_tocnog_u_pitanju", beg))
    if len({s2._norm(t) for t in [beg] + [w["antwort"] for w in wr]}) != 4:
        n.append(("duplikat_opcija", ""))
    expls = [r["erklaerung"]] + [w["erklaerung"] for w in wr]
    # prag 30 (odluka 30. 11. 2026): izvorni prag 50 javljao je i sasvim dobre kratke rečenice
    if any(len(e.strip()) < 30 for e in expls):
        n.append(("objasnjenje_kratko", str(min(len(e.strip()) for e in expls))))
    if len(set(expls)) != 4:
        n.append(("ista_objasnjenja", ""))
    hat_neg = any(x in frage for x in ("NICHT", "KEIN"))
    if r["typ"] == "nicht_dazu" and not hat_neg:
        n.append(("nicht_dazu_bez_NICHT", ""))
    if r["typ"] == "dazu" and re.search(r"\b(NICHT|KEINE?[RSNM]?)\b", frage):
        n.append(("dazu_s_NICHT", ""))
    for w in wr:
        if s2.curenje_cijelo(w["antwort"], frage):
            n.append(("netocna_u_pitanju", w["antwort"]))
    sab = [e for e in expls if e.lstrip().startswith(SABLONE)]
    if sab:
        n.append(("sablona", str(len(sab))))
    return n


def zeig(r, nal=None):
    print("\n%s  %s/%s" % (r["sifra"], r["typ"], r["schwierigkeit"]))
    if nal:
        print("  NALAZI: " + "; ".join((a + ": " + b) if a == "ZADATAK" else a + (" (" + b + ")" if b else "") for a, b in nal))
    print("  F: " + r["frage"])
    print("  RICHTIG: %s :: %s" % (r["richtig"], r["erklaerung"]))
    for w in r["falsch"]:
        print("  falsch: %s :: %s" % (w["antwort"], w["erklaerung"]))


class Sperre:
    """Zaključavanje jednog područja dok traje upis – više agenata smije raditi u istoj datoteci."""
    def __init__(self, nn):
        self.p = os.path.join(QA, ".lock_%s" % nn)

    def __enter__(self):
        for _ in range(600):
            try:
                os.close(os.open(self.p, os.O_CREAT | os.O_EXCL | os.O_WRONLY))
                return self
            except FileExistsError:
                if time.time() - os.path.getmtime(self.p) > 120:  # zaostala brava (prekinut proces)
                    try:
                        os.remove(self.p)
                    except OSError:
                        pass
                time.sleep(0.2)
        sys.exit("područje je zaključano dulje od 2 minute: " + self.p)

    def __exit__(self, *a):
        try:
            os.remove(self.p)
        except OSError:
            pass


def cmd_popis():
    ges, z = 0, collections.Counter()
    print("%-5s %8s %8s" % ("podr.", "pitanja", "s nalazom"))
    for nn in gebiete():
        recs = lies(nn)
        zeilen = []
        for r in recs:
            nal = nalazi(r)
            if nal:
                zeilen.append("%s\t%s\n" % (r["sifra"], "; ".join(a + (" (" + b + ")" if b else "") for a, b in nal)))
                for a, _ in nal:
                    z[a] += 1
        open(os.path.join(QA, "popis_%s.tsv" % nn), "w", encoding="utf-8", newline="").write("sifra\tnalazi\n" + "".join(zeilen))
        ges += len(zeilen)
        print("%-5s %8d %8d" % (nn, len(recs), len(zeilen)))
    print("ukupno pitanja s nalazom:", ges)
    for k, v in z.most_common():
        print("   %-24s %d" % (k, v))


# ime popisa: zadano „popis“ (slaže ga naredba popis); ručno složeni popisi (npr. krug2) preko varijable okoline DUELL_POPIS
POPIS = os.environ.get("DUELL_POPIS", "popis")


def popis_zeilen(nn):
    p = os.path.join(QA, "%s_%s.tsv" % (POPIS, nn))
    if not os.path.exists(p):
        sys.exit("nema popisa %s za područje %s" % (POPIS, nn))
    return [l.split("\t") for l in open(p, encoding="utf-8").read().splitlines()[1:] if l.strip()]


def popis(nn):
    return [z[0] for z in popis_zeilen(nn)]


def cmd_show(nn, start=0, n=30):
    zeilen = popis_zeilen(nn)
    by = {r["sifra"]: r for r in lies(nn)}
    print("# podrucje %s: %d pitanja na popisu %s (prikaz %d..%d)" % (nn, len(zeilen), POPIS, start, min(start + n, len(zeilen)) - 1))
    for z in zeilen[start:start + n]:
        r = by.get(z[0])
        if r:
            nal = nalazi(r)
            if POPIS != "popis":  # ručno složen popis: zadatak stoji u popisu, alat ga sam ne prepoznaje
                nal = [("ZADATAK", z[1] if len(z) > 1 else "")] + nal
            zeig(r, nal or [("rijeseno", "")])


def cmd_export(nn, start, n, fn):
    by = {r["sifra"]: r for r in lies(nn)}
    recs = [by[s] for s in popis(nn)[start:start + n] if s in by]
    text = json.dumps(recs, ensure_ascii=False, indent=1) + "\n"
    open(fn, "w", encoding="utf-8", newline="").write(text)
    print("zapisano %d pitanja u %s" % (len(recs), fn))


def cmd_zeige(sifre):
    cache = {}
    for s in sifre:
        nn = s[3:5]
        if nn not in cache:
            cache[nn] = {r["sifra"]: r for r in lies(nn)} if os.path.exists(pfad(nn)) else {}
        r = cache[nn].get(s)
        if r:
            zeig(r, nalazi(r))
        else:
            print("\n%s: ne postoji" % s)


def cmd_fix(fn):
    neu = json.load(open(fn, encoding="utf-8"))
    if not isinstance(neu, list):
        sys.exit("datoteka mora biti JSON lista zapisa")
    nach = collections.defaultdict(list)
    for r in neu:
        s = r.get("sifra") if isinstance(r, dict) else None
        if not (isinstance(s, str) and re.match(r"^DE-\d\d-\d\d-\d\d-\d+$", s)):
            print("  ODBIJENO %s: neispravna šifra" % s)
            continue
        nach[s[3:5]].append(r)
    okn = 0
    jetzt = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
    for nn, liste in sorted(nach.items()):
        if not os.path.exists(pfad(nn)):
            for r in liste:
                print("  ODBIJENO %s: područje ne postoji" % r["sifra"])
            continue
        with Sperre(nn):
            okn += fix_gebiet(nn, liste, fn, jetzt)
    print("UPISANO %d/%d" % (okn, len(neu)))


def fix_gebiet(nn, liste, fn, jetzt):
    if True:
        recs = lies(nn)
        idx = {r["sifra"]: i for i, r in enumerate(recs)}
        log = []
        for r in liste:
            s = r["sifra"]
            if s not in idx:
                print("  ODBIJENO %s: šifra ne postoji" % s)
                continue
            alt = recs[idx[s]]
            fehler = form_fehler(r)
            if not fehler:
                if r["edition"] != alt["edition"]:
                    fehler.append("edition se ne mijenja")
                if r["richtig"] != alt["richtig"]:
                    fehler.append("točan odgovor (richtig) se ne mijenja")
            if not fehler:
                # blokira samo nalaz koji je NOV – nalaz koji je pitanje već imalo (npr. lažna uzbuna curenja) ne sprječava upis ostalog
                vorher = {a for a, _ in nalazi(alt)}
                fehler = [a + (" (" + b + ")" if b else "") for a, b in nalazi(r) if a not in vorher]
            if fehler:
                print("  ODBIJENO %s: %s" % (s, "; ".join(fehler)))
                continue
            rec = {k: r[k] for k in FELDER if k in r}
            if "wiki" not in rec and "wiki" in alt:
                rec["wiki"] = alt["wiki"]
            geaendert = [k for k in FELDER if rec.get(k) != alt.get(k)]
            if not geaendert:
                print("  BEZ IZMJENE %s" % s)
                continue
            recs[idx[s]] = rec
            log.append("%s\t%s\t%s\t%s\n" % (jetzt, s, ",".join(geaendert), os.path.basename(fn)))
        if log:
            bak = os.path.join(QA, "backup", os.path.basename(pfad(nn)))
            if not os.path.exists(bak):
                os.makedirs(os.path.dirname(bak), exist_ok=True)
                shutil.copy(pfad(nn), bak)
            schreib(nn, recs)
            open(os.path.join(QA, "dnevnik.tsv"), "a", encoding="utf-8", newline="").write("".join(log))
        return len(log)


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a:
        sys.exit(__doc__)
    if a[0] == "popis":
        cmd_popis()
    elif a[0] == "show":
        cmd_show(a[1], int(a[2]) if len(a) > 2 else 0, int(a[3]) if len(a) > 3 else 30)
    elif a[0] == "export":
        cmd_export(a[1], int(a[2]), int(a[3]), a[4])
    elif a[0] == "zeige":
        cmd_zeige(a[1:])
    elif a[0] == "fix":
        cmd_fix(a[1])
    else:
        sys.exit(__doc__)
