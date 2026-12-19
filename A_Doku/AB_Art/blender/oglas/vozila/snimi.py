# Pomoćna: snimi(ime, kamera, cilj, objektiv, w, h, postotak) -> PNG u mapi renderi/
import bpy, os
from mathutils import Vector
OUT = r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/blender/oglas/vozila/renderi/"
os.makedirs(OUT, exist_ok=True)

def snimi(ime, kam, cilj, lens=50, w=1080, h=1080, pct=100, fstop=8.0, prozirno=False, sakrij=()):
    scn = bpy.context.scene
    cam = bpy.data.objects["P_Kamera"]; cd = cam.data
    cam.location = Vector(kam); d = Vector(cilj) - cam.location
    cam.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
    cd.lens = lens; cd.dof.use_dof = True; cd.dof.focus_distance = d.length; cd.dof.aperture_fstop = fstop
    r = scn.render; r.resolution_x, r.resolution_y, r.resolution_percentage = w, h, pct
    IS = r.image_settings
    if hasattr(IS, "media_type"): IS.media_type = "IMAGE"
    IS.file_format = "PNG"; IS.color_mode = "RGBA"
    r.film_transparent = prozirno
    skriveni = []
    for n in sakrij:
        o = bpy.data.objects.get(n) or bpy.data.collections.get(n)
        if o and not o.hide_render: o.hide_render = True; skriveni.append(o)
    r.filepath = OUT + ime + ".png"
    bpy.ops.render.render(write_still=True)
    for o in skriveni: o.hide_render = False
    r.film_transparent = False
    return r.filepath
