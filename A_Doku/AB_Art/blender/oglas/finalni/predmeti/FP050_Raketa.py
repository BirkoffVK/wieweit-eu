# FP050 Raketa (jackpot u igri). JEDINA skripta koja gradi FP050_Raketa.blend.
# v1 (22. 12. 2026., EP44): mjere i oblik iz vozila/raketa.py, bez rampe; dva objekta s istim ishodištem (dno mlaznice, os +z):
# FP050_Raketa (tijelo, krilca, prozorčići, mlaznica) i FP050_Plamen (u sceni se skalira, 0 = ugašen).
# Boja livreje: materijali FP050_Livreja (nos, pojasevi, krilca); u epizodi se mijenja kopijom materijala.
import bpy, math, os, sys
from mathutils import Vector, Matrix
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import finalni_lib as L
from finalni_lib import Gradnja
L.pocni()
V = lambda x, y, z: Vector((x, y, z))
MB = L.mat("FP050_Bijela", "#F4F4F1", 0.28, coat=0.8)
ML = L.mat("FP050_Livreja", "#D9383A", 0.3, coat=0.8)
MK = L.mat("FP050_Krom", "#D5D9DD", 0.15, metal=1.0)
MS = L.mat("FP050_TamnoSiva", "#4A4E55", 0.35, metal=0.8)
MC = L.mat("FP050_Crna", "#1D1E21", 0.5)
MP = L.mat("FP050_Staklo", "#3B6E9E", 0.05, coat=1.0)
RB, ZB1, ZT = 0.22, 1.50, 2.45
def ogiva(z):
    t = max(0.0, (z - ZB1) / (ZT - ZB1)); return max(0.004, RB * math.sqrt(max(0.0, 1 - t ** 1.9)) * (1 - 0.15 * t))
g = Gradnja("FP050_Raketa", [MB])
def pojas(z0, z1, m, n=1):
    g.lathe((0, 0, 0), [(ogiva(z0 + (z1 - z0) * i / n), z0 + (z1 - z0) * i / n) for i in range(n + 1)], m, seg=64)
g.lathe((0, 0, 0), [(0.001, 0.20), (0.15, 0.20), (0.19, 0.22), (0.205, 0.26), (RB, 0.32)], MB, seg=64)
for z0, z1, m, n in ((0.32, 0.66, MB, 1), (0.66, 0.70, ML, 1), (0.70, 1.12, MB, 1), (1.12, 1.15, ML, 1), (1.15, 1.50, MB, 1),
                     (1.50, 1.78, MB, 8), (1.78, 2.45, ML, 22)): pojas(z0, z1, m, n)
fin = [(0.0, 0.92), (0.0, 0.10), (0.30, -0.08), (0.36, -0.08), (0.36, 0.10), (0.10, 0.62)]
for i in range(4):                                                        # krilca
    R = Matrix.Rotation(math.pi / 4 + i * math.pi / 2, 4, "Z"); mi = g._mi(ML)
    a = [g.bm.verts.new(R @ V(RB - 0.02 + u, 0.022, z)) for u, z in fin]; b = [g.bm.verts.new(R @ V(RB - 0.02 + u, -0.022, z)) for u, z in fin]
    F = [g.bm.faces.new(a), g.bm.faces.new(b[::-1])] + [g.bm.faces.new((a[k], b[k], b[(k + 1) % 6], a[(k + 1) % 6])) for k in range(6)]
    for f in F: f.material_index = mi
for z, rr, ang in ((1.30, 0.085, -90), (1.62, 0.055, -90), (1.30, 0.085, 90), (1.30, 0.085, 0), (1.30, 0.085, 180)):   # prozorčići
    an = math.radians(ang); n = V(math.cos(an), math.sin(an), 0); q = n.to_track_quat("Z", "X").to_matrix().to_4x4(); c = n * (ogiva(z) + 0.002) + V(0, 0, z)
    g.lathe(c, [(rr + 0.016 * math.cos(k * math.pi / 5), 0.016 * math.sin(k * math.pi / 5)) for k in range(11)], MK, seg=36, rot=q)
    g.sphere(c - n * 0.004, rr, MP, seg=24, scale=(1, 1, 0.16), rot=q)
g.lathe((0, 0, 0), [(0.10, 0.20), (0.085, 0.16), (0.10, 0.10), (0.135, 0.03), (0.15, 0.0)], MS, seg=48)
g.lathe((0, 0, 0), [(0.142, 0.004), (0.128, 0.03), (0.09, 0.10), (0.075, 0.16)], MC, seg=48)
g.torus(V(0, 0, 0.205), 0.17, 0.012, MK, seg=48, rseg=8)
g.rod(V(0, 0, ZT - 0.01), V(0, 0, ZT + 0.14), 0.007, MK); g.sphere(V(0, 0, ZT + 0.15), 0.018, MK, seg=12)
r = g.obj(None, None, bevel=0.004, segs=2)
def kap(ime, duz, sir, m, z0):                                            # kapljica plamena prema dolje
    pr = [(0.001, z0 - duz)] + [(sir * math.sin(math.pi * 0.5 * i / 20) ** 0.7 * (1 - 0.25 * i / 20), z0 - duz * (1 - i / 20)) for i in range(1, 20)]
    p.lathe((0, 0, 0), pr + [(sir * 0.72, z0), (0.001, z0)], m, seg=40)
p = Gradnja("FP050_Plamen", [])
kap("v", 1.05, 0.20, L.mat("FP050_PlamenVanjski", "#FF7A1A", 0.5, emit=4.0), 0.03)
kap("j", 0.55, 0.13, L.mat("FP050_PlamenJezgra", "#FFD34A", 0.5, emit=6.0), 0.06)
pl = p.obj(None, None, bevel=0)
L.zapisi("FP050", [r, pl], opis="v1 (EP44): raketa u jednoj mreži i odvojeni plamen")
