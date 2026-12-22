# EP06 Skok preko lokve (Video-Sprint V-06). 20. 12. (Kresimir): dvije male lokve (20 % stare veličine) jedna iza druge.
# 100 dođe pred prvu, odmjeri je, namigne i preskoči je (vidi se let), doskoči pred drugu. Zadovoljan, skoči i preko
# druge - prekratko: doskoči usred nje, pljusak; iznenađenje, slegne ramenima, pogled u kameru. Bez rezova.
# Osnovna scena SC_07 se ne prepisuje.
#   blender -b SC_07_Park.blend --python ep06_skok_preko_lokve.py -- scena|radnja|film|spremi [pct] [radna_mapa]
import bpy, sys, math, os, bmesh, random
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
INFO = lambda *a: print("EP06", *a)
T = lambda x, y: Vector((x, y, AN.tlo(x, y, iznad=0.6)))

# ---------------- dvije lokve (svijet, m): 20 % stare (3,9 x 1,25 m), po dubini (-y) ----------------
DUZ, SIR = 3.90 * 0.2, 1.25 * 0.2
A_POC = -3.95; A_KRAJ = A_POC - DUZ                                    # prva lokva
DOSKOK1 = (0.0, A_KRAJ - 0.25)                                         # doskok iza prve
B_POC = DOSKOK1[1] - 0.35; B_KRAJ = B_POC - DUZ                        # druga lokva
DOSKOK2 = (0.03, (B_POC + B_KRAJ) / 2)                                 # doskok usred druge (prekratko)
def mat(ime, boja, hrap, metal=0.0):
    m = bpy.data.materials.new(ime); m.use_nodes = True; m.diffuse_color = boja + (1.0,)
    pb = m.node_tree.nodes["Principled BSDF"]; pb.inputs["Base Color"].default_value = boja + (1.0,); pb.inputs["Roughness"].default_value = hrap
    pb.inputs["Metallic"].default_value = metal; return m
M_V = mat("EP06_Voda", (0.16, 0.24, 0.32), 0.03)
def lokva(ime, y_poc, y_kraj, seed):
    me = bpy.data.meshes.new(ime); bm = bmesh.new(); rnd = random.Random(seed)
    n = 48; c = Vector((0, (y_poc + y_kraj) / 2, 0)); a, b = SIR / 2, (y_poc - y_kraj) / 2
    vs = []
    for i in range(n):
        t = 2 * math.pi * i / n; r = 1.0 + 0.07 * math.sin(3 * t + 0.5) + 0.04 * math.sin(7 * t) + rnd.uniform(-0.02, 0.02)
        x, y = c.x + a * r * math.cos(t), c.y + b * r * math.sin(t)
        vs.append(bm.verts.new((x, y, AN.tlo(x, y, iznad=0.6) + 0.005)))
    bm.faces.new(vs); bm.to_mesh(me); bm.free(); me.materials.append(M_V)
    o = bpy.data.objects.new(ime, me); scn.collection.objects.link(o); return o
LOKVA = lokva("EP06_Lokva", A_POC, A_KRAJ, 6)
LOKVA2 = lokva("EP06_Lokva_2", B_POC, B_KRAJ, 7)

# ---------------- lik ----------------
LIK = {100: 100}
L100 = lik3_uvezi.uvezi_lika(LIK[100], scena=scn)[0]; AN._mjere(L100)
POC, RUB = (0.0, -2.95), (0.0, A_POC + 0.22)
L100.matrix_world = Matrix.Translation(T(*POC))                          # gleda -y (prema lokvama)
r100 = AN.rig_od(L100)
K = {}

# ---------------- kamere 9:16 (smjer za čistu scenu; bez rezova) ----------------
def kamera(ime, lens, loc, cilj):
    cd = bpy.data.cameras.new(ime); cd.lens = lens; cd.clip_start = 0.02; cd.clip_end = 2000
    c = bpy.data.objects.new("CAM_EP06_" + ime, cd); scn.collection.objects.link(c)
    c.location = loc; c.rotation_euler = (Vector(cilj) - Vector(loc)).to_track_quat("-Z", "Y").to_euler(); return c
KAM_N = kamera("1_Sprijeda", 35, T(1.6, B_KRAJ - 2.6) + Vector((0, 0, 2.3)), T(0.0, (A_POC + B_KRAJ) / 2) + Vector((0, 0, 0.45)))   # ukoso sprijeda, odozgo (20. 12.)

def let(kor, k0, cilj, trajanje, visina):
    """skok: korijen leti po luku od trenutnog mjesta do cilja; stopala se u letu podignu (koljena gore)."""
    rig = AN.rig_od(kor); pbs = rig.pose.bones
    scn.frame_set(k0); p0 = kor.location.copy(); p1 = Vector(cilj)
    k1 = k0 + AN._kadrovi(trajanje)
    noga = AN._duljina_noge(kor)
    st = {x: pbs["IK_stopalo_" + x].head.copy() for x in ("L", "R")}
    for x in ("L", "R"): AN._kljucaj(pbs["IK_stopalo_" + x], k0)
    for j in range(1, 6):
        t = j / 6; f = round(k0 + t * (k1 - k0))
        kor.location = p0.lerp(p1, t) + Vector((0, 0, 4 * visina * t * (1 - t))); kor.keyframe_insert("location", frame=f)
    kor.location = p0; kor.keyframe_insert("location", frame=k0)
    kor.location = p1; kor.keyframe_insert("location", frame=k1)
    for x in ("L", "R"):                                                 # koljena gore na vrhu leta
        AN._kost_na(rig, "IK_stopalo_" + x, st[x] + Vector((0, 0, 0.35 * noga))); AN._kljucaj(pbs["IK_stopalo_" + x], round((k0 + k1) / 2))
    scn.frame_set(k0)
    return k1

def pljusak(p0, k0, ime):
    M_K = mat(ime + "_Kapljica", (0.55, 0.68, 0.78), 0.05); rnd = random.Random(60)
    for i in range(14):
        kut = 2 * math.pi * i / 14 + rnd.uniform(-0.15, 0.15); d = Vector((math.cos(kut), math.sin(kut), 0))
        me = bpy.data.meshes.new("%s_%d" % (ime, i)); bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=1, radius=0.022 * rnd.uniform(0.7, 1.2))
        bm.to_mesh(me); bm.free(); me.materials.append(M_K); o = bpy.data.objects.new(me.name, me); scn.collection.objects.link(o)
        v = rnd.uniform(0.9, 1.2); h = 0.28 * v
        for dt, rr, zz, sc in ((0, 0.12, 0.0, 0.3), (5, 0.25 * v, h, 1.0), (10, 0.33 * v, h * 0.7, 0.9), (15, 0.38 * v, 0.02, 0.6)):
            o.location = p0 + d * rr + Vector((0, 0, zz)); o.scale = (sc,) * 3
            o.keyframe_insert("location", frame=k0 + dt); o.keyframe_insert("scale", frame=k0 + dt)
        for f, vv in ((1, True), (k0 - 1, True), (k0, False), (k0 + 16, True)):
            o.hide_render = o.hide_viewport = vv; o.keyframe_insert("hide_render", frame=f); o.keyframe_insert("hide_viewport", frame=f)

if nacin != "scena":
    # dolazak i odmjeravanje prve lokve
    k = AN.A02_hoda(L100, [T(*POC), T(*RUB)], 1); k = AN.A37_zaustavi_se(L100, k, trajanje=0.4); K["stao"] = k
    scn.frame_set(k); AN.A01_disi(L100, k, 1.2, seed=100, treptanje=False)
    k_o = k + 4
    ko = AN.A178_odmjeri(L100, T(0.0, A_KRAJ - 0.2) + Vector((0, 0, 0.05)), k_o, trajanje=0.8, ruka="R"); K["odmjeri"] = k_o
    k_nam = ko + 2; lik3_lice.namigni(r100, k_nam, strana=L100["odmjeri_oko"], trajanje=12, osmijeh=0.7); K["namig"] = k_nam
    # skok 1: preko prve lokve
    k_z = k_nam + 16; k1 = AN.A45_skok_zamah(L100, k_z, trajanje=0.9); K["zamah1"] = k_z
    k_l = let(L100, k1, T(*DOSKOK1), 0.42, 0.32); K["let1"] = (k1, k_l)
    k2 = AN.A45b_skok_doskok(L100, k_l, trajanje=0.8); K["doskok1"] = k_l
    lik3_lice.izraz(r100, "zadovoljan", kadar=k_l + 6)
    scn.frame_set(k2); AN.A01_disi(L100, k2, 0.5, seed=102, treptanje=False)
    # skok 2: preko druge - prekratko, usred lokve
    k_z2 = k2 + AN._kadrovi(0.4); k3 = AN.A45_skok_zamah(L100, k_z2, trajanje=0.8); K["zamah2"] = k_z2
    k_l2 = let(L100, k3, T(*DOSKOK2), 0.32, 0.18); K["let2"] = (k3, k_l2)
    k4 = AN.A45b_skok_doskok(L100, k_l2, trajanje=1.0, intenzitet=1.2); K["doskok2"] = k_l2
    pljusak(T(*DOSKOK2), k_l2, "EP06_Kap")
    k_i = k_l2 + AN._kadrovi(0.4); lik3_lice.izraz(r100, "neutralan", kadar=k_i - 3); lik3_lice.izraz(r100, "iznenadjen", kadar=k_i + 3)
    k_s = AN.A36_slegne_ramenima(L100, k4 + 8); K["slegne"] = k4 + 8
    k_k = k_s + 2; kraj = k_k + AN._kadrovi(1.5)
    scn.frame_end = KRAJ = max(KRAJ, kraj)
    scn.frame_set(k4); AN.A01_disi(L100, k4, (KRAJ - k4) / AN._fps(), seed=101, treptanje=False)
    for f in (k_k, KRAJ):
        scn.frame_set(f); AN.A174_gledaj(L100, KAM_N.location, glava=0.7, kadar=f); r100.pose.bones["glava"].keyframe_insert("rotation_euler", frame=f)
    lik3_lice.pogled_u(r100, KAM_N.location, kadar=k_k + 2); K["u_kameru"] = k_k
    INFO("sudari", AN.popravi_sudare(L100, predmeti=[]))
    INFO("kadrovi", K, "kraj", KRAJ)

scn.camera = KAM_N; scn.render.resolution_x, scn.render.resolution_y = 1080, 1920; scn.render.resolution_percentage = pct
INFO("lokve duge %.2f m, široke %.2f m" % (DUZ, SIR))
AN.spremi_blend("EP06_Park_Lokva", [("9x16_sprijeda", KAM_N, (1080, 1920))], mapa=OUT)

im = scn.render.image_settings
if nacin == "film":
    if hasattr(im, "media_type"): im.media_type = "VIDEO"
    im.file_format = "FFMPEG"
    scn.render.ffmpeg.format = "MPEG4"; scn.render.ffmpeg.codec = "H264"; scn.render.ffmpeg.constant_rate_factor = "HIGH"
    scn.render.filepath = REN + "EP06_animatic.mp4"
    bpy.ops.render.render(animation=True)
