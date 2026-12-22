# FP004 Muffin: košarica + kapica (EP14). JEDINA skripta koja gradi FP004_Muffin.blend.
# v1: 1:1 iz ep14. v2 (21. 12.): naborana papirnata košarica (48 nabora), kvrgava kapica koja se prelijeva preko
# ruba, komadići čokolade, tijesto s reljefom. Ishodište = dno tanjurića FP005; košarica od 0,0094 (u udubini tanjurića).
import bpy, bmesh, math, os, sys, random
from mathutils import Vector, Matrix
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import finalni_lib as L
from finalni_lib import Gradnja
L.pocni()
V = lambda x, y, z: Vector((x, y, z))
RX = lambda a: Matrix.Rotation(a, 4, "X")
RY = lambda a: Matrix.Rotation(a, 4, "Y")
RZ = lambda a: Matrix.Rotation(a, 4, "Z")

MKO = L.tkanina(L.postavi(L.mat_rgb("FP004_Kosarica", (0.85, 0.35, 0.4), 0.55), Sheen_Weight=0.3), jakost=0.05, mjerilo=500.0)
MT = L.tkanina(L.postavi(L.mat_rgb("FP004_Tijesto", (0.45, 0.26, 0.12), 0.75), Subsurface_Weight=0.1, Subsurface_Scale=0.003),
               jakost=0.35, mjerilo=160.0)
MC = L.postavi(L.mat_rgb("FP004_Cokolada", (0.07, 0.035, 0.02), 0.35), Coat_Weight=0.3)
me = bpy.data.meshes.new("FP004_Kosarica"); bm = bmesh.new(); N, Z0, Z1 = 48, 0.0094, 0.057
red = []
for j in range(7):
    z = Z0 + (Z1 - Z0) * j / 6; r = 0.032 + (0.04 - 0.032) * j / 6
    red.append([bm.verts.new((r * (1 + 0.045 * (1 if i % 2 else -1)) * math.cos(2 * math.pi * i / N),
                              r * (1 + 0.045 * (1 if i % 2 else -1)) * math.sin(2 * math.pi * i / N), z)) for i in range(N)])
for j in range(6):
    for i in range(N): bm.faces.new((red[j][i], red[j][(i + 1) % N], red[j + 1][(i + 1) % N], red[j + 1][i]))
bm.faces.new(list(reversed(red[0])))
for f in bm.faces: f.smooth = True
bm.normal_update(); bm.to_mesh(me); bm.free(); me.materials.append(MKO)
kos = L.objekt("FP004_Kosarica", me)
me = bpy.data.meshes.new("FP004_Kapica"); bm = bmesh.new(); rnd = random.Random(14)
for x in bmesh.ops.create_uvsphere(bm, u_segments=48, v_segments=24, radius=0.05)["verts"]:
    a = math.atan2(x.co.y, x.co.x); b = math.acos(max(-1.0, min(1.0, x.co.z / 0.05)))
    f = 1 + 0.035 * math.sin(7 * a) * math.sin(5 * b) + rnd.uniform(-0.012, 0.012)
    z = max(-0.005, x.co.z) * 0.8
    if z < 0.004: f *= 1.05                                                # rub se prelijeva
    x.co = Vector((x.co.x * f, x.co.y * f, z * f + 0.057))
for f in bm.faces: f.smooth = True
for k in range(12):
    t = rnd.uniform(0, 2 * math.pi); p = rnd.uniform(0.15, 1.2)
    c = V(0.05 * math.sin(p) * math.cos(t) * 0.97, 0.05 * math.sin(p) * math.sin(t) * 0.97, max(-0.005, 0.05 * math.cos(p)) * 0.8 + 0.057)
    vs = bmesh.ops.create_icosphere(bm, subdivisions=1, radius=0.006, matrix=Matrix.Translation(c) @ RZ(rnd.uniform(0, 3)) @ Matrix.Diagonal((1, 0.8, 0.6, 1)))["verts"]
    for f in {f for v in vs for f in v.link_faces}: f.material_index = 1
bm.normal_update(); bm.to_mesh(me); bm.free(); me.materials.append(MT); me.materials.append(MC)
kap = L.objekt("FP004_Kapica", me)
L.zapisi("FP004", [kos, kap], opis="v2: muffin u naboranoj košarici s čokoladom")
