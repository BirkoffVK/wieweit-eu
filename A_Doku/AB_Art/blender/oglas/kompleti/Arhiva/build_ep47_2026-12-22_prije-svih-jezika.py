# build_ep47.py (22. 12. 2026.) - natpisi za EP47 "Kočenje u busu" (Učenje); alat i naredbe: oglas_natpisi.py
# Raspored: logo, kartica s riječju (linija 7, par jezika, odgovor se tipka i zapne kad bus zakoči, pa postane zelen), ispod traka linije
# sa zonama A1-B2 na kojoj vlakić nakon točnog odgovora ode TOČNO jednu stanicu dalje. Riječ: baza W-07-0152 (raskrižje = die Kreuzung).
# Mijenja se samo TEKST; 3D se ne renderira ponovno. Vremena su sličice 3D videa (24/s).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import oglas_natpisi as ON

TEKST = {
    "hr": dict(par="HR → DE", linija="Grad i priroda", rijec="raskrižje", odgovor="die Kreuzung", prije="Točan odgovor = stanicu dalje", poslije="Stanicu dalje!",
        naslov="Uči riječi usput - bez gramatike", podnaslov="Više od 5.000 riječi - prve lekcije besplatne"),
}
LINIJA, BOJA_LINIJE = "7", "#00968f"
TIPKA, TOCNO, VLAK = (26, 60), 152, (178, 200)                           # tipkanje; odgovor pozeleni; vlakić vozi
KRAJ_KARTICA, STANICA, OD_ST = 306, 8, 2                                 # 8 stanica, po dvije u zoni; vlakić kreće s prve u A2
sek = lambda f: (f - 1) / ON.FPS


def kartica(K, T, upisano, tocno):
    w, h = 980, 254; im = K.ploca(w, h, 40, ON.BIJELA, ON.ZELENA if tocno else BOJA_LINIJE, 12 if tocno else 7); d = K.D.Draw(im)
    im.alpha_composite(K.ploca(64, 64, 32, BOJA_LINIJE), (36, 26)); K.pisi(d, 68, 73, LINIJA, 700, 42, "#FFFFFF", "m")
    wp = int(K.sirina(T["par"], 700, 38)) + 52; im.alpha_composite(K.ploca(wp, 64, 32, ON.PLAVA), (w - 36 - wp, 26)); K.pisi(d, w - 36 - wp / 2, 72, T["par"], 700, 38, "#FFFFFF", "m")
    K.pisi(d, 118, 73, T["linija"], 600, K.stane(T["linija"], 600, 44, w - 36 - wp - 24 - 118), ON.TAMNA)
    K.pisi(d, 40, 192, T["rijec"], 700, K.stane(T["rijec"], 700, 66, 372), ON.TAMNA)
    px, pw = 440, 504; im.alpha_composite(K.ploca(pw, 112, 28, ON.ZELENA if tocno else (236, 241, 242, 255), None if tocno else ON.SIVA, 0 if tocno else 4), (px, 118))
    v = K.stane(T["odgovor"], 700, 62, pw - (130 if tocno else 60)); K.pisi(d, px + 28, 194, upisano, 700, v, "#FFFFFF" if tocno else ON.TAMNA)
    if tocno: d.line([(px + pw - 88, 176), (px + pw - 66, 200), (px + pw - 26, 150)], fill="#FFFFFF", width=13, joint="curve")
    else: x = px + 32 + K.sirina(upisano, 700, v); d.rectangle((x, 144, x + 5, 204), fill=ON.PLAVA)
    return im


X_ST = lambda i: 50 + 70 + i * (980 - 140) / (STANICA - 1)               # x stanice u kadru


def linija(K, T, gotova):
    w, h = 980, 244; im = K.ploca(w, h, 40, ON.BIJELA); d = K.D.Draw(im); y = 172; n = OD_ST + (1 if gotova else 0); x = lambda i: X_ST(i) - 50
    t = T["poslije" if gotova else "prije"]; K.pisi(d, w / 2, 54, t, 700, K.stane(t, 700, 44 if gotova else 40, w - 80), ON.ZELENA if gotova else ON.TAMNA, "m")
    d.line((x(0), y, x(STANICA - 1), y), fill="#C9D2D5", width=12); d.line((x(0), y, x(n), y), fill=BOJA_LINIJE, width=16)
    S = 3
    for i in range(STANICA):
        r = 17; q = K.ploca(2 * r * 1, 2 * r, r, BOJA_LINIJE if i <= n else "#FFFFFF", BOJA_LINIJE if i <= n else "#9AA8AD", 6); im.alpha_composite(q, (int(x(i)) - r, y - r))
    for j, z in enumerate(("A1", "A2", "B1", "B2")): K.pisi(d, (x(2 * j) + x(2 * j + 1)) / 2, y + 54, z, 700, 34, ON.TAMNA if j <= 1 else ON.SIVA, "m")
    return im


def pripremi(cfg, ver):
    K = ON.Kartice(1.0); T = cfg["tekst"]; n = cfg["slicica"]; KV = [float(i + 1) for i in range(n)]; kraj = sek(KRAJ_KARTICA); W = ON.W
    zg = K.zaglavlje(); zg = zg.resize((int(zg.width * 0.8), int(zg.height * 0.8)), K.I.LANCZOS); y = 34
    L = [(zg, W / 2, y + zg.height / 2, 0.0, kraj, False)]; y += zg.height + 16
    o = T["odgovor"]; m = max(1, len(o) - 3); kor = [(1, "")] + [(TIPKA[0] + (TIPKA[1] - TIPKA[0]) * i / m, o[:i + 1]) for i in range(m)]     # zapne na zadnja tri slova
    for i, (f, u) in enumerate(kor):
        k = kartica(K, T, u, False); do = sek(kor[i + 1][0]) if i + 1 < len(kor) else sek(TOCNO); L.append((k, W / 2, y + k.height / 2, sek(f) - 0.5, do + 0.5, False))
    k = kartica(K, T, o, True); L.append((k, W / 2, y + k.height / 2, sek(TOCNO), kraj, True)); y += k.height + 16
    for g in (False, True):
        k = linija(K, T, g); L.append((k, W / 2, y + k.height / 2, sek(VLAK[1]) if g else -0.5, kraj if g else sek(VLAK[1]) + 0.5, False))
    v = K.vozilo("zug", 88); a, b = X_ST(OD_ST), X_ST(OD_ST + 1)
    def xv(t): u = min(1.0, max(0.0, (t - sek(VLAK[0])) / (sek(VLAK[1]) - sek(VLAK[0])))); return a + (b - a) * u * u * (3 - 2 * u)
    L.append((v, xv, y + 172 - 8 - v.height / 2, -0.5, kraj, False))
    c = cfg["poziv"]; k = K.poziv(c["naslov"], c["podnaslov"], c["domena"]); L.append((k, W / 2, 40 + k.height / 2, sek(c["od"]), None, True))
    print("NATPISI", cfg["ep"], "trajanje %.1f s" % (n / ON.FPS), "natpisi do y", max(y + 244, 40 + k.height)); return KV, L


_nalijepi = ON.__dict__.get("_nalijepi_osnovni") or ON.nalijepi; ON._nalijepi_osnovni = _nalijepi


def nalijepi(kadar, L, t):
    """x smije biti funkcija vremena (vlakić); kartice istog mjesta: vrijedi samo zadnja koja je počela (inače bi se tipkanje udvojilo)"""
    zadnja = {}
    for i, l in enumerate(L):
        if not callable(l[1]) and l[3] is not None and t >= l[3] + (0.5 if not l[5] and l[3] != 0.0 else 0.0): zadnja[round(l[2])] = i
    aktivni = [l for i, l in enumerate(L) if callable(l[1]) or zadnja.get(round(l[2])) == i or (l[5] and t >= l[3])]
    return _nalijepi(kadar, [(k, x(t) if callable(x) else x, y, t0, t1, s) for k, x, y, t0, t1, s in aktivni], t)


ON.pripremi = pripremi; ON.nalijepi = nalijepi                           # i u usporednim procesima (učitaju ovu datoteku)


def config(jezik):
    T = TEKST[jezik]; return dict(ep="EP47", jezik=jezik, slicica=408, tekst=T, poziv=dict(naslov=T["naslov"], podnaslov=T["podnaslov"], domena="wieweit.com", od=KRAJ_KARTICA + 2))


if __name__ == "__main__": ON.glavna(config(sys.argv[sys.argv.index("--jezik") + 1] if "--jezik" in sys.argv else "hr"))
