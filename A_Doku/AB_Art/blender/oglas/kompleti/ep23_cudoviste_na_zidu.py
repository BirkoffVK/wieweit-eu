# EP23 Čudovište na zidu (Video-Sprint V-23). Golema sjena pauka na zidu podigne nogu; 100 je odmjeri (A178, ruka
# ostaje ispružena) i namigne. Rez sa strane: pred lampom na niti visi sićušan pauk; spušta se i sjena sklizne sa
# zida. Pauk sleti na šaku, ponovi pozdrav; 100 mu jednim malim mahom uzvrati. Sjena je lažna silueta (varijanta 3
# iz V-23-01, odabrana bez probe - brzina). Lampa je u ovoj epizodi premještena iza lika. SC_05 se ne prepisuje.
#   blender -b SC_05_Living_Room.blend --python ep23_cudoviste_na_zidu.py -- scena|radnja|film|spremi [pct] [radna_mapa]
import bpy, sys, math, os, bmesh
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
INFO = lambda *a: print("EP23", *a)
T = lambda x, y: Vector((x, y, AN.tlo(x, y, iznad=1.2)))

# ---------------- lampa iza lika ----------------
LAMPA_XY = (0.55, 1.15)
dl = Vector((LAMPA_XY[0], LAMPA_XY[1], 0)) - Vector((O["I_DB_Lampa"].location.x, O["I_DB_Lampa"].location.y, 0))
O["I_DB_Lampa"].location += dl; O["SC05_Lampa"].location += dl
for n in ("I_DB_Fotelja",):
    if n in O: O[n].hide_render = O[n].hide_viewport = True                  # fotelja bi stajala na mjestu lika

# ---------------- pauk ----------------
def mat(ime, boja, hrap=0.5, alfa=1.0):
    m = bpy.data.materials.new(ime); m.use_nodes = True; m.diffuse_color = boja + (alfa,)
    pb = m.node_tree.nodes["Principled BSDF"]; pb.inputs["Base Color"].default_value = boja + (1.0,); pb.inputs["Roughness"].default_value = hrap
    if alfa < 1.0:
        pb.inputs["Alpha"].default_value = alfa
        try: m.surface_render_method = "BLENDED"
        except Exception: m.blend_method = "BLEND"
    return m
M_T, M_N = mat("EP23_Pauk", (0.18, 0.12, 0.22), 0.45), mat("EP23_PaukNoge", (0.12, 0.08, 0.15), 0.5)
M_B, M_Z = mat("EP23_OkoBijelo", (0.97, 0.97, 0.97), 0.2), mat("EP23_OkoZjenica", (0.02, 0.02, 0.03), 0.1)
M_S = mat("EP23_Sjena", (0.06, 0.05, 0.08), 0.9, alfa=0.55)
R = 0.018                                                                # polumjer tijela (već povećan, kao predmeti u ruci)
NOGE = [(-1, a) for a in (25, 5, -15, -35)] + [(1, a) for a in (25, 5, -15, -35)]   # (strana x, kut od vodoravne °)
def noga_mesh(bm, sx, kut):
    a = math.radians(kut); p0 = Vector((sx * R * 0.8, 0, 0)); p1 = p0 + Vector((sx * math.cos(a), 0, math.sin(a))) * R * 1.6
    p2 = p1 + Vector((sx * R * 1.4, 0, -R * 1.9))
    for a_, b_ in ((p0, p1), (p1, p2)):
        d = b_ - a_; g = bmesh.ops.create_cone(bm, cap_ends=True, segments=6, radius1=R * 0.12, radius2=R * 0.1, depth=d.length)
        Rm = d.to_track_quat("Z", "Y").to_matrix()
        for v in g["verts"]: v.co = Rm @ v.co + (a_ + b_) / 2
def gradi_pauka(ime, mt, mn, oci=True):
    me = bpy.data.meshes.new(ime); bm = bmesh.new()
    g = bmesh.ops.create_uvsphere(bm, u_segments=16, v_segments=10, radius=R)
    for v in g["verts"]: v.co.z *= 0.9
    for f in bm.faces: f.material_index = 0
    n0 = len(bm.faces)
    for sx, kut in NOGE[1:]:
        if (sx, kut) == (1, 25): continue
        noga_mesh(bm, sx, kut)
    for f in bm.faces[n0:]: f.material_index = 1
    if oci:
        for sx in (-1, 1):
            n1 = len(bm.faces); g = bmesh.ops.create_uvsphere(bm, u_segments=10, v_segments=6, radius=R * 0.42)
            for v in g["verts"]: v.co += Vector((sx * R * 0.38, -R * 0.78, R * 0.35))
            for f in bm.faces[n1:]: f.material_index = 2
            n1 = len(bm.faces); g = bmesh.ops.create_uvsphere(bm, u_segments=8, v_segments=5, radius=R * 0.2)
            for v in g["verts"]: v.co += Vector((sx * R * 0.38, -R * 1.12, R * 0.38))
            for f in bm.faces[n1:]: f.material_index = 3
    bm.to_mesh(me); bm.free()
    for m in (mt, mn, M_B if oci else mt, M_Z if oci else mt): me.materials.append(m)
    o = bpy.data.objects.new(ime, me); scn.collection.objects.link(o)
    mn_ = bpy.data.meshes.new(ime + "_Noga"); bm = bmesh.new(); noga_mesh(bm, 1, 25)
    for v in bm.verts: v.co -= Vector((R * 0.8, 0, 0))                     # ishodište u korijenu noge
    bm.to_mesh(mn_); bm.free(); mn_.materials.append(mn)
    n = bpy.data.objects.new(ime + "_Noga", mn_); scn.collection.objects.link(n); n.parent = o; n.location = (R * 0.8, 0, 0)
    for p in o.data.polygons: p.use_smooth = True
    return o, n
PAUK, PNOGA = gradi_pauka("EP23_Pauk", M_T, M_N)
SJENA, SNOGA = gradi_pauka("EP23_Sjena", M_S, M_S, oci=False)
def pozdrav(noge, k0):
    """jedna prednja noga gore, dva mala titraja, dolje"""
    for n in noge:
        for f, kut in ((k0, 0), (k0 + 6, -70), (k0 + 10, -55), (k0 + 14, -72), (k0 + 18, -58), (k0 + 24, -68), (k0 + 32, 0)):
            n.rotation_euler = (0, math.radians(kut), 0); n.keyframe_insert("rotation_euler", frame=f)
# sjena na desnom zidu (x 2,04): plosnata, 5 mm ispred zida
VEL = 22.0
SJENA.rotation_euler = (0, 0, math.radians(90)); SJENA.scale = (VEL, VEL * 0.01, VEL)
ZID_SJ = Vector((2.035 - R * 0.02 * VEL, 0.85, 1.25))
REZ2, REZ3 = s(2.25), s(6.5)

# ---------------- lik ----------------
LIK = {100: 100}
L100 = lik3_uvezi.uvezi_lika(LIK[100], scena=scn)[0]; AN._mjere(L100)
POC = (0.75, 0.68)
L100.matrix_world = Matrix.Translation(T(*POC)) @ Matrix.Rotation(math.radians(90), 4, "Z")   # gleda +x (zid)
r100 = AN.rig_od(L100)
oci = lambda: O["L3_%d_ANCHOR_eyes" % LIK[100]].matrix_world.translation.copy()
K = {}

def glava(tocka, f, udio=0.7):
    scn.frame_set(f); AN.A174_gledaj(L100, tocka, glava=udio, kadar=f); r100.pose.bones["glava"].keyframe_insert("rotation_euler", frame=f)

if True:
    # 100: pogled gore na sjenu (A174), odmjeri s ispruženom rukom (A178 drzi), namig (F12)
    AN.A01_disi(L100, 1, 1.5, seed=100, treptanje=False)
    glava(ZID_SJ, s(0.5), 0.6); glava(ZID_SJ, s(1.4), 0.6)
    ko = AN.A178_odmjeri(L100, ZID_SJ, s(1.5), trajanje=0.75, ruka="R", drzi=True); K["odmjeri"] = (s(1.5), ko)
    k_nam = ko + 2; lik3_lice.namigni(r100, k_nam, strana=L100["odmjeri_oko"], trajanje=12, osmijeh=0.7); K["namig"] = k_nam
    scn.frame_set(ko); SAKA = AN._saka_tocka(L100, "R"); r_s = L100["m_saka"] * r100.matrix_world.to_scale().x
    NA_SACI = SAKA + Vector((0, 0, r_s * 0.85 + R * 0.9))
    # glava i dalje na zidu; pola sekunde nakon slijetanja pogled na šaku (A174, F06)
    K_SLETIO = s(4.8)
    glava(ZID_SJ, ko + 6); glava(ZID_SJ, K_SLETIO + AN._kadrovi(0.5))
    k_d = K_SLETIO + AN._kadrovi(0.5) + 8; glava(NA_SACI, k_d, 0.8); glava(NA_SACI, KRAJ, 0.8)
    lik3_lice.pogled_u(r100, ZID_SJ, kadar=s(0.5)); lik3_lice.pogled_u(r100, NA_SACI, kadar=k_d)
    lik3_lice.izraz(r100, "neutralan", kadar=k_d - 2); lik3_lice.izraz(r100, "iznenadjen", kadar=k_d + 5); K["pogled_saka"] = k_d
    # pauk: visi pred lampom nad šakom, spušta se, sleti; sjena se miče sa zida usklađeno
    PAUK.rotation_euler = (0, 0, math.radians(90))                       # oči prema liku (-x)
    for f, z in ((1, 1.62), (s(2.6), 1.62), (K_SLETIO, NA_SACI.z)):
        PAUK.location = Vector((NA_SACI.x, NA_SACI.y, z)); PAUK.keyframe_insert("location", frame=f)
    me = bpy.data.meshes.new("EP23_Nit"); bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=4, radius1=0.0008, radius2=0.0008, depth=1.0)
    for v in bm.verts: v.co.z += 0.5
    bm.to_mesh(me); bm.free(); NIT = bpy.data.objects.new("EP23_Nit", me); scn.collection.objects.link(NIT); me.materials.append(mat("EP23_Nit", (0.85, 0.85, 0.85), 0.3))
    for f in range(1, KRAJ + 1, 4):
        scn.frame_set(f); p = PAUK.location.copy(); NIT.location = p + Vector((0, 0, R)); NIT.scale = (1, 1, max(0.01, 1.9 - p.z - R))
        NIT.keyframe_insert("location", frame=f); NIT.keyframe_insert("scale", frame=f)
    for f, z in ((1, ZID_SJ.z), (s(2.6), ZID_SJ.z), (K_SLETIO, ZID_SJ.z + 1.6)):
        SJENA.location = Vector((ZID_SJ.x, ZID_SJ.y, z)); SJENA.keyframe_insert("location", frame=f)
    pozdrav([SNOGA, PNOGA], s(0.3)); K["pozdrav_sjena"] = s(0.3)
    pozdrav([PNOGA], s(6.6)); K["pozdrav_saka"] = s(6.6)
    # 100 uzvrati jednim malim mahom (A18), osmijeh (F03)
    k_m = s(8.0) + 2; AN.A18_mase(L100, k_m, trajanje=1.1, ruka="L", broj=1, mah=0.6); K["mah"] = k_m
    lik3_lice.izraz(r100, "zadovoljan", kadar=k_m + 10)
    INFO("sudari", AN.popravi_sudare(L100, predmeti=[]))
    INFO("kadrovi", K)

# ---------------- kamere 9:16 ----------------
def kamera(ime, lens, loc, cilj):
    cd = bpy.data.cameras.new(ime); cd.lens = lens; cd.clip_start = 0.01; cd.clip_end = 2000
    c = bpy.data.objects.new("CAM_EP23_" + ime, cd); scn.collection.objects.link(c)
    c.location = loc; c.rotation_euler = (Vector(cilj) - Vector(loc)).to_track_quat("-Z", "Y").to_euler(); return c
KAM = [kamera("1_Zid", 18, Vector((1.35, -1.3, 0.75)), Vector((1.3, 0.65, 1.3))),
       kamera("2_Lampa", 24, Vector((1.65, 0.1, 1.25)), Vector((0.8, 1.0, 1.15))),
       kamera("3_Saka", 40, Vector((NA_SACI.x + 0.55, NA_SACI.y - 0.25, NA_SACI.z + 0.08)), Vector((NA_SACI.x, NA_SACI.y, NA_SACI.z + 0.12)))]
for f, c in ((1, KAM[0]), (REZ2, KAM[1]), (REZ3, KAM[2])):
    m = scn.timeline_markers.new(c.name, frame=f); m.camera = c
scn.camera = KAM[0]; scn.render.resolution_x, scn.render.resolution_y = 1080, 1920; scn.render.resolution_percentage = pct
AN.spremi_blend("EP23_Dnevni_Pauk", [("9x16_%d" % i, c, (1080, 1920)) for i, c in enumerate(KAM, 1)], mapa=OUT)

im = scn.render.image_settings
if nacin in ("scena", "radnja"):
    if hasattr(im, "media_type"): im.media_type = "IMAGE"
    im.file_format = "PNG"
    sl = sorted({s(0.3) + 10, K["odmjeri"][1], s(3.2), K_SLETIO + 4, K["pogled_saka"] + 8, s(6.6) + 10, K["mah"] + 12, KRAJ})
    for f in sl:
        scn.frame_set(f); scn.camera = KAM[2] if f >= REZ3 else KAM[1] if f >= REZ2 else KAM[0]
        scn.render.filepath = REN + "ep23_radnja_%03d.png" % f; bpy.ops.render.render(write_still=True)
elif nacin == "film":
    if hasattr(im, "media_type"): im.media_type = "VIDEO"
    im.file_format = "FFMPEG"
    scn.render.ffmpeg.format = "MPEG4"; scn.render.ffmpeg.codec = "H264"; scn.render.ffmpeg.constant_rate_factor = "HIGH"
    scn.render.filepath = REN + "EP23_10s_H01_C01_9x16_INT_animatic.mp4"
    bpy.ops.render.render(animation=True)
