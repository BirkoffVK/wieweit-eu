# zvuk_ep47.py (29. 12. 2026.) - zvuk za oglas EP47 Kočenje u busu (Učenje): efekti i malo crkutanja, bez glazbe
#   blender -b --factory-startup --python-exit-code 1 --python zvuk_ep47.py -- <radna mapa za WAV>
# Samo hrvatski; ostali jezici: spoji_zvuk.py 47. Sličice su iz ep47_kocenje.py i build_ep47.py, provjerene na gotovom videu (24 sl./s).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zvuk_alati as Z
ON, MALI = -0.2, 0.45                                                     # mjesto u kadru
Z.pocetak(408, seed=47)
s = lambda f: (f - 1) / 24.0


def kaze(kadar, lik, sto, jacina, mjesto): Z.stavi(kadar, Z.crkut(lik, sto), jacina, mjesto, 0.12, ime="%s: %s" % (lik.upper(), sto))


# 0. autobus: vozi, na 62-78 zakoči, stoji, od 172 opet kreće (isto kao ulica iza prozora)
Z.stavi(1, Z.bus_iznutra(17.0, ((0, 1.0), (s(62), 1.0), (s(78), 0.0), (s(172), 0.0), (s(222), 0.85), (17.0, 0.85))), 0.13, 0.0, 0.05, ime="autobus vozi")

# 1. pusti stup i tipka riječ
Z.stavi(13, Z.zamah(0.24, 700, 300), 0.12, ON, ime="pusti stup")
Z.stavi(26, Z.tapka(1.46, 9.0, 0.95), 0.32, ON, ime="tipka riječ")

# 2. kočenje: zanjiše se, promaši, uhvati stup
Z.stavi(62, Z.kocenje(0.75), 0.30, 0.0, ime="bus zakoči")
kaze(66, "srednji", "uzbuna", 0.33, ON)
Z.stavi(78, Z.zamah(0.24, 400, 1400), 0.22, ON, ime="maše po zraku"); Z.stavi(78, Z.uzdah_kocnice(), 0.16, 0.0)
Z.stavi(92, Z.stup(), 0.38, -0.6, ime="uhvati stup")
kaze(103, "mali", "cudjenje", 0.30, MALI)

# 3. ipak točno: stanicu dalje
Z.stavi(152, Z.kartica(3), 0.34, 0.0, 0.12, ime="točno")
kaze(177, "srednji", "veselje", 0.32, ON)
Z.stavi(178, Z.motoric(0.95, 150, 230, 15), 0.12, -0.1, ime="vlakić vozi")
Z.stavi(201, Z.zvoncic(), 0.20, 0.0, 0.12, ime="stanicu dalje")
Z.stavi(231, Z.zamah(0.24, 350, 1000), 0.16, 0.0, ime="digne ruku")
Z.stavi(247, Z.kuc(360, 50), 0.24, ON, ime="namjesti šešir")

# 4. poziv
Z.stavi(308, Z.pop(320, 760, 0.12), 0.30, 0.0, 0.12, ime="poziv iskoči")
kaze(344, "mali", "smijeh", 0.29, MALI)

Z.zavrsi("E47-Oglas-47/EP47-Oglas_hr_1080.mp4", sys.argv[sys.argv.index("--") + 1])
