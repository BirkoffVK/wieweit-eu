# FP058 Papirnati avion (EP51). JEDINA skripta koja gradi FP058_PapirnatiAvion.blend.
# v1 (23. 12. 2026.): presavijena strelica od crvenog papira, nos prema -y, ishodište u težištu.
# v2 (23. 12. 2026., Kresimir: reklamiramo web adresu): žut papir, šira krila, preko oba krila rukom napisano "wieweit.com".
# Natpis se čita kad je nos prema dolje (gledatelj vidi gornju stranu, rep gore). Crveni podignuti rubovi i trup.
import bpy, bmesh, math, os, sys
from mathutils import Vector, Matrix
from mathutils.bvhtree import BVHTree
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import finalni_lib as L
L.pocni()
V = lambda x, y, z: Vector((x, y, z))
MP = L.postavi(L.mat("FP058_Papir", "#FFC928", 0.75), Sheen_Weight=0.15)
MU = L.postavi(L.mat("FP058_PapirUnutra", "#E8452C", 0.75), Sheen_Weight=0.15)
MT = L.mat("FP058_Slova", "#12303A", 0.8)
me = bpy.data.meshes.new("FP058_Avion"); bm = bmesh.new()
nos = V(0, -0.16, 0.0)
def ploha(tocke, m):
    f = bm.faces.new([bm.verts.new(p) for p in tocke]); f.material_index = m; f.smooth = False
for s in (1, -1):
    a, b, c, d = V(s * 0.004, 0.14, 0.012), V(s * 0.075, 0.14, 0.020), V(s * 0.162, 0.13, 0.022), V(s * 0.176, 0.125, 0.054)
    n1, n2, n3 = nos + V(s * 0.003, 0.0, 0.002), nos + V(s * 0.008, 0.012, 0.002), nos + V(s * 0.012, 0.035, 0.002)
    ploha([n1, n2, b, a][::s], 0); ploha([n2, n3, c, b][::s], 0)          # krilo s pregibom
    ploha([n3, d, c][::s], 1)                                            # podignut rub
    ploha([n1, a, V(s * 0.003, 0.13, -0.050), nos + V(s * 0.003, 0.03, -0.012)][::s], 1)   # trup ispod krila
bvh = BVHTree.FromBMesh(bm)
# natpis: pismo -> mreža, spuštena na krila (1,8 mm iznad papira debelog 2,2 mm)
cu = bpy.data.curves.new("FP058_Tekst", "FONT"); cu.body = "wieweit.com"; cu.font = bpy.data.fonts.load("C:/Windows/Fonts/segoeprb.ttf")
cu.align_x = "CENTER"; cu.align_y = "CENTER"; cu.size = 0.1; cu.resolution_u = 4
to = L.objekt("FP058_Tekst", cu); bpy.context.view_layer.update(); tm = bpy.data.meshes.new_from_object(to); bpy.data.objects.remove(to, do_unlink=True)
bt = bmesh.new(); bt.from_mesh(tm); bmesh.ops.triangulate(bt, faces=bt.faces[:])
xs = [v.co.x for v in bt.verts]; ys = [v.co.y for v in bt.verts]; k = 0.262 / (max(xs) - min(xs)); cx, cy = (max(xs) + min(xs)) / 2, (max(ys) + min(ys)) / 2
for v in bt.verts: v.co = V((v.co.x - cx) * k, (v.co.y - cy) * k * 1.25 + 0.094, 0)
for _ in range(2): bmesh.ops.subdivide_edges(bt, edges=[e for e in bt.edges if e.calc_length() > 0.006], cuts=1); bmesh.ops.triangulate(bt, faces=bt.faces[:])
van = 0; z0 = 0.017
for v in bt.verts:
    h = bvh.ray_cast(V(v.co.x, v.co.y, 1), V(0, 0, -1))[0]
    if h is None or h.z < 0: van += 1; v.co.z = z0 + 0.0029
    else: v.co.z = h.z + 0.0029
print("FP058 slova izvan krila:", van, "od", len(bt.verts), "y", round(min(v.co.y for v in bt.verts), 3), round(max(v.co.y for v in bt.verts), 3))
for f in bt.faces:
    if f.normal.z < 0: f.normal_flip()
tm2 = bpy.data.meshes.new("FP058_TekstM"); bt.to_mesh(tm2); bt.free()
bm.to_mesh(me); bm.free()
for m in (MP, MU, MT): me.materials.append(m)
o = L.objekt("FP058_Avion", me); md = o.modifiers.new("Debljina", "SOLIDIFY"); md.thickness = 0.0022; md.offset = 0.0
# debljina se zapeče samo na papiru, pa se slova dodaju u istu mrežu
bpy.context.view_layer.update(); gotov = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); o.modifiers.clear()
bz = bmesh.new(); bz.from_mesh(gotov); n0 = len(bz.faces); bz.from_mesh(tm2); bz.faces.ensure_lookup_table()
for f in bz.faces[n0:]: f.material_index = 2
bz.to_mesh(me); bz.free()
L.zapisi("FP058", [o], opis="v2: žuta strelica širih krila s natpisom wieweit.com, crveni rubovi")
