# EP03 Koraci u autobusu (Video-Sprint V-03). 100 se drži za stup (A16), odmjeri slobodno sjedalo (A178, slobodnom
# rukom), namigne i pusti stup (A180) - autobus se zanjiše, 100 se vrati na stup. 104 u mirnoj fazi u dva koraka
# sjedne (A05a) i izvadi mobitel (A08a), F13, F03. 100 gleda, F06. Osnovna scena SC_02 se ne prepisuje.
#   blender -b SC_02_Bus_Interior.blend --python ep03_koraci_u_autobusu.py -- scena|radnja|film|spremi [pct] [radna_mapa]
import bpy, sys, math, os
from mathutils import Vector, Matrix
D = r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/blender/oglas/kompleti/"
arg = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
nacin = arg[0] if arg else "scena"; pct = int(arg[1]) if len(arg) > 1 else 50
RAD = arg[2] if len(arg) > 2 else None
OUT = (RAD + "/out/") if RAD else r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/Video-Out-blender/"
REN = (RAD + "/renderi/") if RAD else D + "renderi/"
sys.path.insert(0, D); sys.path.append(r"C:/B_U_26/LKU/A_Tools/blender/AK/gradnja")
if RAD: sys.path.insert(0, RAD)
import kontakti as KT, animacije as AN, lik3_uvezi, lik3_lice
s = lambda sek: 1 + AN._kadrovi(sek)
scn = bpy.context.scene
scn.eevee.taa_render_samples = 16
scn.frame_start, scn.frame_end = 1, s(10.0) - 1
KRAJ = scn.frame_end
KT.dodaj_kontakte()
for k in [k for k in bpy.data.collections if k.name.startswith("Lik3_")]:
    for o in list(k.all_objects): bpy.data.objects.remove(o, do_unlink=True)
    bpy.data.collections.remove(k)
O = bpy.data.objects
INFO = lambda *a: print("EP03", *a)
T = lambda x, y: Vector((x, y, AN.tlo(x, y, iznad=1.2)))

with bpy.data.libraries.load(D + "kitovi/EK_Kit.blend", link=True, relative=True) as (src, dst): dst.collections = ["EK_Telefon"]   # mobitel za A08a
STUP = O["I_BU_Stup.004"]                                                # x -0,69, y 0,43
SJED = O["I_BU_Sjedalo2_BezStupa.003"]                                  # prvi red, gleda prostor za stajanje
MJESTO = 1 + min(range(2), key=lambda i: KT.kt(SJED, "Sjedalo_%d" % (i + 1)).translation.y)   # uz prolaz
LIK = {100: 100, 104: 127}
L = {u: lik3_uvezi.uvezi_lika(b, scena=scn)[0] for u, b in LIK.items()}
L100, L104 = L[100], L[104]
for k in L.values(): AN._mjere(k)
r100, r104 = AN.rig_od(L100), AN.rig_od(L104)
oci = lambda b: O["L3_%d_ANCHOR_eyes" % LIK[b]].matrix_world.translation.copy()
L100.matrix_world = Matrix.Translation(T(STUP.location.x + 0.02, STUP.location.y - 0.35)) @ Matrix.Rotation(math.radians(-90), 4, "Z")
AN.A16_drzi_stup(L100, STUP, ruka="R", smjer=0.0)
POC_104 = T(-0.25, -0.1)                                               # dva koraka do sjedala
L104.matrix_world = Matrix.Translation(POC_104) @ Matrix.Rotation(math.radians(-90), 4, "Z")
SJ_T = KT.kt(SJED, "Sjedalo_%d" % MJESTO).translation + Vector((0, 0, 0.35))
K = {}

if nacin != "scena":
    AN.A01_disi(L100, 1, 2.9, seed=100, treptanje=False, njihanje=1.0)
    AN.A01_disi(L104, 1, 5.0, seed=104, treptanje=False, njihanje=1.0)
    ko = AN.A178_odmjeri(L100, SJ_T, s(1.0), trajanje=0.75, ruka="L"); K["odmjeri"] = s(1.0)
    k_n = ko + 1; lik3_lice.namigni(r100, k_n, strana=L100["odmjeri_oko"], trajanje=12, osmijeh=0.7); K["namig"] = k_n
    k1 = AN.A180_pusti_stup(L100, s(3.0), kut=8.0, trajanje=1.6); K["pusti"] = s(3.0); K["opet_drzi"] = k1
    scn.frame_set(k1); AN.A01_disi(L100, k1, (KRAJ - k1) / AN._fps(), seed=101, treptanje=False, njihanje=1.0)
    # 104: mirna faza, dva koraka do sjedala, sjedne, izvadi mobitel
    pred, kut = AN.tocka_pred(L104, SJED, MJESTO)
    k = AN.A02_hoda(L104, [POC_104, pred], s(5.0), brzina=1.2); K["104_kod_sjedala"] = k
    k = AN.A20_okreni_se(L104, pred + Matrix.Rotation(kut, 3, "Z") @ Vector((0, -1.0, 0)), k + 1, trajanje=0.4)
    k = AN.korijen_na_sjedalo(L104, SJED, k + 1, MJESTO)
    k = AN.A05a_sjeda(L104, SJED, MJESTO, k, trajanje=1.0); K["104_sjela"] = k
    k = AN.A08a_vadi_mobitel(L104, k + 3, trajanje=0.8); K["104_mobitel"] = k
    scn.frame_set(k); AN.A01_disi(L104, k, max(0.1, (KRAJ - k) / AN._fps()), seed=105, treptanje=False)
    lik3_lice.trepni(r104, k + 2, trajanje=16); lik3_lice.izraz(r104, "zadovoljan", kadar=k + 18)
    # 100 gleda 104 (A174), F06
    k_g = s(6.2)
    for f in (k_g, s(7.0), KRAJ):
        scn.frame_set(f); c = oci(104); AN.A174_gledaj(L100, c, glava=0.7, kadar=f); r100.pose.bones["glava"].keyframe_insert("rotation_euler", frame=f)
    lik3_lice.pogled_u(r100, oci(104), kadar=k_g); lik3_lice.izraz(r100, "neutralan", kadar=K["104_sjela"]); lik3_lice.izraz(r100, "iznenadjen", kadar=K["104_sjela"] + 6)
    INFO("kadrovi", K)

def kamera(ime, lens, loc, cilj):
    cd = bpy.data.cameras.new(ime); cd.lens = lens; cd.clip_start = 0.02; cd.clip_end = 2000
    c = bpy.data.objects.new("CAM_EP03_" + ime, cd); scn.collection.objects.link(c)
    c.location = loc; c.rotation_euler = (Vector(cilj) - Vector(loc)).to_track_quat("-Z", "Y").to_euler(); return c
KAM = kamera("9x16_Hodnik", 22, Vector((1.45, -0.28, 1.15)), Vector((-1.4, 0.3, 0.75)))
scn.camera = KAM; scn.render.resolution_x, scn.render.resolution_y = 1080, 1920; scn.render.resolution_percentage = pct
AN.spremi_blend("EP03_Bus_Koraci", [("9x16", KAM, (1080, 1920))], mapa=OUT)

im = scn.render.image_settings
if nacin == "film":
    if hasattr(im, "media_type"): im.media_type = "VIDEO"
    im.file_format = "FFMPEG"
    scn.render.ffmpeg.format = "MPEG4"; scn.render.ffmpeg.codec = "H264"; scn.render.ffmpeg.constant_rate_factor = "HIGH"
    scn.render.filepath = REN + "EP03_10s_H01_C01_9x16_INT_animatic.mp4"
    bpy.ops.render.render(animation=True)
