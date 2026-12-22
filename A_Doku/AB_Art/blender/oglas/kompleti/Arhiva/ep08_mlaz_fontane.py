# EP08 Mlaz fontane (Video-Sprint V-08). 104 odmjeri domet mlaza (A178) i sjedne na klupu tik izvan mokrog kruga
# (A05a), F03. 903 uz rub bazena gleda dolje u vodu. Mlaz pulsira: mali, mali, pa jaki - preleti 903 (suh) i zalije
# 104: F06, A13; 903 mrda ušima. Brza verzija: postojeća fontana ostaje, poseban mlaz (cijev po paraboli) i mokri
# krug su lokalno u skripti; klupa primaknuta. Osnovna scena SC_07 se ne prepisuje.
#   blender -b SC_07_Park.blend --python ep08_mlaz_fontane.py -- scena|radnja|film|spremi [pct] [radna_mapa]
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
INFO = lambda *a: print("EP08", *a)
T = lambda x, y: Vector((x, y, AN.tlo(x, y, iznad=0.6)))
def mat(ime, boja, hrap, alfa=1.0):
    m = bpy.data.materials.new(ime); m.use_nodes = True; m.diffuse_color = boja + (alfa,)
    pb = m.node_tree.nodes["Principled BSDF"]; pb.inputs["Base Color"].default_value = boja + (1.0,); pb.inputs["Roughness"].default_value = hrap
    if alfa < 1.0:
        pb.inputs["Alpha"].default_value = alfa
        try: m.surface_render_method = "BLENDED"
        except Exception: pass
    return m
def vidljiv(o, raspon):
    o.hide_render = o.hide_viewport = True; o.keyframe_insert("hide_render", frame=1); o.keyframe_insert("hide_viewport", frame=1)
    for a, b in raspon:
        for f, v in ((a, False), (b + 1, True)):
            o.hide_render = o.hide_viewport = v; o.keyframe_insert("hide_render", frame=f); o.keyframe_insert("hide_viewport", frame=f)

# ---------------- preslagivanje: klupa bliže fontani ----------------
KLUPA = O["I_KO_Klupa"]; KLUPA.location = Vector((0.0, 3.25, KLUPA.location.z))       # rz 180: gleda fontanu (-y)
R_MOKRO = 2.85
me = bpy.data.meshes.new("EP08_MokriKrug"); bm = bmesh.new()
g = bmesh.ops.create_circle(bm, cap_ends=True, segments=64, radius=R_MOKRO)
for v in g["verts"]: v.co.z = AN.tlo(v.co.x, v.co.y, iznad=0.6) + 0.005
bm.to_mesh(me); bm.free(); me.materials.append(mat("EP08_Mokro", (0.42, 0.40, 0.37), 0.25))
KRUG = bpy.data.objects.new("EP08_MokriKrug", me); scn.collection.objects.link(KRUG)

# ---------------- mlaz: cijev po paraboli od vrha fontane prema +y ----------------
IZVOR = Vector((0.0, 0.25, 1.05))
M_V = mat("EP08_Mlaz", (0.7, 0.85, 0.95), 0.05, alfa=0.75)
def mlaz(ime, domet, vis, z_kraj):
    me = bpy.data.meshes.new(ime); bm = bmesh.new(); n = 28
    pts = []
    for i in range(n + 1):
        t = i / n; y = IZVOR.y + domet * t; z = IZVOR.z + (z_kraj - IZVOR.z) * t + 4 * vis * t * (1 - t)
        pts.append(Vector((0, y, z)))
    for i in range(n):
        a, b = pts[i], pts[i + 1]; d = b - a; r = 0.035 * (1 - 0.4 * i / n)
        c = bmesh.ops.create_cone(bm, cap_ends=False, segments=8, radius1=r, radius2=r * 0.97, depth=d.length * 1.02)
        Rm = d.to_track_quat("Z", "Y").to_matrix()
        for v in c["verts"]: v.co = Rm @ v.co + (a + b) / 2
    bm.to_mesh(me); bm.free(); me.materials.append(M_V)
    o = bpy.data.objects.new(ime, me); scn.collection.objects.link(o); return o, pts[-1]
Z_TLO = AN.tlo(0, R_MOKRO, iznad=0.6)
MALI, _ = mlaz("EP08_Mlaz_Mali", R_MOKRO - 0.35, 0.55, Z_TLO)
KLUPA_SJ = Vector((0.0, 3.25, Z_TLO + 0.7))
VELIKI, KRAJ_V = mlaz("EP08_Mlaz_Veliki", KLUPA_SJ.y - IZVOR.y, 1.25, KLUPA_SJ.z)
P1, P2, P3 = (s(3.4), s(4.1)), (s(4.6), s(5.3)), (s(6.3), s(7.4))
vidljiv(MALI, [P1, P2]); vidljiv(VELIKI, [P3])
for o, (a, b) in ((MALI, P1), (MALI, P2), (VELIKI, P3)):                 # mlaz raste i pada (skala uzduž)
    for f, sc in ((a, 0.15), (a + 5, 1.0), (b - 4, 1.0), (b, 0.3)):
        o.scale = (1, sc, 1); o.keyframe_insert("scale", frame=f)
# kapljice na klupi i liku pri jakom pulsu
rnd = random.Random(8); M_K = mat("EP08_Kap", (0.7, 0.85, 0.95), 0.05, alfa=0.85)
for i in range(18):
    me = bpy.data.meshes.new("EP08_Kap_%d" % i); bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=1, radius=0.02 * rnd.uniform(0.6, 1.3))
    bm.to_mesh(me); bm.free(); me.materials.append(M_K); o = bpy.data.objects.new(me.name, me); scn.collection.objects.link(o)
    kut = rnd.uniform(0, 2 * math.pi); d = Vector((math.cos(kut), math.sin(kut) * 0.6, 0)); v = rnd.uniform(0.6, 1.2)
    k0 = P3[0] + 6
    for dt, rr, zz in ((0, 0.05, 0.25), (5, 0.3 * v, 0.55 * v), (10, 0.45 * v, 0.3), (14, 0.5 * v, -0.15)):
        o.location = KLUPA_SJ + d * rr + Vector((0, 0, zz)); o.keyframe_insert("location", frame=k0 + dt)
    vidljiv(o, [(k0, k0 + 14)])

# ---------------- likovi ----------------
LIK = {104: 127, 903: 107}
L = {u: lik3_uvezi.uvezi_lika(b, scena=scn)[0] for u, b in LIK.items()}
L104, L903 = L[104], L[903]
for k in L.values(): AN._mjere(k)
r104, r903 = AN.rig_od(L104), AN.rig_od(L903)
MJESTO = 1
AN._osvjezi()
PRED, KUT = AN.tocka_pred(L104, KLUPA, MJESTO)
L104.matrix_world = Matrix.Translation(PRED) @ Matrix.Rotation(KUT, 4, "Z")
L903.matrix_world = Matrix.Translation(T(0.35, 2.0)) @ Matrix.Rotation(math.radians(10), 4, "Z")   # uz rub bazena, gleda -y (u vodu)
K = {}

if nacin != "scena":
    AN.disi(L104, 1, 1.5, seed=104, treptanje=False); AN.disi(L903, 1, 9.9, seed=903, treptanje=False)
    ko = AN.odmjeri(L104, T(0.0, R_MOKRO), s(0.2), trajanje=0.75, ruka="R"); K["odmjeri"] = s(0.2)
    k = AN.korijen_na_sjedalo(L104, KLUPA, ko + 3, MJESTO)
    k = AN.sjeda(L104, KLUPA, MJESTO, k, trajanje=1.1); K["sjela"] = k
    scn.frame_set(k); AN.disi(L104, k, (KRAJ - k) / AN._fps(), seed=105, treptanje=False)
    lik3_lice.izraz(r104, "zadovoljan", kadar=k + 4)
    # 903 gleda dolje u bazen; na jaki puls pogleda gore za mlazom, pa uši
    voda = Vector((0.2, 1.2, 0.35))
    for f in (1, P3[0]):
        scn.frame_set(f); AN.gledaj(L903, voda, glava=0.7, kadar=f); r903.pose.bones["glava"].keyframe_insert("rotation_euler", frame=f)
    gore = Vector((0.0, 2.3, 2.3))
    for f in (P3[0] + 6, KRAJ):
        scn.frame_set(f); AN.gledaj(L903, gore, glava=0.8, kadar=f); r903.pose.bones["glava"].keyframe_insert("rotation_euler", frame=f)
    lik3_lice.pogled_u(r903, voda, kadar=1); lik3_lice.pogled_u(r903, gore, kadar=P3[0] + 6)
    lik3_lice.mrdni_usima(r903, P3[1] + 6); lik3_lice.izraz(r903, "veseo", kadar=P3[1] + 10); K["usi"] = P3[1] + 6
    # 104 pokisne: F06, A13
    k_m = P3[0] + 8
    lik3_lice.izraz(r104, "neutralan", kadar=k_m - 2); lik3_lice.izraz(r104, "iznenadjen", kadar=k_m + 4)
    AN.razocaranje(L104, k_m + AN._kadrovi(0.6), trajanje=1.4); K["A13"] = k_m + AN._kadrovi(0.6)
    K.update(puls1=P1[0], puls2=P2[0], jaki=P3[0])
    INFO("kadrovi", K)

def kamera(ime, lens, loc, cilj):
    cd = bpy.data.cameras.new(ime); cd.lens = lens; cd.clip_start = 0.02; cd.clip_end = 2000
    c = bpy.data.objects.new("CAM_EP08_" + ime, cd); scn.collection.objects.link(c)
    c.location = loc; c.rotation_euler = (Vector(cilj) - Vector(loc)).to_track_quat("-Z", "Y").to_euler(); return c
KAM = kamera("9x16_Fontana", 20, Vector((1.1, -2.7, 1.0)), Vector((0.0, 2.2, 1.35)))
scn.camera = KAM; scn.render.resolution_x, scn.render.resolution_y = 1080, 1920; scn.render.resolution_percentage = pct
AN.spremi_blend("EP08_Park_Fontana", [("9x16", KAM, (1080, 1920))], mapa=OUT)

im = scn.render.image_settings
if nacin == "film":
    if hasattr(im, "media_type"): im.media_type = "VIDEO"
    im.file_format = "FFMPEG"
    scn.render.ffmpeg.format = "MPEG4"; scn.render.ffmpeg.codec = "H264"; scn.render.ffmpeg.constant_rate_factor = "HIGH"
    scn.render.filepath = REN + "EP08_10s_H01_C01_9x16_INT_animatic.mp4"
    bpy.ops.render.render(animation=True)
