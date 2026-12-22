# FP025 Mekani jastuk za leđa (EP28 EP28_Jastuk). JEDINA skripta koja gradi FP025_Jastuk.blend.
# v1 (21. 12. 2026.): napuhani jastuk (deblji u sredini, tanji prema rubovima), rub (paspul) okolo, gumb sprijeda i
# straga, tkanina s baršunastim sjajem. Mjere u metrima svijeta (objekt mjerila 1): 0,42 (x) x 0,38 (y) x 0,14 (z),
# debljina po lokalnoj osi z, ishodište u središtu.
import bpy, bmesh, math, os, sys
from mathutils import Vector, Matrix
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import finalni_lib as L
from finalni_lib import Gradnja
L.pocni()
V = lambda x, y, z: Vector((x, y, z))
MT = L.tkanina(L.postavi(L.mat("FP025_Tkanina", "#8FB996", 0.8), Sheen_Weight=0.5, Sheen_Roughness=0.45), 0.05, 700.0)
MP = L.tkanina(L.mat("FP025_Rub", "#F4EBDD", 0.8), 0.04, 700.0)
MG = L.mat("FP025_Gumb", "#5E7F64", 0.5)
HX, HY, HZ = 0.21, 0.19, 0.07

g = Gradnja("FP025_Jastuk", [MT])
pf = set(g.bm.faces)
bmesh.ops.create_cube(g.bm, size=2.0)
bmesh.ops.subdivide_edges(g.bm, edges=g.bm.edges[:], cuts=14, use_grid_fill=True)
sve = set(v for f in g.bm.faces for v in f.verts)
for v in sve: v.co = Vector((v.co.x * HX, v.co.y * HY, v.co.z))
for v in sve:                                                        # napuhni: debljina pada prema rubu
    u = max(abs(v.co.x) / HX, abs(v.co.y) / HY); k = (1 - u ** 2.4) ** 0.5
    v.co.z = (HZ * k + 0.006) * (1 if v.co.z > 0 else -1)
    v.co.x *= 1 - 0.05 * k; v.co.y *= 1 - 0.05 * k
bmesh.ops.remove_doubles(g.bm, verts=g.bm.verts[:], dist=1e-5)
for f in g.bm.faces: f.smooth = True
bmesh.ops.recalc_face_normals(g.bm, faces=g.bm.faces)
# rub (paspul) okolo
tocke = []
for i in range(64):
    a = 2 * math.pi * i / 64; cx, cy = math.cos(a), math.sin(a); s = 1 / max(abs(cx) / HX, abs(cy) / HY)
    tocke.append(V(cx * s * 0.995, cy * s * 0.995, 0))
for i in range(64): g.rod(tocke[i], tocke[(i + 1) % 64], 0.0085, MP, seg=8)
for zz in (1, -1): g.sphere(V(0, 0, zz * (HZ + 0.002)), 0.016, MG, seg=12, scale=(1, 1, 0.45))
o = g.obj(None, None, bevel=0, segs=1)
L.zapisi("FP025", [o], opis="v1: napuhani jastuk s paspulom i gumbima")
