# EP13 KRUG 2 (21. 12., Geminijev pregled MP4): kuglice žute (zgužvani post-it, vide se na bijelom podu); kad treća uđe u
# koš - slavlje (A14 obje ruke gore, oduševljen) umjesto rezigniran; film 13,5 s. Izvorna ep13_nepogresivi_strijelac.py ostaje.
#   blender -b SC_10_Office.blend --python ep13_strijelac_krug2.py -- spremi 50 "<Video -2 krug>/_rad"
# EP13 Nepogrešivi strijelac (Video-Sprint V-13). 100 nacilja koš za papir i baci kuglicu - prekratko. Rez: bliže,
# opet prekratko. Rez: tik uz koš ispusti kuglicu ravno u njega i slavi. Osnovna scena SC_10 se ne prepisuje.
#   blender -b SC_10_Office.blend --python ep13_nepogresivi_strijelac.py -- scena|radnja|film|spremi [pct] [radna_mapa]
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
MJ = KT.MJ
s = lambda sek: 1 + AN._kadrovi(sek)
scn = bpy.context.scene
scn.eevee.taa_render_samples = 16
scn.frame_start, scn.frame_end = 1, s(13.5) - 1                            # 20. 12.: dulje - lik hoda između bacanja
KRAJ = scn.frame_end
KT.dodaj_kontakte()
for k in [k for k in bpy.data.collections if k.name.startswith("Lik3_")]:
    for o in list(k.all_objects): bpy.data.objects.remove(o, do_unlink=True)
    bpy.data.collections.remove(k)
O = bpy.data.objects
INFO = lambda *a: print("EP13", *a)
T = lambda x, y: Vector((x, y, AN.tlo(x, y, iznad=1.2)))

# ---------------- rekviziti (lokalno u epizodi) ----------------
def mat(ime, boja, hrap):
    m = bpy.data.materials.get(ime) or bpy.data.materials.new(ime); m.use_nodes = True; m.diffuse_color = boja + (1.0,)
    pb = m.node_tree.nodes["Principled BSDF"]; pb.inputs["Base Color"].default_value = boja + (1.0,); pb.inputs["Roughness"].default_value = hrap
    return m
def kuglica(ime, polumjer, seed):
    me = bpy.data.meshes.new(ime); bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=2, radius=polumjer)
    rnd = random.Random(seed)
    for v in bm.verts: v.co *= 1.0 + rnd.uniform(-0.16, 0.1)
    bm.to_mesh(me); bm.free(); o = bpy.data.objects.new(ime, me); o.data.materials.append(mat("EP13_Papir", (0.98, 0.8, 0.1), 0.85))
    scn.collection.objects.link(o); return o
def kos(ime, loc, polumjer, visina):
    me = bpy.data.meshes.new(ime); bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, segments=20, radius1=polumjer * 0.85, radius2=polumjer, depth=visina)
    bmesh.ops.delete(bm, geom=[f for f in bm.faces if f.calc_center_median().z > visina / 2 - 1e-5], context="FACES_ONLY")
    for v in bm.verts: v.co.z += visina / 2 + 0.002
    bm.to_mesh(me); bm.free(); o = bpy.data.objects.new(ime, me)
    o.data.materials.append(mat("EP13_Kos", (0.25, 0.42, 0.55), 0.5))
    sol = o.modifiers.new("debljina", "SOLIDIFY"); sol.thickness = 0.008; sol.offset = -1.0
    o.location = Vector(loc); scn.collection.objects.link(o); return o
def sakrij(o, do_kadra):
    for v, f in ((True, 1), (True, do_kadra), (False, do_kadra + 1)):
        o.hide_render = v; o.hide_viewport = v; o.keyframe_insert("hide_render", frame=f); o.keyframe_insert("hide_viewport", frame=f)

# ---------------- lik i položaji (svijet, m): koš na y 0, lik gleda +y ----------------
LIK = {100: 100}
L100 = lik3_uvezi.uvezi_lika(LIK[100], scena=scn)[0]; AN._mjere(L100)
rig = AN.rig_od(L100); r_w = L100["m_saka"] * rig.matrix_world.to_scale().x
X0 = 0.1
POL = {1: (X0, -3.0), 2: (X0, -1.5), 3: (X0, -0.55)}                    # 20. 12.: koš dalje od lika (ispruži ruku naprijed)
REZ2, REZ3 = s(5.6), s(9.0)                                              # 20. 12.: bez teleporta - lik dohoda do novog mjesta
ROT = Matrix.Rotation(math.pi, 4, "Z")
for f, p in ((1, 1), (REZ2, 2), (REZ3, 3)):
    L100.matrix_world = Matrix.Translation(T(*POL[p])) @ ROT; L100.keyframe_insert("location", frame=f); L100.keyframe_insert("rotation_euler", frame=f)
for fc in (L100.animation_data.action.fcurves if hasattr(L100.animation_data.action, "fcurves") else []):
    for kp in fc.keyframe_points: kp.interpolation = "CONSTANT"
KUG = [kuglica("EP13_Kuglica_%d" % i, 0.75 * r_w, 100 + 7 * i) for i in (1, 2, 3)]
K = {}

# ---------------- kamere 9:16 ----------------
def kamera(ime, lens, loc, cilj):
    cd = bpy.data.cameras.new(ime); cd.lens = lens; cd.clip_start = 0.02; cd.clip_end = 2000
    c = bpy.data.objects.new("CAM_EP13_" + ime, cd); scn.collection.objects.link(c)
    c.location = loc; c.rotation_euler = (Vector(cilj) - Vector(loc)).to_track_quat("-Z", "Y").to_euler(); return c

if nacin != "scena" or True:
    # -- treći (tik uz koš): šaka nad košem, koš se postavi ispod šake
    scn.frame_set(REZ3)
    AN.A01_disi(L100, REZ3, 0.3, seed=103, treptanje=False)
    ko3 = AN.A178_odmjeri(L100, T(X0 - 0.12, 0.6) + Vector((0, 0, 0.25)), REZ3 + 4, ruka="R", drzi=True, kim=0.0)   # 20. 12.: ruka naprijed prema sredini, koš ispred lika
    scn.frame_set(ko3); sk = AN._saka_tocka(L100, "R")
    KOS = kos("EP13_Kos", (sk.x, sk.y - 0.02, T(sk.x, sk.y).z), 0.11, 0.24); KOS_XY = (sk.x, sk.y - 0.02)
    INFO("koš (svijet)", [round(v, 2) for v in KOS.location])
    pusti3 = max(ko3 + AN._kadrovi(0.55), s(9.9))
    AN.A182b_u_saci(L100, KUG[2], 1, pusti3, "R")
    fr3, fp3, fk3 = AN.A182_baci(L100, KUG[2], Vector((sk.x, sk.y, KOS.location.z + 0.012)), pusti3, ruka="R", zamah=False, odskok=0.0, kotrljanje=0.0)
    K["3_nad_kosem"] = ko3; K["3_pusti"] = fr3; K["3_u_kosu"] = fp3
    # -- prvi: gesta 0,75 s pa izbačaj; kuglica padne na pola puta
    AN.A01_disi(L100, 1, 1.4, seed=100, treptanje=False)
    sakrij(KUG[1], REZ2 - 1); sakrij(KUG[2], REZ3 - 1)
    CILJ1 = T(X0 - 0.15, -1.75)
    ko1 = AN.A178_odmjeri(L100, T(*KOS_XY) + Vector((0, 0, 0.15)), s(1.5), trajanje=0.75, ruka="R")
    AN.A182b_u_saci(L100, KUG[0], 1, ko1, "R")
    fr1, fp1, fk1 = AN.A182_baci(L100, KUG[0], CILJ1, ko1, ruka="R"); K["1_odmjeri"] = s(1.5); K["1_pusti"] = fr1
    # -- drugi (bliže): isti pokret bez geste, opet prekratko
    CILJ2 = T(X0 - 0.2, -0.8)
    AN.A182b_u_saci(L100, KUG[1], REZ2, REZ2 + AN._kadrovi(0.6), "R")
    fr2, fp2, fk2 = AN.A182_baci(L100, KUG[1], CILJ2, REZ2 + AN._kadrovi(0.6), ruka="R"); K["2_pusti"] = fr2
    # 20. 12. (Kresimir): nakon svakog promašaja lik dohoda bliže (bez teleporta); zadnje mjesto je uz koš
    r_l = AN.rig_od(L100)
    kh1 = AN.A02_hoda(L100, [T(*POL[1]), T(*POL[2])], fp1 + 6, brzina=2.0); K["hoda1"] = (fp1 + 6, kh1)
    kh2 = AN.A02_hoda(L100, [T(*POL[2]), T(*POL[3])], fp2 + 6, brzina=2.0); K["hoda2"] = (fp2 + 6, kh2)
    # 20. 12. (Kresimir): emocije iz tablice emocije.json, stupanj "srednji" (slab = prethodna verzija EP13)
    import emocije as EM
    cilj_kos = T(*KOS_XY) + Vector((0, 0, 0.2))
    lik3_lice.izraz(r_l, "neutralan", kadar=fp1)
    EM.emocija(L100, "razocaran", "jak", od=fp1, do=kh1 - 8)
    EM.emocija(L100, "fokus", "jak", od=kh1 - 4, do=fr2, cilj=cilj_kos)
    EM.emocija(L100, "ljut", "jak", od=fp2, do=fp3 - 2, cilj=cilj_kos)   # oči bijesno u koš
    EM.emocija(L100, "odusevljen", "jak", od=fp3 + 2, do=KRAJ)             # 21. 12. (Gemini): slavi kao da je pogodio s drugog kraja
    K["razocaran"], K["fokus"], K["ljut"], K["odusevljen"] = fp1, kh1 - 4, fp2, fp3 + 2
    K["slavi"] = fp3 + 3; ks = AN.A14_pobjeda(L100, K["slavi"], trajanje=1.8)
    AN.A01_disi(L100, ks, max(0.1, (KRAJ - ks) / AN._fps()), seed=104, treptanje=False)

KAM = [kamera("1_Daleko", 26, T(X0 + 0.55, -4.1) + Vector((0, 0, 1.15)), T(*KOS_XY) + Vector((0, 0, 0.25))),
       kamera("2_Blize", 26, T(X0 + 0.5, -2.45) + Vector((0, 0, 1.05)), T(*KOS_XY) + Vector((0, 0, 0.2))),
       kamera("3_Odozgo", 24, T(KOS_XY[0] + 0.3, KOS_XY[1] + 0.55) + Vector((0, 0, 1.55)), T(*KOS_XY) + Vector((0, 0, 0.2))),
       kamera("4_Lice", 28, T(X0 - 0.2, 1.1) + Vector((0, 0, 0.9)), T(*POL[3]) + Vector((0, 0, 0.75)))]
REZ4 = s(8.0)
for f, c in ((1, KAM[0]), (REZ2, KAM[1]), (REZ3, KAM[2]), (REZ4, KAM[3])):
    m = scn.timeline_markers.new(c.name, frame=f); m.camera = c
scn.camera = KAM[0]; scn.render.resolution_x, scn.render.resolution_y = 1080, 1920; scn.render.resolution_percentage = pct
INFO("sudari", AN.popravi_sudare(L100, predmeti=[]))
INFO("kadrovi", K)
import finalni; finalni.povezi()                                         # 21. 12.: finalni modeli (KATALOG_FINALNIH.md)
AN.spremi_blend("EP13_Ured_Strijelac", [("9x16_%d" % i, c, (1080, 1920)) for i, c in enumerate(KAM, 1)], mapa=OUT)

im = scn.render.image_settings
if nacin in ("scena", "radnja"):
    if hasattr(im, "media_type"): im.media_type = "IMAGE"
    im.file_format = "PNG"
    sl = sorted({s(1.0), K["1_odmjeri"] + 12, K["1_pusti"] + 6, REZ2 + 30, K["3_nad_kosem"] + 4, K["3_u_kosu"] + 2, K["slavi"] + 30, KRAJ})
    for f in sl:
        scn.frame_set(f); scn.camera = KAM[3] if f >= REZ4 else KAM[2] if f >= REZ3 else KAM[1] if f >= REZ2 else KAM[0]
        scn.render.filepath = REN + "ep13_radnja_%03d.png" % f; bpy.ops.render.render(write_still=True)
elif nacin == "film":
    if hasattr(im, "media_type"): im.media_type = "VIDEO"
    im.file_format = "FFMPEG"
    scn.render.ffmpeg.format = "MPEG4"; scn.render.ffmpeg.codec = "H264"; scn.render.ffmpeg.constant_rate_factor = "HIGH"
    scn.render.filepath = REN + "EP13_10s_H01_C01_9x16_INT_animatic.mp4"
    bpy.ops.render.render(animation=True)
