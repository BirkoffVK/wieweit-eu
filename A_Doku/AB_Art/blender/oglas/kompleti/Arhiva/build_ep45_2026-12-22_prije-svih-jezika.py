# build_ep45.py (22. 12. 2026.) - natpisi za EP45 "Kratka pauza"; alat i naredbe: oglas_natpisi.py
# Raspored: logo, traka s rečenicom (mijenja se tri puta), ispod tri okrugle značke: zemlja, Interrail, Europa. Značka je siva dok vožnja
# nije gotova, a na kraju svakog tipkanja dobije zeleni rub i kvačicu. Sličice u značkama nemaju teksta ni zastave, vrijede za sve jezike.
# Mijenja se samo TEKST; 3D se ne renderira ponovno. Vremena su sličice 3D videa (24/s). Bez "3 minute": tri vožnje su 24 pitanja.
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import oglas_natpisi as ON

TEKST = {
    "hr": dict(recenice=("Popodne u uredu ...", "Kratka pauza za mozak!", "Gotovo za danas!"), znacke=("Zemlja", "Interrail", "Europa"),
        naslov="Kratka pauza bez skrolanja", podnaslov="3 besplatne vožnje svaki dan"),
}
RECENICE, ZNACKE = (1, 66, 236), (140, 184, 230)                         # kad počne koja rečenica; kad je koja vožnja gotova
KRAJ_KARTICA, PROMJER = 306, 250


def slicica(K, i, v):
    """0 = pribadača (zemlja), 1 = brzi vlak (Interrail), 2 = raketa u krugu od 12 zvjezdica (Europa); kvadrat v x v"""
    S = 4; im = K.I.new("RGBA", (v * S, v * S), (0, 0, 0, 0)); d = K.D.Draw(im); q = v * S
    if i == 0:
        c, y, r = q / 2, q * 0.38, q * 0.25; d.polygon([(c - r * 0.93, y + r * 0.38), (c + r * 0.93, y + r * 0.38), (c, q * 0.9)], fill="#D9383A")
        d.ellipse((c - r, y - r, c + r, y + r), fill="#D9383A"); d.ellipse((c - r * 0.42, y - r * 0.42, c + r * 0.42, y + r * 0.42), fill="#FFFFFF")
    if i == 2:
        for k in range(12):
            a = k * math.pi / 6; cx, cy, r = q / 2 + math.sin(a) * q * 0.44, q / 2 - math.cos(a) * q * 0.44, q * 0.05
            d.polygon([(cx + math.sin(j * math.pi / 5) * r * (1 if j % 2 == 0 else 0.42), cy - math.cos(j * math.pi / 5) * r * (1 if j % 2 == 0 else 0.42)) for j in range(10)], fill=ON.ZUTA)
    im = im.resize((v, v), K.I.LANCZOS)
    if i: ic = K.vozilo(("schnellzug", "rakete")[i - 1], int(v * (0.92, 0.6)[i - 1])); im.alpha_composite(ic, ((v - ic.width) // 2, (v - ic.height) // 2))
    return im


def znacka(K, i, T, gotova):
    w, P = 316, PROMJER; h = P + 74; im = K.I.new("RGBA", (w, h), (0, 0, 0, 0)); x = (w - P) // 2
    im.alpha_composite(K.ploca(P, P, P // 2, ON.BIJELA, ON.ZELENA if gotova else ON.SIVA, 14 if gotova else 7), (x, 0))
    v = int(P * 0.72); s = slicica(K, i, v)
    if not gotova:                                                       # još nije odvožena: siva i blijeda
        a = s.getchannel("A").point(lambda z: int(z * 0.45)); s = s.convert("L").convert("RGBA"); s.putalpha(a)
    im.alpha_composite(s, (x + (P - v) // 2, (P - v) // 2))
    im.alpha_composite(K.ploca(w, 62, 31, ON.ZELENA if gotova else ON.SIVA), (0, h - 62)); t = "%d/3 %s" % (i + 1, T["znacke"][i])
    K.pisi(K.D.Draw(im), w / 2, h - 18, t, 700, K.stane(t, 700, 40, w - 36), "#FFFFFF", "m")
    if gotova:
        k = K.ploca(84, 84, 42, ON.ZELENA, "#FFFFFF", 6); K.D.Draw(k).line([(24, 43), (37, 56), (61, 30)], fill="#FFFFFF", width=10, joint="curve")
        im.alpha_composite(k, (w - 88, 0))
    return im


def pripremi(cfg, ver):
    K = ON.Kartice(1.0); T = cfg["tekst"]; n = cfg["slicica"]; KV = [float(i + 1) for i in range(n)]; sek = lambda f: (f - 1) / ON.FPS; kraj = sek(KRAJ_KARTICA); W = ON.W
    zg = K.zaglavlje(); zg = zg.resize((int(zg.width * 0.8), int(zg.height * 0.8)), K.I.LANCZOS); y = 34
    L = [(zg, W / 2, y + zg.height / 2, 0.0, kraj, False)]; y += zg.height + 16
    hp = 124
    for j, r in enumerate(T["recenice"]):
        p = K.ploca(980, hp, 34, ON.BIJELA if j == 0 else ON.PLAVA); K.pisi(K.D.Draw(p), 490, 84, r, 700, K.stane(r, 700, 66, 900), ON.TAMNA if j == 0 else "#FFFFFF", "m")
        L.append((p, W / 2, y + hp / 2, sek(RECENICE[j]) - (0.5 if j == 0 else 0), sek(RECENICE[j + 1]) if j < 2 else kraj, True))
    y += hp + 22
    for i, f in enumerate(ZNACKE):
        for g in (False, True):
            z = znacka(K, i, T, g); L.append((z, W / 2 + (i - 1) * 332, y + z.height / 2, sek(f) if g else -0.5, kraj if g else sek(f) + 0.3, True))
    c = cfg["poziv"]; k = K.poziv(c["naslov"], c["podnaslov"], c["domena"]); L.append((k, W / 2, 40 + k.height / 2, sek(c["od"]), None, True))
    print("NATPISI", cfg["ep"], "trajanje %.1f s" % (n / ON.FPS), "natpisi do y", max(y + PROMJER + 74, 40 + k.height)); return KV, L


ON.pripremi = pripremi                                                   # i u usporednim procesima (učitaju ovu datoteku)


def config(jezik):
    T = TEKST[jezik]; return dict(ep="EP45", jezik=jezik, slicica=408, tekst=T, poziv=dict(naslov=T["naslov"], podnaslov=T["podnaslov"], domena="wieweit.com", od=KRAJ_KARTICA + 2))


if __name__ == "__main__": ON.glavna(config(sys.argv[sys.argv.index("--jezik") + 1] if "--jezik" in sys.argv else "hr"))
