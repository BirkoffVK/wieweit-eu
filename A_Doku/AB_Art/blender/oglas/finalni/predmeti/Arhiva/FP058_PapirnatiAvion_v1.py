# FP058 Papirnati avion (EP51). JEDINA skripta koja gradi FP058_PapirnatiAvion.blend.
# v1 (23. 12. 2026.): presavijena strelica od crvenog papira, nos prema -y, ishodište u težištu. Dulja od stvarne (0,30 m) da se
# u letu vidi na mobitelu. Krila imaju pregib i podignut rub, ispod je presavijeni trup (za njega se drži).
import bpy, bmesh, math, os, sys
from mathutils import Vector, Matrix
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import finalni_lib as L
L.pocni()
V = lambda x, y, z: Vector((x, y, z))
MP = L.postavi(L.mat("FP058_Papir", "#E8452C", 0.75), Sheen_Weight=0.15)
MU = L.postavi(L.mat("FP058_PapirUnutra", "#F7B733", 0.75), Sheen_Weight=0.15)
me = bpy.data.meshes.new("FP058_Avion"); bm = bmesh.new()
nos = V(0, -0.16, 0.0)
def ploha(tocke, m):
    f = bm.faces.new([bm.verts.new(p) for p in tocke]); f.material_index = m; f.smooth = False
for s in (1, -1):
    a, b, c, d = V(s * 0.006, 0.14, 0.012), V(s * 0.058, 0.14, 0.024), V(s * 0.108, 0.13, 0.022), V(s * 0.118, 0.125, 0.052)
    n1, n2, n3 = nos + V(s * 0.004, 0.0, 0.002), nos + V(s * 0.008, 0.012, 0.002), nos + V(s * 0.012, 0.035, 0.002)
    ploha([n1, n2, b, a][::s], 1)                                        # unutarnji pregib (žuta strana papira)
    ploha([n2, n3, c, b][::s], 0)                                        # krilo
    ploha([n3, d, c][::s], 0)                                            # podignut rub krila
    ploha([n1, a, V(s * 0.003, 0.13, -0.050), nos + V(s * 0.003, 0.03, -0.012)][::s], 0)   # trup ispod krila
bm.to_mesh(me); bm.free(); me.materials.append(MP); me.materials.append(MU)
o = L.objekt("FP058_Avion", me); md = o.modifiers.new("Debljina", "SOLIDIFY"); md.thickness = 0.0022; md.offset = 0.0
L.zapisi("FP058", [o], opis="v1: presavijena papirnata strelica, crvena sa žutim pregibom")
