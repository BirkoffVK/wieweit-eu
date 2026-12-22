# EP12 Mjesto za TV (Video-Sprint V-12). 100 odmjeri ekran (A178), namigne, sjedne u fotelju (A05a). Rez preko ramena:
# sjenilo lampe pokriva ekran. F06, nagne se u stranu (A181) i ostane tako. 903 na kauču vidi sve i mrda ušima.
# Fotelja okrenuta prema TV-u, lampa na liniji pogleda (snižena da sjenilo bude u visini pogleda) - samo u epizodi.
#   blender -b SC_05_Living_Room.blend --python ep12_mjesto_za_tv.py -- scena|radnja|film|spremi [pct] [radna_mapa]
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
INFO = lambda *a: print("EP12", *a)
T = lambda x, y: Vector((x, y, AN.tlo(x, y, iznad=0.6)))
for n in ("I_DB_Stolic", "I_EK_Telefon", "I_EK_Tablet_Lezi", "I_UL_Salica", "I_UL_Salica.001"):
    if n in O: O[n].hide_render = O[n].hide_viewport = True              # sitnice na stoliću (stolić ostaje sakriven, put do fotelje)

# ---------------- preslagivanje ----------------
TV = O["I_DB_TVKomoda"]; EKRAN = KT.kt(TV, "Ekran").translation.copy()
FOT = O["I_DB_Fotelja"]; KAUC = O["I_DB_Kauc"]; LAMPA = O["I_DB_Lampa"]; SVJ = O["SC05_Lampa"]
FOT.location = Vector((-0.35, 0.62, FOT.location.z))
d = EKRAN - FOT.location
FOT.rotation_euler = (0, 0, math.atan2(d.x, -d.y))                        # sjedalo gleda lokalno -y -> prema ekranu
AN._osvjezi()
INFO("ekran (svijet)", [round(v, 2) for v in EKRAN])

# ---------------- likovi ----------------
LIK = {100: 100, 903: 107}
L = {u: lik3_uvezi.uvezi_lika(b, scena=scn)[0] for u, b in LIK.items()}
L100, L903 = L[100], L[903]
for k in L.values(): AN._mjere(k)
r100, r903 = AN.rig_od(L100), AN.rig_od(L903)
oci = lambda b: O["L3_%d_ANCHOR_eyes" % LIK[b]].matrix_world.translation.copy()
AN.A04_sjedni(L903, KAUC, 1, noge="ispruzene"); AN._ruke_uz_tijelo(L903, naprijed=0.2)
PRED, KUT = AN.tocka_pred(L100, FOT)
smjer_tv = (EKRAN - PRED); smjer_tv.z = 0; smjer_tv.normalize()
bok_tv = Vector((-smjer_tv.y, smjer_tv.x, 0))                            # 20. 12. (Kresimir): 100 dolazi sa strane, ne kroz lampu
if (KAUC.location - PRED).to_2d().dot(bok_tv.to_2d()) > 0: bok_tv = -bok_tv
POC = PRED + bok_tv * 0.9 + smjer_tv * 0.15
L100.matrix_world = Matrix.Translation(Vector((POC.x, POC.y, PRED.z))) @ Matrix.Rotation(math.atan2(smjer_tv.x, -smjer_tv.y), 4, "Z")
K = {}
REZ2, REZ3 = s(4.7), s(6.8)                                              # rez tek kad je sjeo (sjedanje traje do ~109)

if nacin != "scena":
    AN.A01_disi(L903, 1, 9.9, seed=903, treptanje=False)
    AN.A01_disi(L100, 1, 0.6, seed=100, treptanje=False)
    ko = AN.A178_odmjeri(L100, EKRAN, s(0.2), trajanje=0.7, ruka="R"); K["odmjeri"] = s(0.2)
    k_nam = ko + 1; lik3_lice.namigni(r100, k_nam, strana=L100["odmjeri_oko"], trajanje=10, osmijeh=0.7); K["namig"] = k_nam
    k = AN.A20_okreni_se(L100, PRED, k_nam + 8, trajanje=0.35)
    k = AN.A02_hoda(L100, [L100.matrix_world.translation.copy(), PRED], k + 1, brzina=1.3)
    k = AN.A20_okreni_se(L100, PRED + Matrix.Rotation(KUT, 3, "Z") @ Vector((0, -1.0, 0)), k + 1, trajanje=0.35)
    k = AN.korijen_na_sjedalo(L100, FOT, k + 1)
    k = AN.A05a_sjeda(L100, FOT, 1, k, trajanje=1.0); K["sjeo"] = k
    scn.frame_set(k); AN.A01_disi(L100, k, (KRAJ - k) / AN._fps(), seed=101, treptanje=False)
    # lampa na liniju oči-ekran (trećina puta), sjenilo u visini pogleda
    O_SJ = oci(100); INFO("oči 100 u fotelji", [round(v, 3) for v in O_SJ])
    P = O_SJ.lerp(EKRAN, 0.34)
    dl = Vector((P.x, P.y, LAMPA.location.z)) - LAMPA.location
    LAMPA.location += dl; SVJ.location += dl
    SJ_Z = 1.6 * MJ                                                       # sredina sjenila (jedinice modela 1,45-1,75)
    LAMPA.scale.z *= P.z / SJ_Z; SVJ.location.z = LAMPA.location.z + (SVJ.location.z - LAMPA.location.z) * (P.z / SJ_Z)
    INFO("lampa", [round(v, 2) for v in LAMPA.location], "visina ×%.2f" % (P.z / SJ_Z))
    # rez preko ramena: stanka, F06, nagib u stranu (A181) do kraja
    k_f = REZ2 + AN._kadrovi(0.5)
    for f in (REZ2, KRAJ):
        scn.frame_set(f); AN.A174_gledaj(L100, EKRAN, glava=0.6, kadar=f); r100.pose.bones["glava"].keyframe_insert("rotation_euler", frame=f)
    lik3_lice.pogled_u(r100, EKRAN, kadar=REZ2)
    lik3_lice.izraz(r100, "neutralan", kadar=k_f - 3); lik3_lice.izraz(r100, "iznenadjen", kadar=k_f + 3); K["F06"] = k_f
    k_n = k_f + AN._kadrovi(0.6); AN.A181_nagni_se_u_stranu(L100, k_n, strana="L", cilj=EKRAN, kut=22.0); K["nagne"] = k_n
    # 903 gleda ekran, mrda ušima
    for f in (1, KRAJ):
        scn.frame_set(f); AN.A174_gledaj(L903, EKRAN, glava=0.6, kadar=f); r903.pose.bones["glava"].keyframe_insert("rotation_euler", frame=f)
    lik3_lice.pogled_u(r903, EKRAN, kadar=1)
    k_u = REZ3 + AN._kadrovi(1.0); lik3_lice.mrdni_usima(r903, k_u); lik3_lice.izraz(r903, "veseo", kadar=k_u + 6); K["usi"] = k_u
    INFO("sudari", {b: AN.popravi_sudare(L[b], predmeti=[]) for b in (100, 903)})
    INFO("kadrovi", K)

# ---------------- kamere 9:16 ----------------
def kamera(ime, lens, loc, cilj):
    cd = bpy.data.cameras.new(ime); cd.lens = lens; cd.clip_start = 0.02; cd.clip_end = 2000
    c = bpy.data.objects.new("CAM_EP12_" + ime, cd); scn.collection.objects.link(c)
    c.location = loc; c.rotation_euler = (Vector(cilj) - Vector(loc)).to_track_quat("-Z", "Y").to_euler(); return c
scn.frame_set(KRAJ); oc = oci(100)
iza = (oc - EKRAN); iza.z = 0; iza.normalize()
KAM = [kamera("1_Soba", 18, Vector((0.25, -1.45, 1.25)), Vector((-0.1, 0.35, 0.55))),
       kamera("2_Rame", 28, oc + iza * 0.45 + Vector((0.12, 0, 0.12)), EKRAN),
       kamera("3_Kauc", 20, Vector((1.35, -1.0, 1.05)), Vector((-1.2, 0.05, 0.55)))]
for f, c in ((1, KAM[0]), (REZ2, KAM[1]), (REZ3, KAM[2])):
    m = scn.timeline_markers.new(c.name, frame=f); m.camera = c
scn.camera = KAM[0]; scn.render.resolution_x, scn.render.resolution_y = 1080, 1920; scn.render.resolution_percentage = pct
AN.spremi_blend("EP12_Dnevni_TV", [("9x16_%d" % i, c, (1080, 1920)) for i, c in enumerate(KAM, 1)], mapa=OUT)

im = scn.render.image_settings
if nacin in ("scena", "radnja"):
    if hasattr(im, "media_type"): im.media_type = "IMAGE"
    im.file_format = "PNG"
    sl = [1] if nacin == "scena" else sorted({K["odmjeri"] + 12, s(1.6), K["sjeo"] - 4, REZ2 + 4, K["nagne"] + 20, REZ3 + 10, K["usi"] + 8, KRAJ})
    for f in sl:
        scn.frame_set(f); scn.camera = KAM[2] if f >= REZ3 else KAM[1] if f >= REZ2 else KAM[0]
        scn.render.filepath = REN + "ep12_%s_%03d.png" % (nacin, f); bpy.ops.render.render(write_still=True)
elif nacin == "film":
    if hasattr(im, "media_type"): im.media_type = "VIDEO"
    im.file_format = "FFMPEG"
    scn.render.ffmpeg.format = "MPEG4"; scn.render.ffmpeg.codec = "H264"; scn.render.ffmpeg.constant_rate_factor = "HIGH"
    scn.render.filepath = REN + "EP12_10s_H01_C01_9x16_INT_animatic.mp4"
    bpy.ops.render.render(animation=True)
