# kimanje glave lika (°) na zadanim kadrovima: blender -b X.blend --python provjeri_glavu.py -- L3_107 30 60 90
import bpy, sys, math
a = [x for x in sys.argv[sys.argv.index("--") + 1:] if not x.startswith("--")]
rig = bpy.data.objects[a[0] + "_RIG"]
for f in a[1:]:
    bpy.context.scene.frame_set(int(f)); e = rig.pose.bones["glava"].rotation_euler
    print("GLAVA", f, round(math.degrees(e.x), 1), round(math.degrees(e.y), 1))
# najniža točka mreža lika iznad tla ispod nje (cm): dodaj --tlo
if "--tlo" in sys.argv:
    from mathutils import Vector
    scn = bpy.context.scene; scn.frame_set(1); dg = bpy.context.evaluated_depsgraph_get()
    for k in [c for c in bpy.data.collections if c.name.startswith("Lik3_")]:
        dno = min(((o.matrix_world @ v.co) for o in k.all_objects if o.type == "MESH" and o.visible_get()
                   for v in o.evaluated_get(dg).data.vertices), key=lambda p: p.z, default=None)
        if dno is None: continue
        for o in k.all_objects: o.hide_set(True)
        hit, p, *_ = scn.ray_cast(bpy.context.evaluated_depsgraph_get(), Vector((dno.x, dno.y, dno.z + 0.01)), Vector((0, 0, -1)))
        for o in k.all_objects: o.hide_set(False)
        print("TLO", k.name, "stopalo iznad tla cm", round((dno.z - p.z) * 100, 2) if hit else None)
