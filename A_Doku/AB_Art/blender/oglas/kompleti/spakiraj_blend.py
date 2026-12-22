"""Spakira .blend da se otvara sam: povezane kitove učini lokalnima, popravi putanje slika i spakira ih.
blender -b --factory-startup <datoteka.blend> --python spakiraj_blend.py"""
import bpy, os
EKRANI = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "ekrani")
for i in bpy.data.images:
    if i.source == "FILE" and i.filepath and not os.path.exists(bpy.path.abspath(i.filepath)):
        n = os.path.basename(i.filepath.replace("\\", "/"))
        if os.path.exists(os.path.join(EKRANI, n)): i.filepath = os.path.join(EKRANI, n)
for coll in (bpy.data.collections, bpy.data.objects, bpy.data.meshes, bpy.data.materials, bpy.data.images,
             bpy.data.node_groups, bpy.data.armatures, bpy.data.actions):
    for idb in coll:
        if idb.library: idb.make_local()
for l in list(bpy.data.libraries): bpy.data.libraries.remove(l)
bpy.ops.file.pack_all()
bpy.ops.wm.save_as_mainfile(filepath=bpy.data.filepath, compress=True)
print("SPAKIRANO", bpy.data.filepath, "biblioteka", len(bpy.data.libraries))
