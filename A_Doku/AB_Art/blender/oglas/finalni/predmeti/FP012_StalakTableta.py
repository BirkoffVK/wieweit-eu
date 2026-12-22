# FP012 Stalak tableta (EP24). JEDINA skripta koja gradi FP012_StalakTableta.blend.
# v1: 1:1 iz ep24. v2 (21. 12.): postolje sa zaobljenim rubovima, uvučeno podnožje i gumena podloga na vrhu.
# Mjere iste (0,49 x 0,42 x 0,1, ishodište u sredini; tablet stoji na vrhu).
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

MS = L.postavi(L.mat_rgb("FP012_Stalak", (0.25, 0.25, 0.28), 0.4, metal=0.2), Coat_Weight=0.2)
MT = L.tkanina(L.mat_rgb("FP012_Guma", (0.06, 0.06, 0.07), 0.8), jakost=0.1, mjerilo=500.0)
g = Gradnja("FP012_Stalak", [MS])
g.box(V(0, 0, 0.005), (0.49, 0.42, 0.09), MS)
g.box(V(0, 0, -0.045), (0.46, 0.39, 0.012), MT)
g.box(V(0, 0, 0.0505), (0.44, 0.37, 0.003), MT)
o = g.obj(None, None, bevel=0.01, segs=3)
L.zapisi("FP012", [o], opis="v2: postolje sa zaobljenim rubovima i gumenom podlogom")
