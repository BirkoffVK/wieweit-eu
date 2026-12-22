# Prvi filmić: tri lika na kauču (SC_05) dišu i tipkaju po mobitelu (A01 + A04 + A06 + A07).
# blender -b SC_05_Living_Room.blend --python proba_film.py -- slike|film|spremi [pct]
# Uvijek sprema kompleti/FILM_01_Kauc_Tipkanje.blend (spremi = samo datoteka, bez rendera).
#   slike: nekoliko kadrova kao PNG (brza provjera); film: MP4 za oba kadra (16:9 i preko ramena, 9:16)
import bpy, sys, math
from mathutils import Vector
D = r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/blender/oglas/kompleti/"
sys.path.insert(0, D); sys.path.append(r"C:/B_U_26/LKU/A_Tools/blender/AK/gradnja")
import kontakti as KT, animacije as AN, lik3_uvezi
MJ = KT.MJ
arg = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
nacin = arg[0] if arg else "slike"; pct = int(arg[1]) if len(arg) > 1 else 50
TRAJANJE = 5.0

scn = bpy.context.scene
scn.eevee.taa_render_samples = 16                                      # probe: 16 uzoraka (brže); završni filmići 64
KT.dodaj_kontakte()
for k in bpy.data.collections:
    if k.name.startswith("Lik3_"): k.hide_render = True; k.hide_viewport = True
kauc = next(o for o in scn.objects if o.instance_collection and o.instance_collection.name == "DB_Kauc")
scn.frame_start = 1
for broj, mjesto, drzi, pocetak in ((107, 1, "L", 0.2), (100, 2, "R", 0.6), (104, 3, "2", 0.0)):
    kor, rig = lik3_uvezi.uvezi_lika(broj, scena=scn)
    AN.A04_sjedni(kor, kauc, mjesto)
    AN.A06_drzi_mobitel(kor)
    AN.A01_disi(kor, 1, TRAJANJE)
    k = 1 + AN._kadrovi(pocetak)
    AN.A07_tipkaj(kor, k, TRAJANJE - pocetak - 0.3, drzi=drzi)
scn.frame_end = 1 + AN._kadrovi(TRAJANJE)
print("FILM fps", AN._fps(), "kadrova", scn.frame_end)


def kamera(ime, lok, cilj, lens):
    cd = bpy.data.cameras.new(ime); cd.lens = lens
    c = bpy.data.objects.new(ime, cd); scn.collection.objects.link(c)
    c.location = kauc.matrix_world @ (Vector(lok) * MJ)
    c.rotation_euler = ((kauc.matrix_world @ (Vector(cilj) * MJ)) - c.location).to_track_quat("-Z", "Y").to_euler()
    return c


KADROVI = (("16x9_kauc", (0.0, -2.9, 1.15), (0.0, 0.0, 0.62), 30, (1920, 1080)),
           ("9x16_rame", (1.22, -0.1, 1.72), (0.62, -0.5, 0.9), 40, (1080, 1920)))
KAM = [(ime, kamera("CAM_film_" + ime, lok, cilj, lens), wh) for ime, lok, cilj, lens, wh in KADROVI]
scn.render.resolution_percentage = pct
AN.spremi_blend("FILM_01_Kauc_Tipkanje", KAM)                       # uvijek: likovi, kamere i animacije u .blend
if nacin == "spremi": KAM = []
for ime, kam, (w, h) in KAM:
    scn.camera = kam
    scn.render.resolution_x, scn.render.resolution_y = w, h
    if nacin == "slike":
        if hasattr(scn.render.image_settings, "media_type"): scn.render.image_settings.media_type = "IMAGE"
        scn.render.image_settings.file_format = "PNG"
        for f in (1, scn.frame_end // 3, 2 * scn.frame_end // 3):
            scn.frame_set(f)
            scn.render.filepath = D + "renderi/film_A07_%s_%03d.png" % (ime, f)
            bpy.ops.render.render(write_still=True)
    else:
        im = scn.render.image_settings
        if hasattr(im, "media_type"): im.media_type = "VIDEO"           # Blender 5: video je posebna vrsta izlaza
        im.file_format = "FFMPEG"
        scn.render.ffmpeg.format = "MPEG4"; scn.render.ffmpeg.codec = "H264"
        scn.render.ffmpeg.constant_rate_factor = "HIGH"
        scn.render.filepath = D + "renderi/film_A07_%s_.mp4" % ime
        bpy.ops.render.render(animation=True)
    print("FILM gotovo", ime)
