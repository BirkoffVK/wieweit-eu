# A09 pokazuje mobitel i A10 gleda u tuđi: tri lika na kauču (SC_05). 104 (sredina) pokaže mobitel lijevom 107,
# 107 i 100 se nagnu i pogledaju; kasnije 107 pokaže svoj mobitel 104. Sprema FILM_07_Kauc_Pokazuje.blend.
# blender -b SC_05_Living_Room.blend --python proba_dva.py -- slike|spremi [pct]
import bpy, sys
from mathutils import Vector
D = r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/blender/oglas/kompleti/"
sys.path.insert(0, D); sys.path.append(r"C:/B_U_26/LKU/A_Tools/blender/AK/gradnja")
import kontakti as KT, animacije as AN, lik3_uvezi
MJ = KT.MJ
arg = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
nacin = arg[0] if arg else "slike"; pct = int(arg[1]) if len(arg) > 1 else 40
TRAJANJE = 8.0
s = lambda sek: 1 + AN._kadrovi(sek)
scn = bpy.context.scene
scn.eevee.taa_render_samples = 16                                      # probe: 16 uzoraka (brže); završni filmići 64
KT.dodaj_kontakte()
for k in bpy.data.collections:
    if k.name.startswith("Lik3_"): k.hide_render = True; k.hide_viewport = True
kauc = next(o for o in scn.objects if o.instance_collection and o.instance_collection.name == "DB_Kauc")
scn.frame_start, scn.frame_end = 1, s(TRAJANJE)
L = {}
for broj, mjesto in ((107, 1), (104, 2), (100, 3)):
    kor, rig = lik3_uvezi.uvezi_lika(broj, scena=scn)
    AN.A04_sjedni(kor, kauc, mjesto); AN.A06_drzi_mobitel(kor)
    AN.A01_disi(kor, 1, TRAJANJE, seed=broj); L[broj] = kor
m = {}
# 1) 104 pokaže 107, oba susjeda pogledaju
AN.A07_tipkaj(L[104], 1, 1.4, drzi="2"); AN.A07_tipkaj(L[107], 1, 1.6, drzi="R"); AN.A07_tipkaj(L[100], 1, 2.0, drzi="L")
k, ekran = AN.A09_pokazi_mobitel(L[104], L[107], s(1.5), 2.2)
AN.A10_gledaj_tudji(L[107], ekran, s(1.9), 1.6, susjedi=[L[104]]); AN.A10_gledaj_tudji(L[100], ekran, s(2.2), 1.4, susjedi=[L[104], L[107]])
print("DVA nagib 107/100", L[107]["nagib_zadnji"], L[100]["nagib_zadnji"])
scn.frame_set(s(2.5)); m["104 pokazuje"] = AN.provjera(L[104]); m["107 gleda"] = AN.provjera(L[107])
AN.A07_tipkaj(L[104], k + 2, 1.2, drzi="2"); AN.A07_tipkaj(L[100], s(3.8), 3.8, drzi="L")
# 2) 107 pokaže svoj mobitel 104
AN.A07_tipkaj(L[107], s(3.7), 1.0, drzi="R")
k, ekran = AN.A09_pokazi_mobitel(L[107], L[104], s(4.9), 2.0)
AN.A10_gledaj_tudji(L[104], ekran, s(5.2), 1.6, susjedi=[L[107], L[100]])
print("DVA nagib 104", L[104]["nagib_zadnji"])
scn.frame_set(s(5.8)); m["107 pokazuje"] = AN.provjera(L[107]); m["104 gleda"] = AN.provjera(L[104])
AN.A07_tipkaj(L[107], k + 2, max(0.3, (scn.frame_end - k - 2) / AN._fps()), drzi="R")
for b, p in m.items(): print("DVA", b, {x: p[x] for x in p if x != "stanje"})


def kamera(ime, lok, cilj, lens):
    cd = bpy.data.cameras.new(ime); cd.lens = lens
    c = bpy.data.objects.new(ime, cd); scn.collection.objects.link(c)
    c.location = kauc.matrix_world @ (Vector(lok) * MJ)
    c.rotation_euler = ((kauc.matrix_world @ (Vector(cilj) * MJ)) - c.location).to_track_quat("-Z", "Y").to_euler()
    return c


KAM = [(ime, kamera("CAM_dva_" + ime, lok, cilj, lens), wh) for ime, lok, cilj, lens, wh in
       (("16x9_kauc", (0.0, -3.3, 1.3), (0.0, 0.0, 0.9), 28, (1920, 1080)),
        ("9x16_kauc", (0.0, -3.6, 1.35), (0.0, 0.0, 0.85), 22, (1080, 1920)))]
scn.render.resolution_percentage = pct
AN.spremi_blend("FILM_07_Kauc_Pokazuje", KAM)
if nacin == "spremi": KAM = []
im = scn.render.image_settings
if hasattr(im, "media_type"): im.media_type = "IMAGE"
im.file_format = "PNG"
for ime, c, (w, h) in KAM[:1]:
    scn.camera = c; scn.render.resolution_x, scn.render.resolution_y = w, h
    for sek in (1.2, 2.0, 2.6, 3.4, 4.6, 5.5, 6.2, 7.4):
        scn.frame_set(s(sek)); scn.render.filepath = D + "renderi/proba_A09_A10_%03d.png" % s(sek)
        bpy.ops.render.render(write_still=True)
