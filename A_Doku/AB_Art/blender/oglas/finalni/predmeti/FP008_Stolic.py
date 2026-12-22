# FP008 Stolić za kavu (EP20). JEDINA skripta koja gradi FP008_Stolic.blend.
# v1: iz dnevni.stolic() bez zdjele. v2 (21. 12.): okvir ispod ploče, tokarene noge koje se sužavaju, knjige s
# koricama, hrptom i stranicama. v2b: drvo s finim vlaknima, mat (Kresimir: godovi bili preveliki i plastični).
# Mjere iste: ploča 1,1 x 0,6 na 0,445 m, polica na 0,14 m.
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
def zaobljeno(g, c, size, m, r, seg=5):
    """kvadar sa zaobljenim bridovima (zaobljenje u mreži)"""
    pe, pf = set(g.bm.edges), set(g.bm.faces)
    g.box(c, size, m)
    bmesh.ops.bevel(g.bm, geom=[e for e in g.bm.edges if e not in pe], offset=r, segments=seg, profile=0.5, affect="EDGES", clamp_overlap=True)
    i = g._mi(m)
    for f in g.bm.faces:
        if f not in pf: f.material_index = i; f.smooth = True

DS = L.drvo(L.mat("FP008_DrvoSvijetlo", "#D7B07E", 0.55), os="X")
DR = L.drvo(L.mat("FP008_Drvo", "#8A5A35", 0.55), os="Z")
STR = L.mat_rgb("FP008_Stranice", (0.92, 0.89, 0.8), 0.8)
KNJ = {1: L.mat("FP008_Knjiga1", "#2E86C1", 0.55), 6: L.mat("FP008_Knjiga6", "#ECE3D0", 0.55), 0: L.mat("FP008_Knjiga0", "#C0392B", 0.55)}
g = Gradnja("FP008_Stolic", [DS])
g.box(V(0, 0, 0.42), (1.1, 0.6, 0.05), DS)                               # ploča
for s in (1, -1):                                                         # okvir ispod ploče
    g.box(V(0, s * 0.255, 0.379), (0.9, 0.02, 0.036), DR); g.box(V(s * 0.455, 0, 0.379), (0.02, 0.49, 0.036), DR)
g.box(V(0, 0, 0.14), (1.0, 0.5, 0.025), DS)                               # polica
PROF = [(0, 0.0), (0.017, 0.0), (0.019, 0.008), (0.016, 0.02), (0.02, 0.12), (0.025, 0.28), (0.031, 0.3), (0.031, 0.315),
        (0.026, 0.325), (0.027, 0.398), (0, 0.398)]
for sx in (1, -1):
    for sy in (1, -1): g.lathe((sx * 0.47, sy * 0.24, 0), PROF, DR, seg=16)
for i, (dz, k) in enumerate(((0.0, 1), (0.03, 6), (0.06, 0))):            # knjige: korice, hrbat, stranice
    C = V(-0.25, 0.0, 0.17 + dz); R = RZ(0.1 * i); sx, sy, sz = 0.3 - 0.03 * i, 0.22, 0.028
    na = lambda x, y, z: C + R.to_3x3() @ V(x, y, z)
    for s in (1, -1): g.box(na(0, 0, s * (sz / 2 - 0.0015)), (sx, sy, 0.003), KNJ[k], rot=R)
    g.box(na(0, -sy / 2 + 0.0015, 0), (sx, 0.003, sz), KNJ[k], rot=R)
    g.box(na(0, 0.0015, 0), (sx - 0.006, sy - 0.006, sz - 0.004), STR, rot=R)
o = g.obj(None, None, bevel=0.004, segs=2)
L.zapisi("FP008", [o], opis="v2: drveni stolić s okvirom, tokarenim nogama i knjigama")
