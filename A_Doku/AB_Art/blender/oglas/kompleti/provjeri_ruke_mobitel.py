# razmak šaka do hvatišta mobitela kroz cijeli filmić (cm, najveći po liku): blender -b X.blend --python provjeri_ruke_mobitel.py
import bpy
scn = bpy.context.scene
kt = {o["kt"]: o.matrix_world.translation.copy() for o in bpy.data.collections["EK_Telefon"].all_objects if o.get("kt", "").startswith("Hvat_")}
for mob in [o for o in bpy.data.objects if o.name.startswith("EK_Telefon_L3_")]:
    kor = mob.parent; rig = bpy.data.objects[kor.name + "_RIG"]; naj = (0, 0)
    for f in range(scn.frame_start, scn.frame_end + 1, 2):
        scn.frame_set(f)
        if mob.scale.x < 0.5: continue
        d = min(min((rig.matrix_world @ rig.pose.bones["IK_saka_" + s].head - mob.matrix_world @ kt["Hvat_" + h]).length for h in ("L", "R")) for s in ("L", "R"))
        dd = max(min((rig.matrix_world @ rig.pose.bones["IK_saka_" + s].head - mob.matrix_world @ kt["Hvat_" + h]).length for h in ("L", "R")) for s in ("L", "R"))
        if d > naj[0]: naj = (d, f)                                       # šaka koja drži (bliža); druga smije tipkati iznad ekrana
    print("RUKE", kor.name, "šaka koja drži, najdalje od hvatišta cm", round(naj[0] * 100, 1), "kadar", naj[1])
