# FP048 Šalica s kavom (EP46, EP49; umjesto kitove UL_SalicaBez). JEDINA skripta koja gradi FP048_Salica.blend.
# v1 (22. 12. 2026.): široka šalica r 0,049, visina 0,060, drška prema +x (vanjski rub 0,071 na visini 0,042 =
# SALICA_DRSKA u alati.py, o njoj i o rubu ovisi A15). Ishodište: sredina dna; na tanjurić FP005 stoji na z = 0,0098.
# Izvana crvena, iznutra bijela, kava s tankom pjenom uz rub.
import bpy, math, os, sys
from mathutils import Vector, Matrix
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import finalni_lib as L
from finalni_lib import Gradnja
L.pocni()
BOJA = L.postavi(L.mat("FP048_Crvena", "#D64545", 0.18), Coat_Weight=0.8, Coat_Roughness=0.05)
BIJ = L.postavi(L.mat("FP048_Bijela", "#F7F5EF", 0.15), Coat_Weight=0.8, Coat_Roughness=0.05)
KAVA = L.postavi(L.mat("FP048_Kava", "#4A2814", 0.12), Coat_Weight=0.6)
PJENA = L.mat("FP048_Pjena", "#B98452", 0.5)
g = Gradnja("FP048_Salica", [BOJA])
g.lathe((0, 0, 0), [(0, 0.0025), (0.025, 0.0025), (0.027, 0.0), (0.031, 0.0), (0.0325, 0.002), (0.040, 0.009),
                    (0.0455, 0.022), (0.048, 0.040), (0.049, 0.0575)], BOJA, seg=72)
g.lathe((0, 0, 0), [(0.049, 0.0575), (0.0487, 0.0593), (0.0475, 0.060), (0.0463, 0.0593), (0.0455, 0.057), (0.0445, 0.040),
                    (0.042, 0.022), (0.036, 0.011), (0.028, 0.0065), (0, 0.0062)], BIJ, seg=72)
g.lathe((0, 0, 0), [(0, 0.0508), (0.0405, 0.0508), (0.0425, 0.0509)], KAVA, seg=72)
g.lathe((0, 0, 0), [(0.0418, 0.0514), (0.0436, 0.0520), (0.0450, 0.0514)], PJENA, seg=72)
n = 28; T = []                                                           # drška: uho oko (0,047; 0; 0,036), vanjski rub x = 0,071
for i in range(n + 1):
    a = math.radians(108 - 216 * i / n)
    T.append(Vector((0.0465 + 0.0205 * math.cos(a), 0, 0.0355 + 0.0165 * math.sin(a))))
for p, q in zip(T, T[1:]): g.rod(p, q, 0.0042, BOJA, seg=14)
for p in T[1:-1]: g.sphere(p, 0.0042, BOJA, seg=14)
o = g.obj(None, None, bevel=0)
L.zapisi("FP048", [o], opis="v1: crvena šalica s kavom, bijela iznutra")
