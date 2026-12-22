# FP020 Velika dječja lopta (EP27). JEDINA skripta koja gradi FP020_Lopta.blend.
# v1 (21. 12. 2026.): šarena lopta s prugama (crvena, žuta, plava s bijelom), bijele kape na polovima, sjajna.
# Polumjer 0,18 m (EP27_Lopta u ep27 iste veličine), ishodište u sredini.
import bpy, bmesh, math, os, sys, random
from mathutils import Vector, Matrix, Quaternion
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import finalni_lib as L
from finalni_lib import Gradnja
L.pocni()
V = lambda x, y, z: Vector((x, y, z))

R = 0.18
BOJE = [L.postavi(L.mat_rgb("FP020_" + n, c, 0.25), Coat_Weight=0.7, Coat_Roughness=0.08)
        for n, c in (("Crvena", (0.85, 0.08, 0.06)), ("Bijela", (0.92, 0.92, 0.9)), ("Zuta", (0.95, 0.7, 0.05)), ("Plava", (0.08, 0.3, 0.8)))]
me = bpy.data.meshes.new("FP020_Lopta"); bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=48, v_segments=24, radius=R)
for f in bm.faces:
    c = f.calc_center_median(); f.smooth = True
    if abs(c.z) > 0.82 * R: f.material_index = 1; continue
    sektor = int(((math.atan2(c.y, c.x) + math.pi) / (2 * math.pi)) * 6) % 6
    f.material_index = (0, 1, 2, 1, 3, 1)[sektor]
bm.to_mesh(me); bm.free()
for m in BOJE: me.materials.append(m)
L.zapisi("FP020", [L.objekt("FP020_Lopta", me)], opis="v1: velika šarena dječja lopta")
