# zvuk_ep27_v3.py (29. 12. 2026.) - zvuk za skeč EP27 nakon popravka hoda i poda (414 sličica): isti efekti i 5 glasova kao u ver2, sve iza hoda 29-30 sličica ranije
#   blender -b --factory-startup --python-exit-code 1 --python zvuk_ep27_v3.py -- <radna mapa za WAV>
# Sličice su iz ključeva scene EP27_Ulica_Lopta_clean.blend i provjerene na gotovom videu (24 sl./s).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zvuk_alati as Z
GRANA, BUS, ONA, MALI = -0.6, -0.7, 0.3, 0.6                              # mjesto u kadru
Z.pocetak(414, seed=27)


def koraci(popis, jacina, visina, mjesto, ime=None):
    for i, f in enumerate(popis): Z.stavi(f, Z.korak(visina * (1.0 if i % 2 else 1.07)), jacina, mjesto, ime=ime if i == 0 else None)


def kaze(kadar, lik, sto, jacina, mjesto): Z.stavi(kadar, Z.crkut(lik, sto), jacina, mjesto, 0.12, ime="%s: %s" % (lik.upper(), sto))


# 1. mali baci loptu, zapne u grani
Z.stavi(35, Z.zamah(0.30, 350, 1500), 0.28, MALI, ime="baci loptu"); Z.stavi(37, Z.lopta(), 0.34, MALI)
koraci([48, 65, 80], 0.17, 1.12, ONA, "ona priđe")
Z.stavi(61, Z.lisce(0.55), 0.26, GRANA, ime="lopta u lišću"); Z.stavi(61, Z.lopta(), 0.26, GRANA)
kaze(66, "mali", "cudjenje", 0.27, MALI)

# 2. mali uzalud skače, ona se propne i ne dohvati
for i, f in enumerate((78, 88, 98)):
    Z.stavi(f, Z.zamah(0.16, 400, 1200), 0.16, MALI); Z.stavi(f + 7, Z.korak(0.95), 0.30, MALI, ime="doskok" if i == 0 else None)
Z.stavi(106, Z.suska(0.40), 0.26, ONA, ime="posegne")
Z.stavi(133, Z.korak(0.95), 0.24, ONA, ime="spusti se na pete")
kaze(141, "cura", "tuga", 0.27, ONA)

# 3. češer: podigne ga, namigne i baci - promašaj
koraci([179, 184, 197, 207, 217], 0.18, 1.12, ONA)
Z.stavi(229, Z.suska(0.35), 0.28, ONA, ime="sagne se"); Z.stavi(239, Z.klak(1.2), 0.24, ONA, ime="uzme češer")
Z.stavi(270, Z.zvoncic(), 0.18, ONA, ime="namig"); kaze(273, "cura", "veselje", 0.27, ONA)
Z.stavi(291, Z.zamah(0.34, 400, 2000), 0.30, 0.2, ime="baci češer")

# 4. autobus strese granu, lopta padne malom u ruke
Z.stavi(247, Z.autobus(5.2, 2.95), 0.31, BUS, 0.10, ime="autobus")
Z.stavi(309, Z.lisce(0.95), 0.30, GRANA, ime="grana se strese"); Z.stavi(309, Z.karton(0.8), 0.30, GRANA)
Z.stavi(323, Z.lopta(), 0.46, MALI, ime="lopta u ruke")
kaze(326, "mali", "veselje", 0.36, MALI)

# 5. spori treptaj, dva poskoka s loptom, smijeh
Z.stavi(362, Z.kuc(2100, 90), 0.14, ONA, ime="spori treptaj"); Z.stavi(377, Z.kuc(2500, 90), 0.14, ONA)
for f in (365, 375): Z.stavi(f, Z.zamah(0.16, 400, 1200), 0.14, MALI); Z.stavi(f + 7, Z.korak(0.95), 0.30, MALI)
kaze(389, "mali", "smijeh", 0.30, MALI)

Z.zavrsi("Exx-Skecevi/EP27-Ulica_1080.mp4", sys.argv[sys.argv.index("--") + 1])
