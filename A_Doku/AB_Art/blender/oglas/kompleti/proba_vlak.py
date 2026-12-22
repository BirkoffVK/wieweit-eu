# A16 + A19 + A08 u vlaku (SC_04): 100 i 104 stoje uz stupove kod vrata, njišu se u vožnji (A01 s njihanjem) i
# povremeno pogledaju kroz prozor; 107 sjedi u prvom redu, izvadi mobitel, tipka, spremi ga i gleda kroz prozor.
# Sprema FILM_10_Vlak_Stup.blend.   blender -b SC_04_Train_Interior.blend --python proba_vlak.py -- slike|spremi [pct]
import bpy, sys, math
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
for k in [k for k in bpy.data.collections if k.name.startswith("Lik3_")]:   # lik za mjerilo iz scene van
    for o in list(k.all_objects): bpy.data.objects.remove(o, do_unlink=True)
    bpy.data.collections.remove(k)
KT.dodaj_kontakte()
scn.frame_start, scn.frame_end = 1, s(TRAJANJE)
inst = lambda ime: [o for o in scn.objects if o.instance_collection and o.instance_collection.name == ime]
stupovi = sorted(inst("VL_Stup"), key=lambda o: o.location.x)
for broj, stup, ruka in ((100, stupovi[0], "R"), (104, stupovi[1], "L")):
    kor, rig = lik3_uvezi.uvezi_lika(broj, scena=scn)
    v = AN.A16_drzi_stup(kor, stup, ruka=ruka, smjer=-math.pi / 2)        # gleda prema kameri (-x)
    AN.A01_disi(kor, 1, TRAJANJE, njihanje=1.0)
    print("VLAK pogledi", broj, AN.A19_pogledaj_okolo(kor, 1, TRAJANJE, seed=broj))
    najv = 0.0
    for f in range(1, scn.frame_end + 1, 6):                            # šaka ostaje na stupu kroz njihanje?
        scn.frame_set(f)
        p = kor.matrix_world @ rig.pose.bones["podlaktica_" + ruka].tail
        os_ = KT.kt(stup, "Stup").translation
        najv = max(najv, Vector((p.x - os_.x, p.y - os_.y)).length / MJ)
    print("VLAK", broj, "šaka od ramena %.2f ruke" % v, "šaka-os stupa najviše %.3f m" % najv, AN.provjera(kor))
sjedalo = min((o for o in inst("VL_Sjedalo2") if o.location.y < 0 and o.location.x > -2.5 * MJ), key=lambda o: o.location.x)
kor, rig = lik3_uvezi.uvezi_lika(107, scena=scn)
AN.A04_sjedni(kor, sjedalo, 1); AN._ruke_uz_tijelo(kor); AN.kljuc(kor, 1)
AN.A01_disi(kor, 1, 1.0)
AN.A19_pogledaj_okolo(kor, 1, 1.0, seed=5)
k = AN.A08a_vadi_mobitel(kor, s(1.0)); scn.frame_set(k); AN.A01_disi(kor, k, 2.4); AN.A07_tipkaj(kor, k, 2.4, drzi="2")
k2 = AN.A08b_spremi_mobitel(kor, k + AN._kadrovi(2.4)); scn.frame_set(k2)
AN.A01_disi(kor, k2, (scn.frame_end - k2) / AN._fps(), njihanje=0.6)
AN.A19_pogledaj_okolo(kor, k2, (scn.frame_end - k2) / AN._fps(), seed=6)
for f in (5, k + 10, k2 + 20):
    scn.frame_set(f); print("VLAK 107 kadar", f, AN.provjera(kor))
KAM = []
for ime, lok, cilj, lens, wh in (("16x9_stupovi", (3.3, -0.1, 1.8), (5.7, 0.05, 0.9), 24, (1920, 1080)),
                                 ("16x9_sjedi", (-3.0, 0.3, 1.35), (-1.9, -0.85, 0.85), 22, (1920, 1080)),
                                 ("9x16_stup", (3.4, -0.1, 1.75), (5.6, 0.05, 0.85), 20, (1080, 1920))):
    cd = bpy.data.cameras.new(ime); cd.lens = lens
    c = bpy.data.objects.new("CAM_vlak_" + ime, cd); scn.collection.objects.link(c)
    c.location = Vector(lok) * MJ
    c.rotation_euler = (Vector(cilj) * MJ - c.location).to_track_quat("-Z", "Y").to_euler()
    KAM.append((ime, c, wh))
scn.render.resolution_percentage = pct
AN.spremi_blend("FILM_10_Vlak_Stup", KAM)
if nacin == "spremi": KAM = []
im = scn.render.image_settings
if hasattr(im, "media_type"): im.media_type = "IMAGE"
im.file_format = "PNG"
for ime, c, (w, h) in KAM:
    scn.camera = c; scn.render.resolution_x, scn.render.resolution_y = w, h
    for sek in ((2.0, 6.0) if ime != "16x9_sjedi" else (0.5, 1.6, 3.0, 6.5)):
        scn.frame_set(s(sek)); scn.render.filepath = D + "renderi/proba_A16v_%s_%03d.png" % (ime, s(sek))
        bpy.ops.render.render(write_still=True)
