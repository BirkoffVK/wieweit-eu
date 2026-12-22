# Filmić s reakcijama: tri lika na kauču (SC_05) tipkaju, razmišljaju i reagiraju (A01, A07, A11-A14).
# blender -b SC_05_Living_Room.blend --python proba_reakcije.py -- slike|film|spremi [pct]
# Uvijek sprema kompleti/FILM_02_Kauc_Reakcije.blend (spremi = samo datoteka, bez rendera).
import bpy, sys
from mathutils import Vector
D = r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/blender/oglas/kompleti/"
sys.path.insert(0, D); sys.path.append(r"C:/B_U_26/LKU/A_Tools/blender/AK/gradnja")
import kontakti as KT, animacije as AN, lik3_uvezi
MJ = KT.MJ
arg = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
nacin = arg[0] if arg else "slike"; pct = int(arg[1]) if len(arg) > 1 else 50
TRAJANJE = 8.0
s = lambda sek: 1 + AN._kadrovi(sek)                                      # sekunde -> kadar

scn = bpy.context.scene
scn.eevee.taa_render_samples = 16                                      # probe: 16 uzoraka (brže); završni filmići 64
KT.dodaj_kontakte()
for k in bpy.data.collections:
    if k.name.startswith("Lik3_"): k.hide_render = True; k.hide_viewport = True
kauc = next(o for o in scn.objects if o.instance_collection and o.instance_collection.name == "DB_Kauc")
# (broj, mjesto, način tipkanja, niz: (početak s, funkcija, trajanje s))
NIZ = {
    107: (1, "L", [(0.0, "tipkaj", 2.0), (2.0, "A11_razmisli", 2.0), (4.0, "tipkaj", 1.0), (5.0, "A12_veselje", 1.1), (6.3, "tipkaj", 1.6)]),
    100: (2, "R", [(0.3, "tipkaj", 2.2), (2.6, "A13_razocaranje", 1.5), (4.3, "tipkaj", 1.2), (5.6, "A11_razmisli", 2.0)]),
    104: (3, "2", [(0.0, "tipkaj", 3.0), (3.1, "A11_razmisli", 2.0), (5.3, "A14_pobjeda", 1.6), (7.0, "tipkaj", 0.9)]),
}
scn.frame_start, scn.frame_end = 1, s(TRAJANJE)
for broj, (mjesto, drzi, niz) in NIZ.items():
    kor, rig = lik3_uvezi.uvezi_lika(broj, scena=scn)
    AN.A04_sjedni(kor, kauc, mjesto); AN.A06_drzi_mobitel(kor)
    AN.A01_disi(kor, 1, TRAJANJE)
    for poc, fn, tr in niz:
        if fn == "tipkaj": AN.A07_tipkaj(kor, s(poc), tr, drzi=drzi)
        else: getattr(AN, fn)(kor, s(poc), tr)
    print("REAK", broj, "gotovo")


def kamera(ime, lok, cilj, lens):
    cd = bpy.data.cameras.new(ime); cd.lens = lens
    c = bpy.data.objects.new(ime, cd); scn.collection.objects.link(c)
    c.location = kauc.matrix_world @ (Vector(lok) * MJ)
    c.rotation_euler = ((kauc.matrix_world @ (Vector(cilj) * MJ)) - c.location).to_track_quat("-Z", "Y").to_euler()
    return c


KADROVI = (("16x9_kauc", (0.0, -3.3, 1.3), (0.0, 0.0, 0.9), 28, (1920, 1080)),
           ("9x16_kauc", (0.0, -3.6, 1.35), (0.0, 0.0, 0.85), 22, (1080, 1920)))
KAM = [(ime, kamera("CAM_reak_" + ime, lok, cilj, lens), wh) for ime, lok, cilj, lens, wh in KADROVI]
scn.render.resolution_percentage = pct
AN.spremi_blend("FILM_02_Kauc_Reakcije", KAM)                        # uvijek: likovi, kamere i animacije u .blend
if nacin == "spremi": KAM = []
im = scn.render.image_settings
for ime, kam, (w, h) in KAM:
    scn.camera = kam
    scn.render.resolution_x, scn.render.resolution_y = w, h
    if nacin == "slike":
        if ime.startswith("9x16"): continue
        if hasattr(im, "media_type"): im.media_type = "IMAGE"
        im.file_format = "PNG"
        for sek in (3.2, 3.4, 5.4, 5.9, 6.6):
            scn.frame_set(s(sek))
            scn.render.filepath = D + "renderi/reak_%s_%03d.png" % (ime, s(sek))
            bpy.ops.render.render(write_still=True)
    else:
        if hasattr(im, "media_type"): im.media_type = "VIDEO"
        im.file_format = "FFMPEG"
        scn.render.ffmpeg.format = "MPEG4"; scn.render.ffmpeg.codec = "H264"; scn.render.ffmpeg.constant_rate_factor = "HIGH"
        scn.render.filepath = D + "renderi/film_reakcije_%s_.mp4" % ime
        bpy.ops.render.render(animation=True)
    print("REAK render", ime)
