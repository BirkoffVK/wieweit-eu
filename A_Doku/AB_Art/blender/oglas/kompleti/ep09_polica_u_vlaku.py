# EP09 Polica u vlaku (Video-Sprint V-09). Uloga 104 (cura, lik 127) dođe hodnikom s kovčegom i odmjeri policu za
# prtljagu; kamera se digne za njezinim pogledom - gore među velikim koferima stoji sićušan kovčeg malog lika (107).
# Rez na malog: sjedi ispod police uz prozor, gleda van, mrda ušima. Osnovna scena SC_04 se ne prepisuje.
#   blender -b SC_04_Train_Interior.blend --python ep09_polica_u_vlaku.py -- scena|radnja|film|spremi [pct] [radna_mapa]
#   scena: preslagivanje, likovi u početnoj pozi, slike; radnja: animacija + ključne sličice; film: animatic 9:16;
#   spremi: samo .blend. radna_mapa: kopija animacije.py i izlaz (out/, renderi/) - za rad izvan kompleti/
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
TRAJANJE = 10.0
s = lambda sek: 1 + AN._kadrovi(sek)
scn = bpy.context.scene
scn.eevee.taa_render_samples = 16
scn.frame_start, scn.frame_end = 1, s(TRAJANJE) - 1                      # 001-240
KRAJ = scn.frame_end
KT.dodaj_kontakte()
for k in [k for k in bpy.data.collections if k.name.startswith("Lik3_")]:   # lik za mjerilo iz scene van
    for o in list(k.all_objects): bpy.data.objects.remove(o, do_unlink=True)
    bpy.data.collections.remove(k)
O = bpy.data.objects
INFO = lambda *a: print("EP09", *a)
Z0 = AN.tlo(0.0, 0.0, iznad=0.5)                                         # pod hodnika (prije kovčega, da ga zraka ne pogodi)
W = lambda x, y, z=None: Vector((x, y, Z0 if z is None else z))          # vagon je u svijetu (m)

# ---------------- preslagivanje ----------------
SJEDALO = O["I_VL_Sjedalo2.005"]                                         # klupa pod policom (lijeva strana, y+)
POLICA_Z = 1.39                                                          # vrh police (izmjereno: dno 1,355)
KOF_X, KOF_Y = -0.62, 0.80                                               # mali kovčeg: uz desni kraj KoferiPolica_1
# drugi veliki kofer s druge strane malog (mali stoji MEĐU velikima)
v2 = O["I_VL_KoferiPolica_2"].copy(); scn.collection.objects.link(v2); v2.name = "EP09_KoferiPolica_desno"
v2.location.x += (-0.45 - 1.16)                                          # od x 1,16 -> -0,45
# veliki koferi uz mali: lokalne kopije bez plave i zelene (to su boje lika 107) - samo u ovoj epizodi
BOJE_VELIKI = {"VL_KoferPlavi": "#9A8F84", "VL_KoferZeleni": "#D2A23A"}     # sivosmeđa, oker; crveni ostaje
def hexc0(h): h = h.lstrip("#"); return tuple((int(h[i:i + 2], 16) / 255) ** 2.2 for i in (0, 2, 4)) + (1.0,)
def veliki_lokalno(ime):
    with bpy.data.libraries.load(D + "kitovi/VL_Kit.blend", link=False, relative=True) as (src, dst): dst.collections = [ime]
    kol = dst.collections[0]; kol.name = "EP09_" + ime
    for o in kol.all_objects:
        if o.type != "MESH": continue
        for sl in o.material_slots:
            if sl.material and sl.material.name.split(".")[0] in BOJE_VELIKI:
                c = hexc0(BOJE_VELIKI[sl.material.name.split(".")[0]]); m = sl.material.copy(); m.name = "EP09_" + sl.material.name.split(".")[0]
                m.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = c; m.diffuse_color = c; sl.material = m
    return kol
O["I_VL_KoferiPolica_1"].instance_collection = veliki_lokalno("VL_KoferiPolica_1")
v2.instance_collection = veliki_lokalno("VL_KoferiPolica_2")
# AE_KoferKotaci: veliki (vuče ga cura) povezan, mali je lokalna kopija u bojama lika 107
def kit_kol(kit, ime, link=True):
    with bpy.data.libraries.load(D + "kitovi/%s.blend" % kit, link=link, relative=True) as (src, dst): dst.collections = [ime]
    return dst.collections[0]
KOL_KOF = bpy.data.collections.get("AE_KoferKotaci") or kit_kol("AE_Kit", "AE_KoferKotaci")
def inst(kol, ime, loc, rz=0.0, sk=MJ):
    o = bpy.data.objects.new(ime, None); o.instance_type = "COLLECTION"; o.instance_collection = kol
    o.location = loc; o.rotation_euler = (0, 0, rz); o.scale = (sk, sk, sk); scn.collection.objects.link(o); return o
KOFER = inst(KOL_KOF, "EP09_Kofer_127", W(1.2, -0.05))
BOJA = {"tijelo": "#2F5F8A", "traka": "#2E6B4C", "crna": "#1E1E22"}       # džemper i kapa lika 107
def hexc(h): h = h.lstrip("#"); return tuple((int(h[i:i + 2], 16) / 255) ** 2.2 for i in (0, 2, 4)) + (1.0,)
import bmesh
def mat(ime, boja, hrap=0.55):
    m = bpy.data.materials.get(ime) or bpy.data.materials.new(ime); m.use_nodes = True; m.diffuse_color = hexc(boja)
    pb = m.node_tree.nodes["Principled BSDF"]; pb.inputs["Base Color"].default_value = hexc(boja); pb.inputs["Roughness"].default_value = hrap
    return m
def dio(ime, dim, loc, m, kol, valjak=False):
    me = bpy.data.meshes.new(ime); bm = bmesh.new()
    if valjak: bmesh.ops.create_cone(bm, cap_ends=True, segments=12, radius1=0.5, radius2=0.5, depth=1.0)
    else: bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts: v.co = Vector((v.co.x * dim[0], v.co.y * dim[1], v.co.z * dim[2]))
    if valjak: bmesh.ops.rotate(bm, verts=bm.verts, cent=(0, 0, 0), matrix=Matrix.Rotation(math.pi / 2, 3, "Y"))
    bmesh.ops.bevel(bm, geom=bm.edges[:], offset=min(dim) * 0.12, segments=2, affect="EDGES") if not valjak else None
    bm.to_mesh(me); bm.free(); o = bpy.data.objects.new(ime, me); me.materials.append(m); o.location = loc; kol.objects.link(o); return o
mali = bpy.data.collections.new("EP09_KoferMali_107")                   # sićušan kovčeg (svijet, m): 0,24 x 0,10 x 0,17 + ručka
MT, MZ, MC = mat("EP09_KoferMali_Plava", BOJA["tijelo"]), mat("EP09_KoferMali_Traka", BOJA["traka"]), mat("EP09_KoferMali_Crna", BOJA["crna"], 0.4)
SW, SD, SH, KR = 0.17, 0.075, 0.115, 0.013                                # širina, dubina, visina tijela, polumjer kotačića
dio("EP09_KM_Tijelo", (SW, SD, SH), Vector((0, 0, 2 * KR + SH / 2)), MT, mali)
dio("EP09_KM_Traka", (SW + 0.006, SD + 0.006, 0.03), Vector((0, 0, 2 * KR + SH * 0.55)), MZ, mali)       # traka 3 mm izvan tijela
for sx in (-1, 1):
    dio("EP09_KM_Kotac_%d" % sx, (0.012, 2 * KR, 2 * KR), Vector((sx * (SW / 2 - 0.03), SD / 2 - KR, KR)), MC, mali, valjak=True)
    dio("EP09_KM_Nosac_%d" % sx, (0.01, 0.01, 0.028), Vector((sx * 0.035, 0, 2 * KR + SH + 0.014 - 0.002)), MC, mali)
dio("EP09_KM_Rucka", (0.085, 0.012, 0.012), Vector((0, 0, 2 * KR + SH + 0.028)), MC, mali)
MALI = inst(mali, "EP09_Kofer_107", Vector((KOF_X, KOF_Y, POLICA_Z + 0.001)), rz=0.0, sk=1.0)

# ---------------- likovi u početnoj pozi ----------------
LIK = {104: 127, 903: 107}                                              # uloga -> broj lika
L = {u: lik3_uvezi.uvezi_lika(b, scena=scn)[0] for u, b in LIK.items()}
L104, L903 = L[104], L[903]
for k in L.values(): AN._mjere(k)
mj = [KT.kt(SJEDALO, "Sjedalo_%d" % i).translation for i in (1, 2)]
PROZOR = 1 + max(range(2), key=lambda i: mj[i].y)                       # mjesto uz prozor (veći y)
AN.A04_sjedni(L903, SJEDALO, PROZOR, kadar=1); AN._ruke_uz_tijelo(L903, naprijed=0.3); AN.kljuc(L903, 1)   # šake na bedrima
POC_104 = (0.75, 0.07); STANI_104 = (-0.1, 0.07)                          # malo bliže lijevim sjedalima: kovčeg vuče lijevo od sebe                           # hodnik (y 0), dolazi zdesna (+x), gleda -x
L104.matrix_world = Matrix.Translation(W(*POC_104)) @ Matrix.Rotation(math.radians(-90), 4, "Z")
INFO("mjesto uz prozor", PROZOR, "sjedalo (svijet)", [round(v, 3) for v in mj[PROZOR - 1]])

# ---------------- kamere 9:16 ----------------
def kamera(ime, lens, loc, cilj):
    cd = bpy.data.cameras.new(ime); cd.lens = lens; cd.clip_start = 0.02; cd.clip_end = 2000
    c = bpy.data.objects.new("CAM_EP09_" + ime, cd); bpy.data.collections["SC04_Kamere_Svjetlo"].objects.link(c)
    c.location = loc; c.rotation_euler = (cilj - c.location).to_track_quat("-Z", "Y").to_euler(); return c
KAM_H = kamera("9x16_Polica", 22, Vector((-1.55, -0.08, 0.9)), Vector((0.0, 0.0, 0.75)))          # hodnik, cura dolazi prema kameri
KAM_M = kamera("9x16_Mali", 26, Vector((-0.95, 0.02, 0.98)), Vector((-0.55, 0.72, 0.68)))         # rez: mali uz prozor, iz hodnika
KAM = [("9x16", KAM_H, (1080, 1920))]
scn.camera = KAM_H; scn.render.resolution_x, scn.render.resolution_y = 1080, 1920
scn.render.resolution_percentage = pct
K = {}

# ---------------- mjerenja (V-09-01) ----------------
scn.frame_set(1); bpy.context.view_layer.update()
rig = AN.rig_od(L104); p = rig.pose.bones; sk = rig.matrix_world.to_scale().x
oci = rig.matrix_world @ ((p["oko_L"].head + p["oko_R"].head) / 2); rame = rig.matrix_world @ p["nadlaktica_R"].head
ruka = (p["nadlaktica_R"].length + p["podlaktica_R"].length) * sk
rub = Vector((KOF_X, 0.62, POLICA_Z))                                    # prednji rub police iznad malog kovčega
INFO("127 oči %.3f rame %.3f ruka %.3f; do ruba police %.3f -> fali %.3f m" % (oci.z, rame.z, ruka, (rub - Vector((rub.x, rame.y, rame.z))).length,
     (rub - Vector((rub.x, rame.y, rame.z))).length - ruka))
mv = [MALI.matrix_world @ (c.matrix_world @ Vector(b)) for c in mali.all_objects if c.type == "MESH" for b in c.bound_box]
INFO("mali kovčeg (svijet) x %.2f..%.2f y %.2f..%.2f z %.2f..%.2f" % (min(v.x for v in mv), max(v.x for v in mv), min(v.y for v in mv),
     max(v.y for v in mv), min(v.z for v in mv), max(v.z for v in mv)))


# ---------------- radnja (V-09-02) ----------------
def glava_u(korijen, tocka, f0, f1, udio=0.6):
    """A174 na rasponu kadrova: glava i oči prema točki"""
    rig = AN.rig_od(korijen); AN._ocisti(rig, ("glava",), f0, f1)
    for f in (f0, f1):
        scn.frame_set(f); AN.A174_gledaj(korijen, tocka, glava=udio, kadar=f)
        rig.pose.bones["glava"].keyframe_insert("rotation_euler", frame=f)

CILJ_KOF = Vector((KOF_X, KOF_Y, POLICA_Z + 0.09))                       # sredina malog kovčega
REZ = s(7.6)
KOF_NAG = float(os.environ.get("EP09_NAG", "52")); KOF_POV = float(os.environ.get("EP09_KOF", "0.8"))                   # veliki kovčeg manji: hodnik je širok 0,4 m                                                             # rez na malog lika
if nacin != "scena":
    r104, r903 = AN.rig_od(L104), AN.rig_od(L903)
    # -- 104 (cura): hodnikom s kovčegom u lijevoj ruci, stane, odmjeri policu desnom (A178), drži pogled gore
    k = AN.A02_hoda(L104, [W(*POC_104), W(*STANI_104)], 1, zauzeta="L"); K["104_stala"] = k
    k = AN.A37_zaustavi_se(L104, k, trajanje=0.4)
    scn.frame_set(k); AN.A01_disi(L104, k, (KRAJ - k) / AN._fps(), seed=104, treptanje=False)
    k_o = k + AN._kadrovi(0.1); K["104_odmjeri"] = k_o
    k = AN.A178_odmjeri(L104, CILJ_KOF, k_o, trajanje=1.0, ruka="R", kim=14.0); K["104_odmjerila"] = k
    K_GORE = k_o                                                         # kamera kreće kad ona pogleda gore
    glava_u(L104, CILJ_KOF, k, s(5.9), udio=0.75)
    lik3_lice.pogled_u(r104, CILJ_KOF, kadar=k)
    # -- 6 s: pogleda dolje prema malom (A174), iznenađena (F06)
    glava903 = O["L3_%d_ANCHOR_eyes" % LIK[903]].matrix_world.translation.copy()
    k_d = s(6.1); glava_u(L104, glava903, k_d, KRAJ, udio=0.75); K["104_dolje"] = k_d
    lik3_lice.pogled_u(r104, glava903, kadar=k_d + 2)
    lik3_lice.izraz(r104, "neutralan", kadar=k_d); lik3_lice.izraz(r104, "iznenadjen", kadar=k_d + 6); K["104_iznenadjena"] = k_d + 8
    # -- 903 (mali): sjedi uz prozor, gleda van (A22) cijelo vrijeme, poslije reza mrdne ušima (A175)
    # 20. 12. (Kresimir): kad ona spusti ruku (kraj A178), mali se okrene od prozora i pogleda je
    k_sp = K["104_odmjerila"]
    AN.A01_disi(L903, 1, (k_sp - 2) / AN._fps(), seed=903, treptanje=False)
    AN.A22_gleda_kroz_prozor(L903, 1, (k_sp - 2) / AN._fps(), seed=9, vrati=False)
    oci104 = lambda: O["L3_%d_ANCHOR_eyes" % LIK[104]].matrix_world.translation.copy()
    for f in range(k_sp, KRAJ + 1, 4):
        scn.frame_set(f); c = oci104(); AN.A174_gledaj(L903, c, glava=0.85, najvise=60.0, kadar=f)
        r903.pose.bones["glava"].keyframe_insert("rotation_euler", frame=f); lik3_lice.pogled_u(r903, c, kadar=f)
    K["903_gleda_nju"] = k_sp
    k_u = REZ + AN._kadrovi(0.9); lik3_lice.mrdni_usima(r903, k_u); K["903_usi"] = k_u + 6
    lik3_lice.izraz(r903, "neutralan", kadar=k_u - 6); lik3_lice.izraz(r903, "veseo", kadar=k_u + 4)
    # -- kamera: za njezinim pogledom gore (1,5 s), stanka na malom kovčegu, natrag na nju; rez na malog
    def cam_h(f, cilj, z):
        KAM_H.location.z = z; KAM_H.rotation_euler = (cilj - KAM_H.location).to_track_quat("-Z", "Y").to_euler()
        KAM_H.keyframe_insert("location", frame=f); KAM_H.keyframe_insert("rotation_euler", frame=f)
    lice = lambda: O["L3_%d_ANCHOR_eyes" % LIK[104]].matrix_world.translation.copy()
    C0 = Vector((0.0, 0.0, 0.75)); scn.frame_set(K_GORE); C1 = lice()
    cam_h(1, C0, 0.9); cam_h(K_GORE - AN._kadrovi(0.6), C0.lerp(C1, 0.7), 0.92)
    k_g = K_GORE + AN._kadrovi(0.5); cam_h(k_g, C1, 0.95)
    k_kof = k_g + AN._kadrovi(1.5); cam_h(k_kof, CILJ_KOF, 1.12); K["kamera_kovceg"] = k_kof
    cam_h(s(5.9), CILJ_KOF, 1.12)
    scn.frame_set(k_d + 4); C2 = (lice() + glava903) / 2
    cam_h(k_d + AN._kadrovi(0.9), C2, 0.98)
    m = scn.timeline_markers.new("H", frame=1); m.camera = KAM_H
    m = scn.timeline_markers.new("M", frame=REZ); m.camera = KAM_M
    K["rez"] = REZ
    # -- kovčeg u lijevoj ruci cijelo vrijeme; sudari; pa kovčeg za šakom
    pov = AN.A31_vuci_kofer(L104, KOFER, 1, KRAJ, ruka="L", povecanje=KOF_POV, nagib=KOF_NAG)
    for b in (104, 903): INFO("sudari", b, AN.popravi_sudare(L[b], predmeti=[]))
    AN.A31_vuci_kofer(L104, KOFER, 1, KRAJ, ruka="L", povecanje=pov, saka_postoji=True, nagib=KOF_NAG)
    # -- provjere
    for b in (104, 903):
        rig = AN.rig_od(L[b]); naj = 0.0; dos = (0.0, 0)
        for x in ("L", "R"):
            prije = None
            for f in range(1, KRAJ + 1):
                scn.frame_set(f); p = rig.matrix_world @ rig.pose.bones["IK_stopalo_" + x].head
                if prije is not None and abs(p.z - prije.z) < 1e-4 and p.z < (rig.matrix_world @ rig.pose.bones["IK_stopalo_" + x].bone.head_local).z + 1e-3:
                    naj = max(naj, (p - prije).xy.length if (p - prije).xy.length < 0.05 else 0.0)
                prije = p
                if f % 2 == 0:
                    v = max(vv for kk, vv in AN.provjera(L[b]).items() if kk != "stanje")
                    if v > dos[0]: dos = (v, f)
        INFO("provjera", b, "klizanje mm/kadar", round(naj * 1000, 2), "doseg najviše cm (kadar)", dos)
    kot = 0.0; hv = 0.0; sjed = 0.0                                        # kovčeg: kotači na tlu, šaka na ručki, ne u sjedalima
    kof_mreze = [c for c in KOFER.instance_collection.all_objects if c.type == "MESH"]
    for f in range(1, KRAJ + 1, 2):
        scn.frame_set(f)
        ys = [abs((KOFER.matrix_world @ (c.matrix_world @ Vector(v))).y) for c in kof_mreze for v in c.bound_box]
        sjed = max(sjed, max(ys) - 0.2)                                   # sjedala počinju na |y| = 0,2
        w = KT.kt(KOFER, "Kotaci").translation; kot = max(kot, abs(w.z - KT.kt_svojstvo(KOFER, "Kotaci", "rub", 0.035 * MJ) * KOFER.scale.x - Z0))
        h = r104.matrix_world @ r104.pose.bones["IK_saka_L"].head; hv = max(hv, (h - KT.kt(KOFER, "Hvat").translation).length)
    INFO("kovčeg povećanje %.2f kotači-pod najviše %.1f cm, šaka-ručka %.1f cm, ulazi u sjedala najviše %.1f cm" % (pov, kot * 100, hv * 100, max(0.0, sjed) * 100))
    scn.frame_set(K["104_odmjerila"] - 4); INFO("odmjeri: šaka-rub police cm", round(((r104.matrix_world @ r104.pose.bones["IK_saka_R"].head) - Vector((KOF_X, 0.62, POLICA_Z))).length * 100, 1))
    INFO("kadrovi", K)

AN.spremi_blend("EP09_Vlak_Polica", [("9x16", KAM_H, (1080, 1920)), ("9x16_mali", KAM_M, (1080, 1920))], mapa=OUT)

# ---------------- slike i film ----------------
im = scn.render.image_settings
if nacin == "scena":
    if hasattr(im, "media_type"): im.media_type = "IMAGE"
    im.file_format = "PNG"; scn.frame_set(1)
    for c, ime in ((KAM_H, "polica_001"), (KAM_M, "mali_001")):
        scn.camera = c; scn.render.filepath = REN + "ep09_scena_%s.png" % ime; bpy.ops.render.render(write_still=True)
    c = kamera("pregled_kovceg", 35, Vector((KOF_X + 0.15, -0.35, 1.25)), Vector((KOF_X, KOF_Y, POLICA_Z + 0.1)))
    scn.camera = c; scn.render.filepath = REN + "ep09_scena_kovceg_lik.png"; bpy.ops.render.render(write_still=True)
elif nacin == "radnja":
    if hasattr(im, "media_type"): im.media_type = "IMAGE"
    im.file_format = "PNG"
    sl = sorted({1, K["104_stala"], K["104_odmjeri"] + 8, K["kamera_kovceg"] - 18, K["kamera_kovceg"] + 10, K["104_iznenadjena"] + 10,
                 REZ - 2, REZ + 2, K["903_usi"], KRAJ})
    for f in sl:
        scn.frame_set(f); scn.camera = KAM_H if f < REZ else KAM_M
        scn.render.filepath = REN + "ep09_radnja_%03d.png" % f; bpy.ops.render.render(write_still=True)
elif nacin == "film":
    if hasattr(im, "media_type"): im.media_type = "VIDEO"
    im.file_format = "FFMPEG"
    scn.render.ffmpeg.format = "MPEG4"; scn.render.ffmpeg.codec = "H264"; scn.render.ffmpeg.constant_rate_factor = "HIGH"
    scn.render.filepath = REN + "EP09_10s_H01_C01_9x16_INT_animatic.mp4"
    bpy.ops.render.render(animation=True)
