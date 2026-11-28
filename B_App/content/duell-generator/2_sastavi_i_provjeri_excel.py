import os
import re
import json
import glob
import urllib.parse
import pandas as pd
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PAKETI_DIR = os.path.join(BASE_DIR, "ulazni_paketi")
ODGOVORI_DIR = os.path.join(BASE_DIR, "odgovori_hydrogen")
GOTOVI_DIR = os.path.join(BASE_DIR, "gotovi_excel")

os.makedirs(ODGOVORI_DIR, exist_ok=True)
os.makedirs(GOTOVI_DIR, exist_ok=True)


def ocisti_json(raw_text: str):
    """Čita odgovor tolerantno (27. 11. 2026): markdown-ograde, više JSON blokova zalijepljenih zaredom, pojedinačni
    7-polja zapisi izvan niza, smeće između blokova. Vraća ravnu listu zapisa; prazna lista = ništa upotrebljivo
    (npr. zalijepljen chat-prompt umjesto odgovora)."""
    txt = raw_text.strip()
    if txt.startswith("```"):
        txt = re.sub(r"^```(?:json)?\s*", "", txt)
        txt = re.sub(r"\s*```$", "", txt)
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
    b = _norm(re.sub(r"\(.*?\)", "", begriff).split("/")[0])
    return len(b) >= 4 and b in _norm(frage)


def provjeri_curenje(begriff: str, frage: str) -> bool:
    b_clean = re.sub(r"\(.*?\)", "", begriff).split("/")[0].strip()
    stop_rijeci = {
        "stadt", "bad", "sankt", "am", "an", "der", "die", "das", "im", "in",
        "ob", "unter", "vor", "bei", "auf", "dem", "eigen", "höhe", "horn",
        "burg", "berg", "feld", "bach", "thal", "tal", "see", "wald", "stein",
        "heim", "hausen", "dorf", "kirchen", "brück", "furt", "haven", "neustadt",
        "großer", "kleiner", "hoher", "alter", "neuer", "deutscher", "deutsche"
    }
    dijelovi = [p.strip() for p in re.split(r"[\s\-]+", b_clean) if len(p.strip()) >= 4]
    f_low = frage.lower()
    for d in dijelovi:
        if d.lower() not in stop_rijeci and d.lower() in f_low:
            return True
    return False


def obradi_par(paket_path: str, odgovor_path: str):
    with open(paket_path, "r", encoding="utf-8") as f:
        paket_data = json.load(f)
    with open(odgovor_path, "r", encoding="utf-8") as f:
        ai_rows = ocisti_json(f.read())

    meta = paket_data["meta"]
    items = paket_data["items"]
    greske = []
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
        greske.append(f"Broj redaka ne odgovara: očekivano {len(items)}, dobiveno {len(ai_map)}")

    final_rows = []
    vidjena_pitanja = set()

    for idx, (b_code, k_code, begriff) in enumerate(items):
        nr = meta["start_nr"] + idx
        if b_code not in ai_map:
            greske.append(f"Red {nr} ({b_code} - {begriff}): NEDOSTAJE u JSON odgovoru")
            continue

        rec = ai_map[b_code]
        _, typ, diff, frage, c_expl, wrongs, wiki_slug = rec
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
            razlozi.append(f"duljina pitanja {len(frage)}")

        pos = idx % 4
        opcije = []
        w_iter = iter(wrongs)
        for slot in range(4):
            if slot == pos:
                opcije.append((begriff, 1, c_expl))
            else:
                w_txt, w_expl = next(w_iter)
                opcije.append((str(w_txt).strip(), 0, str(w_expl).strip()))

        tekstovi = [o[0] for o in opcije]
        objasnjenja = [o[2] for o in opcije]

        if len({_norm(x) for x in tekstovi}) != 4:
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
            greske.append(f"Red {nr} ({b_code} - {begriff}): moguće curenje dijela pojma (ostaje ok) -> {frage}")

        wiki_url = "https://" + "de.wikipedia.org/wiki/" + urllib.parse.quote(str(wiki_slug).strip(), safe="()_-/")

        final_rows.append({
            "liga": meta["liga"],
            "paket": meta["paket"],
            "nr": nr,
            "katalog_code": k_code,
            "gruppe": meta["gruppe"],
            "begriff_code": b_code,
            "begriff": begriff,
            "typ": typ,
            "frage": frage,
            "schwierigkeit": diff,
            "a1_text": opcije[0][0], "a1_richtig": opcije[0][1], "a1_erklaerung": opcije[0][2],
            "a2_text": opcije[1][0], "a2_richtig": opcije[1][1], "a2_erklaerung": opcije[1][2],
            "a3_text": opcije[2][0], "a3_richtig": opcije[2][1], "a3_erklaerung": opcije[2][2],
            "a4_text": opcije[3][0], "a4_richtig": opcije[3][1], "a4_erklaerung": opcije[3][2],
            "quelle": wiki_url,
            "status": status,
            "hinweis": hinweis,
        })

    print(f"\n=== Provjera za {meta['target_excel']} ===")
    if greske:
        print(f"Pronađeno {len(greske)} upozorenja/grešaka:")
        for g in greske:
            print("  -", g)
    else:
        print("0 tehničkih grešaka! Sve provjere prošle.")

    df_fragen = pd.DataFrame(final_rows)
    if df_fragen.empty:
        print(f"  → ništa za spremiti ({meta['target_excel']})")
        return
    n_aktiv = len(items)
    n_isklj = meta.get("excluded_rows", 0)
    n_dazu = int((df_fragen["typ"] == "dazu").sum()) if not df_fragen.empty else 0
    n_nicht = int((df_fragen["typ"] == "nicht_dazu").sum()) if not df_fragen.empty else 0

    df_protokoll = pd.DataFrame([
        {
            "Untergruppe / Datei": f"{meta['gruppe']} ({meta['target_excel']})",
            "Eingabezeilen": n_aktiv + n_isklj,
            "Aktive Zeilen": n_aktiv,
            "Ausgeschlossene Zeilen": n_isklj,
            "Bearbeitete Zeilen": len(df_fragen),
            "Offen": n_aktiv - len(df_fragen),
            "ok": int((df_fragen["status"] == "ok").sum()) if not df_fragen.empty else 0,
            "unsicher": int((df_fragen["status"] == "unsicher").sum()) if not df_fragen.empty else 0,
            "uebersprungen": 0,
            "geprüft: web": 0,
            "geprüft: wissen": len(df_fragen),
            "ungeprüft": 0,
            "Anzahl dazu": n_dazu,
            "Anzahl nicht_dazu": n_nicht,
            "Korrigierte tech. Fehler": 0,
        }
    ])

    grupa_dir = meta.get("grupa_dir", meta["gruppe"].split(".")[0].zfill(2))
    out_folder = os.path.join(GOTOVI_DIR, grupa_dir)
    os.makedirs(out_folder, exist_ok=True)
    out_excel = os.path.join(out_folder, meta["target_excel"])

    with pd.ExcelWriter(out_excel, engine="openpyxl") as writer:
        df_fragen.to_excel(writer, sheet_name="Fragen", index=False)
        df_protokoll.to_excel(writer, sheet_name="Protokoll", index=False)

    wb = openpyxl.load_workbook(out_excel)
    fill = PatternFill(start_color="1F4E78", end_color="1F4E78", fill_type="solid")
    font = Font(bold=True, color="FFFFFF")
    for ws in wb.worksheets:
        ws.freeze_panes = "A2"
        ws.auto_filter.ref = ws.dimensions
        for cell in ws[1]:
            cell.fill = fill
            cell.font = font
            cell.alignment = Alignment(horizontal="center", vertical="center")
    wb.save(out_excel)
    print(f"Spremljeno: {out_excel} ({len(df_fragen)} redaka)")


def main():
    # i .md / .txt – odgovor zalijepljen pod krivim nastavkom se svejedno čita
    odgovori = sorted(f for f in glob.glob(os.path.join(ODGOVORI_DIR, "**", "odgovor_*.*"), recursive=True)
                      if f.lower().endswith((".json", ".md", ".txt")))
    if not odgovori:
        print(f"Nema JSON odgovora u '{ODGOVORI_DIR}/'.")
        return

    for o_path in odgovori:
        rel_dir = os.path.relpath(os.path.dirname(o_path), ODGOVORI_DIR)
        paket_fname = re.sub(r"\.(md|txt)$", ".json", os.path.basename(o_path).replace("odgovor_", "paket_", 1))
        p_path = os.path.join(PAKETI_DIR, rel_dir, paket_fname)
        if not os.path.exists(p_path):   # 27. 11.: paketi smiju ostati u podmapi done/
            p_path = os.path.join(PAKETI_DIR, rel_dir, "done", paket_fname)
        if os.path.exists(p_path):
            obradi_par(p_path, o_path)
        else:
            print(f"Nedostaje ulazni paket: {p_path}")


if __name__ == "__main__":
    main()