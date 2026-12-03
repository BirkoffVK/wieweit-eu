#!/usr/bin/env python3
"""Pitanja pregledana uz web (pruefung.web_1 = ispravljeno ili potvrdjeno) dobivaju claude_1 = ok.
Pitanja s web_1 = otvoreno ostaju kako jesu. gemini_1 / chatgpt_1 se ne diraju.
Bez argumenta samo broji; s --upis piše bazu (kopija prije: B_App/_tmp/duell_master_vorher_claude_ok/) i dnevnik."""
import sys, os, shutil, collections, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from master_tool import lies, schreib, gebiete, QA, BASE

UPIS = "--upis" in sys.argv
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

if UPIS:
    kopija =os.path.normpath(os.path.join(BASE, "..", "..", "_tmp", "duell_master_vorher_claude_ok"))
    if not os.path.exists(kopija):
        os.makedirs(kopija)
        for nn in gebiete():
            shutil.copy2(os.path.join(BASE, "duell_de_%s.json" % nn), kopija)

ukupno = collections.Counter()
log = []
for nn in gebiete():
    recs = lies(nn)
    n = 0
    for r in recs:
        pr = r.get("pruefung") or {}
        w = pr.get("web_1")
        ukupno["web_" + str(w)] += 1
        if w in ("ispravljeno", "potvrdjeno") and pr.get("claude_1") != "ok":
            ukupno["prije_" + str(pr.get("claude_1"))] += 1
            pr["claude_1"] = "ok"
            r["pruefung"] = pr
            n += 1
            log.append("%s\t%s\tclaude_1=ok\tweb_1=%s\n" % (datetime.datetime.now().isoformat(timespec="seconds"), r["sifra"], w))
    ukupno["promjena"] += n
    if UPIS and n:
        schreib(nn, recs)
    print(nn, n)
print(dict(ukupno))
if UPIS:
    open(os.path.join(QA, "dnevnik.tsv"), "a", encoding="utf-8", newline="").write("".join(log))
    print("UPISANO")
