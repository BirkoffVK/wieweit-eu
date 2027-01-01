# zvuk_ep46.py (29. 12. 2026.) - zvuk za oglas EP46 Mozak prije i poslije prve kave (kuhinjski stol, jedan lik): efekti i malo crkutanja, bez glazbe
#   blender -b --factory-startup --python-exit-code 1 --python zvuk_ep46.py -- <radna mapa za WAV>
# Samo hrvatski; ostali jezici: spoji_zvuk.py 46. Sličice su iz ep46_kava.py i build_ep46.py, provjerene na gotovom videu (24 sl./s).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zvuk_alati as Z
ON, KAVA = -0.05, 0.5                                                     # mjesto u kadru
Z.pocetak(408, seed=46)


def kaze(kadar, sto, jacina): Z.stavi(kadar, Z.crkut("srednji", sto), jacina, ON, 0.12, ime="SREDNJI: %s" % sto)


# 1. prije kave: tromo tapka, kava = pješice, klone
Z.stavi(15, Z.tapka(1.25, 2.6, 0.75), 0.28, ON, ime="tromo tapka")
Z.stavi(54, Z.kartica(1), 0.26, 0.0, 0.12, ime="kartica pješice")
kaze(66, "tuga", 0.30)
Z.stavi(101, Z.kuc(480, 60), 0.24, -0.2, ime="odloži mobitel")

# 2. gutljaj, pa struja
Z.stavi(128, Z.tanjur(1.35), 0.18, KAVA, ime="digne šalicu")
Z.stavi(149, Z.srk(0.62), 0.38, 0.15, ime="srkne")
Z.stavi(184, Z.tanjur(1.2), 0.26, KAVA, ime="vrati šalicu")
Z.stavi(193, Z.struja(0.42), 0.24, ON, ime="kava proradi")
kaze(195, "uzbuna", 0.32)
Z.stavi(200, Z.pop(300, 560, 0.10), 0.18, 0.0, 0.12, ime="traka s pravilom")

# 3. poslije kave: brzo tapka, raketa, slavi
Z.stavi(222, Z.zamah(0.20, 400, 1300), 0.16, -0.2, ime="zgrabi mobitel")
Z.stavi(233, Z.tapka(1.21, 13.0, 1.05), 0.33, ON, ime="brzo tapka")
Z.stavi(264, Z.kartica(3), 0.36, 0.0, 0.12, ime="kartica raketa")
Z.stavi(266, Z.zamah(0.26, 350, 1500), 0.18, ON, ime="ruke u zrak")
kaze(272, "veselje", 0.33)
Z.stavi(306, Z.kuc(900, 70), 0.17, ON, ime="mrdne ušima 1"); Z.stavi(310, Z.kuc(1050, 70), 0.15, ON)

# 4. poziv
Z.stavi(318, Z.zamah(0.24, 900, 280), 0.14, ON, ime="spusti ruke")
Z.stavi(328, Z.pop(320, 760, 0.12), 0.30, 0.0, 0.12, ime="poziv iskoči")
kaze(348, "da", 0.28)
Z.stavi(378, Z.kuc(900, 70), 0.17, ON, ime="mrdne ušima 2"); Z.stavi(382, Z.kuc(1050, 70), 0.15, ON)

Z.zavrsi("E46-Oglas-46/EP46-Oglas_hr_1080.mp4", sys.argv[sys.argv.index("--") + 1])
