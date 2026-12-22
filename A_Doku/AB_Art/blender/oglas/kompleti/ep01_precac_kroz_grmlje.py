# EP01 Prečac kroz grmlje (Video-Sprint V-01). 100 i 104 na stazi pred zavojem; 100 krene ravno kroz visoki grm,
# 104 mirno obiđe stazom i stigne prvi. Scena SC_07 Park, preslagivanje samo za ovu priču (ulazna staza dobiva zavoj).
# Sprema Video-Out-blender/EP01_Park_Precac.blend (osnovna scena SC_07 se ne prepisuje).
#   blender -b SC_07_Park.blend --python ep01_precac_kroz_grmlje.py -- scena|radnja|film|spremi [pct]
#   scena = V-01-01 (scena, likovi u početnoj pozi, slike); radnja = V-01-02 (animacija, provjere, slike ključnih kadrova);
#   film = V-01-03 (animatic 9:16, 16 uzoraka, pct 50); spremi = samo .blend s animacijom
import bpy, sys, math
from mathutils import Vector, Matrix
D = r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/blender/oglas/kompleti/"
arg = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
nacin = arg[0] if arg else "scena"; pct = int(arg[1]) if len(arg) > 1 else 50
RAD = arg[2] if len(arg) > 2 else None                                   # radna mapa: kopija animacije.py, izlaz out/ i renderi/
OUT = (RAD + "/out/") if RAD else r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/Video-Out-blender/"
REN = (RAD + "/renderi/") if RAD else D + "renderi/"
sys.path.insert(0, D); sys.path.append(r"C:/B_U_26/LKU/A_Tools/blender/AK/gradnja")
if RAD: sys.path.insert(0, RAD)
import kontakti as KT, animacije as AN, lik3_uvezi, park as PK, priroda as P
MJ = KT.MJ
TRAJANJE = 10.0
s = lambda sek: 1 + AN._kadrovi(sek)
scn = bpy.context.scene
scn.eevee.taa_render_samples = 16                                        # probe 16 uzoraka
scn.frame_start, scn.frame_end = 1, s(TRAJANJE) - 1                      # 001-240
KT.dodaj_kontakte()
for k in [k for k in bpy.data.collections if k.name.startswith("Lik3_")]:   # lik za mjerilo iz scene van
    for o in list(k.all_objects): bpy.data.objects.remove(o, do_unlink=True)
    bpy.data.collections.remove(k)
kp = bpy.data.collections["SC07_Park"]

# ---------------- preslagivanje (jedinice modela) ----------------
ZAVOJ = [(0.0, -4.6), (0.6, -5.3), (1.75, -6.2), (2.05, -7.15), (1.75, -8.1), (0.6, -8.9), (0.0, -9.7), (0.0, -12.6)]
GRM = [(0.25, -6.75, 0.0), (0.3, -7.55, 2.4)]                       # dvije instance PR_Grm_Veliki (x, y, rot)
bpy.data.objects.remove(bpy.data.objects["SC07_Staza_Ulaz"], do_unlink=True)
PK.staza(kp, "EP01_Staza_Zavoj", ZAVOJ, w=1.3)
for o in list(kp.objects):                                               # trava na novoj stazi i oko grma van
    p = o.matrix_world.translation / MJ
    if o.instance_collection and o.instance_collection.name.startswith("PR_Trava") and -1.6 < p.x < 3.3 and -11.0 < p.y < -4.6:
        bpy.data.objects.remove(o, do_unlink=True)
pomak = {"I_KO_Svjetiljka.001": (3.5, -9.3), "I_PK_Gredica.001": (3.9, -5.5)}   # svjetiljka i gredica dalje od zavoja
for ime, (x, y) in pomak.items():
    o = bpy.data.objects[ime]; o.location.x, o.location.y = x * MJ, y * MJ
if "PR_Grm_Veliki" not in bpy.data.collections:                        # novi model: povezati iz kita (Link, kao ostali)
    with bpy.data.libraries.load(D + "kitovi/PR_Kit.blend", link=True, relative=True) as (src, dst):
        dst.collections = ["PR_Grm_Veliki"]
grmovi = []
for i, (x, y, r) in enumerate(GRM):
    g = P.instanca("PR_Grm_Veliki", kp, (x * MJ, y * MJ, 0.0), r, 1.0, ime="EP01_Grm_%d" % (i + 1)); grmovi.append(g)

# ---------------- putovi (svijet) ----------------
def gusto(pts, n=12):
    return PK._catmull([Vector((x, y, 0)) for x, y in pts], n)
def duljina(pts):
    return sum((b - a).length for a, b in zip(pts, pts[1:]))
T = lambda x, y: Vector((x * MJ, y * MJ, AN.tlo(x * MJ, y * MJ, iznad=0.6)))
POC_104 = (1.17, -5.75); KRAJ_104 = (0.5, -9.2)                        # 104 stazom oko zavoja
POC_100 = (-1.35, -4.95); KRAJ_100 = (1.3, -8.85)                       # 100 ravno kroz grm
put104 = gusto(ZAVOJ[1:7]); i0 = min(range(len(put104)), key=lambda i: (put104[i].xy - Vector(POC_104)).length); i1 = min(range(len(put104)), key=lambda i: (put104[i].xy - Vector(KRAJ_104)).length); put104 = put104[i0:i1 + 1]
d104 = duljina(put104); d100 = (Vector(KRAJ_100) - Vector(POC_100)).length
print("EP01 duljina staze oko zavoja (m, model)", round(d104, 2), "ravno kroz grm", round(d100, 2),
      "hod 104 pri 0,8 m/s (s)", round(d104 / 0.8, 2), "ravno bez grma (s)", round(d100 / 0.8, 2))

# ---------------- likovi u početnoj pozi ----------------
LIK = {100: 100, 104: 127}                                              # uloga -> broj lika (19. 12.: trojka 127 - 100 - 107)
L = {u: lik3_uvezi.uvezi_lika(b, scena=scn)[0] for u, b in LIK.items()}
L[100].matrix_world = Matrix.Translation(T(*POC_100)) @ Matrix.Rotation(0.0, 4, "Z")
L[104].matrix_world = Matrix.Translation(T(*POC_104)) @ Matrix.Rotation(math.radians(40.0), 4, "Z")   # smjer staze
for b, o in L.items():
    vrh = bpy.data.objects["L3_%d_ANCHOR_head_top" % LIK[b]].matrix_world.translation
    print("EP01 lik", b, "visina (svijet m)", round(vrh.z - o.matrix_world.translation.z, 3))
bb = []
for g in grmovi:
    for c in g.instance_collection.all_objects:
        if c.type == "MESH": bb += [g.matrix_world @ c.matrix_world @ Vector(v) for v in c.bound_box]
print("EP01 grm (svijet m) x", round(min(v.x for v in bb), 2), round(max(v.x for v in bb), 2), "y", round(min(v.y for v in bb), 2),
      round(max(v.y for v in bb), 2), "visina", round(max(v.z for v in bb), 2))

# ---------------- kamera 9:16 ----------------
cd = bpy.data.cameras.new("EP01_9x16"); cd.lens = 28; cd.clip_end = 2000
KAM_OBJ = bpy.data.objects.new("CAM_EP01_9x16_Precac", cd); bpy.data.collections["SC07_Kamere_Svjetlo"].objects.link(KAM_OBJ)
KAM_OBJ.location = Vector((0.5, -11.8, 3.7)) * MJ
KAM_OBJ.rotation_euler = (Vector((0.35, -6.7, 0.7)) * MJ - KAM_OBJ.location).to_track_quat("-Z", "Y").to_euler()
KAM = [("9x16", KAM_OBJ, (1080, 1920))]
scn.camera = KAM_OBJ
scn.render.resolution_percentage = pct
K = {}                                                                   # ključni kadrovi za slike i izvještaj

# ---------------- radnja (V-01-02) ----------------
def tocka_na(a, b, y):
    """točka na pravcu a-b (jedinice modela) na zadanom y"""
    u = (y - a[1]) / (b[1] - a[1]); return (a[0] + (b[0] - a[0]) * u, y)

def glava_u(korijen, tocka, f0, f1, udio=0.6):
    """A174 na rasponu kadrova: glava i oči prema točki (ključevi na f0 i f1, ključevi glave između se brišu)"""
    rig = AN.rig_od(korijen)
    AN._ocisti(rig, ("glava",), f0, f1)
    for f in (f0, f1):
        scn.frame_set(f); AN.A174_gledaj(korijen, tocka, glava=udio, kadar=f)
        rig.pose.bones["glava"].keyframe_insert("rotation_euler", frame=f)

def sakrij(korijen, f, skriven):
    for o in [o for o in bpy.data.collections["Lik3_%s" % korijen.name.split("_")[1]].all_objects if o is not None]:
        o.hide_render = o.hide_viewport = skriven
        o.keyframe_insert("hide_render", frame=f); o.keyframe_insert("hide_viewport", frame=f)

if nacin != "scena":
    L100, L104 = L[100], L[104]
    CILJ = T(2.0, -7.2) + Vector((0, 0, 0.9 * MJ))                   # zavoj staze iza grma (u što 100 cilja)
    # -- 104: kreće odmah, hoda stazom istim tempom, stane, okrene se, spori treptaj i zadovoljstvo
    k = AN.A02_hoda(L104, [Vector((p.x * MJ, p.y * MJ, AN.tlo(p.x * MJ, p.y * MJ, iznad=0.6))) for p in put104], 1)
    K["104_stigao"] = k
    scn.frame_set(1)
    k = AN.A37_zaustavi_se(L104, k)
    POG_104 = T(*KRAJ_100) * 0.6 + KAM_OBJ.location * 0.4                # između izlaza iz grma i kamere (lice u kadru)
    POG_104.z = T(*KRAJ_100).z + 1.0 * MJ
    k = AN.A20_okreni_se(L104, POG_104, k + AN._kadrovi(0.15), trajanje=0.7)
    scn.frame_set(k); AN.A01_disi(L104, k, (scn.frame_end - k) / AN._fps(), seed=104, treptanje=False)
    # -- 100: odmjeri zavoj (A178), namigne (F12), okrene se prema grmu i krene ravno
    r100 = AN.rig_od(L100)
    AN.A01_disi(L100, 1, 2.6, seed=100, treptanje=False)
    k = AN.A178_odmjeri(L100, CILJ, s(0.2), trajanje=0.85); K["100_odmjeri"] = (s(0.2), k)
    k_nam = k + AN._kadrovi(0.15); import lik3_lice
    lik3_lice.namigni(r100, k_nam, strana=L100["odmjeri_oko"], trajanje=12, osmijeh=0.7); K["100_namig"] = k_nam + 4
    smjer = T(*KRAJ_100) - T(*POC_100)
    k = AN.A20_okreni_se(L100, T(*POC_100) + smjer, k_nam + 13, trajanje=0.35)
    E1 = tocka_na(POC_100, KRAJ_100, -6.6); X1 = tocka_na(POC_100, KRAJ_100, -8.0)
    k = AN.A02_hoda(L100, [T(*POC_100), T(*E1)], k + 1); K["100_skriven"] = k
    sakrij(L100, 1, False); sakrij(L100, k, True)
    # -- grm se trese dok je 100 u njemu: prva gromada (straga), pa druga (sprijeda) - tresenje putuje prema izlazu
    k_ulaz = k - AN._kadrovi(1.0)                                         # prvi dodir granja (oko 1 s prije nestanka)
    K_IZLAZ = s(6.3)                                                      # 100 kreće iz grma (unutra, skriven)
    for i, (g, a0, a1) in enumerate(((grmovi[0], k_ulaz, K_IZLAZ - AN._kadrovi(1.2)), (grmovi[1], k_ulaz + AN._kadrovi(1.3), K_IZLAZ + AN._kadrovi(0.9)))):
        r0 = g.rotation_euler.copy()
        for f in range(a0 - 2, a1 + 5, 2):
            u = max(0.0, min(1.0, (f - a0) / max(1, a1 - a0)))
            ovoj = math.sin(math.pi * u) ** 0.5 if a0 <= f <= a1 else 0.0
            w = 2 * math.pi * f / AN._fps()
            g.rotation_euler = (r0.x + math.radians(4.0 * ovoj * math.sin(w * 4.7 + i)), r0.y + math.radians(3.5 * ovoj * math.sin(w * 3.9 + 2 * i)), r0.z)
            sk = 1.0 + 0.035 * ovoj * math.sin(w * 5.3 + i)
            g.scale = (sk, 2.0 - sk, 1.0 + 0.5 * (sk - 1.0))
            g.keyframe_insert("rotation_euler", frame=f); g.keyframe_insert("scale", frame=f)
    K["grm_trese"] = (k_ulaz, K_IZLAZ + AN._kadrovi(0.9))
    # -- 100 izlazi iz grma: stane (A37), pogleda 104 (A174), F06, A13
    L100.matrix_world = Matrix.Translation(T(*X1)) @ Matrix.Rotation(AN._kut_korijena(L100), 4, "Z")
    L100.keyframe_insert("location", frame=K_IZLAZ - 1); L100.keyframe_insert("rotation_euler", frame=K_IZLAZ - 1)
    sakrij(L100, K_IZLAZ, False)
    k = AN.A02_hoda(L100, [T(*X1), T(*KRAJ_100)], K_IZLAZ); K["100_vani"] = k
    k = AN.A37_zaustavi_se(L100, k, trajanje=0.4)
    scn.frame_set(k); AN.A01_disi(L100, k, (scn.frame_end - k) / AN._fps(), seed=100, treptanje=False)
    glava104 = bpy.data.objects["L3_%d_ANCHOR_eyes" % LIK[104]].matrix_world.translation.copy()
    k_pog = k + 1
    glava_u(L100, glava104, k_pog, scn.frame_end, udio=0.7)
    lik3_lice.izraz(r100, "neutralan", kadar=k_pog); lik3_lice.izraz(r100, "iznenadjen", kadar=k_pog + 5)
    K["100_iznenadjen"] = k_pog + 8
    k = AN.A13_razocaranje(L100, k_pog + AN._kadrovi(0.45), trajanje=min(1.5, (scn.frame_end - k_pog - AN._kadrovi(0.45)) / AN._fps()))
    K["100_razocaran"] = k - AN._kadrovi(0.5)
    # -- 104: kad ga 100 ugleda: spori treptaj (F13) i zadovoljan izraz (F03)
    r104 = AN.rig_od(L104); k_t = k_pog + AN._kadrovi(0.1)
    lik3_lice.izraz(r104, "neutralan", kadar=k_t - 2); lik3_lice.trepni(r104, k_t, trajanje=16)
    lik3_lice.izraz(r104, "zadovoljan", kadar=k_t + 18); lik3_lice.izraz(r104, "zadovoljan", kadar=scn.frame_end)
    lik3_lice.pogled_u(r104, bpy.data.objects["L3_%d_ANCHOR_eyes" % LIK[100]].matrix_world.translation, kadar=k_t - 2)
    K["104_treptaj"] = k_t + 8; K["104_zadovoljan"] = k_t + 22
    # -- provjere (pregled 5.5)
    for b in (100, 104):
        print("EP01 sudari", b, AN.popravi_sudare(L[b]))
        rig = AN.rig_od(L[b]); naj = 0.0; dos = 0.0
        for x in ("L", "R"):
            prije = None
            for f in range(1, scn.frame_end + 1):
                scn.frame_set(f); p = rig.matrix_world @ rig.pose.bones["IK_stopalo_" + x].head
                if prije is not None and abs(p.z - prije.z) < 1e-4 and p.z < (rig.matrix_world @ rig.pose.bones["IK_stopalo_" + x].bone.head_local).z + 1e-3:
                    naj = max(naj, (p - prije).xy.length if (p - prije).xy.length < 0.05 else 0.0)
                prije = p
                if f % 4 == 0 and not rig.hide_viewport: dos = max(dos, max(v for kk, v in AN.provjera(L[b]).items() if kk != "stanje"))
        print("EP01 provjera", b, "klizanje mm/kadar", round(naj * 1000, 2), "doseg najviše cm", dos)
    print("EP01 kadrovi", K)

AN.spremi_blend("EP01_Park_Precac", KAM, mapa=OUT)

# ---------------- slike i film ----------------
im = scn.render.image_settings
if nacin == "scena":
    if hasattr(im, "media_type"): im.media_type = "IMAGE"
    im.file_format = "PNG"; scn.frame_set(1)
    likovi = [o for k in bpy.data.collections if k.name.startswith("Lik3_") for o in k.all_objects]
    for o in likovi: o.hide_render = True
    scn.render.filepath = REN + "ep01_scena_prazno_001.png"; bpy.ops.render.render(write_still=True)
    for o in likovi: o.hide_render = False
    scn.render.filepath = REN + "ep01_scena_likovi_001.png"; bpy.ops.render.render(write_still=True)
elif nacin == "radnja":
    if hasattr(im, "media_type"): im.media_type = "IMAGE"
    im.file_format = "PNG"
    sl = sorted({K["100_odmjeri"][0] + AN._kadrovi(0.45), K["100_namig"], K["100_skriven"] - 12, K["grm_trese"][0] + 40,
                 K["104_stigao"], K["100_vani"] - 10, K["100_iznenadjen"], K["104_zadovoljan"], K["100_razocaran"]})
    for f in sl:
        scn.frame_set(f); scn.render.filepath = REN + "ep01_radnja_%03d.png" % f
        bpy.ops.render.render(write_still=True)
elif nacin == "film":
    if hasattr(im, "media_type"): im.media_type = "VIDEO"
    im.file_format = "FFMPEG"
    scn.render.ffmpeg.format = "MPEG4"; scn.render.ffmpeg.codec = "H264"; scn.render.ffmpeg.constant_rate_factor = "HIGH"
    scn.render.filepath = REN + "EP01_10s_H01_C01_9x16_INT_animatic.mp4"
    bpy.ops.render.render(animation=True)
