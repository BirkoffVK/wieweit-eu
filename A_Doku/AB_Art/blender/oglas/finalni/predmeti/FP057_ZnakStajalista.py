# FP057 Znak autobusnog stajališta. JEDINA skripta koja gradi FP057_ZnakStajalista.blend.
# v1 (22. 12. 2026., EP48): stup 2,5 m, žuta ploča s crtežom autobusa s obje strane (bez teksta: vrijedi za sve jezike), mala ploča s
# voznim redom, betonska stopa. Lice prema -y. Stvarna veličina; u sceni MJ. Ishodište: tlo, os stupa.
import bpy, math, os, sys
from mathutils import Vector, Matrix
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import finalni_lib as L
from finalni_lib import Gradnja
L.pocni()
V = lambda x, y, z: Vector((x, y, z))
RY = lambda a: Matrix.Rotation(a, 4, "Y")
RX = lambda a: Matrix.Rotation(a, 4, "X")
MM = L.mat("FP057_Metal", "#8E979C", 0.3, metal=1.0); MZ = L.postavi(L.mat("FP057_Zuta", "#F4B41E", 0.35), Coat_Weight=0.5)
MT = L.postavi(L.mat("FP057_Tamna", "#123C4D", 0.45), Coat_Weight=0.3); MB = L.mat("FP057_Bijela", "#F6F3EA", 0.5); MK = L.mat("FP057_Beton", "#A9A69E", 0.95)
g = Gradnja("FP057_ZnakStajalista", [MM])
g.lathe(V(0, 0, 0), [(0.0, 0.001), (0.19, 0.001), (0.19, 0.07), (0.16, 0.10), (0.0, 0.10)], MK, seg=40)
g.cyl(V(0, 0, 1.29), 0.032, 2.4, MM, seg=28); g.sphere(V(0, 0, 2.49), 0.036, MM, seg=20)
Z = 2.12
L.zaobljeno(g, V(0, 0, Z), (0.66, 0.080, 0.66), MT, 0.035, seg=5); L.zaobljeno(g, V(0, 0, Z), (0.60, 0.094, 0.60), MZ, 0.035, seg=5)
for s in (1, -1):
    y = -s * 0.049; b = lambda x, z, w, h, m, d=0.010, r=0.004: L.zaobljeno(g, V(x, y, Z + z), (w, d, h), m, r, seg=3)
    b(0, 0.015, 0.40, 0.33, MT, 0.012, 0.005); b(0, 0.065, 0.33, 0.15, MB, 0.020); b(0, 0.158, 0.20, 0.022, MZ, 0.020)
    for x in (-0.13, 0.13): g.cyl(V(x, y - s * 0.004, Z - 0.085), 0.026, 0.016, MB, axis="y", seg=24); b(x, -0.175, 0.07, 0.06, MT, 0.012, 0.005)
    for x in (-0.23, 0.23): b(x, 0.06, 0.03, 0.10, MT, 0.012, 0.005)
L.zaobljeno(g, V(0, -0.036, 1.30), (0.30, 0.024, 0.42), MT, 0.010, seg=4); L.zaobljeno(g, V(0, -0.050, 1.29), (0.26, 0.010, 0.35), MB, 0.004, seg=3)
for i in range(6): g.box(V(-0.02, -0.0565, 1.42 - i * 0.048), (0.18, 0.004, 0.014), MT)
o = g.obj(None, None, bevel=0.0)
L.zapisi("FP057", [o], opis="v1 (EP48): znak stajališta s crtežom autobusa, bez teksta")
