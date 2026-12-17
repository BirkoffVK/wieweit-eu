# 96-10 (Kresimir 17. 12. 2026): „osvojeno po područjima“ na IR kartama po SLUŽBENIM višim regijama (ne 100 jedinica, ne 3 države).
# Korak 2: svaki kolodvor IR karte → regija (NUTS-1/2/3 ili službena nacionalna regija), nazivi regija s Wikidate na jezicima sučelja.
# Ulaz: jedinice.json (dohvati.py) + kolodvori iz baze. Izlaz: regije.json (pregled) i SQL u migrations/.
#   py -X utf8 regije.py            → pregled po karti
#   py -X utf8 regije.py --sql      → + SQL
import json, subprocess, sys, time, urllib.parse, urllib.request
from pathlib import Path
D = Path(__file__).resolve().parent
B = D.parent.parent
UA = "wieweit-dev/0.1 (https://wieweit.com)"
JEZICI = ["de", "en", "hr", "fr", "it", "es", "pt", "nl", "da", "sv", "nb", "fi", "is", "et", "lv", "lt", "pl", "cs", "sk", "hu", "ro", "bg", "el",
          "sq", "mk", "sr", "bs", "sl", "tr", "uk", "ru", "ka", "hy", "az", "ga", "mt", "lb", "ca", "la"]


def q(sql):
    f = D / "upit.sql"; f.write_text(sql, encoding="utf-8")
    r = subprocess.run(["npx", "supabase", "db", "query", "--remote", "--read-only", "-f", str(f)], capture_output=True, text=True, encoding="utf-8", cwd=B, shell=True)
    t = r.stdout; return json.loads(t[t.index("{"):])["rows"]


def sparql(upit):
    url = "https://query.wikidata.org/sparql?format=json&query=" + urllib.parse.quote(upit)
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/sparql-results+json"})
    for _ in range(4):
        try:
            return json.load(urllib.request.urlopen(req, timeout=90))["results"]["bindings"]
        except Exception as ex:
            print("ponovno:", ex); time.sleep(5)
    raise SystemExit("Wikidata ne odgovara")


# ---------- razina po državi ----------
# NUTS: duljina šifre (3 = NUTS-1, 4 = NUTS-2, 5 = NUTS-3) i važeći prefiksi (stari zapisi na Wikidati se preskaču)
NUTS = {
    "FR": (3, "FR1 FRB FRC FRD FRE FRF FRG FRH FRI FRJ FRK FRL FRM"),
    "IT": (4, "ITC1 ITC2 ITC3 ITC4 ITH1 ITH2 ITH3 ITH4 ITH5 ITI1 ITI2 ITI3 ITI4 ITF1 ITF2 ITF3 ITF4 ITF5 ITF6 ITG1 ITG2"),
    "ES": (4, "ES11 ES12 ES13 ES21 ES22 ES23 ES24 ES30 ES41 ES42 ES43 ES51 ES52 ES53 ES61 ES62 ES63 ES64 ES70"),
    "TR": (3, "TR1 TR2 TR3 TR4 TR5 TR6 TR7 TR8 TR9 TRA TRB TRC"),
    "BG": (4, "BG31 BG32 BG33 BG34 BG41 BG42"),
    "CH": (4, "CH01 CH02 CH03 CH04 CH05 CH06 CH07"),
    "RS": (4, "RS11 RS12 RS21 RS22"),
    "SE": (4, "SE11 SE12 SE21 SE22 SE23 SE31 SE32 SE33"),
    "FI": (4, "FI19 FI1B FI1C FI1D FI20"),
    "GB": (3, "UKC UKD UKE UKF UKG UKH UKI UKJ UKK UKL UKM UKN"),
    "CZ": (4, "CZ01 CZ02 CZ03 CZ04 CZ05 CZ06 CZ07 CZ08"),
    "HU": (4, "HU11 HU12 HU21 HU22 HU23 HU31 HU32 HU33"),
    "SK": (4, "SK01 SK02 SK03 SK04"),
}
# države koje ostaju na svojoj jedinici (već prva službena razina, razuman broj)
OSTAJE = {"AT", "BE", "DE", "DK", "GE", "GR", "IS", "LT", "LU", "NL", "PL", "UA", "AM"}
# ručno: jedinica → šifra NUTS (Wikidata je nema ili ima zastarjelu)
RUCNO_NUTS = {
    # HR – NUTS-2 (2021)
    **{f"HR-{k}": "HR02" for k in "03 04 07 10 11 12 14 16".split()},
    **{f"HR-{k}": "HR03" for k in "08 09 13 15 17 18 19".split()},
    "HR-21": "HR05",
    **{f"HR-{k}": "HR06" for k in "01 02 05 06 20".split()},
    # RO – NUTS-2 razvojne regije
    **{f"RO-{k}": "RO11" for k in "BH BN CJ MM SM SJ".split()},
    **{f"RO-{k}": "RO12" for k in "AB BV CV HR MS SB".split()},
    **{f"RO-{k}": "RO21" for k in "BC BT IS NT SV VS".split()},
    **{f"RO-{k}": "RO22" for k in "BR BZ CT GL TL VN".split()},
    **{f"RO-{k}": "RO31" for k in "AG CL DB GR IL PH TR".split()},
    **{f"RO-{k}": "RO32" for k in "B IF".split()},
    **{f"RO-{k}": "RO41" for k in "DJ GJ MH OT VL".split()},
    **{f"RO-{k}": "RO42" for k in "AR CS HD TM".split()},
    # PT – NUTS-2 (kopno, 2013)
    **{f"PT-{k}": "PT11" for k in "03 04 13 16 17".split()},
    **{f"PT-{k}": "PT16" for k in "01 05 06 09 10 18".split()},
    **{f"PT-{k}": "PT17" for k in "11 15".split()},
    **{f"PT-{k}": "PT18" for k in "02 07 12 14".split()},
    "PT-08": "PT15",
    # SI – NUTS-3 statističke regije
    "SI-001": "SI043", "SI-011": "SI034", "SI-017": "SI037", "SI-032": "SI041", "SI-036": "SI043", "SI-041": "SI042", "SI-043": "SI041",
    "SI-048": "SI037", "SI-050": "SI044", "SI-052": "SI042", "SI-054": "SI036", "SI-061": "SI041", "SI-064": "SI041", "SI-070": "SI032",
    "SI-080": "SI031", "SI-084": "SI043", "SI-085": "SI037", "SI-094": "SI038", "SI-096": "SI032", "SI-106": "SI034", "SI-111": "SI044",
    "SI-112": "SI033", "SI-113": "SI032", "SI-129": "SI035", "SI-133": "SI034", "SI-194": "SI041",
    # AL – NUTS-2
    **{f"AL-{k}": "AL01" for k in "02 07 08 09 10".split()},
    **{f"AL-{k}": "AL02" for k in "03 11".split()},
    **{f"AL-{k}": "AL03" for k in "01 04 05 06 12".split()},
    # LV – NUTS-3 statističke regije
    "LV-DGV": "LV005", "LV-REZ": "LV005", "LV-JEL": "LV009",
    "LV-JKB": "LV009", 
    # EE – NUTS-3
    
    # IE – NUTS-2
    **{f"IE-{k}": "IE04" for k in "CN DL G LM MO MN RN SO".split()},
    **{f"IE-{k}": "IE05" for k in "CW CE CO KY KK LK TA WD WX".split()},
    **{f"IE-{k}": "IE06" for k in "D KE LS LD LH MH OY WH WW".split()},
    # MT – NUTS-3 (sve postaje na otoku Malti)
    **{f"MT-{k}": "MT001" for k in "04 05 30 32 45 46 51 56 64 68".split()},
    # HU – NUTS-2 (gradovi županijskog ranga)
    "HU-BU": "HU11", "HU-ED": "HU12", "HU-GY": "HU22", "HU-SH": "HU22", "HU-SF": "HU21", "HU-PS": "HU23", "HU-KM": "HU33", "HU-SD": "HU33",
    "HU-DE": "HU32", "HU-NY": "HU32", "HU-MI": "HU31",
    
    # IT – metropolitanski gradovi / slobodni konzorciji bez važeće NUTS šifre na Wikidati
    "IT-AG": "ITG1", "IT-CL": "ITG1", "IT-CT": "ITG1", "IT-EN": "ITG1", "IT-ME": "ITG1", "IT-PA": "ITG1", "IT-SR": "ITG1", "IT-TP": "ITG1",
    "IT-AO": "ITC2", "IT-BA": "ITF4", "IT-BO": "ITH5", "IT-CA": "ITG2", "IT-FI": "ITI1", "IT-GE": "ITC3", "IT-NA": "ITF3", "IT-RC": "ITF6",
    "IT-RM": "ITI4", "IT-TO": "ITC1", "IT-VE": "ITH3",
    "FR-75": "FR1", "ES-LO": "ES23",
    # GB – ITL1 za vijeća bez šifre
    "GB-ABE": "UKM", "GB-AGB": "UKM", "GB-DGY": "UKM", "GB-DND": "UKM", "GB-EDH": "UKM", "GB-GLG": "UKM", "GB-HLD": "UKM",
    "GB-AGY": "UKL", "GB-CGN": "UKL", "GB-CRF": "UKL", "GB-CWY": "UKL",
    "GB-DRY": "UKN", "GB-FER": "UKN", "GB-MYL": "UKN", "GB-NYM": "UKN",
    "GB-BAS": "UKK", "GB-CON": "UKK", "GB-DEV": "UKK", "GB-DOR": "UKK", "GB-GLS": "UKK", "GB-PLY": "UKK", "GB-SOM": "UKK", "GB-SWD": "UKK",
    "GB-BIR": "UKG", "GB-SHR": "UKG", "GB-BNH": "UKJ", "GB-ESX": "UKJ", "GB-KEN": "UKJ", "GB-MIK": "UKJ", "GB-STH": "UKJ",
    "GB-CAM": "UKH", "GB-PTE": "UKH", "GB-KHL": "UKE", "GB-NYK": "UKE", "GB-SHF": "UKE", "GB-YOR": "UKE",
    "GB-LAN": "UKD", "GB-MAN": "UKD", "GB-LCE": "UKF", "GB-LIN": "UKF", "GB-MDB": "UKC", "GB-NET": "UKC",
    # PL / CZ – stare slovne šifre (Wikidata ih nema): vojvodstva ostaju (OSTAJE) preko nove šifre, CZ → NUTS-2
    "CZ-PR": "CZ01", "CZ-ST": "CZ02", "CZ-JC": "CZ03", "CZ-PL": "CZ03", "CZ-KA": "CZ04", "CZ-US": "CZ04", "CZ-LI": "CZ05", "CZ-KR": "CZ05",
    "CZ-PA": "CZ05", "CZ-VY": "CZ06", "CZ-JM": "CZ06", "CZ-OL": "CZ07", "CZ-ZL": "CZ07", "CZ-MO": "CZ08",
}
PL_NOVO = {"DS": "02", "KP": "04", "LU": "06", "LB": "08", "LD": "10", "MA": "12", "MZ": "14", "OP": "16", "PK": "18", "PD": "20", "PM": "22",
           "SL": "24", "SK": "26", "WN": "28", "WP": "30", "ZP": "32"}
# službene regije izvan NUTS-a (naziv za traženje na Wikidati) – jedinica → regija
RUCNO_REG = {
    # ME – statističke regije nemaju stavku na Wikidati → Crna Gora kao jedno područje
    **{f"ME-{k}": ("qid", "Q236") for k in "02 03 04 05 07 08 10 12 14 16 17 20".split()},
    # MD – regije razvoja (Nord, Centru, Sud), Kišinjev, Gagauzija; lijeva obala Dnjestra = službena jedinica MD-SN
    **{f"MD-{k}": ("qid", "Q12739241") for k in "BA BR DR ED FA FL GL OC SI SO DO RI".split()},
    **{f"MD-{k}": ("qid", "Q12739236") for k in "AN CL CR HI OR RE ST TE UN IA NI SD DU".split()},
    **{f"MD-{k}": ("qid", "Q12739240") for k in "BS CA CM CS LE SV TA CT".split()},
    "MD-CU": ("qid", "Q17176229"), "MD-GA": ("qid", "Q164819"),
    **{f"MD-{k}": ("jedinica", "MD-SN") for k in "BD SN CAM".split()},
    # AZ – ekonomske regije (2021)
    **{f"AZ-{k}": ("qid", "Q108306287") for k in "AGC AGM BAR FUZ".split()},
    **{f"AZ-{k}": ("qid", "Q4258528") for k in "AST CAL LA LER".split()},
    **{f"AZ-{k}": ("qid", "Q4314702") for k in "CUL NX SAR".split()},
    **{f"AZ-{k}": ("qid", "Q108306231") for k in "DAS GA SKR".split()},
    **{f"AZ-{k}": ("qid", "Q108306353") for k in "GOY KUR YEV".split()},
    **{f"AZ-{k}": ("qid", "Q108306317") for k in "IMI".split()},
    **{f"AZ-{k}": ("qid", "Q4530462") for k in "ISM SMI".split()},
    **{f"AZ-{k}": ("qid", "Q4522512") for k in "OGU SA ZAQ".split()},
    **{f"AZ-{k}": ("qid", "Q108306186") for k in "QAZ".split()},
    **{f"AZ-{k}": ("qid", "Q4243453") for k in "QBA SIY XAC".split()},
    **{f"AZ-{k}": ("qid", "Q108083626") for k in "SAB SAL SR".split()},
    "AZ-SM": ("qid", "Q4068334"), "AZ-BA": ("qid", "Q9248"), "AZ-ZAN": ("qid", "Q107453896"),
    # NO – landsdeler (Statistisk sentralbyrå): Østlandet, Sørlandet, Vestlandet, Trøndelag, Nord-Norge
    **{f"NO-{k}": ("qid", "Q216065") for k in "01 02 03 04 05 06 07 08 30 31 32 33 34 38 39 40".split()},
    **{f"NO-{k}": ("qid", "Q648851") for k in "09 10 42".split()},
    **{f"NO-{k}": ("qid", "Q127598") for k in "11 12 14 15 46".split()},
    **{f"NO-{k}": ("qid", "Q50199070") for k in "16 17 50".split()},
    **{f"NO-{k}": ("qid", "Q214041") for k in "18 19 20 54 55 56".split()},
    # LV – statističke regije; EE – županije
    "LV-RIX": ("qid", "Q1773"), "LV-011": ("qid", "Q29962533"), "LV-067": ("qid", "Q29962533"), "LV-JUR": ("qid", "Q29962533"),
    "LV-LPX": ("qid", "Q6447622"), "LV-VEN": ("qid", "Q6447622"), "LV-VMR": ("qid", "Q16355759"),
    "GR-A1": ("qid", "Q758056"),
    "EE-37": ("jedinica", "EE-37"), "EE-44": ("qid", "Q189963"), "EE-67": ("qid", "Q185036"), "EE-78": ("qid", "Q192370"),
}
# šifre NUTS koje Wikidata nema ili ima na krivoj stavci
# nazivi koje Wikidata nema na glavnim jezicima
NAZIV_DOPUNA = {"Q107033562": {"en": "North and East Finland", "de": "Nord- und Ostfinnland", "hr": "Sjeverna i Istočna Finska", "fi": "Pohjois- ja Itä-Suomi",
                               "sv": "Norra och Östra Finland"}}
NUTS_QID = {"BG41": "Q31570", "BG42": "Q31571", "HR05": "Q20572603", "SK01": "Q183498", "MT001": "Q233"}
# FR – departmani na Wikidati imaju šifre NUTS iz 2010.: stara NUTS-2 regija → današnja NUTS-1 regija (2016)
FR_STARO = {"FR10": "FR1", "FR21": "FRF", "FR22": "FRE", "FR23": "FRD", "FR24": "FRB", "FR25": "FRD", "FR26": "FRC", "FR30": "FRE", "FR41": "FRF",
            "FR42": "FRF", "FR43": "FRC", "FR51": "FRG", "FR52": "FRH", "FR53": "FRI", "FR61": "FRI", "FR62": "FRJ", "FR63": "FRI", "FR71": "FRK",
            "FR72": "FRK", "FR81": "FRJ", "FR82": "FRL", "FR83": "FRM"}
# ispravke po kolodvoru (naziv kolodvora → regija): jedinice BiH s obrisa su dijelovi bez službenog značenja; nekoliko kolodvora u tuđoj jedinici
ORT_REG = {
    **{o: ("qid", "Q11196") for o in ["Banja Luka", "Bijeljina", "Doboj", "Derventa", "Gradiška", "Prijedor", "Prnjavor", "Srbac", "Teslić", "Kozarska Dubica",
                                        "Novi Grad", "Kotor-Varoš", "Mrkonjić Grad", "Milići", "Zvornik", "Sokolac", "Foča", "Višegrad", "Nevesinje", "Trebinje"]},
    **{o: ("qid", "Q11198") for o in ["Fojnica", "Konjic", "Ljubuški", "Mostar", "Prozor", "Stolac", "Tomislavgrad", "Gradačac",
                                                            "Orahovica Donja", "Zavidovići", "Bosanska Krupa", "Ključ", "Sanski Most", "Tuzla", "Kladanj",
                                                            "Sarajevo", "Goražde", "Divičani", "Donja Mahala"]},
    "Brčko": ("qid", "Q194483"),
    "Metković": ("nuts", "HR03"),
    # MK – statističke regije (NUTS-3) po kolodvoru (šifre općina iz 2020. Wikidata nema)
    **{o: ("nuts", "MK001") for o in ["Велес", "Кавадарци", "Свети Николе"]},
    **{o: ("nuts", "MK002") for o in ["Берово", "Delcevo", "Kochani", "Македонска Каменица", "Probishtip", "Shtip"]},
    **{o: ("nuts", "MK003") for o in ["Кичево", "Македонски Брод", "Охрид", "Labunista", "Центар Жупа"]},
    **{o: ("nuts", "MK004") for o in ["Гевгелија", "Ново Село", "Radovis", "Струмица"]},
    **{o: ("nuts", "MK005") for o in ["Битола", "Krivogashtani", "Прилеп", "Ресен"]},
    **{o: ("nuts", "MK006") for o in ["Гостивар", "Rostusa", "Тетово"]},
    **{o: ("nuts", "MK007") for o in ["Крива Паланка", "Куманово"]},
    **{o: ("nuts", "MK008") for o in ["Петровец", "Скопје"]},
    # XK – okruzi
    **{o: ("qid", "Q856426") for o in ["Glogovac", "Lipljan", "Podujevë", "Prishtina"]},
    **{o: ("qid", "Q1046673") for o in ["Leposaviq", "Mitrovicë", "Srbica"]},
    **{o: ("qid", "Q609247") for o in ["Deçani", "Istok", "Klina"]},
    **{o: ("qid", "Q1059386") for o in ["Gjakovë"]},
    **{o: ("qid", "Q1048331") for o in ["Prizreni", "Suhareka", "Sharri"]},
    **{o: ("qid", "Q868964") for o in ["Ferizaj", "Shtërpca", "Hani i Elezit"]},
    **{o: ("qid", "Q1048355") for o in ["Gjilani", "Kamenica", "Vitina"]},
}
# Simplon (IR-TR): zemlje dijaspore samo kao države (Turska po NUTS-1)
SAMO_DRZAVA = {"IR-TR": {"DE", "FR", "NL", "AT", "BE"}}

J = json.load(open(D / "jedinice.json", encoding="utf-8"))["jedinice"]
orte = q("select karta, id, name, land from public.netz_orte where aktiv and karta like 'IR-%' and land is not null order by karta, id")


def regija(karta, o):
    land = o["land"]; d = land[:2]
    if o["name"] in ORT_REG:
        x = ORT_REG[o["name"]]
        return x if isinstance(x, tuple) else ("trazi", x)
    if d in SAMO_DRZAVA.get(karta, set()):
        return ("drzava", d)
    if land in RUCNO_NUTS:
        return ("nuts", RUCNO_NUTS[land])
    if land in RUCNO_REG:
        x = RUCNO_REG[land]
        return ("qid", J[x[1]]["item"]) if x[0] == "jedinica" else x
    if d in NUTS:
        n, ok = NUTS[d]
        for c in J.get(land, {}).get("nuts", []):
            if any(c.startswith(p) for p in ok.split()) and len(c) >= n:
                return ("nuts", c[:n])
            if d == "FR" and c[:4] in FR_STARO:
                return ("nuts", FR_STARO[c[:4]])
        return ("FALI", land)
    if d == "PL":
        return ("iso", f"PL-{PL_NOVO[land[3:]]}")
    if d in OSTAJE:
        return ("qid", J[land]["item"]) if J.get(land, {}).get("item") else ("FALI", land)
    return ("FALI", land)


dodjela = [(o, regija(o["karta"], o)) for o in orte]
fali = [(o["karta"], o["land"], o["name"]) for o, r in dodjela if r[0] == "FALI"]
if fali:
    print("FALI:", len(fali)); [print(" ", x) for x in fali[:60]]

# ---------- ključ regije → Wikidata QID ----------
nuts = sorted({r[1] for _, r in dodjela if r[0] == "nuts"})
qid = {}
for i in range(0, len(nuts), 60):
    vals = " ".join(f'"{c}"' for c in nuts[i:i + 60])
    for b in sparql(f"SELECT ?c ?item WHERE {{ VALUES ?c {{ {vals} }} ?item wdt:P605 ?c . }}"):
        qid.setdefault(("nuts", b["c"]["value"]), b["item"]["value"].rsplit("/", 1)[1])
iso = sorted({r[1] for _, r in dodjela if r[0] in ("iso", "drzava")})
vals = " ".join(f'"{c}"' for c in iso)
for b in sparql(f"SELECT ?c ?item WHERE {{ VALUES ?c {{ {vals} }} {{ ?item wdt:P300 ?c }} UNION {{ ?item wdt:P297 ?c ; wdt:P31 wd:Q6256 }} }}"):
    qid.setdefault(("iso", b["c"]["value"]), b["item"]["value"].rsplit("/", 1)[1])
    qid.setdefault(("drzava", b["c"]["value"]), b["item"]["value"].rsplit("/", 1)[1])
for _, r in dodjela:
    if r[0] == "qid":
        qid[r] = r[1]
    if r[0] == "nuts" and r[1] in NUTS_QID:
        qid[r] = NUTS_QID[r[1]]
# traženje po nazivu (wbsearchentities) – prvi pogodak; pregled ispod
for naziv in sorted({r[1] for _, r in dodjela if r[0] == "trazi"}):
    url = "https://www.wikidata.org/w/api.php?action=wbsearchentities&format=json&language=en&limit=1&search=" + urllib.parse.quote(naziv)
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    h = json.load(urllib.request.urlopen(req, timeout=60)).get("search", [])
    if h:
        qid[("trazi", naziv)] = h[0]["id"]
        print("traženo:", naziv, "→", h[0]["id"], h[0].get("description", ""))
    else:
        print("NEMA:", naziv)

# ---------- nazivi ----------
svi = sorted(set(qid.values()))
naz = {}
for i in range(0, len(svi), 50):
    vals = " ".join(f"wd:{x}" for x in svi[i:i + 50])
    langs = ", ".join(f'"{l}"' for l in JEZICI + ["sr-el", "sh"])
    for b in sparql(f"SELECT ?item ?l WHERE {{ VALUES ?item {{ {vals} }} ?item rdfs:label ?l FILTER(lang(?l) IN ({langs})) }}"):
        naz.setdefault(b["item"]["value"].rsplit("/", 1)[1], {})[b["l"]["xml:lang"]] = b["l"]["value"]
for k, v in NAZIV_DOPUNA.items():
    naz.setdefault(k, {}).update({j: t for j, t in v.items() if j not in naz[k]})
for n in naz.values():
    if "sr-el" in n: n["sr"] = n.pop("sr-el")  # igra piše srpski latinicom
    elif "sh" in n: n["sr"] = n["sh"]
    n.pop("sh", None)

# ---------- pregled ----------
po = {}
redovi = []
for o, r in dodjela:
    k = qid.get(r)
    if not k:
        print("bez QID:", o["karta"], o["name"], r); continue
    po.setdefault(o["karta"], {}).setdefault(k, 0)
    po[o["karta"]][k] += 1
    redovi.append({"karta": o["karta"], "ort": o["id"], "regija": k})
for karta, m in sorted(po.items()):
    print(f"\n{karta}: {len(m)} područja")
    print("  " + " · ".join(f"{naz.get(k, {}).get('hr') or naz.get(k, {}).get('en') or k} ({n})" for k, n in sorted(m.items(), key=lambda x: -x[1])))
json.dump({"redovi": redovi, "nazivi": naz}, open(D / "regije.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)

if "--sql" in sys.argv:
    reg = {k: naz.get(k, {}) for k in {r["regija"] for r in redovi}}
    sql = ("-- 96-10 (Kresimir 17. 12. 2026): IR karte – kolodvor → službena regija (NUTS / nacionalne statističke regije), nazivi s Wikidate.\n"
           "-- Izvor: B_App/_tmp/regije_ir/regije.py\nbegin;\n"
           "insert into public.statistik_regije (qid, nazivi)\n"
           f"select x.key, x.value from jsonb_each($j${json.dumps(reg, ensure_ascii=False)}$j$::jsonb) x\n"
           "on conflict (qid) do update set nazivi = excluded.nazivi;\n"
           "delete from public.statistik_regije_orte where karta like 'IR-%';\n"
           "insert into public.statistik_regije_orte (karta, ort, regija)\n"
           f"select x.karta, x.ort, x.regija from jsonb_to_recordset($j${json.dumps(redovi, ensure_ascii=False)}$j$::jsonb) x(karta text, ort text, regija text)\n"
           "on conflict do nothing;\ncommit;\n")
    (B / "supabase" / "migrations" / "20261217170100_sprint96_10_regije_podaci.sql").write_text(sql, encoding="utf-8")
    print("\nSQL:", len(redovi), "kolodvora,", len(reg), "regija")
