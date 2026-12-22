# FP040 Uredski stol s ladičarom (UR_Kit UR_RadniStol, EP30). JEDINA skripta koja gradi FP040_UredskiStol.blend.
# v1 (22. 12. 2026.): mjere kita u metrima, stvarna veličina (u kitu i sceni scale 0,686): ploča 1,6 x 0,75, vrh 0,76,
# ladičar desno (+x), radnik sjedi na -y strani. Hrastova ploča zaobljenog ruba, bijelo lakirano tijelo, petrolej
# ladice s fugom i mjedenim ručkama, leđna ploča od letvica (vidi se kad je kamera ispred stola), provodnik kabela.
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

MH = L.drvo(L.postavi(L.mat("FP040_Hrast", "#C2935E", 0.4), Coat_Weight=0.25), os="X", tamnije=0.8, gustoca=45.0)
ML = L.drvo(L.postavi(L.mat("FP040_HrastLetve", "#B78854", 0.45), Coat_Weight=0.15), os="Z", tamnije=0.8, gustoca=55.0)
MB = L.postavi(L.mat("FP040_Bijela", "#F1EADC", 0.42), Coat_Weight=0.25)
MT = L.postavi(L.mat("FP040_Petrolej", "#2F6F78", 0.42), Coat_Weight=0.25)
MM = L.mat("FP040_Mjed", "#C9A05A", 0.28, metal=0.95)
MC = L.mat("FP040_Crna", "#24272B", 0.6)
g = Gradnja("FP040_UredskiStol", [MH])
LX, WY = 1.6, 0.75
g.ploca(V(0, 0, 0.742), LX, WY, 0.045, 0.036, MH, rot=RX(math.pi / 2), seg=10)                     # vrh 0,76
L.zaobljeno(g, V(-LX / 2 + 0.05, 0, 0.372), (0.04, WY - 0.07, 0.70), MB, 0.008, seg=3)             # lijeva stranica
xd = LX / 2 - 0.26
L.zaobljeno(g, V(xd, 0.012, 0.382), (0.46, WY - 0.09, 0.68), MB, 0.008, seg=3)                     # ladičar
g.box(V(xd, 0.012, 0.03), (0.40, WY - 0.16, 0.06), MC)                                              # uvučeno podnožje
g.box(V(-LX / 2 + 0.05, 0, 0.012), (0.034, WY - 0.12, 0.024), MC)
for k in range(3):
    z = 0.155 + k * 0.22
    L.zaobljeno(g, V(xd, -WY / 2 + 0.042, z), (0.42, 0.022, 0.205), MT, 0.006, seg=3)
    g.rod(V(xd - 0.075, -WY / 2 + 0.014, z + 0.045), V(xd + 0.075, -WY / 2 + 0.014, z + 0.045), 0.006, MM, seg=12)
    for s in (-1, 1): g.rod(V(xd + s * 0.06, -WY / 2 + 0.014, z + 0.045), V(xd + s * 0.06, -WY / 2 + 0.034, z + 0.045), 0.004, MM, seg=8)
yl = WY / 2 - 0.07                                                                                    # leđna ploča s letvicama
g.box(V(-0.23, yl - 0.008, 0.47), (1.02, 0.010, 0.46), MB)
n = 25
for i in range(n):
    L.zaobljeno(g, V(-0.23 - 0.495 + 0.99 * i / (n - 1), yl + 0.004, 0.47), (0.024, 0.016, 0.46), ML, 0.005, seg=2)
g.cyl(V(-0.3, 0.27, 0.7615), 0.032, 0.004, MC, seg=28); g.torus(V(-0.3, 0.27, 0.7625), 0.032, 0.003, MM, seg=28, rseg=8)
o = g.obj(None, None, bevel=0.003, segs=2)
L.zapisi("FP040", [o], opis="v1: hrastov uredski stol s petrolej ladicama i letvicama na leđima (mjere UR_RadniStol)")
