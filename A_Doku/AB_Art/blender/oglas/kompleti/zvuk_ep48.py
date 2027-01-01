# zvuk_ep48.py (29. 12. 2026.) - zvuk za oglas EP48 Pobjegao im bus (stajalište): efekti i malo crkutanja, bez glazbe
#   blender -b --factory-startup --python-exit-code 1 --python zvuk_ep48.py -- <radna mapa za WAV>
# Samo hrvatski; ostali jezici: spoji_zvuk.py 48. Sličice su iz ep48_bus.py i build_ep48.py, provjerene na gotovom videu (24 sl./s).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import zvuk_alati as Z
ON, MALI = -0.4, 0.5                                                      # mjesto u kadru
Z.pocetak(408, seed=48)


def kaze(kadar, lik, sto, jacina, mjesto): Z.stavi(kadar, Z.crkut(lik, sto), jacina, mjesto, 0.12, ime="%s: %s" % (lik.upper(), sto))


# 0. autobus iza njih: dođe slijeva (104-146), stoji, ode udesno (178-226); isti zvuk na dvije strane, udio se seli s lijeve na desnu
s = lambda f: (f - 104) / 24.0; SEK = s(246)
bus = Z.bus_iznutra(SEK, ((0, 1.0), (s(146), 0.0), (s(178), 0.0), (s(226), 1.0), (SEK, 1.0)))
u = np.arange(len(bus)) / Z.SR
blizu = np.interp(u, [s(f) for f in (104, 118, 146, 152, 176, 204, 218, 232, 246)], (0.12, 1.0, 0.9, 0.55, 0.6, 1.0, 0.7, 0.15, 0.0))
desno = np.interp(u, [s(f) for f in (104, 146, 178, 222)], (0.0, 0.5, 0.5, 1.0))
Z.stavi(104, bus * blizu * np.sqrt(1 - desno), 0.24, -0.8, 0.10, ime="bus dolazi"); Z.stavi(104, bus * blizu * np.sqrt(desno), 0.24, 0.8, 0.10)
Z.stavi(134, Z.kocenje(0.50), 0.07, -0.2, 0.25, ime="bus koči"); Z.stavi(146, Z.uzdah_kocnice(), 0.24, 0.0, ime="bus stane")
Z.stavi(174, Z.uzdah_kocnice(), 0.20, 0.1, ime="bus kreće")

# 1. čeka, pogleda na sat, izvadi mobitel, tipka
Z.stavi(4, Z.zamah(0.20, 350, 1000), 0.14, ON, ime="pogleda na sat")
Z.stavi(47, Z.zamah(0.20, 400, 1200), 0.14, ON, ime="izvadi mobitel")
Z.stavi(57, Z.tapka(1.1, 9.0, 0.95), 0.32, ON, ime="tipka")

# 2. raketa! slave, a bus dođe i ode
Z.stavi(86, Z.kartica(3), 0.36, 0.0, 0.12, ime="super rijetko, raketa")
kaze(92, "mali", "veselje", 0.33, MALI)
for f in (100, 110, 120, 130, 178, 188, 198, 208): Z.stavi(f, Z.korak(1.25), 0.17, MALI, ime="mali doskoči" if f == 100 else None)
Z.stavi(171, Z.zamah(0.22, 350, 1400), 0.16, ON, ime="opet slavi")
kaze(180, "srednji", "veselje", 0.32, ON)

# 3. tišina, pa shvati
Z.stavi(216, Z.zamah(0.20, 900, 350), 0.12, ON, ime="spremi mobitel")
Z.stavi(232, Z.pop(560, 280, 0.14), 0.24, 0.0, 0.12, ime="natpis: otišao bez njih")
Z.stavi(249, Z.korak(1.0), 0.24, ON, ime="trzne se"); Z.stavi(252, Z.korak(1.07), 0.20, ON)
kaze(250, "srednji", "cudjenje", 0.33, ON)
Z.stavi(266, Z.zamah(0.24, 300, 1100), 0.18, ON, ime="ruke na glavu"); Z.stavi(271, Z.kuc(400, 60), 0.24, ON)

# 4. poziv; mali slegne ramenima
Z.stavi(308, Z.pop(320, 760, 0.12), 0.30, 0.0, 0.12, ime="poziv iskoči")
Z.stavi(323, Z.zamah(0.20, 400, 1000), 0.12, MALI, ime="slegne ramenima")
kaze(327, "mali", "pitanje", 0.32, MALI)
Z.stavi(334, Z.zamah(0.24, 900, 280), 0.12, ON, ime="spusti ruke")
kaze(364, "srednji", "ljutnja", 0.29, ON)

Z.zavrsi("E48-Oglas-48/EP48-Oglas_hr_1080.mp4", sys.argv[sys.argv.index("--") + 1])
