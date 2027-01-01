# zvuk_ep44.py (29. 12. 2026.) - zvuk za oglas EP44 Tko poznaje susjede (kviz: tri dugmeta, bus, auto, raketa): efekti i malo crkutanja, bez glazbe
#   blender -b --factory-startup --python-exit-code 1 --python zvuk_ep44.py -- <radna mapa za WAV>
# Samo hrvatski; ostali jezici: spoji_zvuk.py 44. Sličice su iz ep44_susjedi.py i build_ep44.py, provjerene na gotovom videu (24 sl./s).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zvuk_alati as Z
ON, MALI, ONA = -0.5, 0.0, 0.5                                            # mjesto u kadru
Z.pocetak(408, seed=44)


def kaze(kadar, lik, sto, jacina, mjesto): Z.stavi(kadar, Z.crkut(lik, sto), jacina, mjesto, 0.12, ime="%s: %s" % (lik.upper(), sto))


# 1. on: namig, plavo dugme, autobus se jedva makne
Z.stavi(10, Z.zvoncic(), 0.17, ON, ime="namig")
Z.stavi(37, Z.dugme(0.9, 0.25), 0.34, ON, 0.12, ime="plavo dugme")
Z.stavi(39, Z.motoric(0.55, 62, 90, 11), 0.15, -0.4, ime="autobus krene")
Z.stavi(51, Z.uzdah_kocnice(), 0.20, -0.4, ime="autobus stane")
Z.stavi(56, Z.kartica(1), 0.28, 0.0, 0.12, ime="često")
kaze(64, "srednji", "tuga", 0.30, ON)

# 2. mali: zeleno dugme, auto do trećine, poskakuje
Z.stavi(87, Z.dugme(1.1, 0.21), 0.34, MALI, 0.12, ime="zeleno dugme")
Z.stavi(89, Z.motoric(1.5, 105, 185, 17), 0.13, -0.2, ime="auto vozi")
kaze(103, "mali", "veselje", 0.32, MALI)
for f in (113, 124, 135): Z.stavi(f, Z.korak(1.25), 0.15, MALI, ime="mali doskoči" if f == 113 else None)
Z.stavi(126, Z.kartica(2), 0.28, 0.0, 0.12, ime="rijetko")

# 3. ona: crveno dugme, raketa preko cijele karte
Z.stavi(165, Z.dugme(1.0, 0.29), 0.36, ONA, 0.12, ime="crveno dugme")
Z.stavi(167, Z.raketa(0.46, 1.79), 0.34, 0.0, 0.25, ime="raketa")
Z.stavi(221, Z.kuc(300, 45), 0.26, 0.5, ime="raketa sleti")
Z.stavi(223, Z.kartica(3), 0.36, 0.0, 0.12, ime="super rijetko")
kaze(230, "cura", "veselje", 0.32, ONA)
Z.stavi(231, Z.zamah(0.24, 300, 1000), 0.15, ON, ime="ruke na glavu"); Z.stavi(237, Z.kuc(400, 60), 0.20, ON)
for f in (238, 249): Z.stavi(f, Z.korak(1.25), 0.13, MALI)

# 4. poziv; on na kraju gunđa u kameru
Z.stavi(308, Z.pop(320, 760, 0.12), 0.30, 0.0, 0.12, ime="poziv iskoči")
Z.stavi(339, Z.zamah(0.24, 900, 280), 0.15, ON, ime="spusti ruke")
kaze(356, "srednji", "ljutnja", 0.29, ON)
Z.stavi(372, Z.kuc(900, 70), 0.15, MALI, ime="mali mrdne ušima"); Z.stavi(376, Z.kuc(1050, 70), 0.13, MALI)

Z.zavrsi("E44-Oglas-44/EP44-Oglas_hr_1080.mp4", sys.argv[sys.argv.index("--") + 1])
