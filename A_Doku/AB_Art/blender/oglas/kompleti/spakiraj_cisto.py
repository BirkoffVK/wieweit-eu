"""Čista datoteka za otvaranje: tvorničko sučelje (bez prozora i preglednika datoteka iz izvorne scene), scena prepisana
iz zadane .blend, sve spakirano. blender -b --factory-startup --python spakiraj_cisto.py -- <datoteka.blend> [scena]"""
import bpy, sys
arg = sys.argv[sys.argv.index("--") + 1:]; src = arg[0]; ime = arg[1] if len(arg) > 1 else "Karta"
with bpy.data.libraries.load(src, link=False) as (fr, to):
    to.scenes = [ime]
sc = to.scenes[0]
for w in bpy.context.window_manager.windows: w.scene = sc
for s in list(bpy.data.scenes):
    if s != sc: bpy.data.scenes.remove(s)
for o in list(bpy.data.objects):
    if o.users == 0: bpy.data.objects.remove(o)
for coll in (bpy.data.collections, bpy.data.objects, bpy.data.meshes, bpy.data.materials, bpy.data.images, bpy.data.node_groups):
    for idb in coll:
        if idb.library: idb.make_local()
for l in list(bpy.data.libraries): bpy.data.libraries.remove(l)
bpy.ops.file.pack_all()
sc.frame_set(1)
bpy.ops.wm.save_as_mainfile(filepath=src, compress=True)
print("CISTO", src, "scene", [s.name for s in bpy.data.scenes], "ekrani", [s.name for s in bpy.data.screens], "biblioteke", len(bpy.data.libraries))
