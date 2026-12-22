# FP046 Komad uredskog zida (EP30, umjesto UR_ZidLijevo). JEDINA skripta koja gradi FP046_ZidUreda.blend.
# v1 (22. 12. 2026.): samostojeći komad zida za prekidač: 2,4 x 0,14 m, visok 2,3 m; lice prema -y na y = 0, debljina na +y,
# ishodište = pod, sredina lica. Krem žbuka, petrolej donji dio s letvicom, hrastova kutna i završna letva na vrhu.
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

MZ = L.tkanina(L.mat("FP046_Zbuka", "#EFE3CD", 0.85), 0.05, 120.0)
MP = L.postavi(L.mat("FP046_Petrolej", "#3A7C84", 0.6), Coat_Weight=0.1)
MH = L.drvo(L.postavi(L.mat("FP046_Hrast", "#BC8D59", 0.45), Coat_Weight=0.2), os="X", tamnije=0.8, gustoca=45.0)
g = Gradnja("FP046_ZidUreda", [MZ])
W, H, D = 2.4, 2.3, 0.14
L.zaobljeno(g, V(0, D / 2, H / 2), (W, D, H), MZ, 0.012, seg=3)
g.box(V(0, -0.004, 0.52), (W - 0.03, 0.010, 0.82), MP)
L.zaobljeno(g, V(0, -0.012, 0.945), (W - 0.02, 0.026, 0.04), MH, 0.008, seg=3)
L.zaobljeno(g, V(0, -0.012, 0.06), (W - 0.02, 0.026, 0.12), MH, 0.008, seg=3)
L.zaobljeno(g, V(0, D / 2, H + 0.018), (W + 0.04, D + 0.05, 0.036), MH, 0.010, seg=3)
o = g.obj(None, None, bevel=0.0)
L.zapisi("FP046", [o], opis="v1: komad uredskog zida s petrolej podnožjem i hrastovim letvama")
