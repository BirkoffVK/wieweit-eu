# zvuk_ep29.py (29. 12. 2026.) - zvuk za skeč EP29 Borba s hladnjakom: efekti i malo crkutanja, bez glazbe (alati: zvuk_alati.py)
#   blender -b --factory-startup --python-exit-code 1 --python zvuk_ep29.py -- <radna mapa za WAV>
# Sličice su iz ključeva scene EP29_Kuhinja_Hladnjak_clean.blend i provjerene na gotovom videu (24 sl./s).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zvuk_alati as Z
HL, STOL, SRED = -0.5, 0.35, -0.1                                         # mjesto u kadru
Z.pocetak(484, seed=29)


def koraci(popis, jacina, visina, ime=None):                              # popis: (sličica doskoka, mjesto)
    for i, (f, m) in enumerate(popis): Z.stavi(f, Z.korak(visina * (1.0 if i % 2 else 1.07)), jacina, m, ime=ime if i == 0 else None)


def kaze(kadar, lik, sto, jacina, mjesto): Z.stavi(kadar, Z.crkut(lik, sto), jacina, mjesto, 0.12, ime="%s: %s" % (lik.upper(), sto))


# 1. otvori hladnjak, torta je previsoko
koraci([(11, 0.1), (17, 0.0), (23, -0.15), (28, -0.3), (33, -0.35)], 0.20, 1.25, "mali dođe")
Z.stavi(44, Z.hladnjak(), 0.42, HL, ime="hladnjak")
Z.stavi(61, Z.suska(0.35), 0.24, HL, ime="posegne"); Z.stavi(84, Z.korak(1.1), 0.22, HL, ime="na pete")
kaze(107, "mali", "tuga", 0.28, -0.3)

# 2. stolica do hladnjaka, popne se i uzme tortu
koraci([(136, -0.2), (140, -0.1), (143, 0.0)], 0.20, 1.25)
Z.stavi(152, Z.klak(1.35), 0.24, 0.1, ime="digne stolicu"); koraci([(163, 0.0), (169, -0.1), (173, -0.15), (178, -0.2)], 0.17, 1.25)
Z.stavi(181, Z.klak(1.15), 0.32, -0.35, ime="spusti stolicu"); Z.stavi(183, Z.klak(1.35), 0.18, -0.35)
Z.stavi(202, Z.karton(1.25), 0.24, -0.35, ime="penje se"); Z.stavi(216, Z.karton(1.1), 0.30, -0.35)
Z.stavi(230, Z.tanjur(1.1), 0.24, HL, ime="uzme tortu")
koraci([(259, -0.2), (269, -0.1), (274, 0.0), (279, 0.1), (283, 0.15), (287, 0.2)], 0.20, 1.25, "siđe i nosi")
Z.stavi(303, Z.tanjur(0.95), 0.36, STOL, ime="torta na stol")

# 3. ponosan pred kamerom; srednji mu iza leđa tiho odnese tortu
kaze(317, "mali", "veselje", 0.30, 0.2)
koraci([(325, 0.15), (329, 0.0), (333, -0.05), (337, -0.05), (340, -0.05)], 0.18, 1.25)
koraci([(328, 0.75), (334, 0.65), (341, 0.45), (348, 0.3), (354, 0.25)], 0.12, 0.85, "srednji se šulja")
Z.stavi(374, Z.tanjur(1.05), 0.20, STOL, ime="uzme tortu")
Z.stavi(383, Z.zvoncic(), 0.17, 0.2, ime="namig")
koraci([(400, 0.25), (406, 0.35), (412, 0.55), (417, 0.75), (423, 0.85)], 0.12, 0.85)

# 4. okrene se: stol je prazan
koraci([(427, SRED), (429, SRED)], 0.18, 1.25)
kaze(428, "mali", "uzbuna", 0.34, SRED)
koraci([(457, SRED), (459, SRED)], 0.18, 1.25)
kaze(462, "mali", "tuga", 0.30, SRED)

Z.zavrsi("Exx-Skecevi/EP29-Kuhinja_1080.mp4", sys.argv[sys.argv.index("--") + 1])
