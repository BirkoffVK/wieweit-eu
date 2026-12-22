# FP042 Računalo: monitor, tipkovnica, miš (UR_Kit UR_Racunalo, EP30). JEDINA skripta koja gradi FP042_Racunalo.blend.
# v1 (22. 12. 2026.): mjere kita (monitor 0,58 x 0,36 središte z 0,33, zaslon na y 0,073 prema -y, tipke 0,4 x 0,11 na
# y -0,15, miš x 0,32; ishodište na ploči stola) - kontakti Ekran i Tipke ostaju. Zaslon stalno svijetli (materijali
# FP042_Ekran*): plava podloga s prozorima. Leđa monitora zaobljena, s okruglim znakom i prorezima (vide se u EP30).
import bpy, bmesh, math, os, sys
from mathutils import Vector, Matrix
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import finalni_lib as L
from finalni_lib import Gradnja
L.pocni()
V = lambda x, y, z: Vector((x, y, z))
RX = lambda a: Matrix.Rotation(a, 4, "X")
RY = lambda a: Matrix.Rotation(a, 4, "Y")
RZ = lambda a: Matrix.Rotation(a, 4, "Z")

MS = L.postavi(L.mat("FP042_Srebro", "#C6CBD1", 0.32, metal=0.85), Coat_Weight=0.1)
MC = L.postavi(L.mat("FP042_Crna", "#1D1F23", 0.35), Coat_Weight=0.4)
MT = L.postavi(L.mat("FP042_Tipke", "#F0EFEA", 0.5), Coat_Weight=0.1)
MT2 = L.mat("FP042_TipkeTamne", "#7F8893", 0.5)
MZ = L.mat("FP042_Znak", "#F4F6F8", 0.25, metal=0.4)
ME = L.mat_rgb("FP042_Ekran", (0.10, 0.30, 0.75), 0.25, emit=1.6)
ME2 = L.mat_rgb("FP042_EkranProzor", (0.80, 0.90, 1.0), 0.25, emit=1.5)
ME3 = L.mat_rgb("FP042_EkranTraka", (0.05, 0.13, 0.33), 0.25, emit=1.0)
ME4 = L.mat_rgb("FP042_EkranZuta", (0.95, 0.65, 0.10), 0.25, emit=1.4)
g = Gradnja("FP042_Racunalo", [MS])
L.zaobljeno(g, V(0, 0.1, 0.006), (0.24, 0.17, 0.012), MS, 0.005, seg=3)                          # postolje i stup
L.zaobljeno(g, V(0, 0.142, 0.125), (0.055, 0.014, 0.235), MS, 0.005, seg=3, rot=RX(math.radians(4)))
g.ploca(V(0, 0.092, 0.33), 0.58, 0.36, 0.016, 0.022, MC, seg=8)                                   # prednji okvir
L.zaobljeno(g, V(0, 0.109, 0.33), (0.565, 0.02, 0.345), MS, 0.009, seg=4)                         # leđa
L.zaobljeno(g, V(0, 0.12, 0.30), (0.26, 0.022, 0.2), MS, 0.01, seg=4)
g.cyl(V(0, 0.1325, 0.33), 0.028, 0.004, MZ, axis="y", seg=36)
for i in range(9): g.box(V(-0.08 + 0.02 * i, 0.1195, 0.462), (0.012, 0.002, 0.012), MC)
E = lambda x, z, w, h, m, d=0.0: g.box(V(x, 0.0795 - d, z), (w, 0.002, h), m)                     # zaslon (sve razmaknuto po y)
E(0, 0.338, 0.552, 0.318, ME)
E(0, 0.1885, 0.552, 0.018, ME3, 0.0022)
E(-0.11, 0.352, 0.27, 0.23, ME2, 0.0022); E(-0.11, 0.458, 0.27, 0.018, ME3, 0.0044)
for i in range(7): E(-0.13 - 0.004 * (i % 3), 0.428 - i * 0.026, 0.19 - 0.02 * (i % 3), 0.008, ME3, 0.0044)
E(0.16, 0.41, 0.17, 0.11, ME2, 0.0022)
for i, h in enumerate((0.03, 0.055, 0.042, 0.075)): E(0.10 + i * 0.038, 0.366 + h / 2, 0.022, h, ME4 if i == 3 else ME, 0.0044)
E(0.16, 0.265, 0.17, 0.12, ME4, 0.0022)
g.ploca(V(0, -0.15, 0.010), 0.44, 0.15, 0.014, 0.014, MS, rot=RX(math.pi / 2), seg=6)             # tipkovnica
for r in range(4):
    n = 14
    for k in range(n):
        x = -0.196 + 0.392 * k / (n - 1)
        L.zaobljeno(g, V(x, -0.106 - r * 0.0265, 0.0205), (0.025, 0.022, 0.009), MT2 if k in (0, n - 1) else MT, 0.003, seg=2)
L.zaobljeno(g, V(0, -0.2115, 0.0205), (0.16, 0.02, 0.009), MT, 0.003, seg=2)
for s in (-1, 1):
    for k in range(3): L.zaobljeno(g, V(s * (0.105 + 0.045 * k), -0.2115, 0.0205), (0.04, 0.02, 0.009), MT2, 0.003, seg=2)
g.sphere(V(0.32, -0.15, 0.006), 0.034, MT, seg=28, scale=(0.72, 1.12, 0.72))                       # miš
g.cyl(V(0.32, -0.172, 0.0275), 0.007, 0.005, MC, axis="x", seg=16)
bmesh.ops.bisect_plane(g.bm, geom=g.bm.verts[:] + g.bm.edges[:] + g.bm.faces[:], plane_co=(0, 0, 0), plane_no=(0, 0, 1), clear_inner=True)
o = g.obj(None, None, bevel=0.0, segs=1)
L.zapisi("FP042", [o], opis="v1: srebrni monitor s upaljenim zaslonom, tipkovnica s tipkama i miš (mjere UR_Racunalo)")
