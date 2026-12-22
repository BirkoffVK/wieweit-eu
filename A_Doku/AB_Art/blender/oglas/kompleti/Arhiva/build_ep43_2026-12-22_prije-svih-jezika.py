# build_ep43.py (22. 12. 2026.) - natpisi za EP43 "Dvoboj za zadnji muffin"; alat i naredbe: oglas_natpisi.py
# Raspored: logo i "Duel", pitanje, ispod dva igrača jedan ispod drugog: odgovor i traka koja se puni (utrka).
# Mijenja se samo TEKST; 3D se ne renderira ponovno. Vremena su sličice 3D videa (24/s).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import oglas_natpisi as ON

# pitanje: duel pitanje iz baze (HR-02.04.02-001); točan odgovor je isti u svim zemljama
TEKST = dict(
    hr=dict(oznaka="Duel 1 na 1", pitanje="Koji je najveći grčki otok?", odgovori=("Rodos", "Kreta"), ocjena=("netočno", "točno"),
            naslov="Izazovi prijatelja 1 na 1", podnaslov="Odvozi vožnje, osvoji karte za duele"),
)
IGRACI, OTKRIJ, PUNO = ("Wie", "Weit"), (42, 146), (0.24, 1.0)           # Weit odgovori kad odloži mobitel; tada se vide i ocjene
KRAJ_KARTICA, CRVENA, KORAKA = 306, "#C8452F", 8


def kartica(K, ime, odgovor, ocjena, udio, stanje, tocno):
    """stanje: 0 = razmišlja, 1 = odgovorio, 2 = ocijenjeno; udio = koliko je traka puna (0-1)"""
    w, h = 980, 150; jak = tocno and stanje == 2
    im = K.ploca(w, h, 30, ON.BIJELA, ON.ZUTA if jak else ON.PLAVA, 11 if jak else 5); d = K.D.Draw(im)
    im.alpha_composite(K.ploca(150, 54, 27, ON.ZUTA if jak else ON.PLAVA), (26, 24)); K.pisi(d, 101, 64, ime, 700, 37, "#111111" if jak else "#FFFFFF", "m")
    if stanje == 0:
        for i in range(3): d.ellipse((206 + i * 32, 44, 222 + i * 32, 60), fill=ON.SIVA)
    else: K.pisi(d, 200, 70, odgovor, 700, K.stane(odgovor, 700, 54, 440), ON.TAMNA)
    boja = ON.ZELENA if tocno else CRVENA
    if stanje == 2: K.pisi(d, w - 32, 66, ocjena, 700, K.stane(ocjena, 700, 42, 270), boja, "r")
    im.alpha_composite(K.ploca(w - 60, 30, 15, "#D5DDE0"), (30, 98))
    if udio > 0.04:
        b = int((w - 60) * udio); im.alpha_composite(K.ploca(b, 30, 15, boja if stanje == 2 else ON.PLAVA), (30, 98))
        if jak: r = K.vozilo("rakete", 74); im.alpha_composite(r, (min(30 + b - 52, w - 26 - r.width), 113 - r.height // 2))
    return im


def pripremi(cfg, ver):
    K = ON.Kartice(1.0); T = cfg["tekst"]; n = cfg["slicica"]; KV = [float(i + 1) for i in range(n)]; sek = lambda f: (f - 1) / ON.FPS; kraj = sek(KRAJ_KARTICA)
    zg = K.zaglavlje(); zg = zg.resize((int(zg.width * 0.8), int(zg.height * 0.8)), K.I.LANCZOS); y0 = 30; W = ON.W; dalje = sek(cfg["poziv"]["od"])
    v = K.stane(T["oznaka"], 700, 38, 480); wb = int(K.sirina(T["oznaka"], 700, v)) + 56; b = K.ploca(wb, 66, 33, ON.ZUTA); K.pisi(K.D.Draw(b), wb / 2, 46, T["oznaka"], 700, v, "#111111", "m")
    L = [(zg, 50 + zg.width / 2, y0 + zg.height / 2, 0.0, dalje, False), (b, W - 50 - wb / 2, y0 + zg.height / 2, 0.0, dalje, False)]
    y = y0 + zg.height + 14; hp = 116; p = K.ploca(980, hp, 30, ON.PLAVA); p.alpha_composite(K.ploca(966, hp, 28, ON.BIJELA), (14, 0))
    K.pisi(K.D.Draw(p), 50, 78, T["pitanje"], 600, K.stane(T["pitanje"], 600, 58, 890), ON.TAMNA); L.append((p, W / 2, y + hp / 2, -0.5, kraj, True)); y += hp + 14
    ocjena = OTKRIJ[1]                                                   # ocjene za oboje kad je i drugi gotov
    for i in (0, 1):
        yy = y + 75 + i * 164; k = lambda u, s: kartica(K, IGRACI[i], T["odgovori"][i], T["ocjena"][i], u, s, i == 1)
        st = [(-99, 0.0, 0)]
        if i == 0: st += [(OTKRIJ[0] + 2 * j, PUNO[0] * (j + 1) / KORAKA, 1) for j in range(KORAKA)] + [(ocjena, PUNO[0], 2)]
        else: st += [(ocjena + 2 * j, PUNO[1] * (j + 1) / KORAKA, 2) for j in range(KORAKA)]
        for j, (f, u, s) in enumerate(st):
            do = kraj if j == len(st) - 1 else sek(st[j + 1][0]) + 0.35                 # sljedeća se pretopi preko prethodne
            L.append((k(u, s), W / 2, yy, -0.5 if f < 0 else sek(f), do, j == 0))      # samo prvo pojavljivanje iskoči, punjenje trake se pretapa
    c = cfg["poziv"]; k = K.poziv(c["naslov"], c["podnaslov"], c["domena"]); L.append((k, W / 2, 34 + k.height / 2, sek(c["od"]), None, True))
    print("NATPISI", cfg["ep"], "trajanje %.1f s" % (n / ON.FPS), "natpisi do y", max(y + 314, 34 + k.height)); return KV, L


ON.pripremi = pripremi                                                   # i u usporednim procesima (učitaju ovu datoteku)


def config(jezik):
    T = TEKST[jezik]; return dict(ep="EP43", jezik=jezik, slicica=408, tekst=T, poziv=dict(naslov=T["naslov"], podnaslov=T["podnaslov"], domena="wieweit.com", od=KRAJ_KARTICA + 2))


if __name__ == "__main__": ON.glavna(config(sys.argv[sys.argv.index("--jezik") + 1] if "--jezik" in sys.argv else "hr"))
