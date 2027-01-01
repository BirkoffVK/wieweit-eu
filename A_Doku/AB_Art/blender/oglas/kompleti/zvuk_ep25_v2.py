# zvuk_ep25_v2.py (29. 12. 2026.) - zvuk za skeč EP25 Zadnji dodir: ver2: isti efekti kao zvuk_ep25.py i crkutanje likova, bez glazbe (alati: zvuk_alati.py)
#   blender -b --factory-startup --python-exit-code 1 --python zvuk_ep25_v2.py -- <radna mapa za WAV>
# Sličice su iz ključeva scene EP25_Aerodrom_Kofer_clean.blend i provjerene na gotovom videu (24 sl./s).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zvuk_alati as Z
MALI, SREDNJI, K1, K2, K3, K4 = -0.6, 0.3, -0.5, -0.38, -0.22, 0.05       # mjesto u kadru
Z.pocetak(266, seed=25)

# domino: mali gurne prvi, svaki sljedeći kofer je bliže kameri - glasniji i dublji
Z.stavi(11, Z.zamah(0.26, 350, 1200), 0.22, MALI, ime="mali se nagne")
Z.stavi(17, Z.taps(), 0.30, MALI, ime="gurne")
Z.stavi(24, Z.klak(1.30), 0.34, K1, ime="1 udari 2"); Z.stavi(31, Z.klak(1.15), 0.42, K2, ime="2 udari 3"); Z.stavi(38, Z.klak(1.0), 0.52, K3, ime="3 udari 4")
Z.stavi(33, Z.zamah(0.25, 400, 1400), 0.22, SREDNJI); Z.stavi(37, Z.korak(1.1), 0.22, SREDNJI)                 # srednji odskoči
Z.stavi(35, Z.tres(1.25, 0.2), 0.26, K1, ime="1 legne"); Z.stavi(42, Z.tres(1.12, 0.2), 0.32, K2, ime="2 legne"); Z.stavi(44.5, Z.tres(1.0, 0.25), 0.40, K3, ime="3 legne")

# četvrti se njiše i smiruje: rub kuca o pod, sve tiše - pa tišina
for i, (f, a) in enumerate(((49, 0.34), (57, 0.29), (65, 0.24), (73, 0.18), (81, 0.12), (89, 0.07))):
    Z.stavi(f, Z.kuc(330 if i % 2 else 410, 38), a, K4, 0.25, ime="njihanje %d" % (i + 1))
    if i < 4: Z.stavi(f - 5, Z.skripi(0.22, 300 - 12 * i, 360 - 12 * i), 0.13 * a / 0.34, K4)

Z.stavi(97, Z.zamah(0.30, 350, 1500), 0.28, SREDNJI, ime="ruke gore"); Z.stavi(99, Z.zamah(0.30, 450, 1700), 0.14, MALI)
Z.stavi(131, Z.zvoncic(), 0.17, SREDNJI, ime="namig")
for f, v, a in ((153, 1.0, 0.30), (164, 0.92, 0.30), (172, 1.1, 0.16), (174.5, 1.05, 0.14)): Z.stavi(f, Z.korak(v), a, 0.2, ime="korak")
Z.stavi(188, Z.taps(), 0.48, K4, 0.25, ime="potapša kofer")

# stanka od pola sekunde, pa baš taj dodir sruši kofer
Z.stavi(199, Z.skripi(0.30, 260, 420, 17), 0.24, K4, ime="nagne se")
Z.stavi(205, Z.fuckalica(0.44, 1050, 330), 0.17, K4, ime="pada")
Z.stavi(216, Z.tres(0.85, 0.4), 0.80, K4, 0.3, ime="4 tresne")
for f, a in ((208, 0.10), (217.5, 0.15), (226, 0.15)): Z.stavi(f, Z.opruga(), a, MALI, ime="mali poskoči")      # mali slavi
for f in (225, 235): Z.stavi(f, Z.korak(1.35), 0.16, MALI)
Z.stavi(231, Z.zamah(0.24, 180, 500), 0.24, SREDNJI, ime="smrkne se")
for i in range(6): Z.stavi(244 + i * 3.0, Z.kuc(620 + 160 * (i % 2), 45), 0.15 * (1 - 0.08 * i), MALI, ime="uši" if i == 0 else None)

# glasovi su na kraju da šum u odobrenim efektima ostane isti
def kaze(kadar, lik, sto, jacina, mjesto): Z.stavi(kadar, Z.crkut(lik, sto), jacina, mjesto, 0.12, ime="%s: %s" % (lik.upper(), sto))


kaze(101, "srednji", "veselje", 0.42, SREDNJI)          # kofer je ostao stajati
kaze(219, "mali", "smijeh", 0.32, MALI)                 # slavi kad i zadnji padne
kaze(236, "srednji", "ljutnja", 0.42, SREDNJI)          # smrkne se

Z.zavrsi("Exx-Skecevi/EP25-Aerodrom_1080.mp4", sys.argv[sys.argv.index("--") + 1], "_ver2")
