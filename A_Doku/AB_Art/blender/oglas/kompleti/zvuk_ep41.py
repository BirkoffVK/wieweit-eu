# zvuk_ep41.py (29. 12. 2026.) - zvuk za oglas EP41 Dijaspora (čekaonica, dva mobitela): efekti i malo crkutanja, bez glazbe (alati: zvuk_alati.py)
#   blender -b --factory-startup --python-exit-code 1 --python zvuk_ep41.py -- <radna mapa za WAV>
# Samo hrvatski; ostali jezici: spoji_zvuk.py 41. Sličice su iz ep41_dijaspora.py i provjerene na gotovom videu (24 sl./s).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zvuk_alati as Z
ON, ONA, SRED = -0.55, 0.5, -0.1                                          # mjesto u kadru
Z.pocetak(408, seed=41)


def kaze(kadar, lik, sto, jacina, mjesto): Z.stavi(kadar, Z.crkut(lik, sto), jacina, mjesto, 0.12, ime="%s: %s" % (lik.upper(), sto))


# 1. on pokaže na nju i namigne, pa brzo utipka svoj odgovor
Z.stavi(5, Z.zamah(0.22, 300, 1100), 0.16, ON, ime="ispruži ruku")
Z.stavi(10, Z.pop(300, 560, 0.09), 0.20, 0.0, 0.12, ime="druga kartica")
Z.stavi(13, Z.zvoncic(), 0.17, ON, ime="namig")
Z.stavi(29, Z.tapka(0.92, 11.0), 0.32, ON, ime="on tipka")
Z.stavi(52, Z.kartica(1), 0.30, 0.0, 0.12, ime="kartica autobus")

# 2. pokaže joj mobitel, ona mirno pogleda i sporo trepne
Z.stavi(58, Z.zamah(0.24, 350, 1200), 0.17, SRED, ime="pokaže mobitel")
kaze(67, "srednji", "da", 0.32, ON)
Z.stavi(97, Z.kuc(700, 60), 0.17, ONA, ime="trepne"); Z.stavi(110, Z.kuc(850, 60), 0.15, ONA)

# 3. ona utipka svoj: raketa, slavi, on se trgne pa naljuti
Z.stavi(124, Z.tapka(0.78, 6.0, 1.15), 0.33, ONA, ime="ona tipka")
Z.stavi(146, Z.kartica(3), 0.36, 0.0, 0.12, ime="kartica raketa")
Z.stavi(149, Z.skripi(0.26, 240, 330), 0.15, ON, ime="on se trgne, sjedalo")
Z.stavi(151, Z.zamah(0.24, 400, 1500), 0.20, ONA, ime="digne ruke")
kaze(158, "cura", "veselje", 0.33, ONA)
Z.stavi(189, Z.skripi(0.30, 300, 190), 0.14, ON, ime="pogrbi se, sjedalo")
kaze(196, "srednji", "ljutnja", 0.31, ON)
kaze(236, "cura", "smijeh", 0.27, ONA)

# 4. poziv
Z.stavi(308, Z.pop(320, 760, 0.12), 0.30, 0.0, 0.12, ime="poziv iskoči")
Z.stavi(335, Z.kuc(900, 70), 0.17, ON, ime="on mrdne ušima"); Z.stavi(339, Z.kuc(1050, 70), 0.15, ON)

Z.zavrsi("E41-Oglas-41/EP41-Oglas_hr_1080.mp4", sys.argv[sys.argv.index("--") + 1])
