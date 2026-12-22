# EP20 Savršena kapa (Video-Sprint V-20). Na stoliću dvije kape (velika i sićušna). 903 gleda veliku, 104 malu (A174).
# Rez na 085: velika kapa pokriva lice lika 903, mala na tjemenu lika 104. 903 zabaci glavu, oči provire ispod oboda.
# Pogledi se sretnu; 903 mrda ušima, 104 sporo trepne i F03. Kape lokalno u skripti (isti kroj, dvije veličine),
# vlastite kape likova sakrivene. Osnovna scena SC_05 se ne prepisuje.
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

# ---------------- kape (isti kroj, dvije veličine) ----------------
def mat(ime, boja, hrap=0.7):
    m = bpy.data.materials.new(ime); m.use_nodes = True; m.diffuse_color = boja + (1.0,)
    pb = m.node_tree.nodes["Principled BSDF"]; pb.inputs["Base Color"].default_value = boja + (1.0,); pb.inputs["Roughness"].default_value = hrap
    return m
def kapa(ime, r, boja):                                                  # kruna (r) + obod (1,45 r), ishodište na dnu
    me = bpy.data.meshes.new(ime); bm = bmesh.new()
    g = bmesh.ops.create_cone(bm, cap_ends=True, segments=32, radius1=r, radius2=r * 0.88, depth=r * 1.1)
    for v in g["verts"]: v.co.z += r * 0.55 + r * 0.06
    bmesh.ops.bevel(bm, geom=[e for e in bm.edges if e.verts[0].co.z > r * 1.1 and e.verts[1].co.z > r * 1.1], offset=r * 0.15, segments=3, affect="EDGES")
    for f in bm.faces: f.material_index = 0
    g = bmesh.ops.create_cone(bm, cap_ends=True, segments=32, radius1=r * 1.45, radius2=r * 1.45, depth=r * 0.06)
    for v in g["verts"]: v.co.z += r * 0.03
    for f in {f for v in g["verts"] for f in v.link_faces}: f.material_index = 0
    g = bmesh.ops.create_cone(bm, cap_ends=False, segments=32, radius1=r * 1.003, radius2=r * 0.98, depth=r * 0.18)
    for v in g["verts"]: v.co.z += r * 0.06 + r * 0.09 + 0.001
    for f in {f for v in g["verts"] for f in v.link_faces}: f.material_index = 1
    bm.to_mesh(me); bm.free(); me.materials.append(mat(ime + "_Mat", boja)); me.materials.append(mat(ime + "_Traka", (0.08, 0.08, 0.08)))
    o = bpy.data.objects.new(ime, me); scn.collection.objects.link(o); return o
VELIKA = kapa("EP20_Kapa_Velika", 0.17, (0.75, 0.2, 0.15))
MALA = kapa("EP20_Kapa_Mala", 0.035, (0.15, 0.35, 0.7))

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
L[903].matrix_world = Matrix.Translation(T(SX - 0.22, y1 + 0.32)) @ Matrix.Rotation(0.0, 4, "Z")      # gledaju -y (kamera)
L[104].matrix_world = Matrix.Translation(T(SX + 0.28, y1 + 0.38)) @ Matrix.Rotation(0.0, 4, "Z")
P_VEL = Vector((SX - 0.14, SY, VRH + 0.001)); P_MAL = Vector((SX + 0.2, SY, VRH + 0.001))
REZ = s(3.5)

def na_glavu(kapa_o, u, k_od, dz=0.0, nagib=0.0):
    """kapa od kadra k_od vezana na kost glave (Child Of), prije toga leži na stoliću."""
    rig = R[u]; scn.frame_set(k_od); bpy.context.view_layer.update()
    gl = rig.pose.bones["glava"]; vrh = rig.matrix_world @ gl.tail
    c = kapa_o.constraints.new("CHILD_OF"); c.target = rig; c.subtarget = "glava"
    c.influence = 0.0; c.keyframe_insert("influence", frame=k_od - 1); c.influence = 1.0; c.keyframe_insert("influence", frame=k_od)
    inv = (rig.matrix_world @ gl.matrix).inverted()
    c.inverse_matrix = inv
    return vrh

K = {}
if nacin != "scena":
    for kp, p in ((VELIKA, P_VEL), (MALA, P_MAL)):
        kp.location = p; kp.keyframe_insert("location", frame=1)
    AN.A01_disi(L[903], 1, 9.9, seed=903, treptanje=False); AN.A01_disi(L[104], 1, 9.9, seed=104, treptanje=False)
    # pogledi: kamera, pa svaki svoju kapu (A174)
    kam_t = Vector((SX, y0 - 1.4, 0.9))
    for u, cilj, kg in ((903, P_VEL, s(1.6)), (104, P_MAL, s(2.0))):
        for f, c in ((1, kam_t), (kg - 6, kam_t), (kg + 4, cilj), (REZ - 1, cilj)):
            scn.frame_set(f); AN.A174_gledaj(L[u], c, glava=0.85, kadar=f); R[u].pose.bones["glava"].keyframe_insert("rotation_euler", frame=f)
        lik3_lice.pogled_u(R[u], cilj, kadar=kg + 2); lik3_lice.izraz(R[u], "zadovoljan", kadar=kg + 14); K["pogled_%d" % u] = kg
    # rez: kape na glavama (glava ravno prema kameri)
    for u in (903, 104):
        scn.frame_set(REZ); AN.A174_gledaj(L[u], kam_t, glava=0.6, kadar=REZ); R[u].pose.bones["glava"].keyframe_insert("rotation_euler", frame=REZ)
        lik3_lice.pogled_u(R[u], kam_t, kadar=REZ); lik3_lice.izraz(R[u], "neutralan", kadar=REZ)
    for kp, u, sp in ((VELIKA, 903, 0.30), (MALA, 104, 0.0)):
        scn.frame_set(REZ); bpy.context.view_layer.update()
        rig = R[u]; gl = rig.pose.bones["glava"]; vrh = rig.matrix_world @ gl.tail
        kp.location = vrh - Vector((0, 0, sp * (kp.dimensions.z if u == 903 else 0) + (0.02 if u == 104 else 0.0)))
        if u == 903: kp.location.z = vrh.z - 0.17 * 1.15                # kruna se spusti preko lica do nosa
        kp.keyframe_insert("location", frame=REZ)
        kp.location = (P_VEL if u == 903 else P_MAL); kp.keyframe_insert("location", frame=REZ - 1)
        for fc in AN._fcurves(kp):
            for t in fc.keyframe_points: t.interpolation = "CONSTANT"
        scn.frame_set(REZ); bpy.context.view_layer.update()
        c = kp.constraints.new("CHILD_OF"); c.target = rig; c.subtarget = "glava"
        c.inverse_matrix = (rig.matrix_world @ gl.matrix).inverted()
        c.influence = 0.0; c.keyframe_insert("influence", frame=REZ - 1); c.influence = 1.0; c.keyframe_insert("influence", frame=REZ)
    # 903 zabaci glavu polako, stanka kad provire oči
    gore = oci(903) + Vector((0, -1.5, 1.6))
    k_z0, k_z1 = s(5.6), s(7.0)
    for f, c in ((k_z0, kam_t), (k_z1, gore), (s(7.8), gore), (s(8.3), oci(104))):
        scn.frame_set(f); AN.A174_gledaj(L[903], c, glava=1.0, kadar=f); R[903].pose.bones["glava"].keyframe_insert("rotation_euler", frame=f)
    lik3_lice.pogled_u(R[903], Vector((oci(903).x, oci(903).y - 2, oci(903).z)), kadar=k_z1)
    lik3_lice.izraz(R[903], "veseo", kadar=k_z1 + 4); K["oci_provire"] = k_z1
    # pogledi se sretnu, uši, spori treptaj, F03
    k_s = s(8.3)
    for u, dr in ((903, 104), (104, 903)):
        scn.frame_set(KRAJ); AN.A174_gledaj(L[u], oci(dr), glava=0.7, kadar=KRAJ); R[u].pose.bones["glava"].keyframe_insert("rotation_euler", frame=KRAJ)
        lik3_lice.pogled_u(R[u], oci(dr), kadar=k_s)
    scn.frame_set(k_s); AN.A174_gledaj(L[104], oci(903), glava=0.7, kadar=k_s); R[104].pose.bones["glava"].keyframe_insert("rotation_euler", frame=k_s)
    lik3_lice.mrdni_usima(R[903], k_s + 6); K["usi"] = k_s + 6
    lik3_lice.trepni(R[104], k_s + 10, trajanje=16); lik3_lice.izraz(R[104], "zadovoljan", kadar=k_s + 24); K["treptaj"] = k_s + 10
    INFO("kadrovi", K)

# ---------------- kamere (prijedlog V-20 kamera) ----------------
def kamera(ime, lens, loc, cilj):
    cd = bpy.data.cameras.new(ime); cd.lens = lens; cd.clip_start = 0.02; cd.clip_end = 2000
    c = bpy.data.objects.new("CAM_EP20_" + ime, cd); scn.collection.objects.link(c)
    c.location = loc; c.rotation_euler = (Vector(cilj) - Vector(loc)).to_track_quat("-Z", "Y").to_euler(); return c
scn.frame_set(1)
sred = (oci(903) + oci(104)) / 2
KA = kamera("9x16_A_Stolic", 32, Vector((SX, y1 + 0.35 - 1.4, VRH + 0.25)), (Vector((SX, SY, VRH)) + oci(903)) / 2)
KB = kamera("9x16_B_Dvojac", 40, Vector((SX - 0.35, y1 + 0.35 - 1.8, 1.0)), sred)
oko = oci(903)
for f, lens, c in ((s(5.5), 40, sred), (s(6.9), 60, oko), (s(7.7), 60, oko), (s(8.4), 40, sred)):
    KB.data.lens = lens; KB.data.keyframe_insert("lens", frame=f)
    KB.rotation_euler = (c - KB.location).to_track_quat("-Z", "Y").to_euler(); KB.keyframe_insert("rotation_euler", frame=f)
for f, c in ((1, KA), (REZ, KB)):
    m = scn.timeline_markers.new(c.name, frame=f); m.camera = c
scn.camera = KA; scn.render.resolution_x, scn.render.resolution_y = 1080, 1920; scn.render.resolution_percentage = pct
AN.spremi_blend("EP20_Dnevni_Kapa", [("9x16_A", KA, (1080, 1920)), ("9x16_B", KB, (1080, 1920))], mapa=OUT)

im = scn.render.image_settings
if nacin == "film":
    if hasattr(im, "media_type"): im.media_type = "VIDEO"
    im.file_format = "FFMPEG"
    scn.render.ffmpeg.format = "MPEG4"; scn.render.ffmpeg.codec = "H264"; scn.render.ffmpeg.constant_rate_factor = "HIGH"
    scn.render.filepath = REN + "EP20_10s_H01_C01_9x16_INT_animatic.mp4"
    bpy.ops.render.render(animation=True)
