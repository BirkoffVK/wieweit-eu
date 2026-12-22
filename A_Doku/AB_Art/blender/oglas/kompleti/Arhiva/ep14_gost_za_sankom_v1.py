# EP14 Gost za šankom (Video-Sprint V-14). Na šanku muffin; iza ruba viri vrh kape gosta (903). Rez: oči gosta.
# Rez: gost je visoko iznad bariste (104). Bočni kadar otkriva postolje. Gost mrda ušima, barista se smiješi.
# Šank je u ovoj epizodi viši (lik 107 je viši od starog 903); osnovna scena SC_06 se ne prepisuje.
#   blender -b SC_06_Cafe_Interior.blend --python ep14_gost_za_sankom.py -- scena|radnja|film|spremi [pct] [radna_mapa]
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
INFO = lambda *a: print("EP14", *a)

# ---------------- šank viši ----------------
SANK = O["I_KU_Sank"]; Z_STARO = 0.75; DIG = 1.3
SANK.scale.z *= DIG; PLOCA = Z_STARO * DIG                                # 0,975
for n in ("I_KU_Aparat", "I_IN_Lisnata"):
    if n in O: O[n].location.z += PLOCA - Z_STARO
INFO("ploča šanka", round(PLOCA, 3))

def mat(ime, boja, hrap=0.6):
    m = bpy.data.materials.new(ime); m.use_nodes = True; m.diffuse_color = boja + (1.0,)
    pb = m.node_tree.nodes["Principled BSDF"]; pb.inputs["Base Color"].default_value = boja + (1.0,); pb.inputs["Roughness"].default_value = hrap
    return m
def tijelo(ime, gradi, m, loc):
    me = bpy.data.meshes.new(ime); bm = bmesh.new(); gradi(bm); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(ime, me); me.materials.append(m); o.location = loc; scn.collection.objects.link(o); return o
def valjak(r1, r2, h, z0=0.0, seg=24):
    def g(bm):
        v = bmesh.ops.create_cone(bm, cap_ends=True, segments=seg, radius1=r1, radius2=r2, depth=h)["verts"]
        for x in v: x.co.z += z0 + h / 2
    return g
def kutija(dx, dy, dz):
    def g(bm):
        v = bmesh.ops.create_cube(bm, size=1.0)["verts"]
        for x in v: x.co = Vector((x.co.x * dx, x.co.y * dy, x.co.z * dz + dz / 2))
        bmesh.ops.bevel(bm, geom=bm.edges[:], offset=0.008, segments=2, affect="EDGES")
    return g

# ---------------- muffin na tanjuriću ----------------
Y0 = 0.1
MUF = Vector((2.42, Y0, PLOCA + 0.001))
tijelo("EP14_Tanjuric", valjak(0.06, 0.075, 0.012), mat("EP14_Porculan", (0.95, 0.95, 0.93), 0.3), MUF)
tijelo("EP14_Muffin_Kosarica", valjak(0.032, 0.04, 0.045, 0.012), mat("EP14_Kosarica", (0.85, 0.35, 0.4)), MUF)
def kapica(bm):
    v = bmesh.ops.create_uvsphere(bm, u_segments=16, v_segments=10, radius=0.05)["verts"]
    for x in v: x.co = Vector((x.co.x, x.co.y, max(-0.005, x.co.z) * 0.8 + 0.057))
tijelo("EP14_Muffin_Kapica", kapica, mat("EP14_Tijesto", (0.45, 0.26, 0.12), 0.8), MUF)
CILJ_MUF = MUF + Vector((0, 0, 0.06))

# ---------------- likovi ----------------
LIK = {903: 107, 104: 127}
L = {u: lik3_uvezi.uvezi_lika(b, scena=scn)[0] for u, b in LIK.items()}
L903, L104 = L[903], L[104]
for k in L.values(): AN._mjere(k)
GOST = Vector((2.0, Y0, 0.0)); BAR = Vector((3.03, Y0 - 0.05, 0.0))
L104.matrix_world = Matrix.Translation(BAR) @ Matrix.Rotation(math.radians(-90), 4, "Z")    # gleda -x
oci = lambda b: O["L3_%d_ANCHOR_eyes" % LIK[b]].matrix_world.translation.copy()
L903.matrix_world = Matrix.Translation(GOST) @ Matrix.Rotation(math.radians(90), 4, "Z")    # gleda +x
bpy.context.view_layer.update(); OCI903 = oci(903).z; OCI104 = oci(104).z
H1 = PLOCA + 0.03 - OCI903                                               # oči tik iznad ruba
H2 = OCI104 + 0.32 - OCI903                                              # glava gosta jasno iznad bariste
INFO("oči 903 %.3f, oči 104 %.3f, postolje 1 %.3f, postolje 2 %.3f" % (OCI903, OCI104, H1, H2))
M_P = mat("EP14_Postolje", (0.55, 0.36, 0.22), 0.7)
P1 = tijelo("EP14_Postolje_1", kutija(0.4, 0.4, H1), M_P, GOST.copy())
P2 = tijelo("EP14_Postolje_2", kutija(0.42, 0.42, H2), M_P, GOST.copy())
REZ1, REZ2, REZ3, REZ4 = s(2.6), s(3.5), s(5.5), s(8.0)                  # oči, visoko, bočni, završni
def vidljiv(o, od, do):
    for f, v in ((1, False), (od, True), (do + 1, False)):
        o.hide_render = o.hide_viewport = not v; o.keyframe_insert("hide_render", frame=f); o.keyframe_insert("hide_viewport", frame=f)
vidljiv(P1, REZ1, REZ2 - 1); vidljiv(P2, REZ2, KRAJ)

# ---------------- kamere 9:16 ----------------
def kamera(ime, lens, loc, cilj):
    cd = bpy.data.cameras.new(ime); cd.lens = lens; cd.clip_start = 0.02; cd.clip_end = 2000
    c = bpy.data.objects.new("CAM_EP14_" + ime, cd); scn.collection.objects.link(c)
    c.location = loc; c.rotation_euler = (Vector(cilj) - Vector(loc)).to_track_quat("-Z", "Y").to_euler(); return c
KAM_S = kamera("1_Sank", 32, Vector((2.62, Y0 + 1.1, PLOCA + 0.2)), Vector((2.2, Y0 - 0.1, PLOCA + 0.15)))
KAM_B = kamera("2_Bocno", 20, Vector((0.55, Y0 - 1.75, 1.05)), Vector((2.2, Y0, 0.95)))
KAM_L = kamera("3_Lica", 20, Vector((2.5, Y0 + 1.35, 1.5)), Vector((2.5, Y0, 1.35)))
for f, c in ((1, KAM_S), (REZ3, KAM_B), (REZ4, KAM_L)):
    m = scn.timeline_markers.new(c.name, frame=f); m.camera = c
scn.camera = KAM_S; scn.render.resolution_x, scn.render.resolution_y = 1080, 1920; scn.render.resolution_percentage = pct
K = {}

def glava(korijen, tocka, f, udio=0.7):
    rig = AN.rig_od(korijen); scn.frame_set(f); AN.gledaj(korijen, tocka, glava=udio, kadar=f)
    rig.pose.bones["glava"].keyframe_insert("rotation_euler", frame=f)

if nacin != "scena":
    r903, r104 = AN.rig_od(L903), AN.rig_od(L104)
    AN.disi(L903, 1, 9.9, seed=903, treptanje=False); AN.disi(L104, 1, 9.9, seed=104, treptanje=False)
    # gost: postolje rezom (korijen gore), pogled stalno na muffinu
    for f, z in ((1, 0.0), (REZ1 - 1, 0.0), (REZ1, H1), (REZ2 - 1, H1), (REZ2, H2)):
        L903.location.z = z; L903.keyframe_insert("location", frame=f)
    act = L903.animation_data.action
    for fc in getattr(act, "fcurves", []):
        if fc.data_path == "location":
            for kp in fc.keyframe_points: kp.interpolation = "CONSTANT"
    for f in (1, REZ1 - 1, REZ1, REZ2 - 1, REZ2, s(8.2)):
        glava(L903, CILJ_MUF, f, 0.6); lik3_lice.pogled_u(r903, CILJ_MUF, kadar=f)
    glava(L903, CILJ_MUF, s(8.7), 0.9); glava(L903, CILJ_MUF, KRAJ, 0.9)    # malo se nagne prema muffinu
    k_u = s(8.5); lik3_lice.mrdni_usima(r903, k_u); K["903_usi"] = k_u
    # barista: dolje (kapa), ravno (oči), gore; bočno: od dna postolja do vrha; kraj: gore, spori treptaj, osmijeh
    scn.frame_set(1); kapa = oci(903) + Vector((0, 0, 0.12))
    glava(L104, CILJ_MUF, 1); glava(L104, CILJ_MUF, s(1.5)); glava(L104, kapa, s(2.0)); glava(L104, kapa, REZ1 - 1)
    scn.frame_set(REZ1); o1 = oci(903); glava(L104, o1, REZ1); glava(L104, o1, REZ2 - 1)
    scn.frame_set(REZ2); o2 = oci(903); glava(L104, o2, REZ2 + 3); glava(L104, o2, REZ3 - 1)
    glava(L104, GOST + Vector((0, 0, 0.05)), REZ3 + 4); glava(L104, o2, s(7.6)); glava(L104, o2, KRAJ)
    for f, t in ((1, CILJ_MUF), (s(2.0), kapa), (REZ1, o1), (REZ2 + 3, o2), (REZ3 + 4, GOST), (s(7.6), o2)):
        lik3_lice.pogled_u(r104, t, kadar=f)
    k_t = s(8.4); lik3_lice.izraz(r104, "neutralan", kadar=k_t - 2); lik3_lice.trepni(r104, k_t, trajanje=16)
    lik3_lice.izraz(r104, "zadovoljan", kadar=k_t + 18)
    INFO("glave razmak (kraj) cm", round((oci(903) - oci(104)).length * 100, 1))
    INFO("kadrovi", dict(rez_oci=REZ1, rez_visoko=REZ2, bocno=REZ3, lica=REZ4, **K))

AN.spremi_blend("EP14_Kafic_Gost", [("9x16_sank", KAM_S, (1080, 1920)), ("9x16_bocno", KAM_B, (1080, 1920)), ("9x16_lica", KAM_L, (1080, 1920))], mapa=OUT)

im = scn.render.image_settings
if nacin in ("scena", "radnja"):
    if hasattr(im, "media_type"): im.media_type = "IMAGE"
    im.file_format = "PNG"
    sl = [1] if nacin == "scena" else [20, REZ1 + 10, REZ2 + 20, REZ3 + 10, s(7.4), REZ4 + 20, KRAJ]
    for f in sl:
        scn.frame_set(f); scn.camera = KAM_L if f >= REZ4 else KAM_B if f >= REZ3 else KAM_S
        scn.render.filepath = REN + "ep14_%s_%03d.png" % (nacin, f); bpy.ops.render.render(write_still=True)
elif nacin == "film":
    if hasattr(im, "media_type"): im.media_type = "VIDEO"
    im.file_format = "FFMPEG"
    scn.render.ffmpeg.format = "MPEG4"; scn.render.ffmpeg.codec = "H264"; scn.render.ffmpeg.constant_rate_factor = "HIGH"
    scn.render.filepath = REN + "EP14_10s_H01_C01_9x16_INT_animatic.mp4"
    bpy.ops.render.render(animation=True)
