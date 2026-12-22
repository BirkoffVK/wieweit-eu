# FP045 Zidni prekidač (EP30). JEDINA skripta koja gradi FP045_Prekidac.blend.
# v1 (22. 12. 2026.): malo veći od stvarnog (0,13 x 0,17 m) da se vidi na mobitelu; u sceni scale 0,686. Lice prema -y,
# ishodište = zid, sredina pločice. Dijelovi: FP045_Ploca, FP045_Tipka (ishodište u osi klackalice y -0,016: film je
# nagne rotacijom oko X, ±9°), FP045_Tocka (crvena lampica).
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

MB = L.postavi(L.mat("FP045_Bijela", "#F7F5F0", 0.3), Coat_Weight=0.5)
MS = L.mat("FP045_Sjena", "#8E9298", 0.6)
MM = L.mat("FP045_Mjed", "#C9A05A", 0.28, metal=0.95)
MT = L.mat_rgb("FP045_Tocka", (1.0, 0.03, 0.03), 0.3, emit=8.0)
K = []
g = Gradnja("FP045_Ploca", [MB])
g.ploca(V(0, -0.003, 0), 0.142, 0.182, 0.02, 0.006, MM, seg=8); g.ploca(V(0, -0.0075, 0), 0.13, 0.17, 0.016, 0.013, MB, seg=8)
g.ploca(V(0, -0.0142, 0), 0.084, 0.118, 0.008, 0.002, MS, seg=6); K.append(g.obj(None, None, bevel=0.0015, segs=2))
g = Gradnja("FP045_Tipka", [MB]); L.zaobljeno(g, V(0, -0.004, 0), (0.078, 0.014, 0.112), MB, 0.004, seg=3)
o = g.obj(None, None, bevel=0.0); o.location = (0, -0.016, 0); K.append(o)
g = Gradnja("FP045_Tocka", [MT]); g.sphere(V(0, -0.0145, 0.071), 0.0065, MT, seg=16); K.append(g.obj(None, None, bevel=0.0))
L.zapisi("FP045", K, opis="v1: zidni prekidač s klackalicom i crvenom lampicom")
