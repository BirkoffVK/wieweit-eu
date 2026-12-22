# FP041 Uredska stolica na kotačićima (UR_Kit UR_Stolica, EP30). JEDINA skripta koja gradi FP041_UredskaStolica.blend.
# v1 (22. 12. 2026.): mjere kita (sjedalo vrh 0,51, naslon na +y do 1,05, nasloni za ruke 0,62, lice prema -y, ishodište
# pod) - kontakti sjedenja ostaju. Aluminijska zvijezda s 5 krakova, dvostruki kotačići, plinski stup s mijehom,
# tapecirano sjedalo i zakrivljeni naslon s okomitim šavom, mekani nasloni za ruke.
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

MT = L.tkanina(L.mat("FP041_Tkanina", "#2F747D", 0.85), 0.06, 700.0)
MK = L.tkanina(L.mat("FP041_Rub", "#24585F", 0.85), 0.05, 700.0)
MA = L.mat("FP041_Alu", "#B9BEC4", 0.3, metal=0.95)
MC = L.postavi(L.mat("FP041_Crna", "#25282C", 0.45), Coat_Weight=0.2)
MG = L.mat("FP041_Guma", "#17191B", 0.8)
g = Gradnja("FP041_UredskaStolica", [MT])
def jastuk(c, size, kut=0.0, pregib=0.0, bump=0.012):
    """napuhan jastuk: zaobljen kvadar, sredina malo deblja, pregib = zakrivljenost po x (naslon grli leđa)"""
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=2.0)
    bmesh.ops.subdivide_edges(bm, edges=bm.edges[:], cuts=14, use_grid_fill=True)
    p = 5.0
    for v in bm.verts:
        q = v.co.copy(); s = (abs(q.x) ** p + abs(q.y) ** p + abs(q.z) ** p) ** (1 / p); q /= s
        x, y, z = q.x * size[0] / 2, q.y * size[1] / 2, q.z * size[2] / 2
        if size[1] < size[2]: y += math.copysign(bump, q.y) * (1 - q.x ** 2) * (1 - q.z ** 2) - pregib * q.x ** 2
        else: z += math.copysign(bump, q.z) * (1 - q.x ** 2) * (1 - q.y ** 2)
        v.co = V(x, y, z)
    bmesh.ops.transform(bm, matrix=Matrix.Translation(c) @ RX(kut), verts=bm.verts)
    return bm
def dodaj(bm, m):
    pf = set(g.bm.faces); me = bpy.data.meshes.new("_j"); bm.to_mesh(me); bm.free(); g.bm.from_mesh(me); bpy.data.meshes.remove(me); g._tag(pf, m, True)
for k in range(5):                                                                     # zvijezda i kotačići
    a = k * 2 * math.pi / 5 + 0.3; c, s = math.cos(a), math.sin(a)
    d = V(0.27 * c, 0.27 * s, 0.082) - V(0.02 * c, 0.02 * s, 0.115); rot = d.to_track_quat("Z", "Y").to_matrix().to_4x4()
    g.cyl(V(0.145 * c, 0.145 * s, 0.0985), 0.024, d.length, MA, seg=16, r2=0.015, rot=rot)
    g.sphere(V(0.27 * c, 0.27 * s, 0.08), 0.018, MA, seg=14)
    g.cyl(V(0.27 * c, 0.27 * s, 0.062), 0.007, 0.03, MC, seg=10)
    for w in (-1, 1):
        p = V(0.27 * c - w * 0.013 * s, 0.27 * s + w * 0.013 * c, 0.031); os_ = V(-s, c, 0).to_track_quat("Z", "Y").to_matrix().to_4x4()
        g.cyl(p, 0.031, 0.016, MG, seg=22, rot=os_); g.cyl(p, 0.018, 0.019, MA, seg=16, rot=os_)
    g.sphere(V(0.27 * c, 0.27 * s, 0.045), 0.021, MC, seg=12, scale=(1, 1, 0.8))
g.cyl(V(0, 0, 0.115), 0.042, 0.05, MA, seg=24)
g.lathe(V(0, 0, 0.14), [(0, 0), (0.034, 0), (0.034, 0.02), (0.03, 0.03), (0.034, 0.04), (0.03, 0.05), (0.034, 0.06), (0.03, 0.07), (0.034, 0.08),
                        (0.02, 0.10), (0.02, 0.27), (0, 0.27)], MC, seg=24)
g.cyl(V(0, 0, 0.36), 0.0145, 0.12, MA, seg=20)
L.zaobljeno(g, V(0, 0.02, 0.418), (0.2, 0.26, 0.032), MC, 0.012, seg=3)                       # mehanizam
g.rod(V(0.08, -0.02, 0.415), V(0.21, -0.05, 0.405), 0.006, MC, seg=10); g.sphere(V(0.215, -0.051, 0.405), 0.012, MC, seg=10)
dodaj(jastuk(V(0, 0, 0.464), (0.49, 0.47, 0.076), bump=0.008), MT)                             # sjedalo, vrh 0,51
nk = math.radians(-8)
dodaj(jastuk(V(0, 0.252, 0.8), (0.45, 0.066, 0.5), kut=nk, pregib=0.03, bump=0.009), MT)       # naslon do 1,05
L.zaobljeno(g, V(0, 0.292, 0.80), (0.30, 0.018, 0.36), MC, 0.008, seg=3, rot=RX(nk))           # školjka straga
g.rod(V(0, 0.12, 0.415), V(0, 0.255, 0.43), 0.017, MC, seg=14); g.rod(V(0, 0.255, 0.43), V(0, 0.283, 0.68), 0.017, MC, seg=14)
g.sphere(V(0, 0.255, 0.43), 0.019, MC, seg=14)
for s in (-1, 1):                                                                       # nasloni za ruke
    g.rod(V(s * 0.17, 0.02, 0.418), V(s * 0.262, 0.02, 0.43), 0.011, MA, seg=12); g.sphere(V(s * 0.262, 0.02, 0.43), 0.0125, MA, seg=12)
    g.rod(V(s * 0.262, 0.02, 0.43), V(s * 0.262, 0.02, 0.605), 0.011, MA, seg=12)
    L.zaobljeno(g, V(s * 0.255, 0.02, 0.618), (0.05, 0.27, 0.028), MC, 0.012, seg=4)
o = g.obj(None, None, bevel=0.0, segs=1)
L.zapisi("FP041", [o], opis="v1: tapecirana uredska stolica s aluminijskom zvijezdom i kotačićima (mjere UR_Stolica)")
