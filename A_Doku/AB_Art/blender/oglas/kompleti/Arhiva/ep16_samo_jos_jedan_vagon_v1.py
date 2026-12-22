# EP16 Samo još jedan vagon (Video-Sprint V-16). 100 čeka iza spuštene rampe, gleda na sat (A03). Prođe zadnji
# putnički vagon, pogled se otvori, 100 se ozari (F02) i namigne (F12). Na 133 drugim kolosijekom iz suprotnog
# smjera ulazi moderni vlak; osmijeh nestane (F05), 100 opet pogleda na sat (petlja).
# Kulisa se slaže u skripti iz SC_07 (sve iz parka se briše; ostaje sunce): tlo, dva kolosijeka KO_Kolosijek, rampa
# (lokalna), putnički vagoni i moderni vlak iz vozila/. Čista bijela scena po V-00-Pregled 5.7. Kamera po V-16 kamera.
#   blender -b SC_07_Park.blend --python ep16_samo_jos_jedan_vagon.py -- scena|radnja|film|spremi [pct] [radna_mapa]
import bpy, sys, math, os, bmesh
from mathutils import Vector, Matrix
D = r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/blender/oglas/kompleti/"
OG = r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/blender/oglas/"
arg = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
nacin = arg[0] if arg else "scena"; pct = int(arg[1]) if len(arg) > 1 else 50
RAD = arg[2] if len(arg) > 2 else None
OUT = (RAD + "/out/") if RAD else r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/Video-Out-blender/"
REN = (RAD + "/renderi/") if RAD else D + "renderi/"
sys.path.insert(0, D); sys.path.append(r"C:/B_U_26/LKU/A_Tools/blender/AK/gradnja")
if RAD: sys.path.insert(0, RAD)
import kontakti as KT, animacije as AN, lik3_uvezi, lik3_lice, cista_scena as CS
MJ = KT.MJ; VS = 1.82
s = lambda sek: 1 + AN._kadrovi(sek)
scn = bpy.context.scene
scn.eevee.taa_render_samples = 16
scn.frame_start, scn.frame_end = 1, s(10.0) - 1
KRAJ = scn.frame_end
INFO = lambda *a: print("EP16", *a)
# ---------------- prazna kulisa ----------------
for o in list(scn.objects):
    if o.type not in ("LIGHT",): bpy.data.objects.remove(o, do_unlink=True)
for k in [k for k in bpy.data.collections if k.name.startswith("Lik3_")]: bpy.data.collections.remove(k)
O = bpy.data.objects
def mesh_obj(ime, gradi):
    me = bpy.data.meshes.new(ime); bm = bmesh.new(); gradi(bm); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(ime, me); scn.collection.objects.link(o); return o
def kutija(bm, c, d):
    g = bmesh.ops.create_cube(bm, size=1.0)
    for v in g["verts"]: v.co = Vector((c[0] + v.co.x * d[0], c[1] + v.co.y * d[1], c[2] + v.co.z * d[2]))
mesh_obj("EP16_Tlo", lambda bm: kutija(bm, (0, 2.0, -0.052), (120, 40, 0.1)))   # vrh 2 mm ispod pragova
Y1, Y2 = 4.0, 6.6                                                       # bliži (parni) i dalji (moderni) kolosijek
with bpy.data.libraries.load(D + "kitovi/KO_Kit.blend", link=True, relative=True) as (a, b): b.collections = ["KO_Kolosijek"]
KOL = b.collections[0]; DUZ = 10.0 * MJ
for j, y in enumerate((Y1, Y2)):
    for i in range(-7, 8):
        e = bpy.data.objects.new("EP16_Kolosijek_%d_%02d" % (j, i + 7), None); scn.collection.objects.link(e)
        e.instance_type = "COLLECTION"; e.instance_collection = KOL; e.location = (i * DUZ, y, 0.0)                     # kit je već u mjerilu MJ
# rampa: stup + spuštena motka (lokalno)
X_R, Y_R = 1.3, 2.3
def rampa(bm):
    kutija(bm, (X_R, Y_R, 0.55), (0.12, 0.12, 1.1)); kutija(bm, (X_R, Y_R, 1.05), (0.22, 0.2, 0.2))
    kutija(bm, (X_R - 2.4, Y_R, 0.98), (4.6, 0.06, 0.07)); kutija(bm, (X_R - 4.5, Y_R, 0.45), (0.05, 0.05, 0.9))
mesh_obj("EP16_Rampa", rampa)
# vozila
def vozilo(datoteka, kol, ime, y, rot):
    with bpy.data.libraries.load(OG + "vozila/" + datoteka, link=False) as (a, b): b.collections = [kol]
    c = b.collections[0]; scn.collection.children.link(c)
    e = bpy.data.objects.new(ime, None); scn.collection.objects.link(e)
    for o in c.objects:
        if o.parent is None: o.parent = e
    e.location = (0, y, 0); e.rotation_euler = (0, 0, rot); e.scale = (VS, VS, VS)
    bpy.context.view_layer.update()
    xs = [(o.matrix_world @ Vector(v)).x for o in c.objects if o.type == "MESH" for v in o.bound_box]
    return e, min(xs), max(xs)
VAG, v0, v1 = vozilo("parna_lokomotiva.blend", "PutnickiVagoni", "EP16_Vagoni", Y1, 0.0)
VLAK, m0, m1 = vozilo("moderni_vlak.blend", "ModerniVlak", "EP16_ModerniVlak", Y2, math.pi)
INFO("vagoni x %.1f..%.1f, moderni %.1f..%.1f" % (v0, v1, m0, m1))
KT.dodaj_kontakte()

# ---------------- lik i kamera ----------------
L = lik3_uvezi.uvezi_lika(100, scena=scn)[0]; AN._mjere(L); r = AN.rig_od(L)
oci = lambda: O["L3_100_ANCHOR_eyes"].matrix_world.translation.copy()
P = Vector((0.0, 1.2, AN.tlo(0.0, 1.2, iznad=1.0)))
L.matrix_world = Matrix.Translation(P) @ Matrix.Rotation(math.pi + 0.45, 4, "Z")   # gleda prugu, malo prema kameri
scn.frame_set(1); bpy.context.view_layer.update()
OCI = oci(); PRSA = P + Vector((0, 0, (OCI.z - P.z) * 0.62))
smjer = Vector((-math.sin(math.radians(55)), -math.cos(math.radians(55)), 0))   # 55° od smjera pogleda (+y)
cd = bpy.data.cameras.new("EP16"); cd.lens = 35; cd.clip_start = 0.02; cd.clip_end = 2000
KAM = bpy.data.objects.new("CAM_EP16_9x16", cd); scn.collection.objects.link(KAM)
KAM.location = P + smjer * 2.5 + Vector((0, 0, 1.0 - 0.0)); KAM.location.z = P.z + 1.0
CILJ = bpy.data.objects.new("CAM_EP16_Cilj", None); scn.collection.objects.link(CILJ); CILJ.location = PRSA
tt = KAM.constraints.new("TRACK_TO"); tt.target = CILJ; tt.track_axis = "TRACK_NEGATIVE_Z"; tt.up_axis = "UP_Y"
for f, lens, c in ((1, 35, PRSA), (s(3.5), 35, PRSA), (s(4.55), 50, OCI), (s(6.65), 50, OCI), (s(9.35), 35, PRSA), (KRAJ, 35, PRSA)):
    cd.lens = lens; cd.keyframe_insert("lens", frame=f); CILJ.location = c; CILJ.keyframe_insert("location", frame=f)
K = {}

if nacin != "scena":
    # parni vagoni (+x): kraj zadnjeg vagona izlazi iz kadra oko 108; moderni vlak (-x) ulazi na 133
    v = 3.0; x_izlaz = 9.5                                               # sporo: vagoni pokrivaju kadar od 001
    for f in (1, KRAJ):
        VAG.location.x = (x_izlaz + v * (f - 108) / AN._fps()) - v0; VAG.keyframe_insert("location", index=0, frame=f)
    vm = 5.0; x_ulaz = 16.0                                              # pokriva pogled do kraja
    for f in (s(5.4), s(5.5), KRAJ):
        VLAK.location.x = (x_ulaz - vm * (f - s(5.5)) / AN._fps()) - (m0 - 0.0) + 0.0 if f >= s(5.5) else 80.0
        VLAK.keyframe_insert("location", index=0, frame=f)
    for o in (VAG, VLAK):
        for fc in AN._fcurves(o):
            for t in fc.keyframe_points: t.interpolation = "LINEAR"
    for t in AN._fcurves(VLAK)[0].keyframe_points[:1]: t.interpolation = "CONSTANT"
    AN.A01_disi(L, 1, 9.9, seed=100, treptanje=False)
    k = AN.A03_ceka(L, 2, trajanje=1.3); K["sat1"] = 2                        # A03
    vag_t = lambda: Vector((VAG.matrix_world.translation.x * 0 + 4.0, Y1, 1.6))
    for f, c in ((k + 2, Vector((2.0, Y1, 1.6))), (s(2.4), Vector((5.0, Y1, 1.6))), (s(3.4), Vector((7.5, Y1, 1.6))),
                 (s(4.2), Vector((3.0, Y2 + 2, 1.4))), (s(5.6), Vector((6.0, Y2, 1.6))), (s(7.9), Vector((6.0, Y2, 1.6)))):
        scn.frame_set(f); AN.A174_gledaj(L, c, glava=0.8, kadar=f); r.pose.bones["glava"].keyframe_insert("rotation_euler", frame=f)
    lik3_lice.izraz(r, "neutralan", kadar=s(4.0)); lik3_lice.izraz(r, "veseo", kadar=s(4.3)); K["F02"] = s(4.3)
    k_n = s(4.65); lik3_lice.namigni(r, k_n, strana="L", trajanje=12, osmijeh=0.8); K["namig"] = k_n
    lik3_lice.izraz(r, "veseo", kadar=s(5.6)); lik3_lice.izraz(r, "neutralan", kadar=s(6.2)); K["F05"] = s(6.2)
    k = AN.A03_ceka(L, s(8.0), trajanje=min(1.3, (KRAJ - s(8.0)) / AN._fps())); K["sat2"] = s(8.0)
    INFO("kadrovi", K)

def _mat(ime, boja, hrap=0.6):
    m = bpy.data.materials.new(ime); m.use_nodes = True; m.diffuse_color = boja + (1.0,)
    pb = m.node_tree.nodes["Principled BSDF"]; pb.inputs["Base Color"].default_value = boja + (1.0,); pb.inputs["Roughness"].default_value = hrap
    return m
def _oboji(uzorak, m):
    import fnmatch
    for o in scn.objects:
        if o.type == "MESH" and fnmatch.fnmatchcase(o.name, uzorak) and not o.data.materials: o.data.materials.append(m)
_oboji("EP16_Tlo", _mat("EP16_Tlo", (0.42, 0.45, 0.33), 0.9))
_oboji("EP16_Rampa", _mat("EP16_Rampa", (0.8, 0.12, 0.1), 0.5))
# CS.ocisti(...) - čista bijela scena kasnije, kad su sve epizode u boji gotove (Kresimir 20. 12.)
scn.camera = KAM; scn.render.resolution_x, scn.render.resolution_y = 1080, 1920; scn.render.resolution_percentage = pct
AN.spremi_blend("EP16_Prijelaz_Vagon", [("9x16", KAM, (1080, 1920))], mapa=OUT)

im = scn.render.image_settings
if nacin == "film":
    if hasattr(im, "media_type"): im.media_type = "VIDEO"
    im.file_format = "FFMPEG"
    scn.render.ffmpeg.format = "MPEG4"; scn.render.ffmpeg.codec = "H264"; scn.render.ffmpeg.constant_rate_factor = "HIGH"
    scn.render.filepath = REN + "EP16_10s_H01_C01_9x16_INT_animatic.mp4"
    bpy.ops.render.render(animation=True)
