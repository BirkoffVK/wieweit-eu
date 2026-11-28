import re, sys
p=sys.argv[1]; s=open(p,encoding="utf-8").read().replace("\r\n","\n")
old_start=s.index("def ocisti_json"); old_end=s.index("def provjeri_curenje")
new_ocisti='''def ocisti_json(raw_text: str):
    """Čita odgovor tolerantno (27. 11. 2026): markdown-ograde, više JSON blokova zalijepljenih zaredom, pojedinačni
    7-polja zapisi izvan niza, smeće između blokova. Vraća ravnu listu zapisa; prazna lista = ništa upotrebljivo
    (npr. zalijepljen chat-prompt umjesto odgovora)."""
    txt = raw_text.strip()
    if txt.startswith("```"):
        txt = re.sub(r"^```(?:json)?\\s*", "", txt)
        txt = re.sub(r"\\s*```$", "", txt)
    dec = json.JSONDecoder()
    zapisi = []
    pos = 0
    while True:
        i = txt.find("[", pos)
        if i < 0:
            break
        try:
            obj, end = dec.raw_decode(txt, i)
        except ValueError:
            pos = i + 1
            continue
        if isinstance(obj, list) and len(obj) == 7 and isinstance(obj[0], str) and isinstance(obj[5], list):
            zapisi.append(obj)
        elif isinstance(obj, list):
            zapisi.extend(x for x in obj if isinstance(x, list))
        pos = end
    return zapisi


def _norm(s: str) -> str:
    return re.sub(r"[^a-z0-9äöüß]+", "", str(s).lower())


def curenje_cijelo(begriff: str, frage: str) -> bool:
    """Cijeli pojam (bez zagrada) u pitanju – pravo curenje („Heimat von Borussia Dortmund“ → Dortmund)."""
    b = _norm(re.sub(r"\\(.*?\\)", "", begriff).split("/")[0])
    return len(b) >= 4 and b in _norm(frage)


'''
s=s[:old_start]+new_ocisti+s[old_end:]
def rep(a,b):
    global s
    pat=r"\n\s*".join(re.escape(l) for l in a.strip("\n").split("\n"))
    m=re.search(pat,s)
    assert m, a[:70]
    s=s[:m.start()]+b.strip("\n")+s[m.end():]
rep("""    ai_map = {str(r[0]).strip(): r for r in ai_rows}
    greske = []
    if len(ai_rows) != len(items):
        greske.append(f"Broj redaka ne odgovara: očekivano {len(items)}, dobiveno {len(ai_rows)}")""",
"""    greske = []
    if not ai_rows:
        greske.append("JSON odgovor ne sadrži nijedan zapis – vjerojatno je zalijepljen krivi tekst (chat-prompt?) → ponoviti u Hydrogenu")
    ai_map = {}
    dupl = 0
    for r in ai_rows:
        if not (isinstance(r, list) and len(r) == 7):
            greske.append(f"Neispravan zapis (nema 7 polja), preskočen: {str(r)[:80]}")
            continue
        k = str(r[0]).strip()
        if k in ai_map:
            dupl += 1   # isti odgovor zalijepljen više puta – prvi vrijedi
            continue
        ai_map[k] = r
    if dupl:
        greske.append(f"{dupl} ponovljenih šifri u odgovoru (višestruko zalijepljeno) – uzet prvi zapis")
    nepoznate = [k for k in ai_map if k not in {b for b, _, _ in items}]
    if nepoznate:
        greske.append(f"{len(nepoznate)} šifri iz odgovora nema u paketu (ignorirane): {', '.join(nepoznate[:5])}")
    if len(ai_map) != len(items):
        greske.append(f"Broj redaka ne odgovara: očekivano {len(items)}, dobiveno {len(ai_map)}")""")
rep("""        _, typ, diff, frage, c_expl, wrongs, wiki_slug = rec
        typ = str(typ).strip()
        diff = str(diff).strip()
        frage = str(frage).strip()
        c_expl = str(c_expl).strip()
        if len(wrongs) != 3:
            greske.append(f"Red {nr} ({b_code}): nema točno 3 kriva odgovora")
            continue""",
"""        _, typ, diff, frage, c_expl, wrongs, wiki_slug = rec
        typ = str(typ).strip()
        diff = str(diff).strip()
        frage = str(frage).strip()
        c_expl = str(c_expl).strip()
        status, hinweis = "ok", "geprüft: wissen"   # 27. 11.: sumnjivi redci idu u Excel sa status unsicher (uvoz ih ne pušta u igru)
        razlozi = []
        if not (isinstance(wrongs, list) and len(wrongs) == 3 and all(isinstance(w, (list, tuple)) and len(w) == 2 for w in wrongs)):
            greske.append(f"Red {nr} ({b_code}): nema točno 3 kriva odgovora s objašnjenjem – preskočen")
            continue
        if typ not in ("dazu", "nicht_dazu"):
            razlozi.append(f"typ „{typ}“ nepoznat"); typ = "dazu"
        if diff not in ("leicht", "mittel", "schwer"):
            razlozi.append(f"schwierigkeit „{diff}“ nepoznata"); diff = "mittel"
        if any(_norm(w[0]) == _norm(begriff) for w in wrongs):
            razlozi.append("točan odgovor i među krivima")
        if curenje_cijelo(begriff, frage):
            razlozi.append("pojam je u pitanju (curenje)")
        if not c_expl or any(not str(w[1]).strip() for w in wrongs):
            razlozi.append("prazno objašnjenje")
        if typ == "nicht_dazu" and not any(w in frage for w in ("NICHT", "KEIN", "KEINE")):
            razlozi.append("nicht_dazu bez velikog NICHT/KEIN")
        if not (40 <= len(frage) <= 160):
            razlozi.append(f"duljina pitanja {len(frage)}")""")
rep("""        if len(set(tekstovi)) != 4:
            greske.append(f"Red {nr} ({b_code} - {begriff}): duplikat među opcijama {tekstovi}")
        if any(not e for e in objasnjenja):
            greske.append(f"Red {nr} ({b_code}): prazno objašnjenje")
        if not frage:
            greske.append(f"Red {nr} ({b_code}): prazno pitanje")
        if frage in vidjena_pitanja:
            greske.append(f"Red {nr} ({b_code}): duplicirano pitanje -> {frage}")
        vidjena_pitanja.add(frage)
        if typ == "nicht_dazu" and not any(w in frage for w in ("NICHT", "KEIN", "KEINE")):
            greske.append(f"Red {nr} ({b_code}): nicht_dazu nema veliko NICHT/KEIN/KEINE -> {frage}")
        if provjeri_curenje(begriff, frage):
            greske.append(f"Red {nr} ({b_code} - {begriff}): MOGUĆE CURENJE pojma -> {frage}")""",
"""        if len({_norm(x) for x in tekstovi}) != 4:
            razlozi.append("duplikat među opcijama")
        if not frage:
            greske.append(f"Red {nr} ({b_code}): prazno pitanje – preskočen")
            continue
        if frage in vidjena_pitanja:
            razlozi.append("isto pitanje već postoji u paketu")
        vidjena_pitanja.add(frage)
        if razlozi:
            status, hinweis = "unsicher", "; ".join(razlozi)
            greske.append(f"Red {nr} ({b_code} - {begriff}): UNSICHER – {hinweis}")
        elif provjeri_curenje(begriff, frage):
            greske.append(f"Red {nr} ({b_code} - {begriff}): moguće curenje dijela pojma (ostaje ok) -> {frage}")""")
rep("""            "status": "ok",
            "hinweis": "geprüft: wissen",""","""            "status": status,
            "hinweis": hinweis,""")
rep("""            "ok": len(df_fragen),
            "unsicher": 0,""","""            "ok": int((df_fragen["status"] == "ok").sum()) if not df_fragen.empty else 0,
            "unsicher": int((df_fragen["status"] == "unsicher").sum()) if not df_fragen.empty else 0,""")
rep("""    odgovori = sorted(glob.glob(os.path.join(ODGOVORI_DIR, "**", "odgovor_*.json"), recursive=True))""",
"""    # i .md / .txt – odgovor zalijepljen pod krivim nastavkom se svejedno čita
    odgovori = sorted(f for f in glob.glob(os.path.join(ODGOVORI_DIR, "**", "odgovor_*.*"), recursive=True)
                      if f.lower().endswith((".json", ".md", ".txt")))""")
rep("""        paket_fname = os.path.basename(o_path).replace("odgovor_", "paket_", 1)""",
"""        paket_fname = re.sub(r"\\.(md|txt)$", ".json", os.path.basename(o_path).replace("odgovor_", "paket_", 1))""")
rep("""    df_fragen = pd.DataFrame(final_rows)""","""    df_fragen = pd.DataFrame(final_rows)
    if df_fragen.empty:
        print(f"  → ništa za spremiti ({meta['target_excel']})")
        return""")
open(p,"w",encoding="utf-8",newline="\r\n").write(s); print("patched")
