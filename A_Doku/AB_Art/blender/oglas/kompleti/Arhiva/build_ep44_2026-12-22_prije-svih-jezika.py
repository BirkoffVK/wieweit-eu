# build_ep44.py (22. 12. 2026.) - natpisi za EP44 "Tko poznaje susjede"; alat i naredbe: oglas_natpisi.py
# Raspored: logo, pitanje, ispod semafor s tri igrača u bojama njihovih dugmadi. Red prvo čeka (tri točkice), na pritisak dugmeta pokaže
# odgovor, a kad vozilo stane i ocjenu. Mijenja se samo TEKST; 3D se ne renderira ponovno. Vremena su sličice 3D videa (24/s).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import oglas_natpisi as ON

# jela su iz tri različite susjedne zemlje; u svakom jeziku birati prema njegovim susjedima (česti, rijetki, vrlo rijetki odgovor)
TEKST = {
    "hr": dict(pitanje="Navedi jelo iz susjedne zemlje.", odgovori=("Ćevapi", "Gulaš", "Potica"), ocjene=("Često", "Rijetko", "Super rijetko!"),
        naslov="Koliko poznaješ svoje susjede?", podnaslov="3 besplatne vožnje svaki dan"),
}
IGRACI = (("Wie", "#1F6FE0", "bus", 40, 56), ("Little Q", "#17A05A", "auto", 90, 126), ("Weit", "#D9383A", "rakete", 168, 222))   # ime, boja dugmeta, vozilo, odgovor, ocjena
KRAJ_KARTICA, RED = 306, 112


def red_igraca(K, i, T, stanje):
    """stanje: 0 = čeka, 1 = odgovorio, 2 = vozilo je stalo, vidi se ocjena"""
    ime, boja, voz, _, _ = IGRACI[i]; w, h = 980, RED; jak = i == 2 and stanje == 2
    im = K.ploca(w, h, 28, ON.BIJELA, ON.ZUTA if jak else boja, 11 if jak else 5); d = K.D.Draw(im)
    im.alpha_composite(K.ploca(196, 62, 31, boja), (26, (h - 62) // 2)); K.pisi(d, 124, h // 2 + 13, ime, 700, 37, "#FFFFFF", "m")
    if stanje == 0:
        for j in range(3): d.ellipse((252 + j * 34, h // 2 - 9, 270 + j * 34, h // 2 + 9), fill=ON.SIVA)
        return im
    o = T["odgovori"][i]; ic = K.vozilo(voz, 90); im.alpha_composite(ic, (w - 34 - ic.width, (h - ic.height) // 2))
    if stanje == 1: K.pisi(d, 250, h // 2 + 19, o, 700, K.stane(o, 700, 54, 540), ON.TAMNA)
    else:
        K.pisi(d, 250, 55, o, 700, K.stane(o, 700, 48, 540), ON.TAMNA)
        K.pisi(d, 250, 94, T["ocjene"][i], 700 if jak else 600, K.stane(T["ocjene"][i], 700, 36, 540), ON.ZELENA if jak else ON.SIVA)
    return im


def pripremi(cfg, ver):
    K = ON.Kartice(1.0); T = cfg["tekst"]; n = cfg["slicica"]; KV = [float(i + 1) for i in range(n)]; sek = lambda f: (f - 1) / ON.FPS; kraj = sek(KRAJ_KARTICA); W = ON.W
    zg = K.zaglavlje(); zg = zg.resize((int(zg.width * 0.8), int(zg.height * 0.8)), K.I.LANCZOS); y = 30
    L = [(zg, 50 + zg.width / 2, y + zg.height / 2, 0.0, kraj, False)]; y += zg.height + 12
    hp = 112; p = K.ploca(980, hp, 30, ON.PLAVA); p.alpha_composite(K.ploca(966, hp, 28, ON.BIJELA), (14, 0))
    K.pisi(K.D.Draw(p), 50, 76, T["pitanje"], 600, K.stane(T["pitanje"], 600, 57, 890), ON.TAMNA); L.append((p, W / 2, y + hp / 2, -0.5, kraj, True)); y += hp + 12
    for i, (_, _, _, od, oc) in enumerate(IGRACI):
        yy = y + RED / 2 + i * (RED + 10); vr = (-0.5, sek(od), sek(oc), kraj)
        for s in (0, 1, 2): L.append((red_igraca(K, i, T, s), W / 2, yy, vr[s], vr[s + 1] + (0.35 if s < 2 else 0), s == 0))      # sljedeće stanje pretopi se preko prethodnog
    c = cfg["poziv"]; k = K.poziv(c["naslov"], c["podnaslov"], c["domena"]); L.append((k, W / 2, 34 + k.height / 2, sek(c["od"]), None, True))
    print("NATPISI", cfg["ep"], "trajanje %.1f s" % (n / ON.FPS), "natpisi do y", max(y + 3 * RED + 20, 34 + k.height)); return KV, L


ON.pripremi = pripremi                                                   # i u usporednim procesima (učitaju ovu datoteku)


def config(jezik):
    T = TEKST[jezik]; return dict(ep="EP44", jezik=jezik, slicica=408, tekst=T, poziv=dict(naslov=T["naslov"], podnaslov=T["podnaslov"], domena="wieweit.com", od=KRAJ_KARTICA + 2))


if __name__ == "__main__": ON.glavna(config(sys.argv[sys.argv.index("--jezik") + 1] if "--jezik" in sys.argv else "hr"))
