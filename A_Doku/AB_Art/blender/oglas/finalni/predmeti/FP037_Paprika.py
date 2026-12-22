# FP037 Paprika (EP29 hladnjak). JEDINA skripta koja gradi FP037_Paprika.blend.
# v1 (21. 12. 2026.): žuta babura s četiri režnja, udubljenjem oko peteljke i zakrivljenom zelenom peteljkom.
# r 0,042, visina 0,085 (s peteljkom 0,1); ishodište: sredina dna.
import bpy, bmesh, math, os, sys
from mathutils import Vector, Matrix
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import finalni_lib as L
from finalni_lib import Gradnja
L.pocni()
V = lambda x, y, z: Vector((x, y, z))
MP = L.postavi(L.mat("FP037_Paprika", "#F2B51C", 0.18), Coat_Weight=0.9, Subsurface_Weight=0.1)
MZ = L.mat("FP037_Peteljka", "#3F7F2C", 0.5)
g = Gradnja("FP037_Paprika", [MP])
g.lathe(V(0, 0, 0), [(0, 0.004), (0.012, 0.0), (0.03, 0.006), (0.039, 0.022), (0.041, 0.045), (0.04, 0.068), (0.034, 0.08),
                     (0.022, 0.085), (0.012, 0.082), (0.008, 0.076), (0, 0.075)], MP, seg=48)
for v in g.bm.verts:
    a = math.atan2(v.co.y, v.co.x); r = math.hypot(v.co.x, v.co.y)
    k = 1 + 0.09 * math.cos(4 * a) * min(1.0, r / 0.03)
    v.co.x *= k; v.co.y *= k
    if v.co.z < 0.012: v.co.z += 0.006 * math.cos(4 * a) * min(1.0, r / 0.03)
g.cyl(V(0, 0, 0.078), 0.0075, 0.01, MZ, seg=14, r2=0.0055)
g.rod(V(0, 0, 0.082), V(0.004, 0.0, 0.094), 0.0035, MZ, seg=10)
g.rod(V(0.004, 0.0, 0.094), V(0.011, 0.0, 0.1), 0.003, MZ, seg=10)
o = g.obj(None, None, bevel=0, segs=1)
L.zapisi("FP037", [o], opis="v1: žuta paprika s četiri režnja i peteljkom")
