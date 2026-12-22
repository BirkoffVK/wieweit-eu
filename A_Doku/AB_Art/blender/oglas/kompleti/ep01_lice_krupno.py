# EP01: krupni isječak lica (render dijela kadra u punoj rezoluciji) za provjeru oka / izraza.
# blender -b ../../../Video-Out-blender/EP01_Park_Precac.blend --python ep01_lice_krupno.py -- <lik> <kadar> [<kadar> ...]
import bpy, sys
from bpy_extras.object_utils import world_to_camera_view
D = r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/blender/oglas/kompleti/"
a = sys.argv[sys.argv.index("--") + 1:]; lik = a[0]
scn = bpy.context.scene; r = scn.render; r.resolution_percentage = 100
r.use_border = True; r.use_crop_to_border = True
im = r.image_settings
if hasattr(im, "media_type"): im.media_type = "IMAGE"
im.file_format = "PNG"
for f in map(int, a[1:]):
    scn.frame_set(f)
    p = world_to_camera_view(scn, scn.camera, bpy.data.objects["L3_%s_ANCHOR_eyes" % lik].matrix_world.translation)
    r.border_min_x, r.border_max_x = max(0, p.x - 0.09), min(1, p.x + 0.09)
    r.border_min_y, r.border_max_y = max(0, p.y - 0.06), min(1, p.y + 0.05)
    r.filepath = D + "renderi/ep01_lice_%s_%03d.png" % (lik, f); bpy.ops.render.render(write_still=True)
