# EP14 Gost za šankom (Video-Sprint V-14). Na šanku muffin; gost (903) se propne uz šank - ne vidi. Donese kutiju,
# popne se: oči tik iznad ruba. Siđe, donese drugu kutiju, stavi je na prvu, popne se dvaput - glava visoko iznad
# bariste (104). Gost mrda ušima, barista se smiješi. 20. 12.: kutije od početka u sceni (A146-A148, A185-A187).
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
# v6 (Kresimir): mali stoji na kraju šanka (+y, šank x 2,28…2,83, y -1,0…2,24) i gleda u pult (-y).
# Lokalni okvir malog: N = naprijed (u pult), LV = lijevo; W(a, b, z) = GOST + a*N + b*LV
Y0 = 2.52
GOST = Vector((2.555, Y0, 0.0)); N = Vector((0, -1, 0)); LV = Vector((-N.y, N.x, 0)); YAW = math.atan2(N.y, N.x)
W = lambda a, b, z=0.0: GOST + N * a + LV * b + Vector((0, 0, z))
MUF = W(0.42, 0, PLOCA + 0.001)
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
BAR = Vector((3.03, 1.95, 0.0)); sb = GOST - BAR                          # šankerica na rubu šanka, okrenuta prema malom
L104.matrix_world = Matrix.Translation(BAR) @ Matrix.Rotation(math.atan2(sb.y, sb.x) + math.pi / 2 + math.radians(20), 4, "Z")   # v7: 20° na njenu lijevu stranu
oci = lambda b: O["L3_%d_ANCHOR_eyes" % LIK[b]].matrix_world.translation.copy()
L903.matrix_world = Matrix.Translation(GOST) @ Matrix.Rotation(YAW + math.pi / 2, 4, "Z")    # gleda u pult
bpy.context.view_layer.update(); OCI903 = oci(903).z; OCI104 = oci(104).z
# 20. 12. (Kresimir): bez postolja iz ničega. Dvije kutije stoje sa strane od početka (svoj materijal); 903 donese
# prvu, popne se i pokuša vidjeti (oči tik iznad ruba), siđe, donese drugu, stavi je na prednju polovicu prve
# (stražnja polovica je stepenica) i popne se dvaput - glava visoko iznad bariste.
H1 = PLOCA + 0.03 - OCI903
H2 = 0.23                                                                   # v5 (Kresimir): druga kutija leži vodoravno - dovoljno
D1, D2, SIR = 0.40, 0.25, 0.34                                         # v8: uže kutije - male ruke ih obuhvate
M_P = mat("EP14_Kutija", (0.62, 0.45, 0.28), 0.8)
# 20. 12. v3 (Kresimir): kutije iza malog (dalje od kamere) - donosi ih prema kameri, lice mu se vidi
# v4 (Kresimir): kutije uz šank (prednja ploha šanka x = 2,28), dalje od kamere; mali ih donosi prema kameri
# v7 (Kresimir): kutije uz prednju plohu pulta (x 2,28), odmah ispod kraja; slaže ih 4 cm od kraja pulta (y 2,24)
K1 = tijelo("EP14_Kutija_1", kutija(D1, SIR, H1), M_P, Vector((2.24 - SIR / 2, 1.85, 0.0)))
K2 = tijelo("EP14_Kutija_2", kutija(D2, SIR - 0.02, H2), M_P, Vector((2.24 - (SIR - 0.02) / 2, 1.85 - D1 / 2 - 0.04 - D2 / 2, 0.0)))
K1.rotation_euler.z = YAW; K2.rotation_euler.z = YAW
PB = (Y0 - 2.24 - 0.04 - D1 / 2) * -1.0                                  # pomak hrpe naprijed od GOST (prednja ploha 4 cm od pulta)
B1 = W(PB, 0); B2 = W(PB + D2 / 2, 0, H1)
VRH1 = W(PB, 0, H1); VRH_A = W(PB - D1 / 4 - 0.055, 0, H1); VRH_B = W(PB + D2 / 2, 0, H1 + H2)
INFO("oči 903 %.3f, oči 104 %.3f, kutija 1 %.3f, kutija 2 %.3f" % (OCI903, OCI104, H1, H2))
T = lambda x, y: Vector((x, y, AN.tlo(x, y, iznad=0.6, bez=(K1, K2))))
TV = lambda v: T(v.x, v.y)
for kt in (K1, K2): kt.keyframe_insert("location", frame=1); kt.keyframe_insert("rotation_euler", frame=1)

# ---------------- kamere 9:16 (originalne; čista scena ima svoju kameru) ----------------
def kamera(ime, lens, loc, cilj):
    cd = bpy.data.cameras.new(ime); cd.lens = lens; cd.clip_start = 0.02; cd.clip_end = 2000
    c = bpy.data.objects.new("CAM_EP14_" + ime, cd); scn.collection.objects.link(c)
    c.location = loc; c.rotation_euler = (Vector(cilj) - Vector(loc)).to_track_quat("-Z", "Y").to_euler(); return c
KAM_S = kamera("1_Sank", 32, Vector((2.62, Y0 + 1.1, PLOCA + 0.2)), Vector((2.2, Y0 - 0.1, PLOCA + 0.15)))
KAM_B = kamera("2_Bocno", 20, Vector((0.55, Y0 - 2.4, 1.15)), Vector((1.6, Y0, 0.75)))
KAM_L = kamera("3_Lica", 20, Vector((2.5, Y0 + 1.35, 1.5)), Vector((2.5, Y0, 1.35)))
_l0, _c0 = Vector((0.6, 1.3, 1.35)), Vector((2.6, 2.25, 0.85)); _d = (_c0 - _l0).normalized(); _r = _d.cross(Vector((0, 0, 1))).normalized()
KAM_0 = kamera("0_Cijela", 18, _l0 - _d * 1.2 - _r * 0.25, _c0 - _r * 0.25)   # v9: šire (Kresimirovo označeno područje), malo ulijevo
KAM_0.data.sensor_fit = "VERTICAL"; KAM_0.data.sensor_height = 24.0
scn.camera = KAM_0; scn.render.resolution_x, scn.render.resolution_y = 1080, 1920; scn.render.resolution_percentage = pct
K = {}

def glava(korijen, tocka, f, udio=0.7):
    rig = AN.rig_od(korijen); scn.frame_set(f); AN.A174_gledaj(korijen, tocka, glava=udio, kadar=f)
    rig.pose.bones["glava"].keyframe_insert("rotation_euler", frame=f)

if nacin != "scena":
    import emocije as EM
    r903, r104 = AN.rig_od(L903), AN.rig_od(L104)
    smjer = lambda a, b: (b - a)
    # v9 (Kresimir): okret postepeno - trajanje po kutu (180° = 1 s), na svakom uglu puta stane i okrene se
    def okret(cilj, k):
        scn.frame_set(k); P = L903.matrix_world.translation; fw = L903.matrix_world.to_3x3() @ Vector((0, -1, 0))
        sm = Vector(cilj) - P; d = abs((math.atan2(sm.y, sm.x) - math.atan2(fw.y, fw.x) + math.pi) % (2 * math.pi) - math.pi)
        if d < math.radians(8) or sm.length < 0.02: return k
        return AN.A20_okreni_se(L903, cilj, k, trajanje=0.3 + 0.7 * d / math.pi)
    def idi(tocke, k, **kw):
        for p, q in zip(tocke, tocke[1:]):
            k = okret(q, k); k = AN.A02_hoda(L903, [p, q], k + 1, **kw)
        return k
    # v8 (Kresimir): svaki korak malog ima svoju emociju; putevi obilaze hrpu i ugao pulta
    E = lambda ime, st, od, do, **kw: EM.emocija(L903, ime, st, od=od, do=max(od + 2, do), **kw)
    XP = 1.98                                                             # staza uz pult (pult x 2,28, hrpa x od 2,33)
    # 1. dođe do pulta - veseli se muffinu
    START = TV(W(-1.1, 0.3)); sm0 = GOST - START
    L903.matrix_world = Matrix.Translation(START) @ Matrix.Rotation(math.atan2(sm0.x, -sm0.y), 4, "Z")
    k = idi([START, T(GOST.x, GOST.y)], 4); k = okret(GOST + N, k + 1)
    E("veseo", "slab", 4, k, glava=False)
    # 2. na prstima - ne vidi
    kp = k + 4
    k = AN.A187_propni_se(L903, kp, trajanje=0.35, do=kp + AN._kadrovi(1.3), udio=0.17); K["prsti"] = kp
    glava(L903, CILJ_MUF, kp + 2, 0.8); lik3_lice.pogled_u(r903, CILJ_MUF, kadar=kp + 2)
    E("fokus", "srednji", kp, k - 6, glava=False)
    E("razocaran", "srednji", k - 4, k + AN._kadrovi(0.8))
    # 3. sjeti se kutija (aha)
    k_aha = k + AN._kadrovi(0.8); k = okret(TV(W(-0.1, 0.4)), k_aha)
    E("iznenadjen", "srednji", k_aha, k + 6, glava=False)
    # 4. po prvu kutiju (oko ugla pulta)
    P1s = TV(K1.location - N * (D1 / 2 + 0.24))
    k_h = k + 1; k = idi([T(GOST.x, GOST.y), T(XP, GOST.y + 0.1), P1s], k_h, brzina=1.2)
    k = okret(K1.location, k + 1)
    E("fokus", "srednji", k_h, k, glava=False)
    # 5. digne prvu - napor
    k_p = k + 2; k = AN.A147_podigni_predmet(L903, K1, k_p); K["kutija1_gore"] = k
    E("ljut", "srednji", k_p, k, glava=False)
    # 6. nosi je do mjesta uz kraj pulta
    Sp1 = TV(B1 - N * (D1 / 2 + 0.24))
    k0 = k; k = okret(Sp1, k + 1)
    k = idi([P1s, T(XP, Sp1.y), Sp1], k + 1, brzina=0.9, njihanje_ruku=0.0); k = okret(B1 + N, k + 1)
    AN.A146_nosi_predmet(L903, K1, k0, k)
    E("fokus", "jak", k0 + 1, k, glava=False)
    # 7. spusti - zadovoljan
    k_s = k + 1; k = AN.A148_spusti_predmet(L903, K1, B1, k_s); K["kutija1_dolje"] = k
    E("veseo", "srednji", k_s + 8, k + 3, glava=False)
    # 8. popne se - koncentriran
    k_c = k + 4; k = AN.A185_penji_se_na(L903, VRH1, k_c); K["popeo1"] = k
    E("fokus", "jak", k_c, k, glava=False)
    # 9. gleda, propne se - ne vidi ni sad
    glava(L903, CILJ_MUF, k + 2, 0.8); lik3_lice.pogled_u(r903, CILJ_MUF, kadar=k + 2)
    E("fokus", "srednji", k + 1, k + AN._kadrovi(1.0), cilj=CILJ_MUF)
    k = AN.A187_propni_se(L903, k + AN._kadrovi(1.0), trajanje=0.3, do=k + AN._kadrovi(1.8), udio=0.135)
    E("razocaran", "jak", k, k + AN._kadrovi(0.9)); K["pokusaj1"] = k
    # 10. siđe - rezigniran
    k_d = k + AN._kadrovi(0.9); k = AN.A186_sidji_s(L903, Sp1, k_d); K["sisao"] = k
    E("rezigniran", "srednji", k_d + 2, k + 4, glava=False)
    # 11. ne odustaje - po drugu kutiju (uz pult, mimo hrpe)
    P2s = TV(K2.location - N * (D2 / 2 + 0.24))
    k_h2 = k + 2
    k = okret(T(XP, Sp1.y), k_h2)
    k = idi([Sp1, T(XP, Sp1.y), P2s], k + 1, brzina=1.2); k = okret(K2.location, k + 1)
    E("ljut", "slab", k_h2, k, glava=False)
    # 12. digne drugu - napor
    k_p = k + 2; k = AN.A147_podigni_predmet(L903, K2, k_p); K["kutija2_gore"] = k
    E("ljut", "srednji", k_p, k, glava=False)
    # 13. nosi je natrag
    Sp2 = TV(B1 - N * (D1 / 2 + 0.16))
    k0 = k; k = okret(T(XP, Sp2.y + 0.1), k + 1)
    k = idi([P2s, T(XP, Sp2.y + 0.1), Sp2], k + 1, brzina=0.9, njihanje_ruku=0.0); k = okret(B1 + N, k + 1)
    AN.A146_nosi_predmet(L903, K2, k0, k)
    E("fokus", "jak", k0 + 1, k, glava=False)
    # 14. stavi je na prvu - nada
    k_s = k + 1; k = AN.A148_spusti_predmet(L903, K2, B2, k_s); K["kutija2_na_prvoj"] = k
    E("veseo", "slab", k_s + 8, k + 3, glava=False)
    # 15. dvaput gore: stepenica (stražnja polovica prve), pa druga kutija
    k_c = k + 4; k = AN.A185_penji_se_na(L903, VRH_A, k_c, trajanje=1.4)
    E("fokus", "jak", k_c, k, glava=False)
    k_c2 = k + 2; k = AN.A185_penji_se_na(L903, VRH_B, k_c2, trajanje=1.4); K["popeo2"] = k
    E("iznenadjen", "slab", k_c2, k - 1, glava=False)                         # skoro gore - napeto
    # 16. vidi muffin - oduševljen, pa pogleda šankericu i smije se
    glava(L903, CILJ_MUF, k + 2, 0.9); lik3_lice.pogled_u(r903, CILJ_MUF, kadar=k + 2)
    E("odusevljen", "jak", k + 1, k + AN._kadrovi(1.2), cilj=CILJ_MUF)
    scn.frame_set(k + AN._kadrovi(1.3)); o104 = oci(104)
    E("veseo", "jak", k + AN._kadrovi(1.3), k + AN._kadrovi(2.5), cilj=o104)
    k_u = k + AN._kadrovi(0.6); lik3_lice.mrdni_usima(r903, k_u); K["903_usi"] = k_u
    KRAJ = k + AN._kadrovi(2.6); scn.frame_end = KRAJ
    # barista: prati gosta pogledom (kapa, oči, pa gore), iznenađena kad ga vidi visoko, na kraju se smiješi
    AN.A01_disi(L104, 1, (KRAJ - 1) / AN._fps(), seed=104, treptanje=False)
    # v3 (Kresimir): barista očima i glavom prati malog cijelo vrijeme (svake 4 sličice), osim dok emocija vodi glavu
    E1 = (K["popeo2"] + 2, K["popeo2"] + AN._kadrovi(1.0))
    for f in range(1, KRAJ + 1, 4):
        if E1[0] - 2 <= f <= E1[1] + 2: continue
        scn.frame_set(f); c = oci(903) + Vector((0, 0, 0.04)); glava(L104, c, f, 0.6); lik3_lice.pogled_u(r104, c, kadar=f)
    EM.emocija(L104, "iznenadjen", "slab", od=K["prsti"] + 4, do=K["kutija1_gore"], glava=False)          # što to radi?
    EM.emocija(L104, "veseo", "slab", od=K["kutija1_gore"] + 2, do=K["popeo1"], glava=False)               # smiješi se
    EM.emocija(L104, "iznenadjen", "srednji", od=K["popeo1"] + 2, do=K["pokusaj1"] + AN._kadrovi(0.8), glava=False)
    EM.emocija(L104, "veseo", "srednji", od=K["sisao"], do=K["popeo2"], glava=False)
    scn.frame_set(E1[0]); EM.emocija(L104, "iznenadjen", "jak", od=E1[0], do=E1[1], cilj=oci(903))
    k_t = E1[1] + 4; lik3_lice.trepni(r104, k_t, trajanje=16)
    EM.emocija(L104, "veseo", "srednji", od=k_t + 16, do=KRAJ, glava=False)
    INFO("glave razmak (kraj) cm", round((oci(903) - oci(104)).length * 100, 1))
    INFO("kadrovi", K, "kraj", KRAJ)

AN.spremi_blend("EP14_Kafic_Gost", [("9x16_cijela", KAM_0, (1080, 1920)), ("9x16_sank", KAM_S, (1080, 1920)), ("9x16_bocno", KAM_B, (1080, 1920)), ("9x16_lica", KAM_L, (1080, 1920))], mapa=OUT)

im = scn.render.image_settings
if nacin in ("scena", "radnja"):
    if hasattr(im, "media_type"): im.media_type = "IMAGE"
    im.file_format = "PNG"
    sl = [1] if nacin == "scena" else list(range(1, KRAJ, 48))
    for f in sl:
        scn.frame_set(f); scn.camera = KAM_B
        scn.render.filepath = REN + "ep14_%s_%03d.png" % (nacin, f); bpy.ops.render.render(write_still=True)
elif nacin == "film":
    if hasattr(im, "media_type"): im.media_type = "VIDEO"
    im.file_format = "FFMPEG"
    scn.render.ffmpeg.format = "MPEG4"; scn.render.ffmpeg.codec = "H264"; scn.render.ffmpeg.constant_rate_factor = "HIGH"
    scn.render.filepath = REN + "EP14_10s_H01_C01_9x16_INT_animatic.mp4"
    bpy.ops.render.render(animation=True)
