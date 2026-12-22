# EP07 Tajming tostera (Video-Sprint V-07). 100 pred tosterom dvaput pogleda na sat i kimne „sad" - ništa. Namigne,
# okrene se prema 903 (za stolom); tost mu iza leđa iskoči u visokom luku i sleti na tanjur pred 903. 903 mrda
# ušima; 100 se okrene natrag, F06, A13. Kriška i tanjur lokalno u skripti. Osnovna scena SC_09 se ne prepisuje.
#   blender -b SC_09_Kitchen.blend --python ep07_tajming_tostera.py -- scena|radnja|film|spremi [pct] [radna_mapa]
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
INFO = lambda *a: print("EP07", *a)
T = lambda x, y: Vector((x, y, AN.tlo(x, y, iznad=0.6)))

# ---------------- rekviziti ----------------
def mat(ime, boja, hrap=0.6):
    m = bpy.data.materials.new(ime); m.use_nodes = True; m.diffuse_color = boja + (1.0,)
    pb = m.node_tree.nodes["Principled BSDF"]; pb.inputs["Base Color"].default_value = boja + (1.0,); pb.inputs["Roughness"].default_value = hrap
    return m
def objekt(ime, gradi, mats):
    me = bpy.data.meshes.new(ime); bm = bmesh.new(); gradi(bm); bm.to_mesh(me); bm.free()
    for m in mats: me.materials.append(m)
    o = bpy.data.objects.new(ime, me); scn.collection.objects.link(o); return o
def kriska(bm):                                                          # kriška: kvadar sa zaobljenim vrhom, kora + sredina
    g = bmesh.ops.create_cube(bm, size=1.0)
    for v in g["verts"]: v.co = Vector((v.co.x * 0.11, v.co.y * 0.016, v.co.z * 0.10))
    bmesh.ops.bevel(bm, geom=bm.edges[:], offset=0.012, segments=3, affect="EDGES")
    for f in bm.faces: f.material_index = 1 if abs(f.normal.y) > 0.8 else 0
TOST = objekt("EP07_Tost", kriska, [mat("EP07_Kora", (0.55, 0.3, 0.1), 0.8), mat("EP07_Tost", (0.85, 0.62, 0.3), 0.9)])
STOL = O["I_KH_Stol"]; STOLICA = O["I_KH_Stolica.001"]
TANJUR_P = Vector((-0.12, -0.33, 0.651))
def tanjur(bm):
    g = bmesh.ops.create_cone(bm, cap_ends=True, segments=28, radius1=0.075, radius2=0.095, depth=0.014)
    for v in g["verts"]: v.co.z += 0.007
TANJUR = objekt("EP07_Tanjur", tanjur, [mat("EP07_Porculan", (0.95, 0.95, 0.93), 0.25)]); TANJUR.location = TANJUR_P

# 20. 12. (Kresimir): toster na velikom stolu za kojim sjedi 903 - na suprotnoj strani stola od stolice
def bbox_inst(o):
    ic = o.instance_collection; m0 = o.matrix_world @ Matrix.Translation(-ic.instance_offset)
    return [m0 @ x.matrix_world @ Vector(c) for x in ic.all_objects if x.type == 'MESH' for c in x.bound_box]
bb = bbox_inst(STOL)
s_lo = Vector((min(p.x for p in bb), min(p.y for p in bb))); s_hi = Vector((max(p.x for p in bb), max(p.y for p in bb)))
S_C = (s_lo + s_hi) / 2; PLOCA_Z = TANJUR_P.z
van = (S_C - STOLICA.matrix_world.translation.to_2d()); van.normalize()   # od stolice prema sredini stola i dalje
pol = (s_hi - s_lo) / 2
bok = Vector((-van.y, van.x))                                          # bok stola (okomito na smjer 903 - stol)
ext_b = max((p.to_2d() - S_C).dot(bok) for p in bb)
t_xy = S_C + bok * max(0.0, ext_b - 0.2)                                # toster na bočnom kraju stola (20. 12.)
TOSTER = Vector((t_xy.x, t_xy.y, PLOCA_Z))                             # dno tostera (svijet)
TOSTER_VRH = TOSTER.z + 0.183 * MJ
def toster(bm):
    for c, d, mi in (((0, 0, 0.09), (0.28, 0.17, 0.18), 0), ((0, 0, 0.181), (0.2, 0.08, 0.004), 1)):
        g = bmesh.ops.create_cube(bm, size=1.0)
        for v in g["verts"]: v.co = Vector(((c[0] + v.co.x * d[0]) * MJ, (c[1] + v.co.y * d[1]) * MJ, (c[2] + v.co.z * d[2]) * MJ))
        for f in {f for v in g["verts"] for f in v.link_faces}: f.material_index = mi
TOSTER_OBJ = objekt("EP07_Toster", toster, [mat("EP07_Toster_Boja", (0.93, 0.89, 0.82), 0.35), mat("EP07_Toster_Crna", (0.04, 0.04, 0.04), 0.5)])
TOSTER_OBJ.location = TOSTER

# ---------------- likovi ----------------
LIK = {100: 100, 903: 107}
L = {u: lik3_uvezi.uvezi_lika(b, scena=scn)[0] for u, b in LIK.items()}
L100, L903 = L[100], L[903]
for k in L.values(): AN._mjere(k)
r100, r903 = AN.rig_od(L100), AN.rig_od(L903)
oci = lambda b: O["L3_%d_ANCHOR_eyes" % LIK[b]].matrix_world.translation.copy()
P100 = TOSTER.to_2d() + bok * 0.55                                    # 100 stoji sa strane stola pred tosterom, lice prema kameri
smjer = TOSTER.to_2d() - P100                                            # lik bez zakreta gleda -y
L100.matrix_world = Matrix.Translation(T(P100.x, P100.y)) @ Matrix.Rotation(math.atan2(smjer.y, smjer.x) + math.pi / 2, 4, "Z")
AN.A04_sjedni(L903, STOLICA, 1, noge="na_rubu"); AN._ruke_uz_tijelo(L903, naprijed=0.45)
K = {}

if nacin != "scena":
    AN.A01_disi(L903, 1, (s(6.0) - 8) / AN._fps(), seed=903, treptanje=False)   # disanje ne smije prekidati praćenje leta
    AN.A01_disi(L100, 1, 0.3, seed=100, treptanje=False)
    # dva kruga „sat pa kim" (drugi brži), stanka poslije svakog
    k = AN.A03_ceka(L100, s(0.3), trajanje=1.2); k = AN.A57_kimni(L100, k + 2, trajanje=0.4); K["kim1"] = k
    k = AN.A03_ceka(L100, k + AN._kadrovi(0.45), trajanje=1.0); k = AN.A57_kimni(L100, k + 2, trajanje=0.35); K["kim2"] = k
    k_n = k + AN._kadrovi(0.4); lik3_lice.namigni(r100, k_n, strana="L", trajanje=12, osmijeh=0.7); K["namig"] = k_n
    k = AN.A20_okreni_se(L100, oci(903) * 1.0, k_n + 6, trajanje=0.6); K["okrenut"] = k
    scn.frame_set(k); AN.A01_disi(L100, k, (KRAJ - k) / AN._fps(), seed=101, treptanje=False)
    # tost: skriven u tosteru, iskoči, luk preko kuhinje, sleti na tanjur s malim odskokom, vrti se
    P0 = Vector((TOSTER.x, TOSTER.y, TOSTER_VRH - 0.03)); P1 = TANJUR_P + Vector((0, 0, 0.014 + 0.016 + 0.002))
    K_SKOK = s(6.0); K_PAD = K_SKOK + AN._kadrovi(1.2); VIS = 1.75
    TOST.location = P0; TOST.rotation_euler = (0, 0, 0)
    for f in (1, K_SKOK): TOST.keyframe_insert("location", frame=f); TOST.keyframe_insert("rotation_euler", frame=f)
    n = K_PAD - K_SKOK
    for i in range(1, n + 1):
        t = i / n; p = P0.lerp(P1, t); p.z += 4 * (VIS - max(P0.z, P1.z) * 0.5) * t * (1 - t) * 0.9
        TOST.location = p; TOST.rotation_euler = (math.radians(-720 * t - 90 * t), math.radians(25 * t), 0)
        TOST.keyframe_insert("location", frame=K_SKOK + i); TOST.keyframe_insert("rotation_euler", frame=K_SKOK + i)
    for dt, dz in ((3, 0.03), (6, 0.0), (8, 0.008), (10, 0.0)):
        TOST.location = P1 + Vector((0, 0, dz)); TOST.rotation_euler = (math.radians(-810 if dz == 0 else -800), 0, 0)
        TOST.keyframe_insert("location", frame=K_PAD + dt); TOST.keyframe_insert("rotation_euler", frame=K_PAD + dt)
    TOST.rotation_euler = (math.radians(-810), 0, 0); TOST.keyframe_insert("rotation_euler", frame=KRAJ)
    K["skok"], K["pad"] = K_SKOK, K_PAD
    # 903 prati let pogledom (A174), uši
    for f in range(K_SKOK - 6, K_PAD + 13, 2):                          # 903 pogledom (glava i oči) prati kriški od tostera do tanjura
        scn.frame_set(f); c = TOST.matrix_world.translation.copy(); AN.A174_gledaj(L903, c, glava=0.85, najvise=60.0, kadar=f)
        r903.pose.bones["glava"].keyframe_insert("rotation_euler", frame=f); lik3_lice.pogled_u(r903, c, kadar=f)
    lik3_lice.izraz(r903, "veseo", kadar=K_PAD + 6); lik3_lice.mrdni_usima(r903, K_PAD + 10); K["usi"] = K_PAD + 10
    scn.frame_set(K_PAD + 14); AN.A01_disi(L903, K_PAD + 14, (KRAJ - K_PAD - 14) / AN._fps(), seed=904, treptanje=False)
    # 100 se okrene natrag prema tosteru, F06, A13
    k = AN.A20_okreni_se(L100, P0 + Vector((0, 0.2, 0)), K_PAD + 4, trajanje=0.6); K["natrag"] = k
    lik3_lice.izraz(r100, "neutralan", kadar=k - 2); lik3_lice.izraz(r100, "iznenadjen", kadar=k + 4)
    AN.A13_razocaranje(L100, k + AN._kadrovi(0.4), trajanje=min(1.4, (KRAJ - k - AN._kadrovi(0.4)) / AN._fps())); K["A13"] = k + AN._kadrovi(0.4)
    INFO("kadrovi", K)

def kamera(ime, lens, loc, cilj):
    cd = bpy.data.cameras.new(ime); cd.lens = lens; cd.clip_start = 0.02; cd.clip_end = 2000
    c = bpy.data.objects.new("CAM_EP07_" + ime, cd); scn.collection.objects.link(c)
    c.location = loc; c.rotation_euler = (Vector(cilj) - Vector(loc)).to_track_quat("-Z", "Y").to_euler(); return c
# sa strane, ukoso sprijeda na 903: vide se lice malog, toster, 100 i cijeli let kriške
sred = (TANJUR_P.to_2d() + TOSTER.to_2d()) / 2
smj = (van + bok); smj.normalize()
KAM = kamera("9x16_Kuhinja", 24, Vector((sred.x + smj.x * 3.4, sred.y + smj.y * 3.4, 1.4)), Vector((sred.x, sred.y, 0.95)))
scn.camera = KAM; scn.render.resolution_x, scn.render.resolution_y = 1080, 1920; scn.render.resolution_percentage = pct
AN.spremi_blend("EP07_Kuhinja_Toster", [("9x16", KAM, (1080, 1920))], mapa=OUT)

im = scn.render.image_settings
if nacin == "film":
    if hasattr(im, "media_type"): im.media_type = "VIDEO"
    im.file_format = "FFMPEG"
    scn.render.ffmpeg.format = "MPEG4"; scn.render.ffmpeg.codec = "H264"; scn.render.ffmpeg.constant_rate_factor = "HIGH"
    scn.render.filepath = REN + "EP07_10s_H01_C01_9x16_INT_animatic.mp4"
    bpy.ops.render.render(animation=True)
