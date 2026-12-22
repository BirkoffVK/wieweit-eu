# EP10 Labirint stupića (Video-Sprint V-10). Pred šalterom prazan cik-cak red stupića s trakom. 100 odmjeri put,
# namigne i žurno vuče kovčeg kroz cijeli prazni labirint; 104 pogleda prazan red, zaobiđe ga uz rub i stane pred
# šalter. 100 izađe iz labirinta i nađe 104 ispred sebe. Osnovna scena SC_08 se ne prepisuje.
#   blender -b SC_08_Airport.blend --python ep10_labirint_stupica.py -- scena|radnja|film|spremi [pct] [radna_mapa]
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
TRAJANJE = 10.0
s = lambda sek: 1 + AN._kadrovi(sek)
scn = bpy.context.scene
scn.eevee.taa_render_samples = 16
scn.frame_start, scn.frame_end = 1, s(TRAJANJE) - 1
KRAJ = scn.frame_end
KT.dodaj_kontakte()
for k in [k for k in bpy.data.collections if k.name.startswith("Lik3_")]:
    for o in list(k.all_objects): bpy.data.objects.remove(o, do_unlink=True)
    bpy.data.collections.remove(k)
O = bpy.data.objects
INFO = lambda *a: print("EP10", *a)
Z0 = AN.tlo(-3.0, -0.4, iznad=0.6)
W = lambda x, y: Vector((x, y, Z0))                                      # svijet (m)

# ---------------- preslagivanje: mjesto pred šalterom ----------------
for n in ("I_AE_Sjedala3", "I_AE_Sjedala3.001", "I_AE_Sjedala3_Teal", "I_IN_GrmKocka", "I_IN_GrmKocka.001", "I_AE_KolicaNiz",
          "I_AE_Stupici", "I_AE_Stupici.001", "I_AE_KoferKotaci"):
    if n in O: O[n].hide_render = O[n].hide_viewport = True
# labirint (svijet, m): tri trake uzduž x, ulaz istočno u gornju, izlaz zapadno iz donje pred šalter
X_Z, X_I = -3.8, -2.2                                                    # zapadni i istočni rub
Y_S, Y_A, Y_B, Y_J = 0.73, -0.025, -0.775, -1.55                         # sjever, zid A, zid B, jug
ZIDOVI = [((X_Z, Y_S), (X_I, Y_S)), ((X_Z, Y_J), (X_I, Y_J)),             # vanjski
          ((X_Z, Y_S), (X_Z, Y_B)), ((X_I, Y_A), (X_I, Y_J)),             # zapad (izlaz ispod Y_B otvoren), istok (ulaz iznad Y_A)
          ((-3.1, Y_A), (X_I, Y_A)), ((X_Z, Y_B), (-2.95, Y_B))]           # unutarnji: prolaz zapadno od A, istočno od B
def hexc(h): h = h.lstrip("#"); return tuple((int(h[i:i + 2], 16) / 255) ** 2.2 for i in (0, 2, 4)) + (1.0,)
def mat(ime, boja, hrap=0.5):
    m = bpy.data.materials.new(ime); m.use_nodes = True; m.diffuse_color = hexc(boja)
    pb = m.node_tree.nodes["Principled BSDF"]; pb.inputs["Base Color"].default_value = hexc(boja); pb.inputs["Roughness"].default_value = hrap
    return m
M_C, M_T = mat("EP10_Stupic", "#222428", 0.35), mat("EP10_Traka", "#2F6FD0", 0.6)
kol = bpy.data.collections.new("EP10_Labirint"); scn.collection.children.link(kol)
bm = bmesh.new(); H = 0.95 * MJ; TZ = 0.9 * MJ
def valjak(c, r, h, z0, mi):
    g = bmesh.ops.create_cone(bm, cap_ends=True, segments=12, radius1=r, radius2=r, depth=h)
    for v in g["verts"]: v.co += Vector((c[0], c[1], z0 + h / 2))
    for f in {f for v in g["verts"] for f in v.link_faces}: f.material_index = mi
def ploca(a, b, z, vis, deb, mi):
    a, b = Vector(a), Vector(b); d = b - a; L = d.length
    g = bmesh.ops.create_cube(bm, size=1.0)
    R = Matrix.Rotation(math.atan2(d.y, d.x), 3, "Z")
    for v in g["verts"]:
        v.co = R @ Vector((v.co.x * L, v.co.y * deb, v.co.z * vis)) + Vector(((a.x + b.x) / 2, (a.y + b.y) / 2, z))
    for f in {f for v in g["verts"] for f in v.link_faces}: f.material_index = mi
stupovi = set()
for a, b in ZIDOVI:
    a, b = Vector(a), Vector(b); n = max(1, round((b - a).length / 0.8))
    for i in range(n + 1): stupovi.add(tuple(round(v, 3) for v in a.lerp(b, i / n)))
    for i in range(n):
        p, q = a.lerp(b, i / n), a.lerp(b, (i + 1) / n); u = (q - p).normalized() * 0.035
        ploca(p + u, q - u, Z0 + TZ, 0.05 * MJ, 0.008, 1)
for c in stupovi:
    valjak(c, 0.16 * MJ, 0.03 * MJ, Z0, 0); valjak(c, 0.03 * MJ, H - 0.035 * MJ, Z0 + 0.03 * MJ, 0); valjak(c, 0.045 * MJ, 0.05 * MJ, Z0 + H - 0.005 * MJ, 0)
me = bpy.data.meshes.new("EP10_Labirint"); bm.to_mesh(me); bm.free(); me.materials.append(M_C); me.materials.append(M_T)
kol.objects.link(bpy.data.objects.new("EP10_Labirint", me))
INFO("stupića", len(stupovi))

# ---------------- likovi ----------------
LIK = {100: 100, 104: 127}
L = {u: lik3_uvezi.uvezi_lika(b, scena=scn)[0] for u, b in LIK.items()}
L100, L104 = L[100], L[104]
for k in L.values(): AN._mjere(k)
POC_100 = (-1.45, 0.35)                                                  # pred ulazom, gleda -x (u labirint)
PUT_100 = [(-1.45, 0.35), (-3.45, 0.35), (-3.45, -0.40), (-2.55, -0.40), (-2.55, -1.15), (-3.95, -1.15)]
POC_104 = (-2.9, 1.15); PUT_104 = [(-2.9, 1.15), (-4.2, 1.15), (-4.2, -1.15)]   # uz sjeverni rub, pa pred šalter
L100.matrix_world = Matrix.Translation(W(*POC_100)) @ Matrix.Rotation(math.radians(-90), 4, "Z")
L104.matrix_world = Matrix.Translation(W(*POC_104)) @ Matrix.Rotation(math.radians(-90), 4, "Z")
dulj = lambda P: sum((Vector(P[i + 1]) - Vector(P[i])).length for i in range(len(P) - 1))
INFO("put 100 kroz labirint %.2f m, put 104 uz rub %.2f m" % (dulj(PUT_100), dulj(PUT_104)))
with bpy.data.libraries.load(D + "kitovi/AE_Kit.blend", link=True, relative=True) as (src, dst): dst.collections = ["AE_KoferKotaci"]
KOFER = bpy.data.objects.new("EP10_Kofer_100", None); KOFER.instance_type = "COLLECTION"; KOFER.instance_collection = dst.collections[0]
KOFER.scale = (MJ,) * 3; KOFER.location = W(-1.2, 0.55); scn.collection.objects.link(KOFER)

# ---------------- kamera 9:16 ----------------
def kamera(ime, lens, loc, cilj):
    cd = bpy.data.cameras.new(ime); cd.lens = lens; cd.clip_end = 2000
    c = bpy.data.objects.new("CAM_EP10_" + ime, cd); scn.collection.objects.link(c)
    c.location = loc; c.rotation_euler = (Vector(cilj) - c.location).to_track_quat("-Z", "Y").to_euler(); return c
KAM = kamera("9x16_Labirint", 22, Vector((-0.6, -0.4, 2.3)), Vector((-3.4, -0.45, 0.15)))
scn.camera = KAM; scn.render.resolution_x, scn.render.resolution_y = 1080, 1920; scn.render.resolution_percentage = pct
K = {}

def zaobli(P, r=0.32, n=6):
    """20. 12.: zavoji puta zaobljeni (luk), da se lik okreće postupno, a ne za 90° u dvije sličice"""
    P = [Vector(p) for p in P]; out = [P[0]]
    for i in range(1, len(P) - 1):
        a, b, c = P[i - 1], P[i], P[i + 1]
        ra = min(r, (b - a).length / 2); rc = min(r, (c - b).length / 2)
        p0 = b + (a - b).normalized() * ra; p2 = b + (c - b).normalized() * rc
        for j in range(n + 1):
            t = j / n; out.append((1 - t) ** 2 * p0 + 2 * (1 - t) * t * b + t * t * p2)
    out.append(P[-1]); return [(p.x, p.y) for p in out]

def ubrzaj(objs, t0, t1, faktor):
    """ključeve između t0 i t1 zbije (faktor < 1 = brže), kasnije pomakne naprijed; vrati novi t1"""
    for o in objs:
        for fc in AN._fcurves(o):
            for kp in fc.keyframe_points:
                x = kp.co.x
                if x <= t0: continue
                nx = t0 + (x - t0) * faktor if x <= t1 else x - (t1 - t0) * (1 - faktor)
                dx = nx - x; kp.co.x = nx; kp.handle_left.x += dx; kp.handle_right.x += dx
            fc.update()
    return round(t0 + (t1 - t0) * faktor)

def gledaju_se(a, b, f0, f1, korak=6):
    """20. 12.: dok prolaze, likovi se gledaju (glava i oči)"""
    for f in range(f0, f1 + 1, korak):
        scn.frame_set(f)
        for x, y in ((a, b), (b, a)):
            r = AN.rig_od(L[x]); c = O["L3_%d_ANCHOR_eyes" % LIK[y]].matrix_world.translation.copy()
            AN.A174_gledaj(L[x], c, glava=0.6, najvise=60.0, kadar=f); r.pose.bones["glava"].keyframe_insert("rotation_euler", frame=f)
            lik3_lice.pogled_u(r, c, kadar=f)

def glava_u(korijen, tocka, f0, f1, udio=0.6):
    rig = AN.rig_od(korijen); AN._ocisti(rig, ("glava",), f0, f1)
    for f in (f0, f1):
        scn.frame_set(f); AN.A174_gledaj(korijen, tocka, glava=udio, kadar=f)
        rig.pose.bones["glava"].keyframe_insert("rotation_euler", frame=f)

if nacin != "scena":
    r100, r104 = AN.rig_od(L100), AN.rig_od(L104)
    # -- 100: odmjeri put (A178) desnom, namigne (F12), žurno kroz labirint s kovčegom u lijevoj (A31)
    AN.A01_disi(L100, 1, 2.5, seed=100, treptanje=False)
    k = AN.A178_odmjeri(L100, W(-3.45, -0.4) + Vector((0, 0, 0.5)), s(0.2), trajanje=0.85, ruka="R"); K["100_odmjeri"] = s(0.2)
    k_nam = k + AN._kadrovi(0.1)
    lik3_lice.namigni(r100, k_nam, strana=L100["odmjeri_oko"], trajanje=12, osmijeh=0.7); K["100_namig"] = k_nam + 4
    k_h = k_nam + 12; k = AN.A02_hoda(L100, [W(*p) for p in zaobli(PUT_100)], k_h, brzina=1.4, zauzeta="L")
    k = ubrzaj([L100, r100], k_h + (k - k_h) // 3, k, 0.7); K["100_izasao"] = k     # pokušava ubrzati
    k = AN.A37_zaustavi_se(L100, k, trajanje=0.35)
    scn.frame_set(k); AN.A01_disi(L100, k, max(0.1, (KRAJ - k) / AN._fps()), seed=100, treptanje=False)
    # -- 104: krene kad je 100 u prvoj traci, pogleda prazan red (A174), ravno uz rub do šaltera (A02, A37)
    k0 = K["100_namig"] + AN._kadrovi(0.3)
    scn.frame_set(1); AN.A01_disi(L104, 1, (k0 - 1) / AN._fps(), seed=104, treptanje=False)
    glava_u(L104, W(-3.0, -0.4) + Vector((0, 0, 0.3)), k0 - AN._kadrovi(0.7), k0, udio=0.7)
    k = AN.A02_hoda(L104, [W(*p) for p in zaobli(PUT_104)], k0, brzina=1.3); K["104_salter"] = k
    k = AN.A37_zaustavi_se(L104, k, trajanje=0.4)
    k = AN.A20_okreni_se(L104, W(-5.0, -1.15), k + 2, trajanje=0.5)
    scn.frame_set(k); AN.A01_disi(L104, k, max(0.1, (KRAJ - k) / AN._fps()), seed=104, treptanje=False)
    gledaju_se(100, 104, k0, min(K["100_izasao"], K["104_salter"]) - 4)
    # -- kraj: 100 vidi 104 pred sobom (F06, A13); 104 zadovoljna (F13, F03)
    k_pog = min(KRAJ - AN._kadrovi(2.0), K["100_izasao"] + AN._kadrovi(0.3))
    lik3_lice.pogled_u(r100, O["L3_%d_ANCHOR_eyes" % LIK[104]].matrix_world.translation, kadar=k_pog)
    lik3_lice.izraz(r100, "neutralan", kadar=k_pog); lik3_lice.izraz(r100, "iznenadjen", kadar=k_pog + 5)
    AN.A13_razocaranje(L100, k_pog + AN._kadrovi(0.45), trajanje=min(1.5, (KRAJ - k_pog - AN._kadrovi(0.45)) / AN._fps()))
    k_t = K["104_salter"] + AN._kadrovi(0.3)
    lik3_lice.trepni(r104, k_t, trajanje=16); lik3_lice.izraz(r104, "zadovoljan", kadar=k_t + 18)
    AN.A31_vuci_kofer(L100, KOFER, 1, KRAJ, ruka="L", povecanje=0.8)
    for b in (100, 104): INFO("sudari", b, AN.popravi_sudare(L[b], predmeti=[]))
    AN.A31_vuci_kofer(L100, KOFER, 1, KRAJ, ruka="L", povecanje=0.8, saka_postoji=True)
    INFO("kadrovi", K)

AN.spremi_blend("EP10_Aerodrom_Labirint", [("9x16", KAM, (1080, 1920))], mapa=OUT)

im = scn.render.image_settings
if nacin in ("scena", "radnja"):
    if hasattr(im, "media_type"): im.media_type = "IMAGE"
    im.file_format = "PNG"
    sl = [1] if nacin == "scena" else sorted({1, K["100_namig"], s(4.0), s(6.0), K["104_salter"], K["100_izasao"], KRAJ})
    for f in sl:
        scn.frame_set(f); scn.render.filepath = REN + "ep10_%s_%03d.png" % (nacin, f); bpy.ops.render.render(write_still=True)
elif nacin == "film":
    if hasattr(im, "media_type"): im.media_type = "VIDEO"
    im.file_format = "FFMPEG"
    scn.render.ffmpeg.format = "MPEG4"; scn.render.ffmpeg.codec = "H264"; scn.render.ffmpeg.constant_rate_factor = "HIGH"
    scn.render.filepath = REN + "EP10_10s_H01_C01_9x16_INT_animatic.mp4"
    bpy.ops.render.render(animation=True)
