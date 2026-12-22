# FP031 Jaja (EP29 hladnjak). JEDINA skripta koja gradi FP031_Jaja.blend.
# v1 (21. 12. 2026.): kartonska kutija za 6 jaja, otvoren poklopac (straga, +y), udubljenja, šest smeđih i bijelih
# jaja. 0,16 x 0,105 x 0,06 (s poklopcem do 0,15 visine), ishodište: sredina dna.
import bpy, bmesh, math, os, sys
from mathutils import Vector, Matrix
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import finalni_lib as L
from finalni_lib import Gradnja
L.pocni()
V = lambda x, y, z: Vector((x, y, z))
MK = L.mat("FP031_Karton", "#CDBFA6", 0.9)
MS = L.postavi(L.mat("FP031_Smede", "#D9A77A", 0.45), Subsurface_Weight=0.05)
MB = L.postavi(L.mat("FP031_Bijelo", "#F3ECE0", 0.45), Subsurface_Weight=0.05)
g = Gradnja("FP031_Jaja", [MK])
X, Y = 0.16, 0.105
L.zaobljeno(g, V(0, 0, 0.0025), (X, Y, 0.005), MK, 0.002, seg=1)
for i in range(3):
    for j in range(2):
        c = V((i - 1) * 0.05, (j - 0.5) * 0.05, 0.0)
        g.lathe(c, [(0, 0.003), (0.012, 0.003), (0.019, 0.012), (0.022, 0.026), (0.024, 0.03), (0.0225, 0.031), (0.02, 0.027),
                    (0.017, 0.013), (0.01, 0.006), (0, 0.006)], MK, seg=20)
        egg = [(0, 0), (0.012, 0.002), (0.019, 0.012), (0.021, 0.024), (0.019, 0.036), (0.013, 0.046), (0.006, 0.051), (0, 0.052)]
        g.lathe(c + V(0, 0, 0.007), egg, MS if (i + j) % 2 else MB, seg=20)
for i in range(4):                                                      # stupići između udubljenja
    g.cyl(V(-0.075 + i * 0.05, 0, 0.018), 0.006, 0.03, MK, seg=10, r2=0.004)
P = Matrix.Translation(V(0, Y / 2, 0.03)) @ Matrix.Rotation(math.radians(-105), 4, "X")      # poklopac na šarki straga
L.zaobljeno(g, P @ V(0, -Y / 2, 0.012), (X, Y, 0.024), MK, 0.004, seg=2, rot=P.to_3x3().to_4x4())
L.zaobljeno(g, P @ V(0, -Y / 2, 0.026), (X - 0.02, Y - 0.02, 0.004), MK, 0.002, seg=1, rot=P.to_3x3().to_4x4())
for s in (-1, 1):
    g.box(V(0, s * (Y / 2 - 0.0015), 0.017), (X, 0.003, 0.028), MK)
    g.box(V(s * (X / 2 - 0.0015), 0, 0.017), (0.003, Y - 0.006, 0.028), MK)
o = g.obj(None, None, bevel=0.0008, segs=1)
L.zapisi("FP031", [o], opis="v1: otvorena kutija sa šest jaja")
