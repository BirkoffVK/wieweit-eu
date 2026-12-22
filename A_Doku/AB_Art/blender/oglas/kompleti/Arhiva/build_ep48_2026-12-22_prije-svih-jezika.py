# build_ep48.py (22. 12. 2026.) - natpisi za EP48 "Pobjegao im bus"; alat i naredbe: oglas_natpisi.py
# Raspored: logo, pitanje, ispod traka s pravilom, pa rezultat (raketa) kad pogode; kad bus ode, umjesto pitanja dosjetka "Bus? Otišao bez njih!".
# Pitanje i odgovor: baza, izdanje 03, 05.04.05 (Muzej Van Gogha = raketa). Mijenja se samo TEKST; 3D se ne renderira ponovno.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import oglas_natpisi as ON

TEKST = {
    "hr": dict(pitanje="Navedi svjetski poznati muzej u Europi.", pravilo="Što rjeđi odgovor, to dalje stigneš.", oznaka="Super rijetko!", odgovor="Muzej Van Gogha", naziv="Raketa!", km="+87 km",
        otisao="A bus? Otišao bez njih!", naslov="Pazi da ne propustiš stanicu!", podnaslov="3 besplatne vožnje svaki dan"),
}
POGODAK, OTISAO, KRAJ_KARTICA = 86, 232, 306                             # sličice 3D videa (24/s)
sek = lambda f: (f - 1) / ON.FPS


def rezultat(K, T):
    """kao K.rezultat, ali odgovor ima cijelu širinu (dulji nazivi ostaju čitljivi na mobitelu), a kilometri su u redu ispod"""
    im = K.ploca(980, 272, 40, ON.BIJELA, ON.ZUTA, 12); d = K.D.Draw(im); w = int(K.sirina(T["oznaka"], 700, 36)) + 48
    ic = K.vozilo("rakete", 200); im.alpha_composite(ic, (36, (272 - ic.height) // 2)); x = 264
    im.alpha_composite(K.ploca(w, 56, 28, ON.ZUTA), (x, 26)); K.pisi(d, x + w / 2, 67, T["oznaka"], 700, 36, "#111111", "m")
    K.pisi(d, x, 156, T["odgovor"], 700, K.stane(T["odgovor"], 700, 72, 940 - x), ON.TAMNA); K.pisi(d, 940, 238, T["km"], 700, 80, ON.ZELENA, "r")
    K.pisi(d, x, 234, T["naziv"], 500, K.stane(T["naziv"], 500, 50, 940 - x - 40 - K.sirina(T["km"], 700, 80)), ON.PLAVA)
    return im


def pripremi(cfg, ver):
    K = ON.Kartice(1.0); T = cfg["tekst"]; n = cfg["slicica"]; KV = [float(i + 1) for i in range(n)]; kraj = sek(KRAJ_KARTICA); W = ON.W
    zg = K.zaglavlje(); zg = zg.resize((int(zg.width * 0.8), int(zg.height * 0.8)), K.I.LANCZOS); y = 34
    L = [(zg, W / 2, y + zg.height / 2, 0.0, kraj, False)]; y += zg.height + 16
    p = K.pitanje(T["pitanje"]); L.append((p, W / 2, y + p.height / 2, -0.5, sek(OTISAO), True))
    b = K.ploca(980, 150, 36, ON.ZUTA); K.pisi(K.D.Draw(b), 490, 98, T["otisao"], 700, K.stane(T["otisao"], 700, 68, 900), "#111111", "m"); L.append((b, W / 2, y + p.height / 2, sek(OTISAO), kraj, True)); y += p.height + 16
    k = K.traka(T["pravilo"]); L.append((k, W / 2, y + k.height / 2, -0.5, sek(POGODAK), True))
    k = rezultat(K, T); L.append((k, W / 2, y + k.height / 2, sek(POGODAK), kraj, True)); y += k.height
    c = cfg["poziv"]; k = K.poziv(c["naslov"], c["podnaslov"], c["domena"]); L.append((k, W / 2, 40 + k.height / 2, sek(c["od"]), None, True))
    print("NATPISI", cfg["ep"], "trajanje %.1f s" % (n / ON.FPS), "natpisi do y", max(y, 40 + k.height)); return KV, L


ON.pripremi = pripremi                                                   # i u usporednim procesima (učitaju ovu datoteku)


def config(jezik):
    T = TEKST[jezik]; return dict(ep="EP48", jezik=jezik, slicica=408, tekst=T, poziv=dict(naslov=T["naslov"], podnaslov=T["podnaslov"], domena="wieweit.com", od=KRAJ_KARTICA + 2))


if __name__ == "__main__": ON.glavna(config(sys.argv[sys.argv.index("--jezik") + 1] if "--jezik" in sys.argv else "hr"))
