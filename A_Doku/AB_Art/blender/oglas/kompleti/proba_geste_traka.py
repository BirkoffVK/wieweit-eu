# V-00a: vodoravna traka s likovima (puna rezolucija, dio kadra) za zadane kadrove - provjera šaka i lica.
# blender -b ../../../Video-Out-blender/PROBA_A57_A178_Geste.blend --python proba_geste_traka.py -- <mapa> <kadar> ...
import bpy, sys
a = sys.argv[sys.argv.index("--") + 1:]
scn = bpy.context.scene; r = scn.render; r.resolution_percentage = 100; r.use_border = True; r.use_crop_to_border = True
r.border_min_x, r.border_max_x, r.border_min_y, r.border_max_y = 0.0, 1.0, 0.48, 0.82
r.image_settings.file_format = "PNG"
for f in map(int, a[1:]):
    scn.frame_set(f); r.filepath = a[0] + "/proba_geste_traka_%03d.png" % f; bpy.ops.render.render(write_still=True)
