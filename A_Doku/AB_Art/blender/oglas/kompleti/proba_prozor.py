# Drugi set: A22 gleda kroz prozor - vlak (SC_04). 107 sjedi do prozora i zagleda se van; 104 stoji uz stup,
# njiše se i zagleda kroz prozor; 100 sjedi do prolaza, tipka pa pogleda kroz prozor. Sprema FILM_13_Vlak_Prozor.blend.
# blender -b SC_04_Train_Interior.blend --python proba_prozor.py -- slike|spremi [pct]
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
scn.eevee.taa_render_samples = 16
for k in [k for k in bpy.data.collections if k.name.startswith("Lik3_")]:
    for o in list(k.all_objects): bpy.data.objects.remove(o, do_unlink=True)
    bpy.data.collections.remove(k)
KT.dodaj_kontakte()
scn.frame_start, scn.frame_end = 1, s(TRAJANJE)
inst = lambda ime: [o for o in scn.objects if o.instance_collection and o.instance_collection.name == ime]
sjed = [o for o in inst("VL_Sjedalo2") if o.location.y < 0 and o.location.x > -2.5 * MJ]
sjed = sorted(sjed, key=lambda o: o.location.x)
L = {}
L[107] = lik3_uvezi.uvezi_lika(107, scena=scn)[0]; AN.A04_sjedni(L[107], sjed[0], 2); AN._ruke_uz_tijelo(L[107], naprijed=0.2); AN.kljuc(L[107], 1)
AN.A01_disi(L[107], 1, TRAJANJE, njihanje=0.6, seed=107)
AN.A22_gleda_kroz_prozor(L[107], s(0.5), 6.5, seed=1)
L[100] = lik3_uvezi.uvezi_lika(100, scena=scn)[0]; AN.A04_sjedni(L[100], sjed[1], 1); AN._ruke_uz_tijelo(L[100], naprijed=0.2); AN.kljuc(L[100], 1)
AN.A01_disi(L[100], 1, TRAJANJE, njihanje=0.6, seed=100)
k = AN.A08a_vadi_mobitel(L[100], s(0.3)); scn.frame_set(k); AN.A07_tipkaj(L[100], k, 2.5, drzi="2")
AN.A22_gleda_kroz_prozor(L[100], k + AN._kadrovi(2.7), 3.6, seed=2)
stup = sorted(inst("VL_Stup"), key=lambda o: o.location.x)[0]
L[104] = lik3_uvezi.uvezi_lika(104, scena=scn)[0]; AN.A16_drzi_stup(L[104], stup, ruka="L", smjer=-math.pi / 2)
AN.A01_disi(L[104], 1, TRAJANJE, njihanje=1.0, seed=104)
AN.A22_gleda_kroz_prozor(L[104], s(1.0), 5.5, seed=3)
for b in (107, 100):
    print("PROZOR sudari", b, AN.popravi_sudare(L[b]) if b == 100 else AN.popravi_sudare(L[b], predmeti=[]))
for b, kor in L.items():
    rig = AN.rig_od(kor); naj = 0.0; okret = 0.0; gdje = None
    for fr in range(1, scn.frame_end + 1, 2):
        scn.frame_set(fr); pr = AN.provjera(kor); v_ = max(v for x, v in pr.items() if x != "stanje")
        if v_ > naj: naj, gdje = v_, (fr, [x for x in pr if x != "stanje" and pr[x] == v_])
        okret = max(okret, abs(math.degrees(rig.pose.bones["glava"].rotation_euler.y)))
    w, van = AN.najblizi_pogled(kor)
    print("PROZOR", b, "prozor udaljen %.2f m" % ((w - kor.matrix_world.translation).length / MJ), "glava okret najviše %.0f°" % okret, "doseg najviše cm", naj, gdje)
KAM = []
for ime, lok, cilj, lens, wh in (("16x9_prozor", (-3.1, 0.35, 1.45), (-1.4, -0.9, 0.95), 22, (1920, 1080)),
                                 ("16x9_stup", (3.3, -0.1, 1.8), (5.7, 0.05, 0.9), 24, (1920, 1080))):
    cd = bpy.data.cameras.new(ime); cd.lens = lens
    c = bpy.data.objects.new("CAM_prozor_" + ime, cd); scn.collection.objects.link(c)
    c.location = Vector(lok) * MJ
    c.rotation_euler = (Vector(cilj) * MJ - c.location).to_track_quat("-Z", "Y").to_euler()
    KAM.append((ime, c, wh))
scn.render.resolution_percentage = pct
AN.spremi_blend("FILM_13_Vlak_Prozor", KAM)
if nacin == "spremi": KAM = []
im = scn.render.image_settings
if hasattr(im, "media_type"): im.media_type = "IMAGE"
im.file_format = "PNG"
for ime, c, (w, h) in KAM:
    scn.camera = c; scn.render.resolution_x, scn.render.resolution_y = w, h
    for sek in (0.2, 2.0, 4.5, 6.8):
        scn.frame_set(s(sek)); scn.render.filepath = D + "renderi/proba_A22_%s_%03d.png" % (ime, s(sek))
        bpy.ops.render.render(write_still=True)
