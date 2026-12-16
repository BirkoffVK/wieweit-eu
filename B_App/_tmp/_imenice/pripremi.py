# Promptovi za slike imenica (Lernen) – Fooocus. Kresimir 15. 12. 2026.
#   py -X utf8 pripremi.py
# Ulaz:  izvor/lern_woerter_de_en.json (izvoz iz baze, samo čitanje: lern_woerter de + en)
# Izlaz: wildcards/lernen_NNN.txt  – paketi za Fooocus (jedan redak = jedan cijeli prompt), u Fooocus/wildcards/
#        popis.tsv                 – paket, red, šifre, de, en, razina, sumnja na apstraktno, prompt
#        prompt_kodovi.json        – prompt → šifre (za preimenuj.py)
# Ista engleska riječ za više šifri (sinonimi) = jedan prompt, jedna slika, kopija za svaku šifru.
import json, re, collections
from pathlib import Path

D = Path(__file__).resolve().parent
PAKET = 32  # Fooocus „Image Number“ najviše 32 (config.txt default_max_image_number za više)
PREDLOZAK = "{en}, simple flat illustration, single subject, centered, isolated on plain white background, clean, friendly, no text"
# njemački nastavci koji često znače apstraktnu imenicu – samo redoslijed (idu na kraj), ništa se ne izbacuje
APSTRAKTNO = re.compile(r"(heit|keit|ung|schaft|ion|tät|ismus|nis|tum|ität)$", re.I)
RAZINE = {"A1": 0, "A2": 1, "B1": 2, "B2": 3}

raw = (D / "izvor" / "lern_woerter_de_en.json").read_text(encoding="utf-8")
rows = json.loads(raw[raw.index("{"):])["rows"]
imenice = [r for r in rows if r["oblik"] in ("der", "die", "das", "pl") and r["aktiv"] is not False]

# Ista engleska riječ za različita značenja (kolizije.txt, Claudeov pregled 15. 12.): ključ „anzeige|en“ → engleski motiv za sliku.
# Sinonimi (Auto / Wagen, Angst / Furcht) ostaju zajedno – jedna slika za obje šifre.
MOTIV = {
    "der Leiter|head": "team leader", "der Bauch|stomach": "belly", "die Ruhe|peace": "silence, calm lake",
    "die Höhe|height": "altitude, mountain height", "das Date|date": "romantic date", "das Datum|date": "calendar date",
    "die Handfläche|palm": "palm of the hand", "die Palme|palm": "palm tree", "der Absatz|heel": "shoe heel",
    "die Ferse|heel": "heel of the foot", "das Gehör|hearing": "ear, sense of hearing", "die Verhandlung|hearing": "court hearing",
    "die Erkältung|cold": "person with a cold, sneezing", "die Kälte|cold": "freezing cold weather",
    "die Ernährung|diet": "nutrition, healthy food", "das Testament|will": "last will document", "der Wille|will": "willpower",
    "die Figur|character": "cartoon character", "die Figur|figure": "human figure", "die Figur|shape": "body shape",
    "die Bekanntschaft|acquaintance": "two people meeting", "die Bekannte|acquaintance": "female acquaintance",
    "der Fan|fan": "sports fan cheering", "der Ventilator|fan": "electric fan", "der Star|star": "celebrity star",
    "der Stern|star": "star in the night sky", "der Speicher|memory": "computer memory chip",
    "das Gedächtnis|memory": "brain, memory", "die Erinnerung|memory": "old photo album, memories",
    "der Boden|bottom": "floor", "der Po|bottom": "cartoon buttocks", "die Bewegung|exercise": "person moving, exercise",
    "die Übung|exercise": "exercise worksheet", "die Pflegerin|carer": "female carer", "die Cousine|cousin": "female cousin",
    "der Platz|room": "town square", "die Mauer|wall": "stone wall", "die Wand|wall": "interior wall",
    "die Tabelle|table": "data table, spreadsheet", "die Kiste|box": "wooden crate", "die Schachtel|box": "small cardboard box",
    "die Tüte|bag": "plastic shopping bag", "die Tasche|bag": "handbag", "der Buchstabe|letter": "letter of the alphabet",
    "die Gegenwart|present": "present time, clock now", "die Torte|cake": "layered cream cake",
    "das Fernsehen|television": "family watching television", "der Fernseher|television": "television set",
    "das Lokal|café": "small restaurant", "die Burg|castle": "medieval fortress", "das Schloss|castle": "palace",
    "die Eintrittskarte|ticket": "admission ticket", "die Fahrkarte|ticket": "train ticket",
    "die Werkstatt|garage": "car repair workshop", "der Schauer|shower": "rain shower", "das Bad|bath": "bathroom",
    "die Badewanne|bath": "bathtub", "der Terminkalender|diary": "appointment planner",
    "die Sahne|cream": "whipped cream", "die Creme|cream": "jar of skin cream", "die Kappe|cap": "baseball cap",
    "die Mütze|cap": "knitted hat", "das Tuch|scarf": "cloth", "der Kofferraum|boot": "car boot, trunk",
    "der Stiefel|boot": "boot, footwear", "die Wäscherei|laundry": "laundromat", "der Knopf|button": "clothing button",
    "die Taste|button": "keyboard key", "das Mus|jam": "fruit puree", "der Pokal|cup": "trophy cup",
    "die Tasse|cup": "cup of coffee", "das Menü|menu": "set meal", "die Speisekarte|menu": "restaurant menu",
    "die Bestellung|order": "waiter taking an order", "die Ordnung|order": "tidy room, order",
    "die Reihenfolge|order": "numbered sequence", "das Trinkgeld|tip": "tip money on a table",
    "der Tipp|tip": "helpful tip, lightbulb", "die Spitze|tip": "pointed tip", "der Gang|course": "course of a meal",
    "der Kurs|course": "class course", "der Stempel|stamp": "rubber stamp", "die Briefmarke|stamp": "postage stamp",
    "die Marke|stamp": "postage stamp", "das Blatt|sheet": "sheet of paper", "das Laken|sheet": "bed sheet",
    "die Diele|hall": "entrance hall", "die Halle|hall": "large hall", "der Schalter|counter": "service counter",
    "die Theke|counter": "bar counter", "das Spiel|match": "football match", "das Streichholz|match": "matchstick",
    "das Lamm|lamb": "lamb, animal", "das Lammfleisch|lamb": "lamb meat", "der Truthahn|turkey": "turkey, bird",
    "das Putenfleisch|turkey": "turkey meat", "das Stroh|straw": "straw bale", "der Strohhalm|straw": "drinking straw",
    "der Felsen|rock": "rock boulder", "der Rock|rock": "skirt", "die Großstadt|city": "big city skyline",
    "die Stadt|city": "town", "der Beitrag|post": "article, blog post", "die Post|post": "post office, mail",
    "das Amt|office": "government office building", "das Büro|office": "office", "die Ausfahrt|exit": "motorway exit",
    "der Ausgang|exit": "exit door with sign", "das Zeichen|sign": "symbol", "das Schild|sign": "signboard",
    "die Rückgabe|return": "returning an item at a counter", "die Rückkehr|return": "homecoming",
    "die Ansicht|view": "view of a building", "die Aussicht|view": "scenic view", "das Fachgebiet|field": "field of expertise",
    "das Feld|field": "farm field", "das Feuer|fire": "campfire", "der Brand|fire": "house on fire",
    "das Mal|time": "tally marks, one time", "die Uhrzeit|time": "clock showing the time", "die Zeit|time": "hourglass, time",
    "der Abschluss|degree": "graduation diploma", "der Grad|degree": "thermometer, degree", "die Quelle|spring": "water spring",
    "das Werk|plant": "factory", "die Pflanze|plant": "plant", "das Werk|work": "work of art", "die Arbeit|work": "work",
    "das Gericht|court": "court of law", "der Hof|court": "courtyard", "die Fläche|area": "surface area",
    "der Schulhof|playground": "school yard", "das Gleis|track": "railway track", "die Bahn|track": "railway",
    "der Abflug|departure": "plane departure", "die Abfahrt|departure": "train departure",
    "die Abreise|departure": "traveller leaving with suitcase", "das Weltall|space": "outer space", "der Raum|space": "empty space",
    "der Ast|branch": "tree branch", "die Filiale|branch": "bank branch office", "der Anschluss|connection": "train connection",
    "der Zusammenhang|connection": "linked puzzle pieces", "die Saison|season": "tourist season, beach",
    "die Jahreszeit|season": "four seasons", "das Grundstück|plot": "plot of land", "die Handlung|plot": "story plot, book",
    "der Stundenplan|timetable": "school timetable", "der Fahrplan|timetable": "train timetable",
    "der Automat|machine": "vending machine", "der Regisseur|director": "film director", "der Direktor|director": "school director",
    "der Gottesdienst|service": "church service", "die Schicht|class": "social class", "der Antrag|application": "application form",
    "die Anwendung|application": "software app on a phone", "die Bewerbung|application": "job application",
    "der Ausverkauf|sale": "clearance sale", "der Betrag|amount": "amount of money", "die Menge|amount": "pile, amount",
    "die Anzeige|report": "police report", "der Bericht|report": "report document", "die Reportage|report": "news reporter",
    "die Zinsen|interest": "bank interest, coins growing", "das Interesse|interest": "curiosity, interest",
    "das Pfand|deposit": "bottle deposit", "die Einzahlung|deposit": "bank deposit", "die Akte|file": "paper file folder",
    "die Datei|file": "computer file icon", "das Wechselgeld|change": "change money, coins", "der Wechsel|change": "currency exchange",
    "die Veränderung|change": "change, transformation", "das Gesetz|law": "law book", "die Partei|party": "political party",
    "die Party|party": "party celebration", "der Auftritt|performance": "stage performance", "die Leistung|performance": "achievement",
    "die Vorstellung|performance": "theatre show", "die Vorstellung|idea": "imagination", "die Idee|idea": "idea, lightbulb",
    "der Gewinn|prize": "prize winnings", "der Preis|prize": "prize trophy", "das Tor|goal": "football goal",
    "das Ziel|goal": "target, goal", "der Treffer|goal": "goal scored", "die Anzahl|number": "quantity",
    "die Nummer|number": "number on a sign", "die Zahl|number": "number digits", "die Form|shape": "geometric shape",
    "der Schritt|step": "footstep", "die Stufe|step": "stair step", "die Rede|speech": "speech at a podium",
    "die Sprache|speech": "language", "die Mitarbeiterin|employee": "female employee",
}
ROD = str.maketrans("äöüÄÖÜ", "aouAOU")
muski = {(r["lema"].translate(ROD), (r["en"] or "").strip().lower()) for r in imenice if r["oblik"] == "der"}


def motiv(r):
    en = (r["en"] or "").strip()
    m = MOTIV.get(f"{r['anzeige']}|{en}")
    if m:
        return m
    # ženski oblik (Ärztin / Arzt): isti engleski kao muški → „female …“
    lema = r["lema"] or ""
    if r["oblik"] == "die" and lema.endswith("in") and any((k.translate(ROD), en.lower()) in muski for k in (lema[:-2], lema[:-2] + "e")) and not re.search(r"female|woman|wife", en, re.I):
        return f"female {en}"
    return en


po_en = collections.OrderedDict()
bez_en = []
for r in imenice:
    en = motiv(r)
    if not en:
        bez_en.append(r)
        continue
    r["en"] = en
    po_en.setdefault(en.lower(), []).append(r)

stavke = []
for en_kljuc, grupa in po_en.items():
    en = grupa[0]["en"].strip()
    razina = min(RAZINE.get(g["razina"], 9) for g in grupa)
    apstr = all(APSTRAKTNO.search(g["lema"] or "") for g in grupa)
    stavke.append({
        "prompt": PREDLOZAK.format(en=en),
        "kodovi": [g["kod"] for g in grupa],
        "de": " / ".join(g["anzeige"] for g in grupa),
        "en": en,
        "razina": min((g["razina"] for g in grupa if g["razina"]), default=""),
        "apstraktno": apstr,
        "_red": (apstr, razina, grupa[0]["kod"]),
    })
stavke.sort(key=lambda s: s["_red"])

out = D / "wildcards"
out.mkdir(exist_ok=True)
for f in out.glob("lernen_*.txt"):
    f.unlink()
tsv = ["paket\tred\tsifre\tde\ten\trazina\tsumnja_apstraktno\tprompt"]
for i in range(0, len(stavke), PAKET):
    n = i // PAKET + 1
    dio = stavke[i:i + PAKET]
    (out / f"lernen_{n:03d}.txt").write_text("\n".join(s["prompt"] for s in dio) + "\n", encoding="utf-8")
    for j, s in enumerate(dio, 1):
        tsv.append(f"{n:03d}\t{j}\t{','.join(s['kodovi'])}\t{s['de']}\t{s['en']}\t{s['razina']}\t{'da' if s['apstraktno'] else ''}\t{s['prompt']}")
(D / "popis.tsv").write_text("\n".join(tsv) + "\n", encoding="utf-8")
(D / "prompt_kodovi.json").write_text(json.dumps({s["prompt"]: s["kodovi"] for s in stavke}, ensure_ascii=False, indent=0), encoding="utf-8")

paketi = (len(stavke) + PAKET - 1) // PAKET
prvi_apstr = next((i // PAKET + 1 for i, s in enumerate(stavke) if s["apstraktno"]), None)
print(f"imenica {len(imenice)}, promptova (slika) {len(stavke)}, šifri s dijeljenom slikom {sum(len(s['kodovi']) for s in stavke if len(s['kodovi']) > 1)}")
print(f"paketa {paketi} po {PAKET}; sumnja na apstraktno {sum(s['apstraktno'] for s in stavke)} (od paketa {prvi_apstr})")
print(f"bez engleskog {len(bez_en)}: {[r['kod'] for r in bez_en][:20]}")
