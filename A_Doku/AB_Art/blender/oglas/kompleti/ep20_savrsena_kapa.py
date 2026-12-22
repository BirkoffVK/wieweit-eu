# EP20 Savršena kapa (Video-Sprint V-20). Na stoliću dvije kape (velika i sićušna). 903 gleda veliku, 104 malu (A174).
# Rez na 085: velika kapa pokriva lice lika 903, mala na tjemenu lika 104. 903 zabaci glavu, oči provire ispod oboda.
# Pogledi se sretnu; 903 mrda ušima, 104 sporo trepne i F03.
# v2 (20. 12., V-00 5.8): bez reza - veliki baci veliku kapu na glavu (A200), ona stavi malu (A199); kapa velikog klizne natrag pa oči provire;
# scenarij pogleda, emocije jak, mirna kamera iz cijelog filma. Kape lokalno u skripti (isti kroj, dvije veličine),
# vlastite kape likova sakrivene.
# v3 (21. 12., Geminijev pregled): velika kapa 10 cm udesno (nije stršala preko lijevog ruba stolića), mali prije bacanja
# oduševljen umjesto fokus (obrve nisu ljute), mala kapa jače plava. Osnovna scena SC_05 se ne prepisuje.
#   blender -b SC_05_Living_Room.blend --python ep20_savrsena_kapa.py -- scena|radnja|film|spremi [pct] [radna_mapa]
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
INFO = lambda *a: print("EP20", *a)
T = lambda x, y: Vector((x, y, AN.tlo(x, y, iznad=0.6)))
for n in ("I_EK_Telefon", "I_EK_Tablet_Lezi", "I_UL_Salica", "I_UL_Salica.001"):
    if n in O: O[n].hide_render = O[n].hide_viewport = True
STOLIC = O["I_DB_Stolic"]
x0, x1, y0, y1, VRH = AN._ploca_stola(STOLIC)
SX, SY = (x0 + x1) / 2, (y0 + y1) / 2
# v2b (Kresimir 20. 12.): zdjela s voćem van - lokalna kopija stolića bez zdjele i voća (kit DB_Kit ostaje isti)
_src = STOLIC.instance_collection.objects["DB_Stolic"]; _me = _src.data.copy(); _me.name = "EP20_Stolic"
_bm = bmesh.new(); _bm.from_mesh(_me)
bmesh.ops.delete(_bm, geom=[f for f in _bm.faces if _me.materials[f.material_index].name.split(".")[0] in ("DB_Tegla", "DB_Jastuk1", "DB_Jastuk2", "DB_List2")], context="FACES")
_bm.to_mesh(_me); _bm.free()
STOLIC2 = bpy.data.objects.new("EP20_Stolic", _me); scn.collection.objects.link(STOLIC2)
STOLIC2.matrix_world = STOLIC.matrix_world @ Matrix.Translation(-STOLIC.instance_collection.instance_offset) @ _src.matrix_world
bpy.data.objects.remove(STOLIC, do_unlink=True)
bpy.context.view_layer.update(); VRH = max((STOLIC2.matrix_world @ Vector(c)).z for c in STOLIC2.bound_box)   # vrh ploče bez zdjele (prije: vrh zdjele)
INFO("vrh ploče", round(VRH, 3))

# ---------------- kape (isti kroj, dvije veličine) ----------------
def mat(ime, boja, hrap=0.7):
    m = bpy.data.materials.new(ime); m.use_nodes = True; m.diffuse_color = boja + (1.0,)
    pb = m.node_tree.nodes["Principled BSDF"]; pb.inputs["Base Color"].default_value = boja + (1.0,); pb.inputs["Roughness"].default_value = hrap
    return m
def kapa(ime, r, boja, suzenje=0.88, obod=1.45, supalj=False, stijenka=0.01):                                                  # kruna (r) + obod (1,45 r), ishodište na dnu
    me = bpy.data.meshes.new(ime); bm = bmesh.new()
    g = bmesh.ops.create_cone(bm, cap_ends=True, segments=32, radius1=r, radius2=r * suzenje, depth=r * 1.1)
    for v in g["verts"]: v.co.z += r * 0.55 + r * 0.06
    bmesh.ops.bevel(bm, geom=[e for e in bm.edges if e.verts[0].co.z > r * 1.1 and e.verts[1].co.z > r * 1.1], offset=r * 0.15, segments=3, affect="EDGES")
    for f in bm.faces: f.material_index = 0
    if supalj:                                                           # v2b (Kresimir 20. 12.): šuplja - lice se vidi unutra
        bmesh.ops.delete(bm, geom=[f for f in bm.faces if all(abs(v.co.z - r * 0.06) < 1e-5 for v in f.verts)], context="FACES_ONLY")
        t_ = stijenka
        g = bmesh.ops.create_cone(bm, cap_ends=True, segments=32, radius1=r - t_, radius2=r * suzenje - t_, depth=r * 1.1 - t_)
        for v in g["verts"]: v.co.z += (r * 1.1 - t_) / 2 + r * 0.06
        un = {f for v in g["verts"] for f in v.link_faces}
        dno = [f for f in un if all(abs(v.co.z - r * 0.06) < 1e-5 for v in f.verts)]
        bmesh.ops.delete(bm, geom=dno, context="FACES_ONLY"); un = [f for f in un if f.is_valid]
        bmesh.ops.reverse_faces(bm, faces=un)
        for f in un: f.material_index = 2
        n_ = 32; red = []
        for rr, zz in ((r * obod, 0.0), (r * obod, r * 0.06), (r - t_, r * 0.06), (r - t_, 0.0)):
            red.append([bm.verts.new((rr * math.cos(2 * math.pi * i / n_), rr * math.sin(2 * math.pi * i / n_), zz)) for i in range(n_)])
        for i in range(n_):
            j = (i + 1) % n_
            for k_ in range(4):
                a_, b_ = red[k_], red[(k_ + 1) % 4]
                bm.faces.new((a_[i], a_[j], b_[j], b_[i])).material_index = 0
        bm.normal_update()
    else:
        g = bmesh.ops.create_cone(bm, cap_ends=True, segments=32, radius1=r * obod, radius2=r * obod, depth=r * 0.06)
        for v in g["verts"]: v.co.z += r * 0.03
        for f in {f for v in g["verts"] for f in v.link_faces}: f.material_index = 0
    g = bmesh.ops.create_cone(bm, cap_ends=False, segments=32, radius1=r * 1.003, radius2=r * 0.98, depth=r * 0.18)
    for v in g["verts"]: v.co.z += r * 0.06 + r * 0.09 + 0.001
    for f in {f for v in g["verts"] for f in v.link_faces}: f.material_index = 1
    bm.to_mesh(me); bm.free(); me.materials.append(mat(ime + "_Mat", boja)); me.materials.append(mat(ime + "_Traka", (0.08, 0.08, 0.08))); me.materials.append(mat(ime + "_Unutra", tuple(c * 0.55 for c in boja), 0.9))
    o = bpy.data.objects.new(ime, me); scn.collection.objects.link(o); return o
RV = 0.24                                                               # v2: kruna šira od glave i ušiju lika 107 (uši na 0,218)
VELIKA = kapa("EP20_Kapa_Velika", RV, (0.75, 0.2, 0.15), suzenje=0.97, obod=1.25, supalj=True)   # gotovo ravna kruna - uši ostaju unutra
MALA = kapa("EP20_Kapa_Mala", 0.035, (0.02, 0.17, 0.78))                  # v3: jače plava

# ---------------- likovi ----------------
LIK = {903: 107, 104: 127}
L = {u: lik3_uvezi.uvezi_lika(b, scena=scn)[0] for u, b in LIK.items()}
for k in L.values(): AN._mjere(k)
R = {u: AN.rig_od(k) for u, k in L.items()}
skrivene = []
for b in LIK.values():
    INFO("objekti", b, [o.name for o in O if o and o.name.startswith("L3_%d" % b) and o.type == "MESH"])
    for o in [o for o in O if o and o.name.startswith("L3_%d" % b)]:
        if o.name.rsplit("_", 1)[-1] in ("kapa", "pletena", "sesir", "hat", "cap"):        # vlastita kapa (107: pletena)
            o.hide_render = o.hide_viewport = True; skrivene.append(o.name)
INFO("sakrivene kape likova", skrivene)
oci = lambda u: O["L3_%d_ANCHOR_eyes" % LIK[u]].matrix_world.translation.copy()

# v2: likovi uz stražnji rub stolića, licem prema kameri (-y); kape pred njima na ploči (blizu ruba, u dosegu)
P903 = T(SX - 0.16, y1 + 0.26); P104 = T(SX + 0.26, y1 + 0.2)
L[903].matrix_world = Matrix.Translation(P903); L[104].matrix_world = Matrix.Translation(P104)
P_VEL = Vector((SX - 0.08, y1 - 0.22, VRH + 0.001)); P_MAL = Vector((x1 - 0.02, y1 - 0.08, VRH + 0.001))   # mala ispred nje (obod malo preko ruba)
import emocije as EM
K = {}
# bijeli zid iza likova (EP17, 20. 12.: iza radnje nema praznine)
_zm = bpy.data.meshes.new("EP20_Zid"); _bm = bmesh.new(); bmesh.ops.create_cube(_bm, size=1.0)
for _v in _bm.verts: _v.co = Vector((_v.co.x * 8.0, _v.co.y * 0.1, _v.co.z * 5.0))
_bm.to_mesh(_zm); _bm.free(); ZID = bpy.data.objects.new("EP20_Zid", _zm); scn.collection.objects.link(ZID)
ZID.location = (SX, y1 + 1.1, 2.5 - 0.002); _zm.materials.append(mat("EP20_Zid", (0.9, 0.9, 0.9), 0.8))
def E(u, ime, od, do): EM.emocija(L[u], ime, "jak", od=od, do=max(od + 3, do), prijelaz=4, glava=False)
if nacin != "scena":
    for kp, p in ((VELIKA, P_VEL), (MALA, P_MAL)):
        kp.location = p; kp.keyframe_insert("location", frame=1); kp.keyframe_insert("rotation_euler", frame=1)
    AN.A01_disi(L[903], 1, 9.9, seed=903, treptanje=False); AN.A01_disi(L[104], 1, 9.9, seed=104, treptanje=False)
    for u in (903, 104): AN._ocisti(R[u], ("glava",), 0, KRAJ + 1)           # disanje ne vodi glavu
    # svatko sam stavi kapu (A199): veliki do nosa, mala jedva na tjeme
    k9, k9_na = AN.A200_baci_na_glavu(L[903], VELIKA, s(2.3), trajanje=1.8, spust=1.16 * RV, hvat=RV * 1.02); K["903_kapa"] = k9_na   # A200: kratke ruke - baci je
    k4, k4_na = AN.A199_stavi_na_glavu(L[104], MALA, s(2.75), trajanje=1.8); K["104_kapa"] = k4_na
    # kapa velikog klizne natrag kad zabaci glavu - oči provire
    kz0, kz1, kz2 = s(5.8), s(6.9), s(7.8); K["zabaci"] = kz0; K["oci_provire"] = kz1
    scn.frame_set(k9); bpy.context.view_layer.update()
    rig = R[903]; pbg = rig.pose.bones["glava"]; Mp = Matrix(VELIKA["A199_glava"]); Mh = rig.matrix_world @ pbg.matrix
    Ml = Mp.inverted() @ VELIKA.matrix_basis                             # kapa u prostoru glave
    up_l = (Mh.inverted().to_3x3() @ Vector((0, 0, 1))).normalized(); nz_l = (Mh.inverted().to_3x3() @ AN._naprijed_lika(L[903])).normalized()
    l_l = (Mh.inverted().to_3x3() @ AN._lijevo_lika(L[903])).normalized(); o_l = Ml.translation.copy()
    Ml2 = Matrix.Translation(up_l * 0.10 - nz_l * 0.04 + o_l) @ Matrix.Rotation(math.radians(-22), 4, l_l) @ Matrix.Translation(-o_l) @ Ml   # prednji rub gore
    for f_, M in ((s(6.2), Ml), (kz1, Ml2)):
        VELIKA.matrix_basis = Mp @ M; VELIKA.keyframe_insert("location", frame=f_); VELIKA.keyframe_insert("rotation_euler", frame=f_)
    for fc in AN._fcurves(VELIKA):
        for kp_ in fc.keyframe_points:
            if kp_.co.x >= s(6.2) - 0.5 and fc.data_path in ("location", "rotation_euler"): kp_.interpolation = "BEZIER"
    # pogledi (lik, cilj, od, do, udio) - A174 do 70°, između A199 (ona ima svoje kimanje)
    kam = lambda: Vector((SX - 0.3, y0 - 1.3, 1.1))                    # približno mjesto kamere (kamera se računa poslije pogleda)
    POG = [(903, lambda: P_VEL, 4, s(1.25), 0.9), (104, lambda: P_MAL, 10, s(1.45), 0.9),
           (903, lambda: oci(104), s(1.35), s(1.75), 0.7), (104, lambda: oci(903), s(1.55), s(2.0), 0.7),
           (903, kam, s(1.8), s(2.25), 0.5),                                  # namig u kameru
           (104, lambda: oci(903), k4 + 1, s(5.75), 0.75),                     # ona gleda njega pod kapom
           (903, lambda: oci(903) + Vector((0, -1.2, 1.6)), kz0, kz2, 1.0),    # zabaci glavu, stanka
           (903, lambda: oci(104), kz2 + 2, KRAJ, 0.75), (104, lambda: oci(903), s(5.8), KRAJ, 0.75)]
    INFO("A199", k9, k9_na, k4, k4_na)
    # lice 903 (veliki) - sve jak
    E(903, "znatizeljan", 1, s(1.3)); E(903, "odusevljen", s(1.35), s(1.75))
    k_n = s(1.95); lik3_lice.namigni(R[903], k_n, strana="L", trajanje=12, osmijeh=0.9); K["namig"] = k_n
    E(903, "odusevljen", s(2.3), k9_na); E(903, "iznenadjen", k9_na + 1, kz0); E(903, "odusevljen", kz1 - 4, KRAJ)
    lik3_lice.mrdni_usima(R[903], s(8.5)); K["usi"] = s(8.5)
    # lice 104 (cura) - promatrač, prati svaki njegov postupak
    E(104, "znatizeljan", 1, s(1.5)); E(104, "veseo", s(1.55), s(2.7)); E(104, "fokus", s(2.75), k4_na)
    E(104, "zadovoljan", k4_na + 1, k4 + 3); E(104, "iznenadjen", k4 + 4, s(5.3)); E(104, "veseo", s(5.35), kz0 + 4)
    E(104, "znatizeljan", kz0 + 5, kz1 - 2); E(104, "odusevljen", kz1 - 1, s(8.6))
    lik3_lice.trepni(R[104], s(8.75), trajanje=16); K["treptaj"] = s(8.75); E(104, "zadovoljan", s(8.75) + 8, KRAJ)
    K["pogledi"] = [(u, od, do) for u, _, od, do, _ in POG]

if nacin != "scena":
    for u, cilj, od, do, udio in POG:
        AN._ocisti(R[u], ("glava",), od - 1, do + 1)
        for f_ in list(range(od, do, 3)) + [do]:
            scn.frame_set(f_); c = cilj(); AN.A174_gledaj(L[u], c, glava=udio, najvise=70.0, kadar=f_)
            R[u].pose.bones["glava"].keyframe_insert("rotation_euler", frame=f_)
            if f_ % 6 == 0: lik3_lice.pogled_u(R[u], c, kadar=f_)
    INFO("glava trzaji prije", AN.zagladi_kost(L[903], "glava", 1, KRAJ, najvise=6.0), AN.zagladi_kost(L[104], "glava", 1, KRAJ, najvise=6.0))
    INFO("kadrovi", K)

# ---------------- kamera: mirna, iz cijelog filma (V-00 5.8 pravilo 14) ----------------
cd = bpy.data.cameras.new("9x16_Dvojac"); cd.clip_start = 0.02; cd.clip_end = 2000; cd.lens = 32.0
KB = bpy.data.objects.new("CAM_EP20_9x16_Dvojac", cd); scn.collection.objects.link(KB)
def _tocke(u, f0, f1, korak=6):
    pts = []
    for f_ in list(range(f0, f1, korak)) + [f1]:
        scn.frame_set(f_)
        for o in L[u].children_recursive:
            if o.type == "MESH" and o.visible_get(): pts += [o.matrix_world @ Vector(c) for c in o.bound_box]
        for kp in (VELIKA, MALA): pts += [kp.matrix_world @ Vector(c) for c in kp.bound_box]
    return pts
PTS = _tocke(903, 1, KRAJ) + _tocke(104, 1, KRAJ) + [Vector((x, y, VRH)) for x in (x0, x1) for y in (y0, y1)]
lo = Vector([min(p[i] for p in PTS) for i in range(3)]); hi = Vector([max(p[i] for p in PTS) for i in range(3)])
Tc = (lo + hi) / 2; d = Vector((0.18, 1.0, -0.2)).normalized()
r_ = d.cross(Vector((0, 0, 1))).normalized(); u_ = r_.cross(d); tv = 0.95 * 18.0 / cd.lens; th = tv * 1080 / 1920
for _ in range(3):
    dist = max(max(abs((p - Tc).dot(r_)) / th, abs((p - Tc).dot(u_)) / tv) - (p - Tc).dot(d) for p in PTS)
    C = Tc - d * dist
    xs = [(p - C).dot(r_) / (p - C).dot(d) for p in PTS]; ys = [(p - C).dot(u_) / (p - C).dot(d) for p in PTS]
    d = (d + r_ * (max(xs) + min(xs)) / 2 + u_ * (max(ys) + min(ys)) / 2).normalized(); r_ = d.cross(Vector((0, 0, 1))).normalized(); u_ = r_.cross(d)
    Tc = C + d * dist
dist = max(max(abs((p - Tc).dot(r_)) / th, abs((p - Tc).dot(u_)) / tv) - (p - Tc).dot(d) for p in PTS)
KB.location = Tc - d * dist; KB.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
INFO("kamera", tuple(round(x, 2) for x in KB.location), "udaljenost", round(dist, 2))
scn.camera = KB
scn.render.resolution_x, scn.render.resolution_y = 1080, 1920; scn.render.resolution_percentage = pct
import finalni; finalni.povezi()                                         # 21. 12.: finalni modeli (KATALOG_FINALNIH.md)
AN.spremi_blend("EP20_Dnevni_Kapa", [("9x16", KB, (1080, 1920))], mapa=OUT)

im = scn.render.image_settings
if nacin == "film":
    if hasattr(im, "media_type"): im.media_type = "VIDEO"
    im.file_format = "FFMPEG"
    scn.render.ffmpeg.format = "MPEG4"; scn.render.ffmpeg.codec = "H264"; scn.render.ffmpeg.constant_rate_factor = "HIGH"
    scn.render.filepath = REN + "EP20_10s_H01_C01_9x16_INT_animatic.mp4"
    bpy.ops.render.render(animation=True)
