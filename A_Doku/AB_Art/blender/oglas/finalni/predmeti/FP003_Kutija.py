# FP003 Kartonska kutija, 2 veličine (EP14). JEDINA skripta koja gradi FP003_Kutija.blend.
# v1: 1:1 iz ep14 kutija(). v2 (21. 12.): ljepljiva traka preko vrha i niz bokove, naljepnica sa strelicama "gore"
# na obje velike strane, karton s reljefom. Mjere iste (lik se penje na njih), ishodište na sredini dna.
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

MK = L.tkanina(L.mat_rgb("FP003_Kutija", (0.62, 0.45, 0.28), 0.85), jakost=0.12, mjerilo=350.0)
MT = L.postavi(L.mat_rgb("FP003_Traka", (0.78, 0.62, 0.4), 0.25), Coat_Weight=0.35)
MB = L.mat_rgb("FP003_Naljepnica", (0.95, 0.94, 0.9), 0.6)
MC = L.mat_rgb("FP003_Strelica", (0.75, 0.12, 0.1), 0.5)
def kutija(ime, dx, dy, dz):
    g = Gradnja(ime, [MK])
    g.box(V(0, 0, dz / 2), (dx, dy, dz), MK)
    tw = 0.05                                                             # traka (1 mm u kartonu, 1,2 mm iznad)
    g.box(V(0, 0, dz + 0.0001), (dx + 0.0024, tw, 0.0022), MT)
    for s in (1, -1): g.box(V(s * (dx / 2 + 0.0001), 0, dz - 0.03), (0.0022, tw, 0.06), MT)
    for s in (1, -1):                                                     # naljepnica i dvije strelice
        y = s * (dy / 2 + 0.0001); zc = dz * 0.55
        g.box(V(-dx * 0.2, y, zc), (0.09, 0.0022, 0.06), MB)
        for k in (-1, 1):
            x0 = -dx * 0.2 + k * 0.022
            g.box(V(x0, y + s * 0.0004, zc - 0.007), (0.006, 0.0022, 0.022), MC)
            g.box(V(x0, y + s * 0.0004, zc + 0.008), (0.011, 0.0022, 0.011), MC, rot=RY(math.radians(45)))
    return g.obj(None, None, bevel=0.006, segs=3)
k1 = kutija("FP003_Kutija_1", 0.36, 0.36, 0.18815887)
k2 = kutija("FP003_Kutija_2", 0.25, 0.34, 0.23); k2.location.x = 0.5
L.zapisi("FP003", [k1, k2], opis="v2: kartonske kutije s trakom i naljepnicom")
