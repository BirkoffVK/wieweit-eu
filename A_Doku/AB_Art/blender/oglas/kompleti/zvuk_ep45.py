# zvuk_ep45.py (29. 12. 2026.) - zvuk za oglas EP45 Kratka pauza (ured, tajna pauza na stolici): efekti i malo crkutanja, bez glazbe
#   blender -b --factory-startup --python-exit-code 1 --python zvuk_ep45.py -- <radna mapa za WAV>
# Samo hrvatski; ostali jezici: spoji_zvuk.py 45. Sličice su iz ep45_pauza.py i build_ep45.py, provjerene na gotovom videu (24 sl./s).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zvuk_alati as Z
ON, ONA = 0.2, -0.75                                                      # mjesto u kadru (on se odgurne udesno, do 0.45)
Z.pocetak(408, seed=45)


def kaze(kadar, lik, sto, jacina, mjesto): Z.stavi(kadar, Z.crkut(lik, sto), jacina, mjesto, 0.12, ime="%s: %s" % (lik.upper(), sto))


# 1. popodne u uredu: ona ravnomjerno, on jedva
Z.stavi(1, Z.tipkanje(12.1, 5.0), 0.13, ONA, ime="ona tipka")
Z.stavi(1, Z.tipkanje(2.3, 2.2), 0.28, ON, ime="on tromo tipka")
kaze(26, "srednji", "tuga", 0.29, ON)

# 2. uspravi se, odgurne stolicu, izvadi mobitel, namigne
Z.stavi(57, Z.zamah(0.24, 280, 850), 0.15, ON, ime="uspravi se")
Z.stavi(66, Z.pop(300, 560, 0.10), 0.20, 0.0, 0.12, ime="natpis pauza")
Z.stavi(68, Z.kotacici(0.72), 0.28, 0.35, ime="stolica natrag")
Z.stavi(91, Z.zamah(0.20, 400, 1200), 0.14, 0.4, ime="izvadi mobitel")
Z.stavi(104, Z.zvoncic(), 0.17, 0.45, ime="namig")

# 3. tri kratke vožnje, svaka značka zvuči bogatije od prethodne
for i, (a, b, kraj) in enumerate(((112, 140, 140), (148, 184, 184), (192, 232, 230))):
    Z.stavi(a, Z.tapka((b - a) / 24.0, 9.0, 0.95), 0.27, 0.4, ime="vožnja %d" % (i + 1))
    Z.stavi(kraj, Z.kartica(i + 1), 0.28 + 0.03 * i, (-0.5, 0.0, 0.5)[i], 0.12, ime="značka %d" % (i + 1))
Z.stavi(239, Z.zamah(0.20, 400, 1400), 0.16, 0.4, ime="digne ruku")
kaze(242, "srednji", "veselje", 0.31, 0.4)

# 4. sve pospremi i natrag na posao kao da ništa nije bilo
Z.stavi(268, Z.zamah(0.22, 900, 300), 0.14, 0.45, ime="spremi mobitel")
Z.stavi(280, Z.kotacici(0.62), 0.28, 0.3, ime="stolica naprijed"); Z.stavi(294, Z.kuc(300, 60), 0.18, ON, ime="stolica stane")
Z.stavi(300, Z.tipkanje(4.45, 13.0), 0.25, ON, ime="on marljivo tipka")

# 5. poziv; ona je sve vidjela
Z.stavi(308, Z.pop(320, 760, 0.12), 0.30, 0.0, 0.12, ime="poziv iskoči")
kaze(318, "cura", "pitanje", 0.27, ONA)
Z.stavi(348, Z.kuc(700, 60), 0.18, ONA, ime="ona trepne"); Z.stavi(361, Z.kuc(850, 60), 0.16, ONA)
kaze(372, "cura", "smijeh", 0.27, ONA)

Z.zavrsi("E45-Oglas-45/EP45-Oglas_hr_1080.mp4", sys.argv[sys.argv.index("--") + 1])
