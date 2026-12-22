# build_ep41.py (22. 12. 2026.) - natpisi za EP41 "Dijaspora: 1 pitanje, 2 jezika"; alat i naredbe: oglas_natpisi.py
# Raspored je vlastiti: dvije široke kartice jedna ispod druge, svaka s pitanjem na svom jeziku i odgovorom ispod njega.
# Mijenjaju se samo TEKST i KARTICE; 3D se ne renderira ponovno. Vremena su sličice 3D videa (24/s).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import oglas_natpisi as ON

# pitanje i odgovori: napisao Claude za ovaj oglas (Kresimir 22. 12.: svaki oglas ima svoje pitanje); kilometri iz V-41, dio B: isti put od oko 766 km -> bus +49 km, raketa +134 km
# 39 jezika = jezici sučelja u bazi 22. 12. 2026. (Geminijev tekst je imao 35)
KARTICE = [
    dict(jezik="HR", pitanje="Navedi nešto što ide u kofer.", odgovor="Čarape", vozilo="bus", naziv="autobus", km="+49 km", od=1, odg=52),
    dict(jezik="DE", pitanje="Nenne etwas, das in den Koffer kommt.", odgovor="Ajvar", vozilo="rakete", naziv="Rakete", km="+134 km", jak=True, od=10, odg=146),
]
KRAJ_KARTICA = 306
TEKST = dict(hr=dict(naslov="Igrajte zajedno na 39 jezika", podnaslov="3 besplatne vožnje svaki dan"))


def kartica(K, o, puna):
    """jezik i pitanje gore; ispod vozilo, odgovor i kilometri (puna) ili tri točke dok lik još tipka"""
    jak = puna and o.get("jak", False); h = 296; im = K.ploca(980, h, 40, ON.BIJELA, ON.ZUTA if jak else ON.PLAVA, 12 if jak else 6); d = K.D.Draw(im)
    im.alpha_composite(K.ploca(104, 64, 20, ON.PLAVA), (34, 30)); K.pisi(d, 86, 77, o["jezik"], 700, 42, "#FFFFFF", "m")
    K.pisi(d, 160, 80, o["pitanje"], 600, K.stane(o["pitanje"], 600, 48, 780), ON.TAMNA)
    d.line((36, 118, 944, 118), fill="#D5DBDC", width=4)
    if not puna:
        for i in range(3): d.ellipse((450 + i * 34, 196, 466 + i * 34, 212), fill=ON.SIVA)
        return im
    ic = K.vozilo(o["vozilo"], 146); im.alpha_composite(ic, (36 + (150 - ic.width) // 2, 202 - ic.height // 2))
    vk = 92 if jak else 78; K.pisi(d, 940, 232, o["km"], 700, vk, ON.ZELENA if jak else ON.TAMNA, "r")
    K.pisi(d, 210, 204, o["odgovor"], 700, K.stane(o["odgovor"], 700, 74, 940 - K.sirina(o["km"], 700, vk) - 250), ON.TAMNA)
    K.pisi(d, 210, 262, o["naziv"], 500, 44, ON.PLAVA); return im


def pripremi(cfg, ver):
    K = ON.Kartice(1.0); n = cfg["slicica"]; KV = [float(i + 1) for i in range(n)]; sek = lambda f: (f - 1) / ON.FPS; kraj = sek(KRAJ_KARTICA)
    zg = K.zaglavlje(); L = [(zg, 50 + zg.width / 2, ON.VRH + zg.height / 2, 0.0, sek(cfg["poziv"]["od"]), False)]; y = ON.VRH + zg.height + 18
    for o in KARTICE:
        a, b = kartica(K, o, False), kartica(K, o, True); s = y + a.height / 2
        L.append((a, ON.W / 2, s, sek(o["od"]) if o["od"] > 1 else -0.5, sek(o["odg"]) + 0.45, True)); L.append((b, ON.W / 2, s, sek(o["odg"]), kraj, True)); y += a.height + 18
    c = cfg["poziv"]; k = K.poziv(c["naslov"], c["podnaslov"], c["domena"]); L.append((k, ON.W / 2, ON.VRH + k.height / 2, sek(c["od"]), None, True))
    print("NATPISI", cfg["ep"], "trajanje %.1f s" % (n / ON.FPS), "natpisi do y", max(y - 18, ON.VRH + k.height)); return KV, L


ON.pripremi = pripremi                                                   # i u usporednim procesima (učitaju ovu datoteku)


def config(jezik):
    T = TEKST[jezik]; return dict(ep="EP41", jezik=jezik, slicica=408, poziv=dict(naslov=T["naslov"], podnaslov=T["podnaslov"], domena="wieweit.com", od=KRAJ_KARTICA + 2))


if __name__ == "__main__": ON.glavna(config(sys.argv[sys.argv.index("--jezik") + 1] if "--jezik" in sys.argv else "hr"))
