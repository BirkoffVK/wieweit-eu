# FP054 Komad unutrašnjosti autobusa (umjesto BU_Stjenka). JEDINA skripta koja gradi FP054_KomadBusa.blend.
# v1 (22. 12. 2026., EP47): stijenka duga 5,2 m s tri velika prozora (0,98-1,92 m), lice prema -y na y = 0. Iznad prozora visoka tamna
# petrolejska ploha (mjesto za natpise u oglasu), ispod svijetla obloga s letvom, žuti rukohvat ispod prozora. Prozori su otvori s
# tankim odsjajem, da se ulica iza njih čisto vidi. Stvarna veličina; u sceni MJ. Ishodište: pod, sredina lica.
import bpy, math, os, sys
from mathutils import Vector, Matrix
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import finalni_lib as L
from finalni_lib import Gradnja
L.pocni()
V = lambda x, y, z: Vector((x, y, z))
RY = lambda a: Matrix.Rotation(a, 4, "Y")
RX = lambda a: Matrix.Rotation(a, 4, "X")
MP = L.mat_rgb("FP054_Petrolej", (0.010, 0.070, 0.115), 0.9)
MO = L.postavi(L.mat("FP054_Obloga", "#DDD5C6", 0.55), Coat_Weight=0.15)
MD = L.mat("FP054_Donji", "#3A7C84", 0.6)
MG = L.mat("FP054_Guma", "#1C2226", 0.5)
MA = L.mat("FP054_Alu", "#B4BABD", 0.3, metal=1.0)
MZ = L.postavi(L.mat("FP054_Zuta", "#F2B81E", 0.28), Coat_Weight=0.6)
W, D, Z0, Z1, HH = 5.2, 0.12, 0.98, 1.92, 4.6
g = Gradnja("FP054_KomadBusa", [MO])
g.box(V(0, D / 2, Z0 / 2), (W, D, Z0), MO)
g.box(V(0, -0.006, 0.20), (W - 0.01, 0.014, 0.36), MD)
L.zaobljeno(g, V(0, -0.012, 0.395), (W - 0.01, 0.026, 0.035), MA, 0.008, seg=3)
g.box(V(0, D / 2, (Z1 + HH) / 2), (W, D, HH - Z1), MP)
L.zaobljeno(g, V(0, -0.03, Z0 - 0.02), (W - 0.02, 0.09, 0.045), MO, 0.016, seg=4)          # polica prozora
L.zaobljeno(g, V(0, -0.014, Z1 + 0.05), (W - 0.02, 0.05, 0.07), MA, 0.014, seg=4)         # letva iznad prozora
xs = [-W / 2 + 0.05, -0.87, 0.87, W / 2 - 0.05]
for x in xs: g.box(V(x, D / 2, (Z0 + Z1) / 2), (0.10, D - 0.004, Z1 - Z0 + 0.002), MO)
for a, b in zip(xs, xs[1:]):                                              # gumeni okvir s oblim kutovima
    x0, x1, r, t = a + 0.05, b - 0.05, 0.11, 0.035; z0, z1 = Z0 + 0.003, Z1 - 0.003; y = D / 2 - 0.02
    g.box(V((x0 + x1) / 2, y, z0 + t / 2), (x1 - x0, 0.05, t), MG); g.box(V((x0 + x1) / 2, y, z1 - t / 2), (x1 - x0, 0.05, t), MG)
    g.box(V(x0 + t / 2, y, (z0 + z1) / 2), (t, 0.05, z1 - z0 - 2 * t + 0.002), MG); g.box(V(x1 - t / 2, y, (z0 + z1) / 2), (t, 0.05, z1 - z0 - 2 * t + 0.002), MG)
    for cx, sx in ((x0 + t, 1), (x1 - t, -1)):
        for cz, sz in ((z0 + t, 1), (z1 - t, -1)):
            for i in range(6):                                            # kut ispunjen stepenicama luka
                u = r * (i + 0.5) / 6; h = r - math.sqrt(max(0.0, r * r - (r - u) ** 2)); g.box(V(cx + sx * u, y, cz + sz * h / 2), (r / 6 + 0.001, 0.046, h + 0.004), MG)
g.rod(V(-W / 2 + 0.1, -0.10, 0.80), V(W / 2 - 0.1, -0.10, 0.80), 0.016, MZ, seg=20)
for x in (-2.3, -0.87, 0.87, 2.3): g.rod(V(x, -0.10, 0.80), V(x, 0.004, 0.80), 0.013, MA, seg=14)
o = g.obj(None, None, bevel=0.0)
L.zapisi("FP054", [o], opis="v1 (EP47): stijenka autobusa s tri prozora i visokom tamnom plohom za natpise")
