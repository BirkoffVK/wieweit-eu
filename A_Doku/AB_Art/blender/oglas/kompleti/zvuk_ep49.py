# zvuk_ep49.py (29. 12. 2026.) - zvuk za oglas EP49 Brzina ili rijetkost (kafić): efekti i malo crkutanja, bez glazbe
#   blender -b --factory-startup --python-exit-code 1 --python zvuk_ep49.py -- <radna mapa za WAV>
# Samo hrvatski; ostali jezici: spoji_zvuk.py 49. Sličice su iz ep49_brzina.py i build_ep49.py, provjerene na gotovom videu (24 sl./s).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zvuk_alati as Z
ONA, ON, STOL = -0.5, 0.5, -0.15                                          # mjesto u kadru
Z.pocetak(408, seed=49)


def kaze(kadar, lik, sto, jacina, mjesto): Z.stavi(kadar, Z.crkut(lik, sto), jacina, mjesto, 0.12, ime="%s: %s" % (lik.upper(), sto))


# 1. on lupa po mobitelu, ona u miru pije kavu; on je prvi gotov
Z.stavi(3, Z.tapka(1.6, 13.0, 0.85), 0.32, ON, ime="on brzo tipka")
Z.stavi(22, Z.tanjur(1.35), 0.17, STOL, ime="ona digne šalicu")
Z.stavi(44, Z.kartica(1), 0.28, 0.0, 0.12, ime="najbrži odgovor, bus")
Z.stavi(49, Z.srk(0.5), 0.32, ONA, ime="ona srkne")
Z.stavi(54, Z.kuc(480, 60), 0.24, ON, ime="on odloži mobitel")
Z.stavi(68, Z.pop(300, 560, 0.10), 0.18, 0.0, 0.12, ime="natpis: ona još razmišlja")
Z.stavi(74, Z.tanjur(1.2), 0.17, STOL, ime="ona vrati šalicu")
Z.stavi(72, Z.zvoncic(), 0.18, ON, ime="on namigne")

# 2. ona ne žuri; on je već siguran u pobjedu
Z.stavi(98, Z.zamah(0.20, 350, 1000), 0.14, ONA, ime="ona uzme mobitel")
Z.stavi(119, Z.kuc(620, 60), 0.15, ONA, ime="ruka na bradu")
kaze(159, "srednji", "da", 0.32, ON)
Z.stavi(191, Z.tapka(0.12, 6.0, 1.15), 0.36, ONA, ime="ona dodirne jednom")

# 3. raketa
Z.stavi(204, Z.kartica(3), 0.36, 0.0, 0.12, ime="najrjeđi odgovor, raketa")
kaze(211, "cura", "veselje", 0.31, ONA)
Z.stavi(228, Z.zamah(0.22, 350, 1000), 0.13, ONA, ime="pokaže mu mobitel")
Z.stavi(253, Z.skripi(0.24, 240, 330), 0.15, ON, ime="on se trgne, stolica")
kaze(256, "srednji", "cudjenje", 0.33, ON)
Z.stavi(273, Z.zamah(0.24, 300, 1100), 0.18, ON, ime="ruke na glavu"); Z.stavi(279, Z.kuc(400, 60), 0.24, ON)

# 4. poziv; ona polako trepne i nasmiješi se
Z.stavi(308, Z.pop(320, 760, 0.12), 0.30, 0.0, 0.12, ime="poziv iskoči")
Z.stavi(328, Z.kuc(700, 60), 0.18, ONA, ime="ona trepne"); Z.stavi(341, Z.kuc(850, 60), 0.16, ONA)
Z.stavi(343, Z.zamah(0.24, 900, 280), 0.13, ON, ime="on spusti ruke")
kaze(362, "cura", "smijeh", 0.28, ONA)

Z.zavrsi("E49-Oglas-49/EP49-Oglas_hr_1080.mp4", sys.argv[sys.argv.index("--") + 1])
