# build_ep42.py (22. 12. 2026.) - natpisi za EP42 "Obiteljska piramida"; alat i naredbe: oglas_natpisi.py
# Raspored: logo i "4 zasebna računa", pitanje, ispod 2 x 2 kartice (svaki član obitelji svoj odgovor), mali je zlatan.
# Mijenja se samo TEKST; 3D se ne renderira ponovno. Vremena su sličice 3D videa (24/s).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import oglas_natpisi as ON

# pitanje i odgovori: napisao Claude za ovaj oglas; kilometri kao EP41 (put oko 766 km): bus 49, vlak 67, raketa 134; auto 58 = između busa i vlaka
# odgovori su redom: bus, auto, vlak, raketa
TEKST = dict(
    hr=dict(racuni="4 zasebna računa", pitanje="Navedi životinju s farme.", tko=("Tata", "Mama", "Baka", "Mali"),
            odgovori=("Krava", "Koza", "Puran", "Alpaka"), vozila=("autobus", "auto", "vlak", "raketa"),
            naslov="Jedna obitelj, 4 zasebna računa", podnaslov="Igraj besplatno"),
)
VOZILA, KM, OTKRIJ = ("bus", "auto", "zug", "rakete"), ("+49 km", "+58 km", "+67 km", "+134 km"), (72, 96, 120, 160)
KRAJ_KARTICA = 306


def kartica(K, tko, odgovor, vozilo, naziv, km, puna, jak):
    w, h = 481, 186; jak = jak and puna; im = K.ploca(w, h, 30, ON.BIJELA, ON.ZUTA if jak else ON.PLAVA, 11 if jak else 5); d = K.D.Draw(im)
    wt = int(K.sirina(tko, 700, 33)) + 40; im.alpha_composite(K.ploca(wt, 46, 23, ON.ZUTA if jak else ON.PLAVA), (22, 20))
    K.pisi(d, 22 + wt / 2, 55, tko, 700, 33, "#111111" if jak else "#FFFFFF", "m")
    if not puna:
        for i in range(3): d.ellipse((206 + i * 30, 112, 220 + i * 30, 126), fill=ON.SIVA)
        return im
    K.pisi(d, w - 26, 60, km, 700, 50 if jak else 44, ON.ZELENA if jak else ON.TAMNA, "r")
    ic = K.vozilo(vozilo, 98); im.alpha_composite(ic, (24 + (98 - ic.width) // 2, 124 - ic.height // 2))
    K.pisi(d, 140, 127, odgovor, 700, K.stane(odgovor, 700, 54, w - 166), ON.TAMNA); K.pisi(d, 140, 164, naziv, 500, 32, ON.PLAVA); return im


def pripremi(cfg, ver):
    K = ON.Kartice(1.0); T = cfg["tekst"]; n = cfg["slicica"]; KV = [float(i + 1) for i in range(n)]; sek = lambda f: (f - 1) / ON.FPS; kraj = sek(KRAJ_KARTICA)
    zg = K.zaglavlje(); zg = zg.resize((int(zg.width * 0.8), int(zg.height * 0.8)), K.I.LANCZOS); y0 = 30; W = ON.W; dalje = sek(cfg["poziv"]["od"])
    v = K.stane(T["racuni"], 700, 38, 480); wb = int(K.sirina(T["racuni"], 700, v)) + 56; b = K.ploca(wb, 66, 33, ON.ZUTA); K.pisi(K.D.Draw(b), wb / 2, 46, T["racuni"], 700, v, "#111111", "m")
    L = [(zg, 50 + zg.width / 2, y0 + zg.height / 2, 0.0, dalje, False), (b, W - 50 - wb / 2, y0 + zg.height / 2, 0.0, dalje, False)]
    y = y0 + zg.height + 12; hp = 104; p = K.ploca(980, hp, 30, ON.PLAVA); p.alpha_composite(K.ploca(966, hp, 28, ON.BIJELA), (14, 0))
    K.pisi(K.D.Draw(p), 50, 71, T["pitanje"], 600, K.stane(T["pitanje"], 600, 54, 890), ON.TAMNA); L.append((p, W / 2, y + hp / 2, -0.5, kraj, True)); y += hp + 12
    for i in range(4):
        x, yy = 50 + 240.5 + (i % 2) * 499, y + 93 + (i // 2) * 198; a = (T["tko"][i], T["odgovori"][i], VOZILA[i], T["vozila"][i], KM[i])
        L.append((kartica(K, *a, False, False), x, yy, -0.5, sek(OTKRIJ[i]) + 0.45, True)); L.append((kartica(K, *a, True, i == 3), x, yy, sek(OTKRIJ[i]), kraj, True))
    c = cfg["poziv"]; k = K.poziv(c["naslov"], c["podnaslov"], c["domena"]); L.append((k, W / 2, 34 + k.height / 2, sek(c["od"]), None, True))
    print("NATPISI", cfg["ep"], "trajanje %.1f s" % (n / ON.FPS), "natpisi do y", max(y + 384, 34 + k.height)); return KV, L


ON.pripremi = pripremi                                                   # i u usporednim procesima (učitaju ovu datoteku)


def config(jezik):
    T = TEKST[jezik]; return dict(ep="EP42", jezik=jezik, slicica=408, tekst=T, poziv=dict(naslov=T["naslov"], podnaslov=T["podnaslov"], domena="wieweit.com", od=KRAJ_KARTICA + 2))


if __name__ == "__main__": ON.glavna(config(sys.argv[sys.argv.index("--jezik") + 1] if "--jezik" in sys.argv else "hr"))
