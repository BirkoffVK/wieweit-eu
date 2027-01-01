# zvuk_ep43.py (29. 12. 2026.) - zvuk za oglas EP43 Dvoboj za zadnji muffin (kafić, duel): efekti i malo crkutanja, bez glazbe
#   blender -b --factory-startup --python-exit-code 1 --python zvuk_ep43.py -- <radna mapa za WAV>
# Samo hrvatski; ostali jezici: spoji_zvuk.py 43. Sličice su iz ep43_dvoboj.py i build_ep43.py, provjerene na gotovom videu (24 sl./s).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zvuk_alati as Z
ON, ONA, SRED = -0.5, 0.5, 0.0                                            # mjesto u kadru
Z.pocetak(408, seed=43)


def kaze(kadar, lik, sto, jacina, mjesto): Z.stavi(kadar, Z.crkut(lik, sto), jacina, mjesto, 0.12, ime="%s: %s" % (lik.upper(), sto))


# 1. oboje tipkaju: on brzo i gotov prvi, ona mirno do kraja
Z.stavi(3, Z.tapka(1.54, 11.0, 0.85), 0.27, ON, ime="on tipka")
Z.stavi(6, Z.tapka(5.0, 5.0, 1.15), 0.24, ONA, ime="ona tipka")
Z.stavi(42, Z.traka(0.67, 330, 440), 0.22, -0.2, 0.12, ime="njegova traka")
Z.stavi(55, Z.kuc(480, 60), 0.24, ON, ime="on odloži mobitel")
Z.stavi(68, Z.zvoncic(), 0.17, ON, ime="namig")
kaze(90, "srednji", "da", 0.31, ON)
Z.stavi(99, Z.zamah(0.26, 300, 900), 0.15, ON, ime="posegne za muffinom")

# 2. ona odloži mobitel: netočno njemu, točno njoj
Z.stavi(141, Z.kuc(540, 60), 0.24, ONA, ime="ona odloži mobitel")
Z.stavi(146, Z.netocno(), 0.26, -0.3, 0.12, ime="netočno")
Z.stavi(150, Z.traka(0.52, 440, 988), 0.24, 0.2, 0.12, ime="njezina traka")
Z.stavi(163, Z.kartica(3), 0.32, 0.3, 0.12, ime="točno, raketa")
Z.stavi(176, Z.kuc(700, 60), 0.15, ONA, ime="trepne"); Z.stavi(187, Z.kuc(850, 60), 0.13, ONA)

# 3. odvuče mu muffin ispred nosa
Z.stavi(228, Z.grebe(0.75), 0.15, SRED, ime="tanjurić klizi")
Z.stavi(248, Z.tanjur(1.0), 0.32, 0.3, ime="tanjurić stane")
Z.stavi(237, Z.skripi(0.24, 240, 330), 0.15, ON, ime="on se trgne, stolica")
kaze(241, "srednji", "cudjenje", 0.33, ON)
Z.stavi(258, Z.zamah(0.22, 300, 1100), 0.18, ON, ime="ruke na glavu"); Z.stavi(265, Z.kuc(400, 60), 0.22, ON)
kaze(270, "srednji", "ljutnja", 0.31, ON)

# 4. poziv
Z.stavi(308, Z.pop(320, 760, 0.12), 0.30, 0.0, 0.12, ime="poziv iskoči")
Z.stavi(332, Z.zamah(0.24, 900, 280), 0.15, ON, ime="spusti ruke"); Z.stavi(341, Z.kuc(380, 60), 0.20, ON)
kaze(352, "cura", "smijeh", 0.27, ONA)

Z.zavrsi("E43-Oglas-43/EP43-Oglas_hr_1080.mp4", sys.argv[sys.argv.index("--") + 1])
