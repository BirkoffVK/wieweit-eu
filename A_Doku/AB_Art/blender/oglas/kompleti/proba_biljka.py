# Provjera biljke DB_Biljka_Mala u SC_05 izbliza (z-fighting tegle, grančice do listova).
# blender -b SC_05_Living_Room.blend --python proba_biljka.py
import bpy
from mathutils import Vector
D = r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/blender/oglas/kompleti/"
scn = bpy.context.scene
scn.eevee.taa_render_samples = 16                                      # probe: 16 uzoraka (brže); završni filmići 64
b = next(o for o in scn.objects if o.instance_collection and o.instance_collection.name == "DB_Biljka_Mala")
c0 = b.matrix_world.translation; MJ = b.scale.x
for ime, lok, cilj in (("bok", (1.1, -1.0, 0.75), (0, 0, 0.5)), ("gore", (0.5, -0.5, 1.2), (0, 0, 0.36))):
    cd = bpy.data.cameras.new(ime); cd.lens = 35
    c = bpy.data.objects.new("CAM_biljka_" + ime, cd); scn.collection.objects.link(c)
    c.location = c0 + Vector(lok) * MJ
    c.rotation_euler = (c0 + Vector(cilj) * MJ - c.location).to_track_quat("-Z", "Y").to_euler()
    scn.camera = c; scn.render.resolution_x, scn.render.resolution_y = 1080, 1080; scn.render.resolution_percentage = 50
    im = scn.render.image_settings
    if hasattr(im, "media_type"): im.media_type = "IMAGE"
    im.file_format = "PNG"
    scn.render.filepath = D + "renderi/proba_biljka_%s.png" % ime
    bpy.ops.render.render(write_still=True)
