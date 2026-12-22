# FP049 Red od tri sjedala u čekaonici (AE_Kit AE_Sjedala3). JEDINA skripta koja gradi FP049_SjedalaAerodrom.blend.
# v1 (22. 12. 2026., EP41): glavne mjere kitovih sjedala (sjedala na x -0,6 / 0 / 0,6, vrh sjedala 0,47, naslon na +y), lice prema -y.
# Metalna greda i noge, svijetle tapecirane školjke, jastuci sjedala i naslona s rubom, nasloni za ruke s tamnom gumom.
# Mreža u stvarnoj veličini; u sceni (kit, epizoda) scale MJ = 0,686. Ishodište: pod, sredina reda.
import bpy, math, os, sys
from mathutils import Vector, Matrix
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import finalni_lib as L
from finalni_lib import Gradnja
L.pocni()
V = lambda x, y, z: Vector((x, y, z))
NAG = Matrix.Rotation(math.radians(-8), 4, "X")
MM = L.mat("FP049_Metal", "#AEB4B8", 0.28, metal=1.0)
MS = L.mat("FP049_Skoljka", "#3B444A", 0.45)
MT = L.tkanina(L.mat("FP049_Jastuk", "#D3CBBB", 0.8), 0.05, 700.0)
MG = L.mat("FP049_Guma", "#1F2427", 0.6)
g = Gradnja("FP049_SjedalaAerodrom", [MT])
L.zaobljeno(g, V(0, 0.02, 0.3), (1.86, 0.09, 0.06), MM, 0.018, seg=4)                       # greda
for s in (1, -1):
    L.zaobljeno(g, V(s * 0.86, 0.0, 0.05), (0.07, 0.56, 0.035), MM, 0.014, seg=4)           # stopa
    L.zaobljeno(g, V(s * 0.86, 0.02, 0.17), (0.055, 0.075, 0.24), MM, 0.016, seg=4)         # noga
    for sy in (1, -1): g.cyl(V(s * 0.86, sy * 0.235, 0.016), 0.03, 0.032, MG, seg=20)
for i in range(3):
    x = (i - 1) * 0.6
    L.zaobljeno(g, V(x, 0.0, 0.365), (0.53, 0.5, 0.05), MS, 0.022, seg=4)                   # školjka sjedala
    L.zaobljeno(g, V(x, -0.03, 0.425), (0.51, 0.485, 0.09), MT, 0.038, seg=6)               # jastuk, vrh 0,47
    L.zaobljeno(g, V(x, 0.272, 0.70), (0.53, 0.035, 0.56), MS, 0.016, seg=4, rot=NAG)       # leđna školjka
    L.zaobljeno(g, V(x, 0.232, 0.71), (0.51, 0.07, 0.50), MT, 0.032, seg=6, rot=NAG)        # jastuk naslona
    g.box(V(x, 0.03, 0.335), (0.12, 0.2, 0.03), MM)                                         # spoj s gredom
for i in range(4):
    x = -0.9 + i * 0.6
    L.zaobljeno(g, V(x, -0.17, 0.48), (0.035, 0.045, 0.25), MM, 0.012, seg=3)               # nosač
    L.zaobljeno(g, V(x, 0.17, 0.48), (0.035, 0.045, 0.25), MM, 0.012, seg=3)
    L.zaobljeno(g, V(x, 0.0, 0.62), (0.055, 0.43, 0.04), MG, 0.018, seg=5)                  # naslon za ruke
    L.zaobljeno(g, V(x, 0.0, 0.345), (0.03, 0.36, 0.035), MM, 0.01, seg=3)
o = g.obj(None, None, bevel=0.002, segs=2)
L.zapisi("FP049", [o], opis="v1 (EP41): tri sjedala u čekaonici na metalnoj gredi, tapecirana (mjere AE_Sjedala3)")
