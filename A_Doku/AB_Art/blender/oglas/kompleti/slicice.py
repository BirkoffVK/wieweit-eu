# slicice.py (22. 12. 2026.) - male sličice (270x480) zadanih kadrova za jedan pogled prije predaje. Datoteka se ne sprema.
#   blender -b "<EP>_clean.blend" --python slicice.py -- <mapa> 20 60 120
import bpy, os, sys
a = sys.argv[sys.argv.index("--") + 1:]; mapa = a[0]; os.makedirs(mapa, exist_ok=True)
s = bpy.context.scene; r = s.render; ep = os.path.basename(bpy.data.filepath)[:4]
r.resolution_x, r.resolution_y, r.resolution_percentage = 270, 480, 100
if hasattr(r.image_settings, "media_type"): r.image_settings.media_type = "IMAGE"
r.image_settings.file_format = "PNG"
for f in map(int, a[1:]):
    f = min(f, s.frame_end); s.frame_set(f); r.filepath = "%s/%s_%04d.png" % (mapa, ep, f); bpy.ops.render.render(write_still=True)
