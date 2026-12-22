# FP001 Koš za papir (EP13). JEDINA skripta koja gradi FP001_Kos.blend - doradu raditi samo ovdje.
#   blender -b --factory-startup --python finalni/predmeti/FP001_Kos.py   (ili finalni.py -- gradi FP001)
# v1 (21. 12. 2026.): 1:1 iz ep13 kos(). v2 (21. 12.): stijenka s debljinom (profil), zarolani rub, prsten na dnu,
# 16 rebara izvana, lakirani metal. Mjere iste: dno r 0,0935 (z 0,002), vrh r 0,11 na 0,24 m, ishodište na dnu.
import bpy, bmesh, math, os, sys, random
from mathutils import Vector, Matrix
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import finalni_lib as L
from finalni_lib import Gradnja
L.pocni()
V = lambda x, y, z: Vector((x, y, z))
RX = lambda a: Matrix.Rotation(a, 4, "X")
RY = lambda a: Matrix.Rotation(a, 4, "Y")
RZ = lambda a: Matrix.Rotation(a, 4, "Z")

M = L.postavi(L.mat_rgb("FP001_Kos", (0.25, 0.42, 0.55), 0.35, metal=0.35), Coat_Weight=0.45, Coat_Roughness=0.12)
MR = L.postavi(L.mat_rgb("FP001_Rub", (0.15, 0.27, 0.37), 0.28, metal=0.55), Coat_Weight=0.45)
g = Gradnja("FP001_Kos", [M])
g.lathe((0, 0, 0), [(0, 0.002), (0.0935, 0.002), (0.11, 0.24), (0.1045, 0.24), (0.0878, 0.009), (0, 0.009)], M, seg=48)
g.torus((0, 0, 0.2412), 0.1072, 0.0055, MR, seg=48, rseg=10)              # zarolani rub
g.torus((0, 0, 0.0078), 0.0935, 0.0052, MR, seg=48, rseg=8)               # prsten na dnu
rz = lambda z: 0.0935 + (0.11 - 0.0935) * (z - 0.002) / 0.238
for k in range(16):                                                       # rebra
    a = 2 * math.pi * k / 16; d = V(math.cos(a), math.sin(a), 0)
    g.rod(d * (rz(0.016) + 0.0012) + V(0, 0, 0.016), d * (rz(0.228) + 0.0012) + V(0, 0, 0.228), 0.0024, M, seg=8)
o = g.obj(None, None, bevel=0.0015, segs=2)
L.zapisi("FP001", [o], opis="v2: lakirani metalni koš s rebrima, zarolanim rubom i prstenom")
