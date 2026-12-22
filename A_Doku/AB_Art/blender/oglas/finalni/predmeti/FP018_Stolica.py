# FP018 Stolica kafića (KU_Kit KU_Stolica, EP26). JEDINA skripta koja gradi FP018_Stolica.blend.
# v1 (21. 12. 2026.): iz interijer.stolica_drvena("KU_Stolica", noge crne), dorađeno: tokarene crne metalne noge s
# filcem, prečke među nogama, okvir sjedala, drveno sjedalo sa zaobljenim rubovima, naslon od dvije zaobljene daske.
# Mjere iste: sjedalo vrh 0,51 m (kontakti STOLICA_DRV), noge na ±0,19, lice prema -y, naslon na +y, ishodište na podu.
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
def zaobljeno(g, c, size, m, r, seg=5, rot=None):
    """kvadar sa zaobljenim bridovima (zaobljenje u mreži)"""
    pe, pf = set(g.bm.edges), set(g.bm.faces)
    if rot is None: g.box(c, size, m)
    else: g.box(c, size, m, rot=rot)
    bmesh.ops.bevel(g.bm, geom=[e for e in g.bm.edges if e not in pe], offset=r, segments=seg, profile=0.5, affect="EDGES", clamp_overlap=True)
    i = g._mi(m)
    for f in g.bm.faces:
        if f not in pf: f.material_index = i; f.smooth = True

MD = L.drvo(L.postavi(L.mat("FP018_Drvo", "#C98E52", 0.5), Coat_Weight=0.1), os="Y")
MC = L.postavi(L.mat("FP018_Crna", "#2C2F33", 0.35, metal=0.5), Coat_Weight=0.3)
MF = L.mat_rgb("FP018_Filc", (0.08, 0.08, 0.08), 0.9)
g = Gradnja("FP018_Stolica", [MD])
for sx in (1, -1):
    for sy in (1, -1):
        g.lathe((sx * 0.19, sy * 0.19, 0), [(0, 0.008), (0.015, 0.008), (0.017, 0.02), (0.021, 0.42), (0.022, 0.44), (0, 0.44)], MC, seg=16)
        g.cyl(V(sx * 0.19, sy * 0.19, 0.004), 0.016, 0.008, MF, seg=16)
    zaobljeno(g, V(sx * 0.19, 0.2, 0.7), (0.04, 0.04, 0.52), MC, 0.012, seg=3, rot=RX(math.radians(-5)))   # stupići naslona
    g.rod(V(sx * 0.19, -0.19, 0.16), V(sx * 0.19, 0.19, 0.16), 0.009, MC, seg=10)                      # bočne prečke
g.rod(V(-0.19, 0.0, 0.13), V(0.19, 0.0, 0.13), 0.009, MC, seg=10)
zaobljeno(g, V(0, 0, 0.455), (0.42, 0.42, 0.04), MC, 0.006, seg=3)                                      # okvir sjedala
zaobljeno(g, V(0, -0.005, 0.4925), (0.46, 0.45, 0.035), MD, 0.015, seg=4)                               # sjedalo, vrh 0,51
zaobljeno(g, V(0, 0.224, 0.84), (0.4, 0.03, 0.2), MD, 0.012, seg=4, rot=RX(math.radians(-5)))          # naslon
zaobljeno(g, V(0, 0.213, 0.62), (0.4, 0.025, 0.07), MD, 0.01, seg=4, rot=RX(math.radians(-5)))
o = g.obj(None, None, bevel=0.002, segs=2)
L.zapisi("FP018", [o], opis="v1: stolica s crnim tokarenim nogama, drvenim sjedalom i naslonom")
