# FP055 Ulica iza prozora (niz kuća). JEDINA skripta koja gradi FP055_Ulica.blend.
# v1 (22. 12. 2026., EP47): šest jednostavnih pročelja u nizu (36 m), lice prema -y na y = 0, između njih stabla. Služi kao pozadina koja
# klizi iza prozora vozila; niz se nastavlja sam na sebe (početak = kraj). FP055_Nebo: svijetla ploha neba.
# Stvarna veličina; u sceni umanjeno (dalje je). Ishodište: tlo, početak niza (x 0-36).
import bpy, math, os, sys
from mathutils import Vector, Matrix
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import finalni_lib as L
from finalni_lib import Gradnja
L.pocni()
V = lambda x, y, z: Vector((x, y, z))
RY = lambda a: Matrix.Rotation(a, 4, "Y")
RX = lambda a: Matrix.Rotation(a, 4, "X")
BOJE = ["#D98C5F", "#6FA8A3", "#E2B85A", "#C96F62", "#8DB0C9", "#9DB27C"]
MK = [L.mat("FP055_Zid%d" % i, b, 0.8) for i, b in enumerate(BOJE)]
MR = L.mat("FP055_Krov", "#8A4A3C", 0.75); MB = L.mat("FP055_Bijela", "#F3EEE2", 0.7); MS = L.mat("FP055_Prozor", "#36566B", 0.3)
MV = L.mat("FP055_Vrata", "#5B3F2E", 0.6); ML = L.mat("FP055_Krosnja", "#5E8F4E", 0.9); MD = L.mat("FP055_Deblo", "#7A5638", 0.9)
MP = L.mat("FP055_Plocnik", "#B9B6AE", 0.9)
g = Gradnja("FP055_Ulica", [MK[0]])
g.box(V(18, -1.6, 0.05), (36, 3.4, 0.1), MP)
VIS = [6.4, 8.6, 5.6, 7.6, 6.2, 8.2]
for i in range(6):
    x, h = 6 * i + 3, VIS[i]; w = 4.9
    g.box(V(x, 1.5, h / 2), (w, 3, h), MK[i])
    g.box(V(x, 1.5, h + 0.12), (w + 0.35, 3.3, 0.24), MB)
    if i % 2 == 0:
        for k in range(5): g.box(V(x, 1.5, h + 0.24 + 0.17 + k * 0.33), (w * (1 - (k + 0.4) / 5.4), 2.9, 0.34), MR)
    g.box(V(x - 1.4, -0.03, 1.15), (1.0, 0.12, 2.1), MV); g.box(V(x - 1.4, -0.03, 2.3), (1.3, 0.2, 0.14), MB)
    g.box(V(x + 0.8, -0.02, 1.5), (2.1, 0.1, 1.5), MB); g.box(V(x + 0.8, -0.05, 1.5), (1.85, 0.1, 1.25), MS)
    if i in (1, 4): g.box(V(x + 0.8, -0.5, 2.55), (2.4, 1.0, 0.12), MR, rot=RX(math.radians(14)))      # tenda
    kat = 3.5
    while kat + 1.4 < h:
        for dx in (-1.5, 0, 1.5): g.box(V(x + dx, -0.02, kat + 0.65), (0.98, 0.1, 1.4), MB); g.box(V(x + dx, -0.05, kat + 0.65), (0.74, 0.1, 1.16), MS)
        kat += 2.4
    g.cyl(V(6 * i + 6, -1.4, 0.95), 0.13, 1.8, MD, seg=14); g.sphere(V(6 * i + 6, -1.4, 2.7), 1.15, ML, seg=24, scale=(1, 1, 1.15))
o = g.obj(None, None, bevel=0.0)
n = Gradnja("FP055_Nebo", [L.mat("FP055_Nebo", "#A9D3E6", 1.0, emit=0.35)])
n.box(V(0, 0, 0), (60, 0.05, 24), n.mats[0] if hasattr(n, "mats") else bpy.data.materials["FP055_Nebo"]); o2 = n.obj(None, None, bevel=0.0)
L.zapisi("FP055", [o, o2], opis="v1 (EP47): niz kuća i stabala koji klizi iza prozora vozila, i ploha neba")
