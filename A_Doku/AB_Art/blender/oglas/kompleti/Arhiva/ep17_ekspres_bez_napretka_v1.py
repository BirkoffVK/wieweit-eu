# EP17 Ekspres bez napretka (Video-Sprint V-17). 100 žustro hoda po pokretnoj stazi koja ide prema njemu (A183) i
# ostaje uz isti stup. U susjednom traku 104 mirno stoji i klizi pokraj njega (A01 + traka); F13, F03. 100 pogleda za
# njim, namigne, pokuša ubrzati pa stane (A37); traka ga odnese iza stupa, F06.
# Pokretna staza (dva suprotna traka sa segmentima, rubovi, stup) lokalno u skripti; brzina trake je jedna vrijednost V.
# Čista bijela scena po V-00-Pregled 5.7. Kamere po V-17 kamera. Osnovna scena SC_08 se ne prepisuje.
#   blender -b SC_08_Airport.blend --python ep17_ekspres_bez_napretka.py -- scena|radnja|film|spremi [pct] [radna_mapa]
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
import kontakti as KT, animacije as AN, lik3_uvezi, lik3_lice, cista_scena as CS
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
INFO = lambda *a: print("EP17", *a)

# ---------------- pokretna staza ----------------
V = 0.8 * MJ                                                            # brzina trake = brzina hoda (m/s svijeta)
X1, X2 = 0.0, 1.0                                                       # trak lika 100 (traka ide +y), trak lika 104 (-y)
Y0, DULJ = -3.0, 6.0; Z_TR = 0.03; SEG = 0.16; SIR = 0.8
def kutija(ime, dim, loc):
    me = bpy.data.meshes.new(ime); bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts: v.co = Vector((v.co.x * dim[0], v.co.y * dim[1], v.co.z * dim[2]))
    bm.to_mesh(me); bm.free(); o = bpy.data.objects.new(ime, me); o.location = Vector(loc); scn.collection.objects.link(o); return o
for j, x in enumerate((X1, X2)):
    kutija("EP17_Podloga_%d" % j, (SIR + 0.02, DULJ + 0.3, 0.02), (x, Y0 + DULJ / 2, 0.012))                       # dno 2 mm iznad poda (bez z-fightinga)
for x in (X1 - SIR / 2 - 0.05, X2 + SIR / 2 + 0.05):
    kutija("EP17_Rub_%.1f" % x, (0.08, DULJ + 0.3, 0.14), (x, Y0 + DULJ / 2, 0.072))
kutija("EP17_RubSredina", (0.12, DULJ + 0.3, 0.14), ((X1 + X2) / 2, Y0 + DULJ / 2, 0.072))
for j, y in enumerate((Y0 - 0.12, Y0 + DULJ + 0.12)):
    kutija("EP17_Kapa_%d" % j, (X2 - X1 + SIR + 0.2, 0.22, 0.012), ((X1 + X2) / 2, y, 0.008))
me = bpy.data.meshes.new("EP17_Stup"); bm = bmesh.new()
bmesh.ops.create_cone(bm, cap_ends=True, segments=24, radius1=0.13, radius2=0.13, depth=2.8); bm.to_mesh(me); bm.free()
STUP = bpy.data.objects.new("EP17_Stup", me); scn.collection.objects.link(STUP); STUP.location = ((X1 + X2) / 2, 0.2, 1.4 + 0.14)
n_seg = round(DULJ / SEG); SEGM = []
for j, (x, sm) in enumerate(((X1, 1), (X2, -1))):
    for i in range(n_seg):
        o = kutija("EP17_Segment_%d_%02d" % (j, i), (SIR, SEG - 0.012, 0.006), (x, 0, Z_TR - 0.003)); SEGM.append((o, i, sm))
if nacin != "scena":
    for f in range(1, KRAJ + 1):
        for o, i, sm in SEGM:
            o.location.y = Y0 + SEG / 2 + (i * SEG + sm * V * (f - 1) / AN._fps()) % DULJ
            o.keyframe_insert("location", index=1, frame=f)
    for o, i, sm in SEGM:
        for fc in AN._fcurves(o):
            for kp in fc.keyframe_points: kp.interpolation = "LINEAR"

# ---------------- likovi ----------------
LIK = {100: 100, 104: 127}
L = {u: lik3_uvezi.uvezi_lika(b, scena=scn)[0] for u, b in LIK.items()}
for k in L.values(): AN._mjere(k)
R = {u: AN.rig_od(k) for u, k in L.items()}
oci = lambda u: O["L3_%d_ANCHOR_eyes" % LIK[u]].matrix_world.translation.copy()
P100 = Vector((X1, 0.3, Z_TR + 0.004))
P104 = Vector((X2, 0.3 + V * 99 / 24.0, Z_TR + 0.004))                   # uz 100 oko 100. sličice
L[100].matrix_world = Matrix.Translation(P100)                           # gleda -y (hoda prema kameri)
L[104].matrix_world = Matrix.Translation(P104)
K = {}

if nacin != "scena":
    kr = AN.A183_hoda_na_traci(L[100], 1, 6.3, V, (0, -1)); K["hod_kraj"] = kr          # A183
    kr2 = AN.A183_hoda_na_traci(L[100], kr, 0.5, V, (0, -1), brzina=1.5); K["ubrza"] = kr
    kz = AN.A37_zaustavi_se(L[100], kr2); K["stane"] = kz                                  # A37
    AN.A183b_pomakni_s_trakom(L[100], kr2, KRAJ, V, (0, 1))
    scn.frame_set(kz); AN.A01_disi(L[100], kz, (KRAJ - kz) / AN._fps(), seed=101, treptanje=False)
    AN.A01_disi(L[104], 1, 9.9, seed=104, treptanje=False)
    AN.A183b_pomakni_s_trakom(L[104], 1, KRAJ, V, (0, -1))
    lik3_lice.trepni(R[104], s(4.6), trajanje=16); lik3_lice.izraz(R[104], "zadovoljan", kadar=s(5.2)); K["104_treptaj"] = s(4.6)
    # 100 gleda za 104, namig, F06
    for f in (s(5.4), s(6.2), s(7.4)):
        scn.frame_set(f); c = oci(104)
        AN.A174_gledaj(L[100], c, glava=0.8, kadar=f); R[100].pose.bones["glava"].keyframe_insert("rotation_euler", frame=f)
    lik3_lice.pogled_u(R[100], oci(104), kadar=s(5.6))
    k_n = s(6.5); lik3_lice.namigni(R[100], k_n, strana="L", trajanje=12, osmijeh=0.7); K["namig"] = k_n
    lik3_lice.izraz(R[100], "neutralan", kadar=s(8.1)); lik3_lice.izraz(R[100], "iznenadjen", kadar=s(8.35)); K["F06"] = s(8.35)
    INFO("kadrovi", K)

# ---------------- kamere (V-17 kamera) ----------------
def kamera(ime, lens, loc, cilj):
    cd = bpy.data.cameras.new(ime); cd.lens = lens; cd.clip_start = 0.02; cd.clip_end = 2000
    c = bpy.data.objects.new("CAM_EP17_" + ime, cd); scn.collection.objects.link(c)
    c.location = loc; c.rotation_euler = (Vector(cilj) - Vector(loc)).to_track_quat("-Z", "Y").to_euler(); return c
KA = kamera("9x16_A_Stopala", 50, Vector((X1, P100.y - 1.0, 0.2 + Z_TR)), P100 + Vector((0, 0, 0.08)))
KB_LOC = P100 + 3.5 * Vector((math.sin(math.radians(30)), -math.cos(math.radians(30)), 0)); KB_LOC.z = 1.2
KB = kamera("9x16_B_Trake", 28, KB_LOC, Vector(((X1 + 0.5) / 2, 0.25, 0.7)))
scn.frame_set(s(6.25)); O100 = oci(100) if nacin != "scena" else P100 + Vector((0, 0, 1.0))
for f, lens, c in ((s(1.5), 28, Vector(((X1 + 0.5) / 2, 0.25, 0.7))), (s(5.5), 28, Vector(((X1 + 0.5) / 2, 0.25, 0.7))),
                   (s(6.25), 45, O100), (s(8.0), 45, O100), (s(8.95), 32, Vector((STUP.location.x, STUP.location.y, 0.9)))):
    KB.data.lens = lens; KB.data.keyframe_insert("lens", frame=f)
    KB.rotation_euler = (c - KB.location).to_track_quat("-Z", "Y").to_euler(); KB.keyframe_insert("rotation_euler", frame=f)
for f, c in ((1, KA), (s(1.5), KB)):
    m = scn.timeline_markers.new(c.name, frame=f); m.camera = c

def _mat(ime, boja, hrap=0.6):
    m = bpy.data.materials.new(ime); m.use_nodes = True; m.diffuse_color = boja + (1.0,)
    pb = m.node_tree.nodes["Principled BSDF"]; pb.inputs["Base Color"].default_value = boja + (1.0,); pb.inputs["Roughness"].default_value = hrap
    return m
def _oboji(uzorak, m):
    import fnmatch
    for o in scn.objects:
        if o.type == "MESH" and fnmatch.fnmatchcase(o.name, uzorak) and not o.data.materials: o.data.materials.append(m)
_oboji("EP17_Segment_*", _mat("EP17_Segment", (0.18, 0.19, 0.22), 0.7))
_oboji("EP17_Podloga_*", _mat("EP17_Podloga", (0.1, 0.1, 0.11), 0.8))
_oboji("EP17_Rub*", _mat("EP17_Rub", (0.55, 0.57, 0.6), 0.4))
_oboji("EP17_Kapa_*", _mat("EP17_Kapa", (0.55, 0.57, 0.6), 0.4))
_oboji("EP17_Stup", _mat("EP17_Stup", (0.85, 0.55, 0.15), 0.5))
# CS.ocisti(...) - čista bijela scena kasnije, kad su sve epizode u boji gotove (Kresimir 20. 12.)
scn.camera = KA; scn.render.resolution_x, scn.render.resolution_y = 1080, 1920; scn.render.resolution_percentage = pct
AN.spremi_blend("EP17_Aerodrom_Traka", [("9x16_A", KA, (1080, 1920)), ("9x16_B", KB, (1080, 1920))], mapa=OUT)

im = scn.render.image_settings
if nacin == "film":
    if hasattr(im, "media_type"): im.media_type = "VIDEO"
    im.file_format = "FFMPEG"
    scn.render.ffmpeg.format = "MPEG4"; scn.render.ffmpeg.codec = "H264"; scn.render.ffmpeg.constant_rate_factor = "HIGH"
    scn.render.filepath = REN + "EP17_10s_H01_C01_9x16_INT_animatic.mp4"
    bpy.ops.render.render(animation=True)
