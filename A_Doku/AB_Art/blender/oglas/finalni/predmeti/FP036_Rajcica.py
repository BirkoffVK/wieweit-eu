# FP036 Rajčica (EP29 hladnjak). JEDINA skripta koja gradi FP036_Rajcica.blend.
# v1 (21. 12. 2026.): rebrasta sjajna crvena rajčica sa zelenom čašicom (6 listića) i peteljkom. r 0,033, visina 0,055;
# ishodište: sredina dna.
import bpy, bmesh, math, os, sys
from mathutils import Vector, Matrix
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import finalni_lib as L
from finalni_lib import Gradnja
L.pocni()
V = lambda x, y, z: Vector((x, y, z))
MR = L.postavi(L.mat("FP036_Rajcica", "#D7301F", 0.2), Coat_Weight=0.8, Subsurface_Weight=0.15)
ML = L.mat("FP036_Casica", "#3C8A2E", 0.55)
g = Gradnja("FP036_Rajcica", [MR])
pf = set(g.bm.faces)
g.sphere(V(0, 0, 0.0255), 0.033, MR, seg=32, scale=(1, 1, 0.8))
for v in set(x for f in g.bm.faces if f not in pf for x in f.verts):
    d = v.co - V(0, 0, 0.0255); a = math.atan2(d.y, d.x); s = (1 - (d.z / 0.0264) ** 2) if abs(d.z) < 0.0264 else 0
    k = 1 + 0.045 * math.cos(6 * a) * s - 0.18 * max(0.0, d.z / 0.0264) ** 6
    v.co = V(0, 0, 0.0255) + V(d.x * k, d.y * k, d.z - 0.004 * max(0.0, d.z / 0.0264) ** 3)
for i in range(6):
    a = 2 * math.pi * i / 6 + 0.2
    g.cyl(V(math.cos(a) * 0.01, math.sin(a) * 0.01, 0.0475), 0.0035, 0.02, ML, seg=8, r2=0.0006,
          rot=Matrix.Rotation(a, 4, "Z") @ Matrix.Rotation(math.radians(80), 4, "Y"))
g.cyl(V(0, 0, 0.051), 0.0028, 0.012, ML, seg=10, r2=0.0022, rot=Matrix.Rotation(0.25, 4, "X"))
o = g.obj(None, None, bevel=0, segs=1)
L.zapisi("FP036", [o], opis="v1: rebrasta rajčica s čašicom")
