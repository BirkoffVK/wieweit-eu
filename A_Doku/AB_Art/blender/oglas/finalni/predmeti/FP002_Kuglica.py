# FP002 Papirnata kuglica, 3 varijante (EP13). JEDINA skripta koja gradi FP002_Kuglica.blend.
# v1: 1:1 iz ep13 kuglica(). v2 (21. 12.): prava zgužvana kuglica - gušća mreža, ravne plohe i oštri pregibi
# (presjeci ravninama), papir koji malo propušta svjetlo. Polumjer isti (0,75 šake lika 100).
# v3 (21. 12., Gemini): žuti zgužvani post-it (bijela se u letu ne vidi na mobitelu).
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

R = 0.04125088
M = L.postavi(L.mat_rgb("FP002_Papir", (0.98, 0.80, 0.10), 0.85), Subsurface_Weight=0.25, Subsurface_Scale=0.004,
              Sheen_Weight=0.2)
L.tkanina(M, jakost=0.08, mjerilo=600.0)
ob = []
for i in (1, 2, 3):
    me = bpy.data.meshes.new("FP002_Kuglica_%d" % i); bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=3, radius=R)
    rnd = random.Random(100 + 7 * i)
    for v in bm.verts: v.co *= 1.0 + rnd.uniform(-0.12, 0.06)
    for _ in range(9):                                                    # pregibi: ravnine režu vrhove
        n = V(rnd.uniform(-1, 1), rnd.uniform(-1, 1), rnd.uniform(-1, 1)).normalized(); d0 = rnd.uniform(0.35, 0.8) * R
        for v in bm.verts:
            s = v.co.dot(n) - d0
            if s > 0: v.co -= n * s * rnd.uniform(0.5, 0.8)
    for v in bm.verts: v.co *= 1.0 + rnd.uniform(-0.03, 0.03)
    for f in bm.faces: f.smooth = False
    bm.to_mesh(me); bm.free(); me.materials.append(M)
    o = L.objekt(me.name, me); o.location.x = (i - 1) * 0.12; ob.append(o)
L.zapisi("FP002", ob, opis="v2: tri zgužvane kuglice papira s oštrim pregibima")
