import csv, os, sys, collections, io
D = os.path.dirname(os.path.abspath(__file__))
ZIEL = sys.argv[1] if len(sys.argv) > 1 else None
POLJA = ["lema", "vrsta", "oblik", "razina", "cestoca", "znacenje", "vidski_par"]
VRSTE = {"imenica", "glagol", "pridjev", "prilog", "zamjenica", "prijedlog", "veznik", "cestica", "uzvik"}
RAZ = {"A1": 1, "A2": 2, "B1": 3, "B2": 4}
OBLIK = {"hr": {"imenica": {"m", "z", "s"}, "glagol": {"nesvrs", "svrs", "dvovidni"}},
         "de": {"imenica": {"der", "die", "das", "pl"}, "glagol": {"", "sich"}}}
BOJE_BROJ = {"hr": {"crven", "plav", "zelen", "žut", "crn", "bijel", "siv", "smeđ", "jedan", "dva", "tri", "četiri", "pet", "deset", "sto", "tisuća", "prvi", "drugi"},
             "de": {"rot", "blau", "grün", "gelb", "schwarz", "weiß", "grau", "braun", "eins", "zwei", "drei", "vier", "fünf", "zehn", "hundert", "tausend", "erste", "zweite"}}

for jez in ("hr", "de"):
    redovi, greske = [], []
    for n in range(1, 11):
        p = os.path.join(D, f"{jez}_{n:02d}.tsv")
        txt = open(p, encoding="utf-8-sig").read().replace("\r\n", "\n")
        rows = [r.split("\t") for r in txt.split("\n") if r.strip()]
        if rows[0][:7] != POLJA: greske.append(f"{p}: zaglavlje {rows[0]}")
        for i, r in enumerate(rows[1:], 2):
            r = [x.strip() for x in r] + [""] * (7 - len(r))
            if len(r) > 7 and any(r[7:]): greske.append(f"{jez}_{n:02d}:{i} stupaca {len(r)}")
            d = dict(zip(POLJA, r[:7])); d["podrucje"] = f"{n:02d}"
            if d["vrsta"] not in VRSTE: greske.append(f"{jez}_{n:02d}:{i} vrsta {d['vrsta']!r} ({d['lema']})")
            if d["razina"] not in RAZ: greske.append(f"{jez}_{n:02d}:{i} razina {d['razina']!r} ({d['lema']})")
            if d["cestoca"] not in {"1", "2", "3"}: greske.append(f"{jez}_{n:02d}:{i} cestoca {d['cestoca']!r} ({d['lema']})")
            dop = OBLIK[jez].get(d["vrsta"])
            if dop is not None and d["oblik"] not in dop: greske.append(f"{jez}_{n:02d}:{i} oblik {d['oblik']!r} ({d['lema']} {d['vrsta']})")
            redovi.append(d)
    ulaz = len(redovi)
    # spajanje: (lema, vrsta) → značenja; prazno značenje otpada ako postoje navedena značenja
    grupe = collections.OrderedDict()
    for d in redovi: grupe.setdefault((d["lema"], d["vrsta"]), []).append(d)
    izlaz, visezn = [], 0
    for (lema, vrsta), lst in grupe.items():
        s_zn = [d for d in lst if d["znacenje"]]
        kand = s_zn if s_zn else lst
        po = collections.OrderedDict()
        for d in kand: po.setdefault(d["znacenje"].lower(), []).append(d)
        if len(po) > 1: visezn += 1
        for zn, ds in po.items():
            b = dict(ds[0])
            b["cestoca"] = min(x["cestoca"] for x in ds)
            b["razina"] = min((x["razina"] for x in ds), key=lambda r: RAZ.get(r, 9))
            b["vidski_par"] = next((x["vidski_par"] for x in ds if x["vidski_par"]), "")
            b["oblik"] = next((x["oblik"] for x in ds if x["oblik"]), "")
            izlaz.append(b)
    leme = {d["lema"] for d in izlaz}
    visi = sorted({d["vidski_par"] for d in izlaz if d["vidski_par"] and d["vidski_par"] not in leme})
    bb = sorted({d["lema"] for d in izlaz if d["lema"].lower() in BOJE_BROJ[jez]})
    izlaz.sort(key=lambda d: (d["cestoca"], d["podrucje"]))
    jl = len({d["lema"] for d in izlaz})
    c = collections.Counter(d["cestoca"] for d in izlaz); v = collections.Counter(d["vrsta"] for d in izlaz)
    print(f"== {jez}: ulaz {ulaz}, izlaz {len(izlaz)} redaka, {jl} lema; višeznačnih lema {visezn}")
    print("   čestoća", dict(sorted(c.items())), "| vrste", dict(v.most_common()))
    print("   greške formata:", len(greske)); [print("    ", g) for g in greske[:15]]
    print("   vidski_par bez stavke:", len(visi), visi[:15])
    print("   boje/brojevi:", bb)
    if ZIEL:
        os.makedirs(ZIEL, exist_ok=True)
        with open(os.path.join(ZIEL, f"wortliste_{jez}.tsv"), "w", encoding="utf-8", newline="\n") as o:
            o.write("\t".join(POLJA + ["podrucje"]) + "\n")
            for d in izlaz: o.write("\t".join(d[k] for k in POLJA + ["podrucje"]) + "\n")
