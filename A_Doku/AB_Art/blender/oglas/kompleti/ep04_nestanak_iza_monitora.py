# EP04 Nestanak iza monitora (Video-Sprint V-04). 903 sjedi na uredskoj stolici (noge ne dosežu pod) i tipka (A17).
# Na zidnoj polici iza monitora pomakne se igračka lokomotiva. 903 digne pogled (A174, F15), odgurne stolicu i ustane
# (A05b, odgurni) - stojeći je niži i nestane iza monitora. Stanka, pa iza ruba ekrana mrdaju uši (A175).
# Lokomotiva lokalno u skripti. Osnovna scena SC_10 se ne prepisuje.
#   blender -b SC_10_Office.blend --python ep04_nestanak_iza_monitora.py -- scena|radnja|film|spremi [pct] [radna_mapa]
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
INFO = lambda *a: print("EP04", *a)
RAC = O["I_UR_Racunalo.001"]; STOLICA = O["I_UR_Stolica.001"]; POLICA = O["I_UR_PolicaZid"]
POLICA.location = Vector((RAC.location.x + 0.15, 0.95, POLICA.location.z))   # 20. 12. (Kresimir): polica tik iza stola, da sve stane u kadar
STOL = min((o for o in O if o.name.startswith("I_UR_") and "Stol" in o.name and "Stolica" not in o.name), key=lambda o: (o.location - STOLICA.location).length)
EKRAN = KT.kt(RAC, "Ekran").translation.copy()

# ---------------- igračka lokomotiva na polici ----------------
def mat(ime, boja, hrap=0.5):
    m = bpy.data.materials.new(ime); m.use_nodes = True; m.diffuse_color = boja + (1.0,)
    pb = m.node_tree.nodes["Principled BSDF"]; pb.inputs["Base Color"].default_value = boja + (1.0,); pb.inputs["Roughness"].default_value = hrap
    return m
me = bpy.data.meshes.new("EP04_Lokomotiva"); bm = bmesh.new()
def kutija(c, d, mi):
    g = bmesh.ops.create_cube(bm, size=1.0)
    for v in g["verts"]: v.co = Vector((c[0] + v.co.x * d[0], c[1] + v.co.y * d[1], c[2] + v.co.z * d[2]))
    for f in {f for v in g["verts"] for f in v.link_faces}: f.material_index = mi
kutija((0, 0, 0.032), (0.13, 0.05, 0.036), 0); kutija((-0.04, 0, 0.072), (0.05, 0.052, 0.044), 1); kutija((0.045, 0, 0.068), (0.016, 0.016, 0.03), 1)
for x in (-0.045, 0.0, 0.045):
    for y in (-0.028, 0.028):
        g = bmesh.ops.create_cone(bm, cap_ends=True, segments=12, radius1=0.016, radius2=0.016, depth=0.008)
        for v in g["verts"]: v.co = Matrix.Rotation(math.pi / 2, 3, "X") @ v.co + Vector((x, y, 0.016))
        for f in {f for v in g["verts"] for f in v.link_faces}: f.material_index = 2
bm.to_mesh(me); bm.free()
for m in (mat("EP04_Lok_Crvena", (0.75, 0.12, 0.1)), mat("EP04_Lok_Plava", (0.12, 0.3, 0.7)), mat("EP04_Lok_Crna", (0.05, 0.05, 0.05))): me.materials.append(m)
LOK = bpy.data.objects.new("EP04_Lokomotiva", me); scn.collection.objects.link(LOK)
LOK_P = Vector((POLICA.location.x - 0.15, POLICA.location.y - 0.09, 1.2 * 1.0 + 0.002))
LOK_P.z = 1.105                                                         # ploča police (polica z 1,09..1,39)
INFO("lokomotiva z", round(LOK_P.z, 3))

# ---------------- lik ----------------
L = lik3_uvezi.uvezi_lika(107, scena=scn)[0]; AN._mjere(L); r = AN.rig_od(L)
oci = lambda: O["L3_107_ANCHOR_eyes"].matrix_world.translation.copy()
AN.A17b_za_racunalo(L, RAC, STOLICA)
K = {}
K_POM = s(1.6); K_UST = s(3.4)

if nacin != "scena":
    LOK.location = LOK_P; LOK.keyframe_insert("location", frame=1); LOK.keyframe_insert("location", frame=K_POM)
    LOK.location = LOK_P + Vector((0.11, 0, 0)); LOK.keyframe_insert("location", frame=K_POM + AN._kadrovi(0.4))
    AN.A01_disi(L, 1, (K_UST - 1) / AN._fps(), seed=903, treptanje=False)   # samo do ustajanja (inače sjedeći ključevi petljaju sa stojećim)
    AN.A17_tipkaj_racunalo(L, 1, trajanje=(K_POM + 4) / AN._fps(), seed=4)
    # A174 + F15: digne pogled prema polici
    k_p = K_POM + 6
    for f in (k_p - 4, k_p + 4, K_UST):
        scn.frame_set(f); c = EKRAN if f == k_p - 4 else LOK_P
        AN.A174_gledaj(L, c, glava=0.7, kadar=f); r.pose.bones["glava"].keyframe_insert("rotation_euler", frame=f)
    lik3_lice.pogled_u(r, LOK_P, kadar=k_p + 2); lik3_lice.izraz(r, "neutralan", kadar=k_p); lik3_lice.izraz(r, "iznenadjen", kadar=k_p + 5); K["pogled"] = k_p
    # A05b: odgurne stolicu i ustane
    # 20. 12. (Kresimir): prije ustajanja se odmakne sa stolicom od stola, ustaje u slobodnom prostoru
    k = AN.A190_odmakni_se_od_stola(L, STOL, K_UST, trajanje=0.6, dodatno=0.1); K["odmaknut"] = k
    k = AN.A05b_ustaje(L, k + 1, trajanje=1.2, odgurni=0.15); K["stoji"] = k
    scn.frame_set(k); AN.A01_disi(L, k, (KRAJ - k) / AN._fps(), seed=904, treptanje=False)
    lik3_lice.izraz(r, "neutralan", kadar=k + 4)
    k_u = k + AN._kadrovi(1.4); lik3_lice.mrdni_usima(r, k_u); lik3_lice.mrdni_usima(r, k_u + AN._kadrovi(1.0)); K["usi"] = k_u
    K.update(pomak=K_POM, ustaje=K_UST)
    INFO("kadrovi", K)

def kamera(ime, lens, loc, cilj):
    cd = bpy.data.cameras.new(ime); cd.lens = lens; cd.clip_start = 0.02; cd.clip_end = 2000
    c = bpy.data.objects.new("CAM_EP04_" + ime, cd); scn.collection.objects.link(c)
    c.location = loc; c.rotation_euler = (Vector(cilj) - Vector(loc)).to_track_quat("-Z", "Y").to_euler(); return c
scn.frame_set(1)
KAM = [kamera("1_Bocno", 24, Vector((0.05, 0.35, 0.95)), Vector((1.75, 1.2, 0.85))),
       kamera("2_Sprijeda", 30, Vector((1.45, 2.15, 0.84)), Vector((1.4, -0.2, 0.72)))]
REZ = s(3.0)
for f, c in ((1, KAM[0]), (REZ, KAM[1])):
    m = scn.timeline_markers.new(c.name, frame=f); m.camera = c
scn.camera = KAM[0]; scn.render.resolution_x, scn.render.resolution_y = 1080, 1920; scn.render.resolution_percentage = pct
AN.spremi_blend("EP04_Ured_Monitor", [("9x16_%d" % i, c, (1080, 1920)) for i, c in enumerate(KAM, 1)], mapa=OUT)

im = scn.render.image_settings
if nacin == "film":
    if hasattr(im, "media_type"): im.media_type = "VIDEO"
    im.file_format = "FFMPEG"
    scn.render.ffmpeg.format = "MPEG4"; scn.render.ffmpeg.codec = "H264"; scn.render.ffmpeg.constant_rate_factor = "HIGH"
    scn.render.filepath = REN + "EP04_10s_H01_C01_9x16_INT_animatic.mp4"
    bpy.ops.render.render(animation=True)
