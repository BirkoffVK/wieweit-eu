# FP035 Sok (EP29 hladnjak). JEDINA skripta koja gradi FP035_Sok.blend.
# v1 (21. 12. 2026.): staklena boca soka od naranče (1 l): prozirno staklo, narančasti sok (do 0,2), narančasti čep
# s rebrima, naljepnica s naranačom. r 0,038, visina 0,25; ishodište: sredina dna; naljepnica sprijeda (-y).
import bpy, bmesh, math, os, sys
from mathutils import Vector, Matrix
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import finalni_lib as L
from finalni_lib import Gradnja
L.pocni()
V = lambda x, y, z: Vector((x, y, z))
MS = L.staklo("FP035_Staklo", "#F3F8F6", 0.02, ior=1.5)
MO = L.postavi(L.mat("FP035_Sok", "#F28C1C", 0.1), Subsurface_Weight=0.4, Transmission_Weight=0.35)
MC = L.mat("FP035_Cep", "#E8731A", 0.35)
MN = L.mat("FP035_Naljepnica", "#FFF3D6", 0.6)
MR = L.postavi(L.mat("FP035_Narandza", "#F39A1E", 0.45), Coat_Weight=0.3)
ML = L.mat("FP035_List", "#3E8E3A", 0.5)
g = Gradnja("FP035_Sok", [MS])
prof = [(0, 0), (0.032, 0), (0.037, 0.005), (0.038, 0.015), (0.038, 0.15), (0.034, 0.18), (0.022, 0.205), (0.0155, 0.222),
        (0.0155, 0.238)]
g.lathe(V(0, 0, 0), prof + [(0.013, 0.238), (0.013, 0.222), (0.0195, 0.205), (0.0315, 0.18), (0.0355, 0.15), (0.0355, 0.015),
                            (0.031, 0.0045), (0, 0.0045)], MS, seg=48)
g.lathe(V(0, 0, 0), [(0, 0.005), (0.0305, 0.005), (0.035, 0.015), (0.035, 0.15), (0.0312, 0.18), (0.024, 0.195), (0, 0.195)], MO, seg=40)
g.lathe(V(0, 0, 0), [(0.0162, 0.232), (0.0172, 0.232), (0.0172, 0.25), (0.015, 0.2515), (0, 0.2515)], MC, seg=36)
for i in range(24):
    a = 2 * math.pi * i / 24
    g.box(V(math.cos(a) * 0.0173, math.sin(a) * 0.0173, 0.2405), (0.0012, 0.0014, 0.016), MC, rot=Matrix.Rotation(a, 4, "Z"))
pf = set(g.bm.faces)
g.lathe(V(0, 0, 0), [(0.0384, 0.055), (0.0384, 0.12)], MN, seg=48)
bmesh.ops.delete(g.bm, geom=[f for f in g.bm.faces if f not in pf and f.calc_center_median().y > 0.015], context="FACES")
c = V(0, -0.0388, 0.088)
g.sphere(c, 0.014, MR, seg=16, scale=(1, 0.25, 1)); g.box(c + V(0.006, -0.001, 0.015), (0.01, 0.002, 0.005), ML, rot=Matrix.Rotation(0.5, 4, "Y"))
o = g.obj(None, None, bevel=0, segs=1)
L.zapisi("FP035", [o], opis="v1: staklena boca soka od naranče s čepom i naljepnicom")
