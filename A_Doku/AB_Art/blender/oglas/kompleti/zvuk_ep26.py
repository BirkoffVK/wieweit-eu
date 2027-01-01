# zvuk_ep26.py (29. 12. 2026.) - zvuk za skeč EP26 Vuci, ne guraj!: efekti i crkutanje likova, bez glazbe (alati: zvuk_alati.py)
#   blender -b --factory-startup --python-exit-code 1 --python zvuk_ep26.py -- <radna mapa za WAV>
# Sličice su iz ključeva scene EP26_Kafic_Vrata_clean.blend i provjerene na gotovom videu (24 sl./s).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zvuk_alati as Z
VRATA, STOL, NJENA = -0.6, 0.1, 0.5                                       # mjesto u kadru
Z.pocetak(394, seed=26)


def koraci(popis, jacina, visina, ime=None):                              # popis: (sličica doskoka, mjesto)
    for i, (f, m) in enumerate(popis): Z.stavi(f, Z.korak(visina * (1.0 if i % 2 else 1.07)), jacina, m, ime=ime if i == 0 else None)


def kaze(kadar, lik, sto, jacina, mjesto): Z.stavi(kadar, Z.crkut(lik, sto), jacina, mjesto, 0.12, ime="%s: %s" % (lik.upper(), sto))


# 1. on udari u staklo i odbije se; ona se začudi
koraci([(10, VRATA), (18, VRATA)], 0.20, 0.95, "dođe do vrata")
Z.stavi(24, Z.staklo(), 0.62, VRATA, 0.25, ime="udari u staklo"); koraci([(32, VRATA), (35, VRATA)], 0.18, 0.95)
kaze(28, "srednji", "cudjenje", 0.26, VRATA)
Z.stavi(31, Z.grebe(0.38), 0.15, NJENA, ime="njezina stolica")
kaze(41, "cura", "pitanje", 0.26, NJENA)

# 2. gura svom snagom, vrata se ne miču; ona ustane i ide prema njemu
koraci([(47, VRATA), (51, VRATA)], 0.18, 0.95)
Z.stavi(56, Z.staklo(), 0.34, VRATA, 0.25, ime="opet u staklo")
kaze(58, "srednji", "napor", 0.27, VRATA)
koraci([(65, 0.45), (68, 0.45), (79, 0.35), (86, 0.25), (94, 0.1), (101, 0.0), (108, -0.1), (116, -0.25), (123, -0.3)], 0.20, 1.12, "ona hoda")
koraci([(84, -0.65), (89, -0.7), (93, -0.7), (97, -0.75), (101, -0.75), (105, -0.8), (109, -0.8), (113, -0.8)], 0.11, 0.9)
kaze(83, "srednji", "ljutnja", 0.26, -0.7)

# 3. namig, ona ga gleda; zalet i trk
Z.stavi(132, Z.zvoncic(), 0.18, -0.75, ime="namig")
kaze(136, "cura", "da", 0.24, -0.35)
kaze(143, "srednji", "zalet", 0.28, -0.75)
koraci([(156.5, -0.75), (160, -0.7), (163.5, -0.65), (167, -0.6), (170, -0.5)], 0.32, 1.0, "trk")

# 4. otvori mu u zadnji tren: proleti i prokliže
Z.stavi(159, Z.kuc(900, 55), 0.26, -0.45, ime="kvaka"); Z.stavi(160, Z.zamah(0.32, 300, 1500), 0.32, VRATA, ime="vrata se otvore")
Z.stavi(171, Z.proklizi(0.80), 0.30, -0.35, 0.2, ime="prokliže")
kaze(173, "srednji", "uzbuna", 0.36, -0.35)
Z.stavi(191, Z.korak(0.85), 0.36, -0.3, ime="stane")
Z.stavi(198, Z.zamah(0.75, 200, 600), 0.14, VRATA); Z.stavi(217, Z.klak(0.8), 0.26, VRATA, ime="vrata se zatvore")
koraci([(200, -0.3), (215, -0.2), (222, -0.15)], 0.22, 0.95)
kaze(222, "cura", "smijeh", 0.30, -0.4)

# 5. sjednu za stol
Z.stavi(235, Z.grebe(0.32), 0.20, 0.0, ime="izvuče stolicu")
koraci([(240, -0.4), (245, -0.4), (251, -0.4), (260, -0.3), (265, -0.2), (270, -0.1), (274, 0.0), (280, 0.1), (285, 0.3), (290, 0.4), (294, 0.5), (300, 0.5), (304, 0.45), (309, 0.45)], 0.18, 1.12)
koraci([(255, 0.0), (262, 0.05), (269, 0.05), (276, 0.05)], 0.18, 0.95)
Z.stavi(287, Z.karton(0.9), 0.26, STOL, ime="on sjedne"); Z.stavi(297, Z.grebe(0.36), 0.15, STOL)
Z.stavi(312, Z.zamah(0.28, 350, 1100), 0.18, STOL); Z.stavi(321, Z.taps(), 0.24, STOL, ime="namjesti šešir")
Z.stavi(333, Z.karton(1.05), 0.24, NJENA, ime="ona sjedne"); Z.stavi(339, Z.grebe(0.32), 0.13, NJENA)

# 6. mali razgovor za stolom: on kimne, ona odgovori i polako trepne
kaze(337, "srednji", "da", 0.28, STOL)
kaze(346, "cura", "veselje", 0.28, NJENA)
Z.stavi(357, Z.kuc(2100, 90), 0.14, NJENA, ime="spori treptaj"); Z.stavi(371, Z.kuc(2500, 90), 0.14, NJENA)

Z.zavrsi("Exx-Skecevi/EP26-Kafic_1080.mp4", sys.argv[sys.argv.index("--") + 1])
