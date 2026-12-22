# FP043 Knjige i čaša s olovkama (UR_Kit UR_SitniceStol, EP30). JEDINA skripta koja gradi FP043_SitniceStol.blend.
# v1 (22. 12. 2026.): mjere kita: tri knjige oko x = 0 (vrh 0,119), čaša s olovkama na x = 0,35; ishodište na ploči stola.
# Knjige s koricama, hrptom i listovima; keramička čaša s prugom, šesterokutne olovke sa šiljkom i gumicom.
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

MK = [L.postavi(L.mat("FP043_Korica%d" % i, c, 0.55), Coat_Weight=0.2) for i, c in enumerate(("#2E5E8C", "#E0A93B", "#C64F3D"))]
MP = L.mat("FP043_Listovi", "#F3ECDD", 0.85)
MZ = L.mat("FP043_Zlatna", "#D7B25C", 0.35, metal=0.7)
MB = L.postavi(L.mat("FP043_Keramika", "#F4EFE6", 0.3), Coat_Weight=0.6)
MT = L.postavi(L.mat("FP043_Pruga", "#2F747D", 0.35), Coat_Weight=0.5)
MD = L.mat("FP043_Drvo", "#E3BE8C", 0.6)
MG = L.mat("FP043_Gumica", "#E58E8E", 0.7)
MM = L.mat("FP043_Metal", "#C0C4C8", 0.3, metal=0.9)
MO = [L.postavi(L.mat("FP043_Olovka%d" % i, c, 0.4), Coat_Weight=0.4) for i, c in enumerate(("#C8362B", "#2F747D", "#EDB22F"))]
g = Gradnja("FP043_SitniceStol", [MK[0]])
for k in range(3):
    w, d, z0 = 0.28 - 0.02 * k, 0.2 - 0.004 * k, 0.0005 + 0.0397 * k; R = RZ((0.0, 0.10, -0.06)[k]); T = lambda x, y, z: R @ V(x, y, z)
    for z in (0.002, 0.0365): L.zaobljeno(g, T(0, 0, z0 + z), (w, d, 0.004), MK[k], 0.0015, seg=2, rot=R)
    L.zaobljeno(g, T(0, 0.004, z0 + 0.01925), (w - 0.012, d - 0.014, 0.030), MP, 0.001, seg=1, rot=R)
    L.zaobljeno(g, T(0, -d / 2 + 0.002, z0 + 0.01925), (w, 0.006, 0.038), MK[k], 0.0025, seg=3, rot=R)       # hrbat prema -y
    for sx in (-1, 1): g.box(T(sx * w * 0.36, -d / 2 - 0.0012, z0 + 0.01925), (0.006, 0.001, 0.03), MZ, rot=R)
g.lathe(V(0.35, 0, 0), [(0, 0.0005), (0.036, 0.0005), (0.0395, 0.006), (0.041, 0.115), (0.0395, 0.118), (0.037, 0.115), (0.035, 0.012), (0, 0.012)], MB, seg=40)
g.lathe(V(0.35, 0, 0), [(0.0405, 0.070), (0.0418, 0.072), (0.0421, 0.088), (0.0409, 0.090)], MT, seg=40)
for k, (dx, dy) in enumerate(((-0.022, -0.012), (0.004, 0.02), (0.024, -0.006))):
    a, b = V(0.35 - dx * 0.4, -dy * 0.4, 0.016), V(0.35 + dx, dy, 0.17); u = (b - a).normalized(); rot = u.to_track_quat("Z", "Y").to_matrix().to_4x4()
    g.cyl((a + b) / 2, 0.0052, (b - a).length, MO[k], seg=6, rot=rot, smooth=False)
    if k == 1:
        g.cyl(b + u * 0.004, 0.0055, 0.008, MM, seg=14, rot=rot); g.cyl(b + u * 0.013, 0.005, 0.010, MG, seg=14, rot=rot)
    else:
        g.cyl(b + u * 0.008, 0.0052, 0.016, MD, seg=12, r2=0.0016, rot=rot); g.cyl(b + u * 0.018, 0.0016, 0.004, MO[k], seg=8, r2=0.0003, rot=rot)
o = g.obj(None, None, bevel=0.0, segs=1)
L.zapisi("FP043", [o], opis="v1: tri knjige i keramička čaša s olovkama (mjere UR_SitniceStol)")
