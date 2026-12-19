# Slike vlaka: kamere relativno prema lokomotivi u kadru 50 (vlak stoji u Hannoveru).
import bpy, math
from mathutils import Vector

OUT = r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/blender/oglas/slike_vlaka/"
scn = bpy.context.scene
FRAME = 50
scn.frame_set(FRAME)
lok = bpy.data.objects["Lok"]
Mw = lok.matrix_world.copy()
def W(x, y, z): return Mw @ Vector((x, y, z))

col = bpy.data.collections["Kamera_Svjetlo"]
cd = bpy.data.cameras.get("KameraVlak") or bpy.data.cameras.new("KameraVlak")
cam = bpy.data.objects.get("KameraVlak") or bpy.data.objects.new("KameraVlak", cd)
if cam.name not in col.objects: col.objects.link(cam)
cd.dof.use_dof = True; cd.dof.aperture_fstop = 4.0

SHOTS = [  # ime, kamera (lokalno), cilj (lokalno), objektiv, širina, visina, prozirno
    ("vlak_01_tri_cetvrt", (0.62, -0.50, 0.30), (-0.12, 0, 0.08), 50, 1600, 1600, False),
    ("vlak_02_profil", (-0.31, -1.45, 0.17), (-0.31, 0, 0.09), 50, 1920, 1080, False),
    ("vlak_03_nisko_sprijeda", (0.42, -0.16, 0.05), (0.0, 0, 0.10), 28, 1080, 1350, False),
    ("vlak_04_odozgo_s_tragom", (-1.05, 0.65, 0.95), (-0.15, 0, 0.0), 40, 1080, 1920, False),
    ("vlak_05_tri_cetvrt_prozirno", (0.62, -0.50, 0.30), (-0.12, 0, 0.08), 50, 1600, 1600, True),
]
HIDE = ["Karta", "Gradovi", "Pruge"]

old = (scn.camera, scn.render.resolution_x, scn.render.resolution_y, scn.render.film_transparent,
       scn.render.image_settings.file_format, scn.render.filepath)
IS = scn.render.image_settings
old_media = getattr(IS, "media_type", None)
if old_media: IS.media_type = "IMAGE"
IS.file_format = "PNG"
scn.render.image_settings.color_mode = "RGBA"
trag = bpy.data.objects["Trag"]
done = []
for name, cpos, tgt, lens, w, h, transp in SHOTS:
    scn.frame_set(124 if name == 'vlak_02_profil' else FRAME); Mw = lok.matrix_world.copy()
    cam.location = W(*cpos)
    d = W(*tgt) - cam.location
    cam.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
    cd.lens = lens; cd.dof.focus_distance = d.length
    scn.camera = cam
    scn.render.resolution_x, scn.render.resolution_y, scn.render.resolution_percentage = w, h, 100
    scn.render.film_transparent = transp
    for n in HIDE: bpy.data.collections[n].hide_render = transp
    trag.hide_render = transp
    scn.render.filepath = OUT + name + ".png"
    bpy.ops.render.render(write_still=True)
    done.append(name)
for n in HIDE: bpy.data.collections[n].hide_render = False
trag.hide_render = False
scn.camera, scn.render.resolution_x, scn.render.resolution_y, scn.render.film_transparent = old[:4]
scn.render.filepath = old[5]
if old_media: IS.media_type = old_media
scn.render.image_settings.file_format = old[4]
scn.render.resolution_percentage = 100
scn.frame_set(FRAME)
result = {"done": done}
