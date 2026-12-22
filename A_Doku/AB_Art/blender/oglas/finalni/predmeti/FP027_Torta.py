# FP027 Torta (EP29 EP29_Torta). JEDINA skripta koja gradi FP027_Torta.blend.
# v2 (21. 12.): STVARNA VELIČINA, mjerilo 1 - mjere niže su u mjerilu scene (MJ 0,686), model x 1/MJ (torta ~28 cm).
# v1 (21. 12. 2026.): torta na porculanskom tanjuru s rubom. Ružičasta glazura, čokoladni preljev s kapima niz bok,
# vijenac bijelih ruža od kreme, jagode s listićima, mrvice uz dno. Ishodište: sredina dna tanjura.
# Mjere u metrima svijeta: tanjur r 0,125; torta r 0,095, visina 0,085 (vrh 0,097); ukupno do 0,13.
import bpy, bmesh, math, os, sys
from mathutils import Vector, Matrix
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import finalni_lib as L
from finalni_lib import Gradnja
L.pocni()
V = lambda x, y, z: Vector((x, y, z))
MT = L.postavi(L.mat("FP027_Tanjur", "#FAF8F4", 0.12), Coat_Weight=0.8)
MG = L.postavi(L.mat("FP027_Glazura", "#F2A7B8", 0.35), Subsurface_Weight=0.15, Coat_Weight=0.2)
MC = L.postavi(L.mat("FP027_Cokolada", "#4A2618", 0.18), Coat_Weight=0.6)
MK = L.postavi(L.mat("FP027_Krema", "#FFF8EE", 0.45), Subsurface_Weight=0.2)
MJ = L.postavi(L.mat("FP027_Jagoda", "#D21F2E", 0.22), Coat_Weight=0.7)
ML = L.mat("FP027_List", "#3E8E3A", 0.5)
MS = L.mat("FP027_Sjemenke", "#F3D36B", 0.5)
g = Gradnja("FP027_Torta", [MT])
g.lathe(V(0, 0, 0), [(0, 0), (0.08, 0), (0.085, 0.004), (0.11, 0.008), (0.125, 0.014), (0.127, 0.017), (0.122, 0.016),
                     (0.105, 0.011), (0.09, 0.009), (0, 0.009)], MT, seg=64)
Z0, R, HT = 0.009, 0.095, 0.085
g.lathe(V(0, 0, 0), [(0, Z0 - 0.001), (R - 0.004, Z0 - 0.001), (R, Z0 + 0.004), (R, Z0 + HT - 0.008), (R - 0.006, Z0 + HT - 0.001),
                     (R - 0.012, Z0 + HT), (0, Z0 + HT)], MG, seg=64)
ZV = Z0 + HT
g.lathe(V(0, 0, 0), [(0, ZV + 0.0005), (R - 0.006, ZV + 0.0005), (R - 0.001, ZV - 0.004), (R + 0.0025, ZV - 0.009),
                     (R + 0.0025, ZV - 0.0125), (R + 0.0012, ZV - 0.014), (R - 0.004, ZV - 0.005), (0, ZV - 0.003)], MC, seg=64)
for i in range(11):                                                                  # kapi preljeva
    a = 2 * math.pi * (i + 0.3 * math.sin(i * 2.1)) / 11; dl = 0.018 + 0.012 * ((i * 7) % 5) / 4
    p = V(math.cos(a) * (R + 0.0022), math.sin(a) * (R + 0.0022), ZV - 0.011); q = p - V(0, 0, dl)
    g.rod(p, q, 0.0034, MC, seg=10); g.sphere(q, 0.0042, MC, seg=10)
for i in range(12):                                                                  # ruže od kreme
    a = 2 * math.pi * i / 12; c = V(math.cos(a) * 0.078, math.sin(a) * 0.078, ZV + 0.006)
    g.lathe(c, [(0, 0), (0.011, 0), (0.012, 0.004), (0.009, 0.009), (0.005, 0.013), (0.002, 0.016), (0, 0.017)], MK, seg=12)
    for k in range(5):
        b = a + 2 * math.pi * k / 5
        g.sphere(c + V(math.cos(b) * 0.007, math.sin(b) * 0.007, 0.004), 0.0045, MK, seg=8)
for i, (rr, a) in enumerate(((0.0, 0.0), (0.035, 0.3), (0.035, 2.4), (0.035, 4.5))):    # jagode
    c = V(math.cos(a) * rr, math.sin(a) * rr, ZV + 0.002)
    rot = Matrix.Rotation(0.35 if i else 0.0, 4, "X") @ Matrix.Rotation(a, 4, "Z")
    g.lathe(c, [(0, 0), (0.006, 0.002), (0.012, 0.009), (0.013, 0.016), (0.011, 0.022), (0.006, 0.026), (0, 0.027)], MJ, seg=20, rot=rot)
    for k in range(10):
        b = 2 * math.pi * k / 10; z = 0.008 + 0.012 * (k % 3) / 2
        g.sphere(c + rot.to_3x3() @ V(math.cos(b) * 0.0122, math.sin(b) * 0.0122, z), 0.0011, MS, seg=6)
    for k in range(5):
        b = 2 * math.pi * k / 5
        g.box(c + rot.to_3x3() @ V(math.cos(b) * 0.006, math.sin(b) * 0.006, 0.027), (0.011, 0.004, 0.0015), ML,
              rot=rot @ Matrix.Rotation(b, 4, "Z") @ Matrix.Rotation(0.4, 4, "Y"))
for i in range(28):                                                                  # mrvice uz dno
    a = 2 * math.pi * i / 28 + 0.11 * (i % 3)
    g.sphere(V(math.cos(a) * (R + 0.004), math.sin(a) * (R + 0.004), Z0 + 0.003), 0.0028 + 0.001 * (i % 2), MK, seg=6)
bmesh.ops.scale(g.bm, vec=(1 / 0.686,) * 3, verts=g.bm.verts[:])                  # v2: stvarna veličina
o = g.obj(None, None, bevel=0, segs=1)
L.zapisi("FP027", [o], opis="v2 stvarna veličina: ružičasta torta s čokoladnim preljevom, ružama od kreme i jagodama na tanjuru")
