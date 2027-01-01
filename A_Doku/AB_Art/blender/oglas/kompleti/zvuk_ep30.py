# zvuk_ep30.py (29. 12. 2026.) - zvuk za skeč EP30 Senzor u mraku: efekti i malo crkutanja, bez glazbe (alati: zvuk_alati.py)
#   blender -b --factory-startup --python-exit-code 1 --python zvuk_ep30.py -- <radna mapa za WAV>
# Sličice su iz ključeva scene EP30_Ured_Senzor_clean.blend i provjerene na gotovom videu (24 sl./s).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zvuk_alati as Z
ON, LAMPA, ONA, ZID = -0.65, 0.05, 0.5, 0.8                               # mjesto u kadru
Z.pocetak(408, seed=30)


def kaze(kadar, lik, sto, jacina, mjesto): Z.stavi(kadar, Z.crkut(lik, sto), jacina, mjesto, 0.12, ime="%s: %s" % (lik.upper(), sto))


# 1. oboje tipkaju, svjetlo se ugasi i tipkanje stane
Z.stavi(1, Z.tipkanje(2.12, 8.0), 0.32, ON, ime="on tipka"); Z.stavi(1, Z.tipkanje(2.18, 9.5), 0.27, ONA, ime="ona tipka")
Z.stavi(54, Z.prekidac(False), 0.42, LAMPA, 0.30, ime="svjetlo se ugasi")
kaze(61, "cura", "cudjenje", 0.30, ONA)

# 2. on namigne, ustane i stane pod lampu
Z.stavi(86, Z.zvoncic(), 0.18, ON, ime="namig")
Z.stavi(100, Z.grebe(0.24), 0.17, ON, ime="odmakne stolicu"); Z.stavi(108, Z.grebe(0.22), 0.14, ON)
for i, (f, m) in enumerate(((127, ON), (142, -0.6), (149, -0.45), (155, -0.3), (161, -0.15), (168, -0.05), (174, 0.0), (180, LAMPA), (186, LAMPA))):
    Z.stavi(f, Z.korak(0.95 if i % 2 else 1.02), 0.23, m, 0.25, ime="hoda" if i == 1 else None)

# 3. maše senzoru, skače - ništa
for i, f in enumerate((203, 209, 215, 221)): Z.stavi(f, Z.zamah(0.20, 350, 1300 if i % 2 else 1000), 0.20, LAMPA, ime="maše" if i == 0 else None)
for i, f in enumerate((236, 246, 256, 266)):
    Z.stavi(f, Z.zamah(0.18, 400, 1400), 0.20, LAMPA); Z.stavi(f + 7, Z.korak(0.85), 0.36, LAMPA, 0.25, ime="doskok" if i == 0 else None)
kaze(290, "srednji", "tuga", 0.32, LAMPA)

# 4. ona pritisne prekidač na zidu
Z.stavi(326, Z.prekidac(True), 0.46, ZID, 0.25, ime="ona upali svjetlo")
kaze(332, "srednji", "cudjenje", 0.34, LAMPA)
kaze(371, "cura", "smijeh", 0.30, ONA)

Z.zavrsi("Exx-Skecevi/EP30-Ured_1080.mp4", sys.argv[sys.argv.index("--") + 1])
