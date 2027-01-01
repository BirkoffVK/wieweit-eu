# zvuk_ep42.py (29. 12. 2026.) - zvuk za oglas EP42 Obiteljska piramida (kauč, četvero tipka, mali pobijedi): efekti i malo crkutanja, bez glazbe
#   blender -b --factory-startup --python-exit-code 1 --python zvuk_ep42.py -- <radna mapa za WAV>
# Samo hrvatski; ostali jezici: spoji_zvuk.py 42. Sličice su iz ep42_obitelj.py i build_ep42.py, provjerene na gotovom videu (24 sl./s).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zvuk_alati as Z
TATA, BAKA, MAMA, MALI = -0.6, 0.1, 0.6, -0.05                            # mjesto u kadru
Z.pocetak(408, seed=42)


def kaze(kadar, lik, sto, jacina, mjesto): Z.stavi(kadar, Z.crkut(lik, sto), jacina, mjesto, 0.12, ime="%s: %s" % (lik.upper(), sto))


# 1. svi tipkaju; kako tko završi, kucaja je sve manje, na kraju ostane samo mali
for ime, od, do, brzina, visina, jacina, m in (("tata tipka", 4, 62, 8.0, 0.80, 0.24, TATA), ("mama tipka", 10, 86, 5.5, 1.10, 0.19, MAMA),
                                              ("baka tipka", 6, 110, 4.0, 0.95, 0.15, BAKA), ("mali tipka", 12, 146, 4.5, 1.30, 0.28, MALI)):
    Z.stavi(od, Z.tapka((do - od) / 24.0, brzina, visina), jacina, m, ime=ime)

# 2. rezultati redom: tata, mama, baka; svaki odloži svoj mobitel
Z.stavi(72, Z.kartica(1), 0.28, -0.3, 0.12, ime="kartica tata, autobus")
kaze(79, "srednji", "da", 0.31, TATA)
Z.stavi(92, Z.kuc(520, 60), 0.18, TATA, ime="odloži mobitel")
Z.stavi(96, Z.kartica(2), 0.28, 0.3, 0.12, ime="kartica mama, auto")
Z.stavi(116, Z.kuc(560, 60), 0.16, MAMA)
Z.stavi(120, Z.kartica(2), 0.28, -0.3, 0.12, ime="kartica baka, vlak")

# 3. mali: raketa; slavi, odrasli redom ruke na glavu, usta i oči
Z.stavi(157, Z.kuc(400, 70), 0.24, MALI, ime="odloži tablet")
Z.stavi(160, Z.kartica(3), 0.36, 0.3, 0.12, ime="kartica mali, raketa")
Z.stavi(171, Z.zamah(0.22, 400, 1500), 0.20, MALI, ime="mali digne ruke")
kaze(174, "mali", "veselje", 0.35, MALI)
for f, m, v in ((182, TATA, 380), (188, MAMA, 460), (194, BAKA, 420)):
    Z.stavi(f, Z.zamah(0.20, 300, 1000), 0.17, m, ime="tata, ruke na glavu" if m == TATA else None); Z.stavi(f + 7, Z.kuc(v, 60), 0.22, m)
kaze(221, "srednji", "ljutnja", 0.31, TATA)
Z.stavi(259, Z.kuc(900, 70), 0.17, MALI, ime="mali mrdne ušima"); Z.stavi(264, Z.kuc(1050, 70), 0.15, MALI)
Z.stavi(290, Z.zamah(0.22, 900, 300), 0.12, BAKA)

# 4. poziv
Z.stavi(308, Z.pop(320, 760, 0.12), 0.30, 0.0, 0.12, ime="poziv iskoči")
Z.stavi(324, Z.zamah(0.24, 900, 280), 0.14, TATA, ime="tata spusti ruke")
kaze(348, "mali", "smijeh", 0.27, MALI)

Z.zavrsi("E42-Oglas-42/EP42-Oglas_hr_1080.mp4", sys.argv[sys.argv.index("--") + 1])
