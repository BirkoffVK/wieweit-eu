# EP02 Kočenje u vlaku (Video-Sprint V-02). Mobitel lika 903 leži na daljem rubu stolića; 903 ga odmjeri (A178) i
# posegne (A179) - prekratko. Zagleda se kroz prozor (A22). Vlak zakoči: krajolik uspori, sporedni putnik (lik 112)
# se nagne naprijed, 903 u naslon, mobitel dokliže pod šaku. 903 ga uzme ne gledajući, pogleda ga (F06), mrda ušima.
# Osnovna scena SC_04 se ne prepisuje.
#   blender -b SC_04_Train_Interior.blend --python ep02_kocenje_u_vlaku.py -- scena|radnja|film|spremi [pct] [radna_mapa]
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
MJ = KT.MJ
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
INFO = lambda *a: print("EP02", *a)

# ---------------- odjeljak: stolić x -4,05 (strana +y); vlak vozi +x (krajolik ide prema -x) ----------------
STOL = O["I_VL_Stolic"]
SJ_903 = O["I_VL_Sjedalo2.001"]                                          # rz 180: gleda -x, leđima u smjeru vožnje
SJ_PUT = O["I_VL_Sjedalo2"]                                              # rz 0: gleda +x, licem u smjeru vožnje
LIK = {903: 107, "putnik": 112}
L = {u: lik3_uvezi.uvezi_lika(b, scena=scn)[0] for u, b in LIK.items()}
L903, LP = L[903], L["putnik"]
for k in L.values(): AN._mjere(k)
prozor = lambda sj: 1 + max(range(2), key=lambda i: KT.kt(sj, "Sjedalo_%d" % (i + 1)).translation.y)
AN.A04_sjedni(L903, SJ_903, prozor(SJ_903), noge="na_rubu"); AN._ruke_uz_tijelo(L903, naprijed=0.3); L903["stol"] = STOL.name
AN.A04_sjedni(LP, SJ_PUT, prozor(SJ_PUT), noge="na_rubu"); AN._ruke_uz_tijelo(LP, naprijed=0.3)
AN._osvjezi()
x0, x1, y0, y1, vrh = AN._ploca_stola(STOL)
r903 = AN.rig_od(L903); rame = r903.matrix_world @ r903.pose.bones["nadlaktica_R"].head
a_w = L903["ruka"] * r903.matrix_world.to_scale().x
# mobitel (EK_Telefon iz kita) na daljem rubu (od 903: manji x), u liniji desne šake
with bpy.data.libraries.load(D + "kitovi/EK_Kit.blend", link=True, relative=True) as (src, dst): dst.collections = ["EK_Telefon"]
TEL = bpy.data.objects.new("EP02_Telefon", None); TEL.instance_type = "COLLECTION"; TEL.instance_collection = dst.collections[0]
TEL.scale = (MJ * 1.6,) * 3; scn.collection.objects.link(TEL)
for n in ("I_EK_Tablet", "I_EK_Laptop"):
    if n in O: O[n].hide_render = O[n].hide_viewport = True            # stari uređaji na stoliću
Y_TEL = min(max(rame.y, y0 + 0.05), y1 - 0.05)
TEL_POC = Vector((x0 + 0.05, Y_TEL, vrh + 0.002)); TEL.location = TEL_POC; TEL.rotation_euler = (0, 0, math.radians(90))
INFO("ploča x %.2f..%.2f y %.2f..%.2f vrh %.3f; rame-mobitel %.3f, ruka %.3f" % (x0, x1, y0, y1, vrh, (TEL_POC - rame).length, a_w))

# ---------------- kamera 9:16: iz prolaza, sa strane ----------------
def kamera(ime, lens, loc, cilj):
    cd = bpy.data.cameras.new(ime); cd.lens = lens; cd.clip_start = 0.02; cd.clip_end = 3000
    c = bpy.data.objects.new("CAM_EP02_" + ime, cd); scn.collection.objects.link(c)
    c.location = loc; c.rotation_euler = (Vector(cilj) - Vector(loc)).to_track_quat("-Z", "Y").to_euler(); return c
KAM = kamera("9x16_Odjeljak", 20, Vector((x0 - 0.2, 0.0, 1.08)), Vector((x1 + 0.05, 0.72, 0.62)))   # preko ramena putnika na lice 903
scn.camera = KAM; scn.render.resolution_x, scn.render.resolution_y = 1080, 1920; scn.render.resolution_percentage = pct
K = {}
K_KOC = s(5.0)

if nacin != "scena":
    # krajolik: stalna brzina, kočenje od 5 s do ~7 s na petinu
    pom = O["SC04_Krajolik_Pomak"]; pom.animation_data_clear()
    v = 7.0; xs = pom.location.x
    for f, x in ((1, xs), (K_KOC, xs - v * 5.0), (s(6.0), xs - v * 5.0 - v * 0.65), (s(7.0), xs - v * 5.0 - v * 0.95), (KRAJ, xs - v * 5.0 - v * 0.95 - v * 0.2 * 3.0)):
        pom.location.x = x; pom.keyframe_insert("location", frame=f)
    for fc in AN._fcurves(pom):
        for kp in fc.keyframe_points: kp.interpolation = "LINEAR"
    # 903: odmjeri, posegne (prekratko), ruka klone na stolić; kroz prozor
    AN.A01_disi(L903, 1, 9.9, seed=903, treptanje=False, njihanje=1.0); AN.A01_disi(LP, 1, 9.9, seed=112, treptanje=False, njihanje=1.0)
    ko = AN.A178_odmjeri(L903, TEL_POC + Vector((0, 0, 0.02)), s(0.15), trajanje=0.6, ruka="R"); K["odmjeri"] = s(0.15)
    k1, ned = AN.A179_posegni(L903, TEL_POC, ko + 1, ploca=vrh); K["posegnuo"] = k1; INFO("nedostaje cm", ned)
    scn.frame_set(k1); SAKA = AN._saka_tocka(L903, "R")
    kp = AN.A22_gleda_kroz_prozor(L903, k1 + 3, trajanje=(s(8.2) - k1 - 3) / AN._fps(), seed=2, vrati=False); K["prozor"] = k1 + 3
    LP_pogled = AN.A22_gleda_kroz_prozor(LP, s(0.5), trajanje=4.2, seed=7, vrati=True)
    # kočenje: trzaj (putnik naprijed, 903 u naslon), mobitel klizi ravno i staje pod šakom
    AN.A188_trzaj(LP, K_KOC, smjer="naprijed", jacina=1.2, trajanje=1.2); AN.A188_trzaj(L903, K_KOC, smjer="natrag", jacina=1.0, trajanje=1.2)
    TEL_KRAJ = Vector((SAKA.x - 0.035, SAKA.y, TEL_POC.z))
    k_k0, k_k1 = K_KOC + 3, s(6.7)
    for f in range(k_k0, k_k1 + 1):
        t = (f - k_k0) / (k_k1 - k_k0); e = 1 - (1 - t) ** 2.2               # usporava
        TEL.location = TEL_POC.lerp(TEL_KRAJ, e); TEL.keyframe_insert("location", frame=f)
    TEL.location = TEL_POC; TEL.keyframe_insert("location", frame=1)
    K["mobitel_stao"] = k_k1
    # uzme ga ne gledajući (šaka se zatvori i digne ga pred sebe), pa ga pogleda (F06) i mrda ušima (A175)
    k_u = s(8.2); scn.frame_set(k_u); AN.kljuc(L903, k_u)
    pred = r903.matrix_world.inverted() @ (Vector((rame.x - 0.16, rame.y - 0.05, vrh + 0.16)))
    k_g = k_u + AN._kadrovi(0.5); scn.frame_set(k_g)
    AN._kost_na(r903, "IK_saka_R", pred); AN.kljuc(L903, k_g)
    scn.frame_set(KRAJ); AN._kost_na(r903, "IK_saka_R", pred); AN.kljuc(L903, KRAJ)
    AN.A182b_u_saci(L903, TEL, k_u, KRAJ, "R"); K["uzeo"] = k_u
    k_p = k_g + 4; scn.frame_set(k_p); telw = TEL.location.copy()
    for f in (k_p, KRAJ):
        scn.frame_set(f); AN.A174_gledaj(L903, telw, glava=0.7, kadar=f); r903.pose.bones["glava"].keyframe_insert("rotation_euler", frame=f)
    lik3_lice.pogled_u(r903, telw, kadar=k_p); lik3_lice.izraz(r903, "neutralan", kadar=k_p); lik3_lice.izraz(r903, "iznenadjen", kadar=k_p + 5)
    k_us = k_p + 12; lik3_lice.mrdni_usima(r903, k_us); K["usi"] = k_us
    INFO("sudari", {b: AN.popravi_sudare(L[b], predmeti=[]) for b in (903, "putnik")})
    INFO("kadrovi", K)

AN.spremi_blend("EP02_Vlak_Kocenje", [("9x16", KAM, (1080, 1920))], mapa=OUT)

im = scn.render.image_settings
if nacin in ("scena", "radnja"):
    if hasattr(im, "media_type"): im.media_type = "IMAGE"
    im.file_format = "PNG"
    sl = [1] if nacin == "scena" else sorted({1, K["posegnuo"] - 10, s(3.5), K_KOC + 6, s(6.0), K["mobitel_stao"], K["uzeo"] + 14, K["usi"] + 6, KRAJ})
    for f in sl:
        scn.frame_set(f); scn.render.filepath = REN + "ep02_%s_%03d.png" % (nacin, f); bpy.ops.render.render(write_still=True)
elif nacin == "film":
    if hasattr(im, "media_type"): im.media_type = "VIDEO"
    im.file_format = "FFMPEG"
    scn.render.ffmpeg.format = "MPEG4"; scn.render.ffmpeg.codec = "H264"; scn.render.ffmpeg.constant_rate_factor = "HIGH"
    scn.render.filepath = REN + "EP02_10s_H01_C01_9x16_INT_animatic.mp4"
    bpy.ops.render.render(animation=True)
