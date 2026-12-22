# build_ep49.py (22. 12. 2026.) - natpisi za EP49 "Brzina ili rijetkost"; alat i naredbe: oglas_natpisi.py
# Raspored: logo, pitanje u jednom redu, pa dva mjesta jedno ispod drugog: najbrži odgovor (bus) i najrjeđi (raketa). Dok odgovora nema, na
# mjestu stoji traka: "Tko će dalje?" pa "Ona još razmišlja ...". Pitanje: baza, izdanje 04, 02.06.30; obje brojke vrijede za isti put (~497 km).
# Mijenja se samo TEKST; 3D se ne renderira ponovno.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import oglas_natpisi as ON

TEKST = {
    "hr": dict(pitanje="Navedi državu u Europi.", tko="Tko će stići dalje?", ceka="Ona još razmišlja ...", brzo=("Najbrži odgovor", "Njemačka", "Bus", "+29 km"),
        rijetko=("Najrjeđi odgovor", "San Marino", "Raketa!", "+87 km"), naslov="Ne pobjeđuje najbrži, nego najrjeđi!", podnaslov="3 besplatne vožnje svaki dan"),
}
BRZO, RIJETKO, KRAJ_KARTICA, HK = 44, 204, 306, 206                      # sličice 3D videa (24/s); visina kartice
sek = lambda f: (f - 1) / ON.FPS


def kartica(K, T, vozilo, jak):
    oz, od, na, km = T; h = HK; im = K.ploca(980, h, 38, ON.BIJELA, ON.ZUTA if jak else ON.SIVA, 12 if jak else 6); d = K.D.Draw(im); x = 226
    ic = K.vozilo(vozilo, 160); im.alpha_composite(ic, (36 + (160 - ic.width) // 2, (h - ic.height) // 2)); w = int(K.sirina(oz, 700, 34)) + 44
    im.alpha_composite(K.ploca(w, 52, 26, ON.ZUTA if jak else ON.SIVA), (x, 24)); K.pisi(d, x + w / 2, 62, oz, 700, 34, "#111111" if jak else "#FFFFFF", "m")
    v = 86 if jak else 72; K.pisi(d, 940, 150, km, 700, v, ON.ZELENA if jak else ON.TAMNA, "r"); sl = 940 - K.sirina(km, 700, v) - 30 - x
    K.pisi(d, x, 134, od, 700, K.stane(od, 700, 68, sl), ON.TAMNA); K.pisi(d, x, 182, na, 500, 42, ON.PLAVA); return im


def trak(K, t): p = K.ploca(980, HK, 38, ON.PLAVA); K.pisi(K.D.Draw(p), 490, HK / 2 + 20, t, 700, K.stane(t, 700, 58, 860), "#FFFFFF", "m"); return p


def pripremi(cfg, ver):
    K = ON.Kartice(1.0); T = cfg["tekst"]; n = cfg["slicica"]; KV = [float(i + 1) for i in range(n)]; kraj = sek(KRAJ_KARTICA); W = ON.W
    zg = K.zaglavlje(); zg = zg.resize((int(zg.width * 0.8), int(zg.height * 0.8)), K.I.LANCZOS); y = 30
    L = [(zg, W / 2, y + zg.height / 2, 0.0, kraj, False)]; y += zg.height + 12
    p = K.pitanje(T["pitanje"]); L.append((p, W / 2, y + p.height / 2, -0.5, kraj, True)); y += p.height + 12
    L.append((trak(K, T["tko"]), W / 2, y + HK / 2, -0.5, sek(BRZO), True)); L.append((kartica(K, T["brzo"], "bus", False), W / 2, y + HK / 2, sek(BRZO), kraj, True)); y += HK + 12
    L.append((trak(K, T["ceka"]), W / 2, y + HK / 2, sek(BRZO + 24), sek(RIJETKO), True)); L.append((kartica(K, T["rijetko"], "rakete", True), W / 2, y + HK / 2, sek(RIJETKO), kraj, True))
    c = cfg["poziv"]; k = K.poziv(c["naslov"], c["podnaslov"], c["domena"]); L.append((k, W / 2, 40 + k.height / 2, sek(c["od"]), None, True))
    print("NATPISI", cfg["ep"], "trajanje %.1f s" % (n / ON.FPS), "natpisi do y", max(y + HK, 40 + k.height)); return KV, L


ON.pripremi = pripremi                                                   # i u usporednim procesima (učitaju ovu datoteku)


def config(jezik):
    T = TEKST[jezik]; return dict(ep="EP49", jezik=jezik, slicica=408, tekst=T, poziv=dict(naslov=T["naslov"], podnaslov=T["podnaslov"], domena="wieweit.com", od=KRAJ_KARTICA + 2))


if __name__ == "__main__": ON.glavna(config(sys.argv[sys.argv.index("--jezik") + 1] if "--jezik" in sys.argv else "hr"))
