# zvuk_ep14_v2.py (29. 12. 2026.) - zvuk za skeč EP14 Gost za šankom: ver2: isti efekti kao zvuk_ep14.py i crkutanje likova, bez glazbe (alati: zvuk_alati.py)
#   blender -b --factory-startup --python-exit-code 1 --python zvuk_ep14_v2.py -- <radna mapa za WAV>
# Sličice su iz ključeva scene EP14_Kafic_Gost_clean.blend i provjerene na gotovom videu (24 sl./s).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zvuk_alati as Z
ONA, PULT, LIJEVO = 0.4, -0.2, -0.55                                      # mjesto u kadru
Z.pocetak(661, seed=14)


def koraci(popis, jacina, visina, ime=None):                              # popis: (sličica doskoka, mjesto); noge naizmjence
    for i, (f, m) in enumerate(popis): Z.stavi(f, Z.korak(visina * (1.0 if i % 2 else 1.07)), jacina, m, ime=ime if i == 0 else None)


# 1. dođe do pulta, propne se - ne vidi muffin
koraci([(12, -0.6), (19, -0.55), (26, -0.5), (33, -0.4), (40, -0.3), (46, PULT)], 0.24, 1.25, "koraci do pulta")
Z.stavi(49, Z.skripi(0.32, 380, 560, 16), 0.16, PULT, ime="propne se"); Z.stavi(77, Z.korak(1.15), 0.24, PULT, ime="spusti se")
Z.stavi(82, Z.zamah(0.30, 180, 480), 0.22, PULT, ime="razočaran")
Z.stavi(94, Z.pop(600, 1400), 0.26, PULT, 0.25, ime="ideja 1")
Z.stavi(105, Z.zamah(0.26, 350, 1100), 0.20, PULT)

# 2. prva kutija
koraci([(126, PULT), (130, PULT), (140, -0.15), (145, -0.1), (151, -0.1), (156, -0.1)], 0.24, 1.25)
Z.stavi(166, Z.karton_klizi(0.42), 0.34, 0.0, ime="digne kutiju 1")
Z.stavi(187, Z.zvoncic(), 0.20, ONA, ime="namig")
koraci([(207, -0.1), (214, -0.1), (224, -0.2), (232, -0.4), (238, -0.6), (243, -0.6), (249, -0.55), (256, -0.5)], 0.28, 1.0, "nosi kutiju 1")
Z.stavi(265, Z.karton(0.95), 0.52, -0.35, 0.25, ime="spusti kutiju 1")
Z.stavi(284, Z.karton(1.15), 0.30, -0.3, ime="stane na nju"); Z.stavi(289, Z.skripi(0.36, 240, 330, 12), 0.12, -0.3); Z.stavi(303, Z.karton(1.25), 0.32, -0.3)
Z.stavi(325, Z.skripi(0.28, 380, 540, 16), 0.16, PULT, ime="opet se propne"); Z.stavi(341, Z.karton(1.2), 0.22, PULT)
Z.stavi(345, Z.zamah(0.30, 180, 480), 0.22, PULT, ime="opet razočaran")
Z.stavi(357, Z.zamah(0.26, 350, 1100), 0.18, PULT)
Z.stavi(378, Z.pop(600, 1400), 0.28, PULT, 0.25, ime="ideja 2")

# 3. druga kutija
Z.stavi(391, Z.zamah(0.36, 300, 900), 0.18, PULT); Z.stavi(406, Z.korak(1.0), 0.38, -0.35, ime="siđe")
koraci([(419, -0.35), (425, -0.3), (430, -0.2), (436, -0.1), (441, -0.05)], 0.24, 1.25)
Z.stavi(448, Z.karton_klizi(0.42), 0.34, 0.15, ime="digne kutiju 2")
koraci([(488, 0.1), (496, 0.05), (507, 0.0), (514, -0.1), (522, -0.3), (527, -0.45), (533, -0.55), (539, -0.55)], 0.28, 1.0, "nosi kutiju 2")
Z.stavi(556, Z.karton(1.15), 0.54, -0.3, 0.25, ime="kutija na kutiju")

# 4. penje se: svaka stepenica zvuči više - pa muffin
Z.stavi(574, Z.karton(1.15), 0.30, -0.35, ime="stepenica 1"); Z.stavi(590, Z.karton(1.3), 0.33, -0.3, ime="stepenica 2")
Z.stavi(598, Z.skripi(0.28, 260, 360, 12), 0.12, -0.2); Z.stavi(605, Z.karton(1.5), 0.36, -0.2, ime="stepenica 3"); Z.stavi(615, Z.karton(1.7), 0.40, PULT, ime="gore je")
Z.stavi(619, Z.zvoncic(), 0.34, 0.0, 0.3, ime="VIDI MUFFIN"); Z.stavi(620.5, Z.zamah(0.34, 400, 1800), 0.26, 0.0)
Z.stavi(638, Z.zamah(0.26, 350, 1100), 0.18, 0.0, ime="pogleda nju")

# glasovi su na kraju da šum u odobrenim efektima ostane isti
def kaze(kadar, lik, sto, jacina, mjesto): Z.stavi(kadar, Z.crkut(lik, sto), jacina, mjesto, 0.12, ime="%s: %s" % (lik.upper(), sto))


kaze(84, "mali", "tuga", 0.29, PULT)                    # ne vidi muffin
kaze(178, "cura", "cudjenje", 0.34, ONA)                # shvati što radi, pa namigne
kaze(621, "mali", "veselje", 0.34, 0.0)                 # vidi muffin
kaze(643, "cura", "smijeh", 0.36, ONA)                  # razveseli se s njim

Z.zavrsi("Exx-Skecevi/EP14-Kafic_1080.mp4", sys.argv[sys.argv.index("--") + 1], "_ver2")
