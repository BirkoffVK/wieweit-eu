# FP028 Kuhinjska stolica (KH_Kit KH_Stolica, EP29 EP29_Stolica). JEDINA skripta koja gradi FP028_KuhinjskaStolica.blend.
# v1 (21. 12. 2026.): drvena stolica (hrast) mjera kitove KH_Stolica: tlocrt 0,316 x 0,334, sjedalo (vrh jastuka) 0,35,
# naslon na +y do 0,66. Suženje nogu prema dolje, prečke, naslon s tri letvice i zaobljenom gornjom daskom, jastuk od
# tkanine (terakota) s gumbom i vrpcama. Ishodište: pod, sredina sjedala.
# v2 (21. 12.): mreža u metrima KITA (objekt u kitu i u epizodi ima mjerilo MJ = 0,686, kompleti/kontakti.py) -
# mjere gore su u svijetu, na kraju se geometrija poveća za 1/MJ.
import bpy, bmesh, math, os, sys
from mathutils import Vector, Matrix
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import finalni_lib as L
from finalni_lib import Gradnja
L.pocni()
V = lambda x, y, z: Vector((x, y, z))
MD = L.drvo(L.postavi(L.mat("FP028_Hrast", "#B7895A", 0.42), Coat_Weight=0.25), os="Z", tamnije=0.78, gustoca=55.0)
MJ = L.tkanina(L.mat("FP028_Jastuk", "#C8643F", 0.85), 0.05, 800.0)
MV = L.mat("FP028_Vrpca", "#E9DCC6", 0.8)
g = Gradnja("FP028_KuhinjskaStolica", [MD])
ZS = 0.31                                                                            # vrh drvenog sjedala
L.zaobljeno(g, V(0, 0.005, ZS - 0.011), (0.30, 0.30, 0.022), MD, 0.008, seg=3)
for sx in (-1, 1):
    for sy in (-1, 1):
        top = V(sx * 0.122, sy * 0.122, ZS - 0.02); bot = V(sx * 0.138, sy * 0.138, 0.0)
        d = top - bot; rot = d.to_track_quat("Z", "Y").to_matrix().to_4x4()
        g.cyl((top + bot) / 2, 0.0125, d.length, MD, seg=16, r2=0.017, rot=rot)                 # suženje prema dolje
for z, r in ((0.11, 0.008), (0.17, 0.007)):                                         # prečke
    for a, b in (((-1, -1), (1, -1)), ((-1, 1), (1, 1)), ((-1, -1), (-1, 1)), ((1, -1), (1, 1))):
        k = 0.122 + 0.016 * (1 - z / ZS)
        g.rod(V(a[0] * k, a[1] * k, z), V(b[0] * k, b[1] * k, z), r, MD, seg=10)
for sx in (-1, 1):                                                                  # stražnji stupovi naslona
    g.rod(V(sx * 0.122, 0.135, ZS - 0.02), V(sx * 0.13, 0.158, 0.64), 0.0125, MD, seg=14)
L.zaobljeno(g, V(0, 0.158, 0.625), (0.29, 0.03, 0.065), MD, 0.012, seg=4,
            rot=Matrix.Rotation(-0.08, 4, "X"))                                      # gornja daska
L.zaobljeno(g, V(0, 0.149, 0.45), (0.25, 0.02, 0.025), MD, 0.006, seg=3, rot=Matrix.Rotation(-0.08, 4, "X"))
for x in (-0.06, 0.0, 0.06):                                                        # letvice
    g.rod(V(x, 0.148, 0.45), V(x, 0.157, 0.595), 0.008, MD, seg=10)
# jastuk: napuhan (deblji u sredini), gumb, vrpce oko stražnjih stupova
pf = set(g.bm.faces)
bm2 = bmesh.new(); bmesh.ops.create_cube(bm2, size=2.0)
bmesh.ops.subdivide_edges(bm2, edges=bm2.edges[:], cuts=8, use_grid_fill=True)
for v in bm2.verts:
    u = max(abs(v.co.x), abs(v.co.y)); k = (1 - u ** 3) ** 0.5
    v.co = V(v.co.x * 0.137 * (1 - 0.04 * k), v.co.y * 0.137 * (1 - 0.04 * k) + 0.002,
             (ZS - 0.002) + (v.co.z + 1) / 2 * (0.01 + 0.032 * k))                  # dno ravno, vrh do 0,35
bmesh.ops.remove_doubles(bm2, verts=bm2.verts[:], dist=1e-5)
me = bpy.data.meshes.new("_j"); bm2.to_mesh(me); bm2.free(); g.bm.from_mesh(me); bpy.data.meshes.remove(me)
g._tag(pf, MJ, True)
g.sphere(V(0, 0.002, ZS + 0.035), 0.0055, MV, seg=10, scale=(1, 1, 0.5))
for sx in (-1, 1):
    g.torus(V(sx * 0.123, 0.13, ZS + 0.012), 0.016, 0.0025, MV, seg=16, rseg=6)
bmesh.ops.scale(g.bm, vec=(1 / 0.686,) * 3, verts=g.bm.verts[:])                  # metri kita
o = g.obj(None, None, bevel=0.002 / 0.686, segs=2)
L.zapisi("FP028", [o], opis="v2 (metri kita): hrastova kuhinjska stolica s letvicama i jastukom (mjere KH_Stolica)")
