# EP11 Pješački prijelaz (Video-Sprint V-11). 100 i 104 na strani ceste suprotnoj od stajališta. Autobus u daljini.
# 100 odmjeri autobus (A178), namigne, zadovoljno sjedne na klupu i izvadi mobitel. 104 mirno prijeđe cestu (preko
# rubnika) i stigne na stajalište kad autobus stane; okrene se, spori treptaj, F03. 100 digne pogled, F06.
# Prijelaz i klupa preslagani u skripti; autobus vozi i usporava (kotači se vrte). Kamere po V-11 kamera.
# Osnovna scena SC_01 se ne prepisuje.
#   blender -b SC_01_City_Bus_Stop.blend --python ep11_pjesacki_prijelaz.py -- scena|radnja|film|spremi [pct] [radna_mapa]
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
with bpy.data.libraries.load(D + "kitovi/EK_Kit.blend", link=True, relative=True) as (src, dst): dst.collections = ["EK_Telefon"]
O = bpy.data.objects
INFO = lambda *a: print("EP11", *a)
T = lambda x, y: Vector((x, y, AN.tlo(x, y, iznad=1.0)))

# ---------------- preslagivanje ----------------
Y_JUG = -9.2                                                             # strana suprotna od stajališta
X_PR = 2.6                                                               # prijelaz izlazi pred nadstrešnicu
O["I_UL_Prijelaz"].location.x = X_PR
# 20. 12. (Kresimir): klupa na strani stajališta; 100 čeka tamo i misli da 104 neće stići, na kraju su blizu, licem u lice
KLUPA = O["I_KO_Klupa"]; KLUPA.location = Vector((X_PR + 1.7, -2.85, AN.tlo(X_PR + 1.7, -2.85, iznad=1.0)))   # izvan nadstrešnice
KLUPA.rotation_euler.z = -math.pi / 2                                    # gleda -x (prema prijelazu i 104)
AN._osvjezi()

# ---------------- autobus: dolazi i staje ----------------
BUS = O["Autobus"]; KOT = [o for o in O if o.name.startswith("AB_Kotac")]
X_STOP, X_POC = -1.0, -32.0; K_STOP = s(7.0)
r_kot = 0.17 * BUS.scale.x
def x_bus(f):
    t = min(1.0, (f - 1) / (K_STOP - 1)); return X_POC + (X_STOP - X_POC) * (1 - (1 - t) ** 2)
if nacin != "scena":
    for f in range(1, KRAJ + 1, 3):
        BUS.location.x = x_bus(f); BUS.keyframe_insert("location", index=0, frame=f)
        for k in KOT: k.rotation_euler.y = (x_bus(f) - X_POC) / r_kot; k.keyframe_insert("rotation_euler", index=1, frame=f)
else:
    BUS.location.x = X_POC

# ---------------- likovi ----------------
LIK = {100: 100, 104: 127}
L = {u: lik3_uvezi.uvezi_lika(b, scena=scn)[0] for u, b in LIK.items()}
for k in L.values(): AN._mjere(k)
R = {u: AN.rig_od(k) for u, k in L.items()}
oci = lambda u: O["L3_%d_ANCHOR_eyes" % LIK[u]].matrix_world.translation.copy()
P100 = T(X_PR + 1.15, -3.25); P104 = T(X_PR + 0.75, Y_JUG + 0.25)                 # 100 na strani stajališta
L[100].matrix_world = Matrix.Translation(P100) @ Matrix.Rotation(math.radians(-90), 4, "Z")   # gleda -x (autobus)
L[104].matrix_world = Matrix.Translation(P104) @ Matrix.Rotation(math.radians(-90), 4, "Z")
CILJ_104 = T(X_PR + 0.7, -3.45)
K = {}

if nacin != "scena":
    AN.A01_disi(L[104], 1, 0.9, seed=104, treptanje=False); AN.A01_disi(L[100], 1, 0.3, seed=100, treptanje=False)
    scn.frame_set(s(0.3)); bus_t = BUS.matrix_world.translation + Vector((3.0, 0, 1.6))
    ko = AN.A178_odmjeri(L[100], bus_t, s(0.3), trajanje=0.75, ruka="L"); K["odmjeri"] = s(0.3)
    k_n = ko + 1; lik3_lice.namigni(R[100], k_n, strana=L[100]["odmjeri_oko"], trajanje=10, osmijeh=0.7); K["namig"] = k_n
    pred, kut = AN.tocka_pred(L[100], KLUPA, 2)
    k = AN.A02_hoda(L[100], [P100, pred], k_n + 6, brzina=1.2)
    k = AN.A20_okreni_se(L[100], pred + Matrix.Rotation(kut, 3, "Z") @ Vector((0, -1.0, 0)), k + 1, trajanje=0.35)
    k = AN.korijen_na_sjedalo(L[100], KLUPA, k + 1, 2)
    k = AN.A05a_sjeda(L[100], KLUPA, 2, k, trajanje=1.0); K["sjeo"] = k
    k = AN.A08a_vadi_mobitel(L[100], k + 4, trajanje=0.8); K["mobitel"] = k
    scn.frame_set(k); AN.A01_disi(L[100], k, (KRAJ - k) / AN._fps(), seed=101, treptanje=False)
    # 104 prelazi cestu (po tlu, preko rubnika), stigne sekundu prije autobusa
    k0 = s(1.0)                                                          # kreće rano, inače ne stigne
    k = AN.A20_okreni_se(L[104], CILJ_104, k0, trajanje=0.5)
    k = AN.A02_hoda(L[104], [P104, CILJ_104], k + 1, brzina=2.3, po_tlu=True); K["104_na_plocniku"] = k
    k = AN.A20_okreni_se(L[104], KLUPA.location, max(k + 2, K_STOP + 3), trajanje=0.6); K["104_okrenut"] = k
    scn.frame_set(k); AN.A01_disi(L[104], k, max(0.1, (KRAJ - k) / AN._fps()), seed=105, treptanje=False)
    lik3_lice.pogled_u(R[104], oci(100), kadar=k); lik3_lice.trepni(R[104], s(7.85), trajanje=14); lik3_lice.izraz(R[104], "zadovoljan", kadar=s(8.3)); K["treptaj"] = s(7.85)
    # 100: gleda mobitel, digne pogled kad autobus stoji, F06
    k_g = s(8.8)
    lik3_lice.izraz(R[100], "zadovoljan", kadar=K["sjeo"] + 4); lik3_lice.izraz(R[100], "zadovoljan", kadar=k_g - 2)
    for f in (k_g - 3, k_g + 6, KRAJ):
        scn.frame_set(f); c = oci(104) if f > k_g else oci(100) + Vector((0, 0.25, -0.35))
        AN.A174_gledaj(L[100], c, glava=0.7, kadar=f); R[100].pose.bones["glava"].keyframe_insert("rotation_euler", frame=f)
    lik3_lice.izraz(R[100], "iznenadjen", kadar=s(9.05)); K["F06"] = s(9.05)
    INFO("kadrovi", K)

# ---------------- kamere (V-11 kamera) ----------------
def kamera(ime, lens, loc, cilj):
    cd = bpy.data.cameras.new(ime); cd.lens = lens; cd.clip_start = 0.02; cd.clip_end = 2000
    c = bpy.data.objects.new("CAM_EP11_" + ime, cd); scn.collection.objects.link(c)
    c.location = loc; c.rotation_euler = (Vector(cilj) - Vector(loc)).to_track_quat("-Z", "Y").to_euler(); return c
def usmjeri(c, cilj, f):
    c.rotation_euler = (Vector(cilj) - c.location).to_track_quat("-Z", "Y").to_euler(); c.keyframe_insert("rotation_euler", frame=f)
# 20. 12. (Kresimir): kamera sa strane stajališta, prema cesti - 104 prelazi prema kameri, 100 na klupi, na kraju
# licem u lice blizu; autobus prolazi cestom iza njih
K0 = kamera("0_Cijela", 24, Vector((X_PR - 0.3, 2.5, 2.0)), Vector((X_PR - 0.3, -4.5, 0.9)))
K0.data.sensor_fit = "VERTICAL"; K0.data.sensor_height = 24.0
scn.frame_set(1); BUS1 = Vector((x_bus(1) + 3.0, BUS.location.y, 1.5))
K1 = kamera("1_Rame", 50, P100 + Vector((0.8, 0.25, 1.5 - (P100.z - AN.tlo(P100.x, P100.y, iznad=1.0)))), BUS1)
K1.location.z = P100.z + 1.5
K2 = kamera("2_Lice", 45, P100 + Vector((-1.5, 0.15, 1.1)), oci(100))
K3 = kamera("3_Klupa", 28, KLUPA.location + Vector((0.0, -1.5, 1.6)), Vector((X_PR - 0.8, -5.2, 0.6)))
K4 = kamera("4_Rubnik", 45, KLUPA.location + Vector((-1.05, 1.35, 1.0)), oci(100))
if nacin != "scena":
    scn.frame_set(s(2.0)); usmjeri(K2, oci(100), s(2.0)); K2.keyframe_insert("location", frame=s(2.0))
    scn.frame_set(K["sjeo"]); K2.location.z -= 0.3; K2.keyframe_insert("location", frame=K["sjeo"]); usmjeri(K2, oci(100), K["sjeo"])
    K4.rotation_euler = (oci(100) - K4.location).to_track_quat("-Z", "Y").to_euler()
    scn.frame_set(s(7.0)); usmjeri(K3, Vector((X_PR - 0.8, -5.2, 0.6)), s(7.0)); K3.data.keyframe_insert("lens", frame=s(7.0))
    scn.frame_set(s(7.9)); usmjeri(K3, oci(104), s(7.9)); K3.data.lens = 55; K3.data.keyframe_insert("lens", frame=s(7.9))
for f, c in ((1, K1), (s(1.7), K2), (s(3.0), K3), (s(8.5), K4)):
    m = scn.timeline_markers.new(c.name, frame=f); m.camera = c
scn.camera = K1; scn.render.resolution_x, scn.render.resolution_y = 1080, 1920; scn.render.resolution_percentage = pct
AN.spremi_blend("EP11_Ulica_Prijelaz", [("9x16_0", K0, (1080, 1920))] + [("9x16_%d" % i, c, (1080, 1920)) for i, c in enumerate((K1, K2, K3, K4), 1)], mapa=OUT)

im = scn.render.image_settings
if nacin == "film":
    if hasattr(im, "media_type"): im.media_type = "VIDEO"
    im.file_format = "FFMPEG"
    scn.render.ffmpeg.format = "MPEG4"; scn.render.ffmpeg.codec = "H264"; scn.render.ffmpeg.constant_rate_factor = "HIGH"
    scn.render.filepath = REN + "EP11_10s_H01_C01_9x16_INT_animatic.mp4"
    bpy.ops.render.render(animation=True)
