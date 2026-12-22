# FP038 Kečap (EP29 vrata hladnjaka). JEDINA skripta koja gradi FP038_Kecap.blend.
# v1 (21. 12. 2026.): crvena plastična boca za stiskanje, bijeli čep s preklopom, naljepnica s rajčicom.
# r 0,03 (tijelo spljošteno po y 0,75), visina 0,19; ishodište: sredina dna; naljepnica sprijeda (-y).
import bpy, bmesh, math, os, sys
from mathutils import Vector, Matrix
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import finalni_lib as L
from finalni_lib import Gradnja
L.pocni()
V = lambda x, y, z: Vector((x, y, z))
MK = L.postavi(L.mat("FP038_Boca", "#C21E19", 0.18), Coat_Weight=0.7, Subsurface_Weight=0.15)
MC = L.mat("FP038_Cep", "#F5F3EE", 0.35)
MN = L.mat("FP038_Naljepnica", "#FFF7E4", 0.55)
MR = L.postavi(L.mat("FP038_Rajcica", "#E2392B", 0.3), Coat_Weight=0.5)
ML = L.mat("FP038_List", "#3C8A2E", 0.5)
g = Gradnja("FP038_Kecap", [MK])
pf = set(g.bm.faces)
g.lathe(V(0, 0, 0), [(0, 0), (0.026, 0), (0.03, 0.006), (0.03, 0.12), (0.025, 0.145), (0.016, 0.155), (0.016, 0.158), (0, 0.158)], MK, seg=40)
for v in set(x for f in g.bm.faces if f not in pf for x in f.verts): v.co.y *= 0.75
g.lathe(V(0, 0, 0), [(0.0165, 0.154), (0.0185, 0.156), (0.0185, 0.172), (0.016, 0.175), (0, 0.175)], MC, seg=32)
g.cyl(V(0, 0, 0.181), 0.0075, 0.012, MC, seg=16, r2=0.004)
L.zaobljeno(g, V(0.0165, 0, 0.176), (0.012, 0.016, 0.005), MC, 0.002, seg=1)
pf = set(g.bm.faces)
g.lathe(V(0, 0, 0), [(0.0304, 0.035), (0.0304, 0.105)], MN, seg=40)
for v in set(x for f in g.bm.faces if f not in pf for x in f.verts): v.co.y *= 0.75
bmesh.ops.delete(g.bm, geom=[f for f in g.bm.faces if f not in pf and f.calc_center_median().y > -0.005], context="FACES")
c = V(0, -0.0232, 0.07)
g.sphere(c, 0.012, MR, seg=14, scale=(1, 0.25, 0.85)); g.box(c + V(0, -0.0005, 0.011), (0.012, 0.002, 0.004), ML)
o = g.obj(None, None, bevel=0, segs=1)
L.zapisi("FP038", [o], opis="v1: crvena boca kečapa s bijelim čepom")
