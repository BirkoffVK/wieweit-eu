# V-01-01: mjerenje SC_07 oko ulazne staze (instance, staze, kamere) - samo ispis.
# blender -b SC_07_Park.blend --python ep01_mjeri.py
import bpy, sys
D = r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/blender/oglas/kompleti/"
sys.path.insert(0, D)
import kontakti as KT
MJ = KT.MJ
for o in bpy.context.scene.objects:
    p = o.matrix_world.translation / MJ
    if -6 < p.x < 6 and -14 < p.y < -3:
        print("MJ_OBJ", o.name, o.type, o.instance_collection.name if o.instance_collection else "", round(p.x, 2), round(p.y, 2), round(p.z, 2))
for o in bpy.context.scene.objects:
    if o.name.startswith("SC07_Staza") or o.type == "CAMERA":
        bb = [o.matrix_world @ __import__("mathutils").Vector(c) / MJ for c in o.bound_box]
        print("MJ_BB", o.name, [round(min(v[i] for v in bb), 2) for i in range(3)], [round(max(v[i] for v in bb), 2) for i in range(3)])
print("MJ_KOL", [c.name for c in bpy.context.scene.collection.children_recursive][:30])
