#!/usr/bin/env python3
"""Provjera i ispravak primjedbi prvog prolaza (stavke iz _qa/web/stavke_NN.json, slaže ih web_stavke.py).
  python web_tool.py show   <NN> <web|jezik> <start> <n>               -> ispis stavki
  python web_tool.py export <NN> <web|jezik> <start> <n> <datoteka.json> -> iste stavke kao predložak za upis
  python web_tool.py upis   <datoteka.json>                              -> upis ishoda i ispravaka
  python web_tool.py stanje                                              -> koliko je stavki riješeno po području

Popis „jezik“ = stavke čije su sve primjedbe jezične (bez weba); popis „web“ = sve ostale (činjenice – provjera na webu).
Ishod stavke: "ispravljeno" (tekst promijenjen), "potvrdjeno" (provjera pokazala da je u bazi točno – bez izmjene),
              "otvoreno" (nije se moglo provjeriti ili je sporan sam točan odgovor – ostaje za urednika).
Stavka vrste "objasnjenje": novi tekst ("neu") zamjenjuje stari u SVIM pitanjima područja u kojima stoji.
Stavka vrste "pitanje": mijenja se "zapis" (ne "zapis_alt"); zaključano: sifra, edition, richtig, schwierigkeit, wiki.
U pitanje se upisuje pruefung.web_1 = ishod; kad se sadržaj promijeni, oznake modela (claude_1 …) se brišu."""
import sys, os, json, datetime, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import master_tool as m

QA, BASE = m.QA, m.BASE
WEB = os.path.join(QA, "web")
RANG = {None: 0, "potvrdjeno": 1, "ispravljeno": 2, "otvoreno": 3}
ISHODI = ("ispravljeno", "potvrdjeno", "otvoreno")


def stavke(nn):
    return json.load(open(os.path.join(WEB, "stavke_%s.json" % nn), encoding="utf-8"))


def nur_jezik(s):
    return all(x["sporno"] == "jezik" for x in (s.get("primjedbe") or [s]))


def liste(nn, welche):
    return [s for s in stavke(nn) if nur_jezik(s) == (welche == "jezik")]


def erledigt(nn):
    p = os.path.join(WEB, "ishod_%s.tsv" % nn)
    if not os.path.exists(p):
        return {}
    return {l.split("\t")[0]: l.split("\t")[1] for l in open(p, encoding="utf-8").read().splitlines()[1:] if l.strip()}


def ohne_pruefung(r):
    return {k: v for k, v in r.items() if k != "pruefung"}


def cmd_show(nn, welche, start, n):
    L = liste(nn, welche)
    by = {r["sifra"]: r for r in m.lies(nn)}
    fertig = erledigt(nn)
    print("# podrucje %s, popis %s: %d stavki (prikaz %d..%d)" % (nn, welche, len(L), start, min(start + n, len(L)) - 1))
    for s in L[start:start + n]:
        print("\n===== %s  %s / %s%s" % (s["id"], s["vrsta"], s["oznaka"], "   [VEĆ UPISANO: %s]" % fertig[s["id"]] if s["id"] in fertig else ""))
        if s["vrsta"] == "objasnjenje":
            st = s["stellen"][0]
            print("  OPCIJA: %s (%s)   – tekst stoji u %d pitanja" % (st["antwort"], "točan odgovor" if st["feld"] == "richtig" else "netočan odgovor", s["n_pitanja"]))
            print("  TEKST: " + s["text"])
            gesehen = []
            for x in s["primjedbe"]:
                if x["napomena"] not in gesehen and len(gesehen) < 3:
                    gesehen.append(x["napomena"])
                    print("  PRIMJEDBA (%s, %s): %s" % (x["oznaka"], x["sporno"], x["napomena"]))
            r = by.get(s["primjedbe"][0]["sifra"])
            if r:
                print("  PRIMJER PITANJA:", end="")
                m.zeig(r)
        else:
            print("  PRIMJEDBA (%s, %s): %s" % (s["oznaka"], s["sporno"], s["napomena"]))
            r = by.get(s["sifra"])
            if r:
                m.zeig(r)


def cmd_export(nn, welche, start, n, fn):
    L = liste(nn, welche)[start:start + n]
    by = {r["sifra"]: r for r in m.lies(nn)}
    out = []
    for s in L:
        if s["vrsta"] == "objasnjenje":
            st = s["stellen"][0]
            out.append({"id": s["id"], "vrsta": "objasnjenje", "opcija": st["antwort"], "alt": s["text"],
                        "ishod": "", "neu": "", "izvor": "", "napomena": ""})
        else:
            z = ohne_pruefung(by[s["sifra"]])
            out.append({"id": s["id"], "vrsta": "pitanje", "sifra": s["sifra"], "primjedba": s["napomena"],
                        "ishod": "", "izvor": "", "napomena": "", "zapis": z, "zapis_alt": json.loads(json.dumps(z))})
    open(fn, "w", encoding="utf-8", newline="").write(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
    print("zapisano %d stavki u %s" % (len(out), fn))


def markiere(r, ishod, geaendert):
    pr = dict(r.get("pruefung") or {k: None for k in m.PRUEF_KEYS})
    if geaendert:
        for k in m.PRUEF_KEYS:
            pr[k] = None
    if RANG[ishod] >= RANG.get(pr.get("web_1"), 0):
        pr["web_1"] = ishod
    r["pruefung"] = pr


def upis_gebiet(nn, eintraege, fn, jetzt):
    S = {s["id"]: s for s in stavke(nn)}
    recs = m.lies(nn)
    idx = {r["sifra"]: i for i, r in enumerate(recs)}
    zeilen, log, ok = [], [], 0
    for e in eintraege:
        sid = e.get("id")
        s = S.get(sid)
        ishod = (e.get("ishod") or "").strip()
        izvor = (e.get("izvor") or "").strip().replace("\t", " ").replace("\n", " ")
        nap = (e.get("napomena") or "").strip().replace("\t", " ").replace("\n", " ")
        if not s:
            print("  ODBIJENO %s: nepoznata stavka" % sid); continue
        if ishod not in ISHODI:
            print("  ODBIJENO %s: ishod mora biti ispravljeno / potvrdjeno / otvoreno" % sid); continue
        if ishod != "otvoreno" and not izvor:
            print("  ODBIJENO %s: nedostaje izvor (URL; za jezične i logičke stavke riječ „jezik“ ili „logika“)" % sid); continue
        if ishod == "otvoreno" and len(nap) < 10:
            print("  ODBIJENO %s: uz „otvoreno“ treba napomena zašto" % sid); continue
        alt_text = neu_text = ""
        betroffen = []
        if s["vrsta"] == "objasnjenje":
            alt_text = s["text"]
            if ishod == "ispravljeno":
                neu_text = (e.get("neu") or "").strip()
                if len(neu_text) < 30 or neu_text == alt_text or "\n" in neu_text:
                    print("  ODBIJENO %s: „neu“ mora biti nova rečenica od najmanje 30 znakova, u jednom retku" % sid); continue
                treffer, uebersprungen = [], []
                for r in recs:
                    stellen = ([r] if r["erklaerung"] == alt_text else []) + [w for w in r["falsch"] if w["erklaerung"] == alt_text]
                    if not stellen:
                        continue
                    alle = [r["erklaerung"]] + [w["erklaerung"] for w in r["falsch"]]
                    nachher = [neu_text if x == alt_text else x for x in alle]
                    if len(set(nachher)) != 4:
                        uebersprungen.append(r["sifra"]); continue
                    for o in stellen:
                        o["erklaerung"] = neu_text
                    treffer.append(r)
                if not treffer:
                    print("  ODBIJENO %s: stari tekst više ne stoji ni u jednom pitanju%s" % (sid, " (preskočeno zbog istih objašnjenja: %s)" % ", ".join(uebersprungen) if uebersprungen else "")); continue
                if uebersprungen:
                    print("  NAPOMENA %s: preskočeno (novi tekst jednak drugom objašnjenju u pitanju): %s" % (sid, ", ".join(uebersprungen)))
                for r in treffer:
                    markiere(r, ishod, True)
                    log.append("%s\t%s\t%s\t%s\n" % (jetzt, r["sifra"], "objasnjenje", "web:" + sid))
                betroffen = [r["sifra"] for r in treffer]
            else:
                for x in s["primjedbe"]:
                    if x["sifra"] in idx:
                        markiere(recs[idx[x["sifra"]]], ishod, False)
                        betroffen.append(x["sifra"])
        else:
            sifra = s["sifra"]
            cur = recs[idx[sifra]]
            if ishod == "ispravljeno":
                z, za = e.get("zapis"), e.get("zapis_alt")
                if not (isinstance(z, dict) and isinstance(za, dict)):
                    print("  ODBIJENO %s: nedostaje zapis / zapis_alt" % sid); continue
                if any(z.get(k) != za.get(k) for k in ("sifra", "edition", "richtig", "schwierigkeit", "wiki")):
                    print("  ODBIJENO %s: zaključana polja (sifra, edition, richtig, schwierigkeit, wiki) se ne mijenjaju" % sid); continue
                neu = json.loads(json.dumps(ohne_pruefung(cur)))
                diff = []
                for k in ("typ", "frage", "erklaerung"):
                    if z.get(k) != za.get(k):
                        neu[k] = z.get(k); diff.append(k)
                fz, fa = z.get("falsch") or [], za.get("falsch") or []
                if len(fz) != 3 or len(fa) != 3:
                    print("  ODBIJENO %s: falsch mora imati 3 opcije" % sid); continue
                for i in range(3):
                    if fz[i] != fa[i]:
                        neu["falsch"][i] = fz[i]; diff.append("falsch%d" % (i + 1))
                if not diff:
                    print("  ODBIJENO %s: ishod „ispravljeno“, a zapis nije promijenjen" % sid); continue
                fehler = m.form_fehler(neu)
                if not fehler:
                    vorher = {a for a, _ in m.nalazi(cur)}
                    fehler = [a + (" (" + b + ")" if b else "") for a, b in m.nalazi(neu) if a not in vorher]
                if fehler:
                    print("  ODBIJENO %s (%s): %s" % (sid, sifra, "; ".join(fehler))); continue
                neu["pruefung"] = cur.get("pruefung")
                recs[idx[sifra]] = neu
                markiere(neu, ishod, True)
                log.append("%s\t%s\t%s\t%s\n" % (jetzt, sifra, ",".join(diff), "web:" + sid))
                alt_text, neu_text = "", ",".join(diff)
            else:
                markiere(cur, ishod, False)
            betroffen = [sifra]
        zeilen.append("%s\t%s\t%d\t%s\t%s\t%s\t%s\t%s\n" % (sid, ishod, len(betroffen), betroffen[0] if betroffen else "", izvor, nap, alt_text, neu_text))
        ok += 1
    if zeilen:
        m.schreib(nn, recs)
        p = os.path.join(WEB, "ishod_%s.tsv" % nn)
        neu_datei = not os.path.exists(p)
        with open(p, "a", encoding="utf-8", newline="") as f:
            if neu_datei:
                f.write("id\tishod\tpitanja\tprva_sifra\tizvor\tnapomena\tstari_tekst\tnovi_tekst\n")
            f.write("".join(zeilen))
        if log:
            open(os.path.join(QA, "dnevnik.tsv"), "a", encoding="utf-8", newline="").write("".join(log))
    return ok


def cmd_upis(fn):
    ein = json.load(open(fn, encoding="utf-8"))
    nach = collections.defaultdict(list)
    for e in ein:
        if isinstance(e, dict) and isinstance(e.get("id"), str) and len(e["id"]) > 3:
            nach[e["id"][:2]].append(e)
    jetzt = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
    ok = 0
    for nn, liste_e in sorted(nach.items()):
        with m.Sperre(nn):
            ok += upis_gebiet(nn, liste_e, fn, jetzt)
    print("UPISANO %d/%d" % (ok, len(ein)))


def cmd_stanje():
    ges = collections.Counter()
    print("%-5s %7s %7s | %11s %10s %8s | %9s" % ("podr.", "stavki", "upisano", "ispravljeno", "potvrdjeno", "otvoreno", "preostalo"))
    for nn in m.gebiete():
        S = stavke(nn)
        f = erledigt(nn)
        c = collections.Counter(f.get(s["id"]) for s in S)
        rest = c[None]
        print("%-5s %7d %7d | %11d %10d %8d | %9d" % (nn, len(S), len(S) - rest, c["ispravljeno"], c["potvrdjeno"], c["otvoreno"], rest))
        ges["s"] += len(S); ges["i"] += c["ispravljeno"]; ges["p"] += c["potvrdjeno"]; ges["o"] += c["otvoreno"]; ges["r"] += rest
    print("%-5s %7d %7d | %11d %10d %8d | %9d" % ("sve", ges["s"], ges["s"] - ges["r"], ges["i"], ges["p"], ges["o"], ges["r"]))


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a:
        sys.exit(__doc__)
    if a[0] == "show":
        cmd_show(a[1], a[2], int(a[3]), int(a[4]))
    elif a[0] == "export":
        cmd_export(a[1], a[2], int(a[3]), int(a[4]), a[5])
    elif a[0] == "upis":
        cmd_upis(a[1])
    elif a[0] == "stanje":
        cmd_stanje()
    else:
        sys.exit(__doc__)
