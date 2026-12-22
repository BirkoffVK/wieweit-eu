# FP024 Daljinski upravljač (EP28 EP28_Daljinski). JEDINA skripta koja gradi FP024_Daljinski.blend.
# v1 (21. 12. 2026.): zaobljeno tamnosivo tijelo, sjajna gornja ploča, crveni gumb za gašenje, prsten sa strelicama
# i OK, glasnoća/programi, brojčana tipkovnica, tamnocrveni IR prozorčić na vrhu (+y). Mjere u metrima svijeta
# (objekt mjerila 1): 0,045 x 0,16 x 0,022, ishodište u središtu; vrh koji gleda prema TV-u je +y.
import bpy, bmesh, math, os, sys
from mathutils import Vector, Matrix
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import finalni_lib as L
from finalni_lib import Gradnja
L.pocni()
V = lambda x, y, z: Vector((x, y, z))
RX = lambda a: Matrix.Rotation(a, 4, "X")
def zaobljeno(g, c, size, m, r, seg=5, rot=None):
    pe, pf = set(g.bm.edges), set(g.bm.faces)
    if rot is None: g.box(c, size, m)
    else: g.box(c, size, m, rot=rot)
    bmesh.ops.bevel(g.bm, geom=[e for e in g.bm.edges if e not in pe], offset=r, segments=seg, profile=0.5, affect="EDGES", clamp_overlap=True)
    i = g._mi(m)
    for f in g.bm.faces:
        if f not in pf: f.material_index = i; f.smooth = True

MT = L.postavi(L.mat("FP024_Tijelo", "#2B2E33", 0.45), Coat_Weight=0.2)
MP = L.postavi(L.mat("FP024_Ploca", "#16181B", 0.15), Coat_Weight=0.8)
MG = L.mat("FP024_Gumbi", "#6B7079", 0.6)
MR = L.mat("FP024_Crveni", "#D7332B", 0.4)
MO = L.mat("FP024_Ok", "#E8ECEF", 0.4)
MIR = L.postavi(L.mat_rgb("FP024_IR", (0.15, 0.01, 0.01), 0.05), Coat_Weight=1.0)

g = Gradnja("FP024_Daljinski", [MT])
zaobljeno(g, V(0, 0, 0), (0.045, 0.16, 0.022), MT, 0.009, seg=5)
zaobljeno(g, V(0, 0.002, 0.0095), (0.037, 0.145, 0.004), MP, 0.004, seg=3)          # sjajna gornja ploča (viri 1,5 mm)
g.box(V(0, 0.0795, 0.0), (0.024, 0.003, 0.008), MIR)                                 # IR prozorčić na vrhu
g.cyl(V(-0.011, 0.062, 0.0125), 0.0045, 0.003, MR, seg=16)                           # gašenje
g.cyl(V(0.011, 0.062, 0.0125), 0.0035, 0.003, MG, seg=12)
g.torus(V(0, 0.035, 0.012), 0.0105, 0.003, MG, seg=24, rseg=6)                        # prsten sa strelicama
g.cyl(V(0, 0.035, 0.0125), 0.0055, 0.003, MO, seg=16)                                # OK
for sx in (1, -1):                                                                   # glasnoća / programi
    g.box(V(sx * 0.012, 0.006, 0.0125), (0.006, 0.018, 0.003), MG)
for r in range(4):                                                                   # brojke 3 x 4
    for c in range(3):
        g.cyl(V((c - 1) * 0.011, -0.018 - r * 0.012, 0.0122), 0.0033, 0.0025, MG, seg=10)
o = g.obj(None, None, bevel=0.0008, segs=2)
L.zapisi("FP024", [o], opis="v1: daljinski s crvenim gumbom za gašenje, prstenom, tipkovnicom i IR prozorčićem")
