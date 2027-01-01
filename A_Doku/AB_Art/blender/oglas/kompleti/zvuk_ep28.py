# zvuk_ep28.py (29. 12. 2026.) - zvuk za skeč EP28 Cijeli kauč je moj: efekti i malo crkutanja, bez glazbe (alati: zvuk_alati.py)
#   blender -b --factory-startup --python-exit-code 1 --python zvuk_ep28.py -- <radna mapa za WAV>
# Sličice su iz ključeva scene EP28_Dnevni_Kauc_clean.blend i provjerene na gotovom videu (24 sl./s).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zvuk_alati as Z
KAUC, STOL, TV = -0.4, -0.1, 0.65                                         # mjesto u kadru
Z.pocetak(444, seed=28)


def koraci(popis, jacina, visina, ime=None):                              # popis: (sličica doskoka, mjesto)
    for i, (f, m) in enumerate(popis): Z.stavi(f, Z.korak(visina * (1.0 if i % 2 else 1.07)), jacina, m, ime=ime if i == 0 else None)


def kaze(kadar, lik, sto, jacina, mjesto): Z.stavi(kadar, Z.crkut(lik, sto), jacina, mjesto, 0.12, ime="%s: %s" % (lik.upper(), sto))


# 1. mali dođe, gurne ga, nema mjesta
koraci([(16, -0.8), (25, -0.8), (33, -0.75), (41, -0.7), (49, -0.6), (57, -0.5), (66, -0.45), (74, -0.4), (81, -0.35)], 0.20, 1.25, "mali dođe")
kaze(89, "mali", "pitanje", 0.27, -0.3)
Z.stavi(104, Z.karton_klizi(0.45), 0.24, KAUC, ime="gura jastuk")
kaze(114, "srednji", "ljutnja", 0.29, -0.6)

# 2. daljinski: uzme ga i ugasi televizor (namig se u kadru ne vidi, pa nema zvuka)
koraci([(162, -0.2), (170, -0.2), (178, STOL), (182, STOL)], 0.17, 1.25)
Z.stavi(205, Z.klak(1.7), 0.20, STOL, ime="uzme daljinski")
Z.stavi(241, Z.kuc(2400, 110), 0.30, STOL, ime="klik"); Z.stavi(243, Z.televizor(False), 0.34, TV, ime="TV se ugasi")
kaze(249, "srednji", "cudjenje", 0.32, -0.6)

# 3. srednji ustane i ode do televizora, mali mu skoči na mjesto
Z.stavi(261, Z.karton_klizi(0.45), 0.20, KAUC, ime="ustaje"); koraci([(272, 0.0), (287, 0.1), (304, 0.25), (312, 0.35), (320, 0.45), (328, 0.5)], 0.24, 0.92, "srednji hoda")
Z.stavi(305, Z.opruga(0.32), 0.26, STOL, ime="skoči"); Z.stavi(319, Z.kauc(), 0.52, KAUC, ime="na kauč")

# 4. opet klikne: televizor se upali, srednji ostane bez kauča
Z.stavi(342, Z.kuc(2400, 110), 0.30, KAUC, ime="klik"); Z.stavi(344, Z.televizor(True), 0.23, TV, ime="TV se upali")
koraci([(363, 0.45), (369, 0.45)], 0.22, 0.92)
Z.stavi(385, Z.zvoncic(), 0.17, -0.6, ime="namig")
kaze(418, "mali", "smijeh", 0.32, -0.6)

Z.zavrsi("Exx-Skecevi/EP28-Dnevni_1080.mp4", sys.argv[sys.argv.index("--") + 1])
