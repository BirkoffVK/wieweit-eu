# FP039 Salata (EP29 ladica hladnjaka). JEDINA skripta koja gradi FP039_Salata.blend.
# v1 (21. 12. 2026.): glavica zelene salate: zbijena svijetla jezgra, tri kruga valovitih listova (unutra svjetliji,
# vani tamniji) koji se otvaraju prema van. r 0,07, visina 0,09; ishodište: sredina dna.
import bpy, bmesh, math, os, sys
from mathutils import Vector, Matrix
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import finalni_lib as L
from finalni_lib import Gradnja
L.pocni()
V = lambda x, y, z: Vector((x, y, z))
M1 = L.postavi(L.mat("FP039_Jezgra", "#C9E27A", 0.4), Subsurface_Weight=0.2)
M2 = L.postavi(L.mat("FP039_List", "#8CC63F", 0.4), Subsurface_Weight=0.2)
M3 = L.postavi(L.mat("FP039_ListVani", "#5E9E2E", 0.45), Subsurface_Weight=0.15)
g = Gradnja("FP039_Salata", [M1])
g.sphere(V(0, 0, 0.042), 0.04, M1, seg=24, scale=(1, 1, 1.05))
def list_(c, a, nag, r, m, val):
    pf = set(g.bm.faces); N, M = 10, 6
    vs = []
    for i in range(N + 1):
        red = []
        for j in range(M + 1):
            u, w = i / N, j / M - 0.5
            sir = r * 0.55 * math.sin(math.pi * min(1.0, u * 1.05)) ** 0.7
            x = w * 2 * sir; y = 0.004 * math.sin(10 * w + val) * u; z = u * r
            red.append(g.bm.verts.new(V(x, y + 0.012 * (abs(w) * 2) ** 2 * u, z)))
        vs.append(red)
    for i in range(N):
        for j in range(M): g.bm.faces.new((vs[i][j], vs[i][j + 1], vs[i + 1][j + 1], vs[i + 1][j]))
    nove = [f for f in g.bm.faces if f not in pf]
    R = Matrix.Translation(c) @ Matrix.Rotation(a, 4, "Z") @ Matrix.Rotation(nag, 4, "X")
    bmesh.ops.transform(g.bm, matrix=R, verts=list(set(v for f in nove for v in f.verts)))
    bmesh.ops.solidify(g.bm, geom=nove, thickness=0.0015)
    g._tag(pf, m, True)
for k, (n, rr, nag, r, m) in enumerate(((5, 0.03, 0.35, 0.075, M2), (6, 0.038, 0.6, 0.08, M2), (7, 0.045, 0.95, 0.07, M3))):
    for i in range(n):
        a = 2 * math.pi * i / n + k * 0.6
        list_(V(math.cos(a) * rr * 0.5, math.sin(a) * rr * 0.5, 0.004), a + math.pi / 2, nag, r, m, i * 1.7 + k)
o = g.obj(None, None, bevel=0, segs=1)
L.zapisi("FP039", [o], opis="v1: glavica zelene salate s valovitim listovima")
