# zvuk_ep13_v2.py (29. 12. 2026.) - zvuk za skeč EP13 Nepogrešivi strijelac: ver2: isti efekti kao zvuk_ep13.py i crkutanje likova, bez glazbe (alati: zvuk_alati.py)
#   blender -b --factory-startup --python-exit-code 1 --python zvuk_ep13_v2.py -- <radna mapa za WAV>
# Sličice su iz ključeva scene EP13_Ured_Strijelac_clean.blend i provjerene na gotovom videu (24 sl./s).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zvuk_alati as Z
LIK, POD, KOS = -0.15, 0.2, 0.0                                           # mjesto u kadru
Z.pocetak(324, seed=13)

# 1. bacanje: nacilja, zamahne, kuglica leti i padne na pola puta
Z.stavi(8, Z.suska(0.40), 0.34, LIK, ime="kuglica u ruci")
Z.stavi(38, Z.zamah(0.28, 300, 900), 0.20, LIK, ime="cilja")
Z.stavi(57, Z.zamah(0.42, 300, 1500), 0.30, LIK, ime="baci 1")
Z.stavi(66, Z.fuckalica(0.52, 1000, 420), 0.13, 0.05, ime="leti 1")
Z.stavi(79, Z.papir(), 0.42, POD, 0.25, ime="padne 1"); Z.stavi(87, Z.papir(1.15), 0.20, POD)
for f, a in ((90, 0.10), (93.5, 0.07), (97, 0.05)): Z.stavi(f, Z.papir(1.3), a, POD)                             # dokotrlja se
for f, v in ((93, 1.0), (99, 0.93), (106, 1.0), (112, 0.93), (119, 1.0), (125, 0.93)): Z.stavi(f, Z.korak(v), 0.26, LIK, ime="korak" if f == 93 else None)

# 2. bacanje: bliže, isto prekratko - koraci nakon njega su teži (ljut je)
Z.stavi(131, Z.suska(0.32), 0.44, LIK, ime="nova kuglica")
Z.stavi(149, Z.zamah(0.40, 320, 1650), 0.32, LIK, ime="baci 2")
Z.stavi(159, Z.fuckalica(0.52, 1120, 470), 0.14, 0.1, ime="leti 2")
Z.stavi(172, Z.papir(), 0.46, 0.25, 0.25, ime="padne 2"); Z.stavi(180, Z.papir(1.15), 0.22, 0.25); Z.stavi(183.5, Z.papir(1.3), 0.10, 0.25)
for f, v in ((186, 0.78), (193, 0.72), (200, 0.78), (206, 0.70)): Z.stavi(f, Z.korak(v), 0.46, LIK, ime="ljut korak" if f == 186 else None)

# 3. tik uz koš: ispruži ruku, dugo gleda (gotovo tišina) - pusti - pogodak
Z.stavi(213, Z.suska(0.32), 0.44, LIK, ime="treća kuglica")
Z.stavi(221, Z.zamah(0.26, 300, 900), 0.20, KOS, ime="ruka nad koš")
Z.stavi(261, Z.pop(700, 480, 0.06), 0.20, KOS, ime="pusti")
Z.stavi(262, Z.fuckalica(0.29, 900, 520), 0.10, KOS)
Z.stavi(269, Z.kosara(), 0.80, KOS, 0.3, ime="POGODAK")
Z.stavi(273, Z.zamah(0.34, 350, 1800), 0.36, 0.0, ime="ruke gore")
Z.stavi(280, Z.zvoncic(), 0.22, 0.0, ime="oduševljen")
Z.stavi(307, Z.zamah(0.30, 400, 1100), 0.22, 0.0, ime="ruke dolje")

# glasovi su na kraju da šum u odobrenim efektima ostane isti
def kaze(kadar, lik, sto, jacina, mjesto): Z.stavi(kadar, Z.crkut(lik, sto), jacina, mjesto, 0.12, ime="%s: %s" % (lik.upper(), sto))


kaze(84, "srednji", "tuga", 0.36, LIK)                  # prvi promašaj
kaze(186, "srednji", "ljutnja", 0.42, LIK)              # drugi promašaj
kaze(281, "srednji", "veselje", 0.46, 0.0)              # pogodak

Z.zavrsi("Exx-Skecevi/EP13-Ured_1080.mp4", sys.argv[sys.argv.index("--") + 1], "_ver2")
