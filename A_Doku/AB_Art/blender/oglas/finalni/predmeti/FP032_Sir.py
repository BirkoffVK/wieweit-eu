# FP032 Sir (EP29 hladnjak). JEDINA skripta koja gradi FP032_Sir.blend.
# v1 (21. 12. 2026.): klin ementalera s rupama (oduzete kugle) i tamnijom korom na zaobljenoj strani, na drvenoj
# dasčici. Klin 0,12 (x) x 0,09 x 0,06, dasčica 0,15 x 0,11; ishodište: sredina dna dasčice.
import bpy, bmesh, math, os, sys
from mathutils import Vector, Matrix
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import finalni_lib as L
from finalni_lib import Gradnja
L.pocni()
V = lambda x, y, z: Vector((x, y, z))
MS = L.postavi(L.mat("FP032_Sir", "#F2C94C", 0.55), Subsurface_Weight=0.1)
MR = L.mat("FP032_Kora", "#D99E2B", 0.5)
MD = L.drvo(L.mat("FP032_Daska", "#C49A6C", 0.5), os="X")
g = Gradnja("FP032_Sir", [MS])
L.zaobljeno(g, V(0, 0, 0.006), (0.15, 0.11, 0.012), MD, 0.004, seg=2)
pf = set(g.bm.faces)                                                    # klin: trokut u tlocrtu (vrh na -x), luk kore na +x
R, a0 = 0.12, math.radians(22); pts = [V(-0.06, 0, 0)] + [V(-0.06 + R * math.cos(t), R * math.sin(t), 0) for t in [-a0 + 2 * a0 * i / 10 for i in range(11)]]
dn = [g.bm.verts.new(p + V(0, 0, 0.0115)) for p in pts]; gr = [g.bm.verts.new(p + V(0, 0, 0.07)) for p in pts]
g.bm.faces.new(list(reversed(dn))); g.bm.faces.new(gr)
for i in range(len(pts)):
    j = (i + 1) % len(pts); g.bm.faces.new((dn[i], dn[j], gr[j], gr[i]))
g._tag(pf, MS, False)
g.bm.normal_update()
kora = set(f for f in g.bm.faces if f not in pf and abs(f.normal.z) < 0.5 and f.calc_center_median().x > 0.0)
for f in kora: f.material_index = g._mi(MR)
o = g.obj(None, None, bevel=0.0015, segs=2)
rez = L.rezac("FP032_Rupe", [("sphere", (x, y, z), r) for x, y, z, r in ((-0.01, 0.0, 0.07, 0.012), (0.03, 0.015, 0.071, 0.009),
          (0.02, -0.03, 0.045, 0.01), (0.045, 0.0, 0.03, 0.011), (0.0, 0.025, 0.035, 0.008), (0.055, 0.03, 0.06, 0.007),
          (-0.03, -0.008, 0.05, 0.007), (0.035, -0.022, 0.072, 0.008))])
L.oduzmi(o, rez, L.mat("FP032_Rupa", "#E2B33F", 0.6))
L.zapisi("FP032", [o], opis="v1: klin sira s rupama na dasčici")
