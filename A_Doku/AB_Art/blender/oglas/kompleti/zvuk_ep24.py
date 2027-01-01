# zvuk_ep24.py (29. 12. 2026.) - zvuk za oglas EP24 Karta na stolu: efekti i malo crkutanja, bez glazbe (alati: zvuk_alati.py)
#   blender -b --factory-startup --python-exit-code 1 --python zvuk_ep24.py -- <radna mapa za WAV> [jezik]      (bez jezika: hr)
# Zvuk je isti za sve jezike. Sličice su iz ključeva EP24_Promo_3D.blend i provjerene na gotovom hrvatskom videu (24 sl./s).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zvuk_alati as Z
arg = sys.argv[sys.argv.index("--") + 1:]; JEZIK = arg[1] if len(arg) > 1 else "hr"
ON, ONA, MALI, BUS, AUTO, RAK = -0.45, 0.0, 0.45, -0.25, -0.1, 0.05        # mjesto u kadru
Z.pocetak(408, seed=24)


def kaze(kadar, lik, sto, jacina, mjesto): Z.stavi(kadar, Z.crkut(lik, sto), jacina, mjesto, 0.12, ime="%s: %s" % (lik.upper(), sto))


# 1. često: tamburica = autobus, daleko ne stigne
Z.stavi(49, Z.kartica(1), 0.30, 0.0, 0.12, ime="kartica Često")
Z.stavi(59, Z.zvoncic(), 0.15, ON, ime="namig")
Z.stavi(98, Z.motoric(0.98, 62, 96, 11), 0.15, BUS, ime="autobus vozi")
Z.stavi(120, Z.uzdah_kocnice(), 0.20, BUS, ime="autobus stane")
kaze(131, "srednji", "tuga", 0.32, ON)

# 2. rijetko: gusle = auto, do pola karte
Z.stavi(160, Z.kartica(2), 0.32, 0.0, 0.12, ime="kartica Rijetko")
Z.stavi(170, Z.motoric(1.85, 105, 185, 17), 0.12, AUTO, ime="auto vozi")
kaze(224, "cura", "da", 0.30, ONA)

# 3. super rijetko: lijerica = raketa, do cilja
Z.stavi(251, Z.kartica(3), 0.34, 0.0, 0.12, ime="kartica Super rijetko")
Z.stavi(251, Z.raketa(0.33, 1.80), 0.34, RAK, 0.25, ime="raketa")
Z.stavi(302, Z.klak(0.9), 0.36, RAK, 0.25, ime="raketa sleti")
kaze(306, "mali", "veselje", 0.33, MALI)

# 4. poziv
Z.stavi(337, Z.pop(320, 760, 0.12), 0.30, 0.0, 0.12, ime="poziv iskoči")
kaze(345, "srednji", "ljutnja", 0.27, ON)
Z.stavi(383, Z.kuc(900, 70), 0.14, MALI); Z.stavi(386, Z.kuc(1050, 70), 0.12, MALI, ime="mali mrdne ušima")

Z.zavrsi("E24-Oglas-24/EP24-Oglas_%s_1080.mp4" % JEZIK, arg[0])
