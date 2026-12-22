# FP052 Stup u autobusu (BU_Kit BU_Stup). JEDINA skripta koja gradi FP052_Stup.blend.
# v1 (22. 12. 2026., EP47): mjere kitova stupa (visina 2,32, polumjer 0,02), oblo žuto lakirano, metalne prirubnice s vijcima,
# spojnica na sredini. Mreža u stvarnoj veličini; u sceni scale MJ = 0,686. Ishodište: pod, os stupa.
import bpy, math, os, sys
from mathutils import Vector, Matrix
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import finalni_lib as L
from finalni_lib import Gradnja
L.pocni()
V = lambda x, y, z: Vector((x, y, z))
RY = lambda a: Matrix.Rotation(a, 4, "Y")
RX = lambda a: Matrix.Rotation(a, 4, "X")
MZ = L.postavi(L.mat("FP052_Zuta", "#F2B81E", 0.28), Coat_Weight=0.6)
MM = L.mat("FP052_Metal", "#A9B0B4", 0.3, metal=1.0)
g = Gradnja("FP052_Stup", [MZ]); H = 2.32
g.cyl(V(0, 0, H / 2), 0.02, H - 0.01, MZ, seg=32)
for z, s in ((0.0, 1), (H, -1)):
    g.lathe(V(0, 0, 0), [(0.0, z + s * 0.001), (0.052, z + s * 0.001), (0.052, z + s * 0.010), (0.034, z + s * 0.018), (0.026, z + s * 0.05), (0.0205, z + s * 0.055)], MM, seg=36)
    for i in range(4):
        a = math.pi / 4 + i * math.pi / 2; g.cyl(V(0.040 * math.cos(a), 0.040 * math.sin(a), z + s * 0.0145), 0.005, 0.008, MM, seg=12)
g.cyl(V(0, 0, 1.55), 0.0245, 0.05, MM, seg=32)
o = g.obj(None, None, bevel=0.0)
L.zapisi("FP052", [o], opis="v1 (EP47): žuti stup u autobusu s metalnim prirubnicama (mjere BU_Stup)")
