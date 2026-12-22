# EP14 KRUG 2 (22. 12., Geminijev pregled MP4): muffin 45 % veći; cijeli film 27,5 s (hodanje i nošenje 40 % kraće, ostalo
# ravnomjerno); kutije spušta licem ukoso prema pultu (prije leđima kameri).
#   blender -b SC_06_Cafe_Interior.blend --python ep14_gost_krug2.py -- spremi 50 "<Video -2 krug>/_rad"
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
VEL_MUF = 1.45
for n_ in ("EP14_Tanjuric", "EP14_Muffin_Kosarica", "EP14_Muffin_Kapica"): O[n_].scale = (VEL_MUF,) * 3     # ishodište na pultu
CILJ_MUF = MUF + Vector((0, 0, 0.06 * VEL_MUF))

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
D1, D2, SIR = 0.36, 0.25, 0.36                                         # v13: prva kvadratna (spusti je postrance, bez zakretanja)
M_P = mat("EP14_Kutija", (0.62, 0.45, 0.28), 0.8)
# 20. 12. v3 (Kresimir): kutije iza malog (dalje od kamere) - donosi ih prema kameri, lice mu se vidi
# v4 (Kresimir): kutije uz šank (prednja ploha šanka x = 2,28), dalje od kamere; mali ih donosi prema kameri
# v7 (Kresimir): kutije uz prednju plohu pulta (x 2,28), odmah ispod kraja; slaže ih 4 cm od kraja pulta (y 2,24)
K1 = tijelo("EP14_Kutija_1", kutija(D1, SIR, H1), M_P, Vector((2.24 - SIR / 2, 1.85, 0.0)))
# v15 (Kresimir): druga kutija zakrenuta za 90° - mali je digne licem prema pultu-kraju i nosi natrag najkraćim putem;
# kad je spusti stojeći postrance (licem +x), legne točno na svoje mjesto (uža strana uz pult)
K2 = tijelo("EP14_Kutija_2", kutija(D2, SIR - 0.02, H2), M_P, Vector((2.24 - D2 / 2, 1.85 - D1 / 2 - 0.04 - (SIR - 0.02) / 2, 0.0)))
K1.rotation_euler.z = YAW; K2.rotation_euler.z = YAW + math.pi / 2
PB = (Y0 - 2.24 - 0.04 - D1 / 2) * -1.0                                  # pomak hrpe naprijed od GOST (prednja ploha 4 cm od pulta)
B1 = W(PB, 0); B2 = W(PB + D2 / 2, 0, H1)
VRH1 = W(PB, 0, H1); VRH_B = W(PB + D2 / 2, 0, H1 + H2)
VRH_A = W(PB - D1 / 4 - 0.055, 0, H1)                                     # stražnji dio prve (stopala ne udaraju u drugu)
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
# v16 (Kresimir): bliže - isti smjer, 0,52 m naprijed i centrirano na sve što se događa (lica, kutije, mali na vrhu);
# izračunato iz cijelog filma (svaka 3. sličica), rub 5 % - širina kadra je granica
_p0 = _l0 - _d * 1.2 - _r * 0.25; _K0 = Vector((-0.105, 1.056, 1.152))
KAM_0 = kamera("0_Cijela", 18, _K0, _K0 + (_c0 - _r * 0.25 - _p0))
KAM_0.data.sensor_fit = "VERTICAL"; KAM_0.data.sensor_height = 24.0
scn.camera = KAM_0; scn.render.resolution_x, scn.render.resolution_y = 1080, 1920; scn.render.resolution_percentage = pct
K = {}

def glava(korijen, tocka, f, udio=0.7, najvise=28.0):
    rig = AN.rig_od(korijen); scn.frame_set(f); AN.A174_gledaj(korijen, tocka, glava=udio, najvise=najvise, kadar=f)
    rig.pose.bones["glava"].keyframe_insert("rotation_euler", frame=f)

if nacin != "scena":
    import emocije as EM
    r903, r104 = AN.rig_od(L903), AN.rig_od(L104)
    smjer = lambda a, b: (b - a)
    # v10 (Kresimir): najkraći glatki put oko prepreka (pult, kutije koje ne nosi); okret postepen i od prepreke
    PULT = (2.28, 2.83, -1.0, 2.24)
    def prepreke(k, r):
        scn.frame_set(k); o = [PULT]
        for kt in (K1, K2):
            if L903.get("drzi") == kt.name: continue
            bb = [kt.matrix_world @ Vector(c) for c in kt.bound_box]
            o.append((min(p.x for p in bb), max(p.x for p in bb), min(p.y for p in bb), max(p.y for p in bb)))
        return [(a - r, b + r, c - r, d + r) for a, b, c, d in o]
    unutra = lambda p, o: o[0] < p.x < o[1] and o[2] < p.y < o[3]
    def slobodno(a, b, ob):
        n_ = max(2, int((b - a).length / 0.02))
        return not any(unutra(a.lerp(b, i / n_), o) for i in range(n_ + 1) for o in ob)
    def izlaz(p, ob):
        """točka uz p izvan svih (napuhanih) prepreka - lik smije stajati uz pult ili kutiju, ali odande prvo odmakne"""
        if not any(unutra(p, o) for o in ob): return None
        kand = []
        for o in ob:
            if unutra(p, o):
                kand += [Vector((o[0] - 0.01, p.y, 0)), Vector((o[1] + 0.01, p.y, 0)), Vector((p.x, o[2] - 0.01, 0)), Vector((p.x, o[3] + 0.01, 0))]
        kand = [c for c in kand if not any(unutra(c, o) for o in ob)]
        return min(kand, key=lambda c: (c - p).length) if kand else None
    def put(p, q, k, r):
        p, q = Vector((p.x, p.y, 0)), Vector((q.x, q.y, 0)); ob = prepreke(k, r)
        pe, qe = izlaz(p, ob), izlaz(q, ob); a0, b0 = pe or p, qe or q
        if slobodno(a0, b0, ob): sred = [a0, b0]
        else:
            vrhovi = [Vector((x, y, 0)) for o in prepreke(k, r + 0.12) for x in o[:2] for y in o[2:]]
            vrhovi = [c for c in vrhovi if not any(unutra(c, o) for o in ob)]
            najb = None
            for c in vrhovi:
                if slobodno(a0, c, ob) and slobodno(c, b0, ob):
                    L_ = (c - a0).length + (b0 - c).length
                    if najb is None or L_ < najb[0]: najb = (L_, [a0, c, b0])
            if najb is None:
                for c1 in vrhovi:
                    for c2 in vrhovi:
                        if c1 is c2: continue
                        if slobodno(a0, c1, ob) and slobodno(c1, c2, ob) and slobodno(c2, b0, ob):
                            L_ = (c1 - a0).length + (c2 - c1).length + (b0 - c2).length
                            if najb is None or L_ < najb[0]: najb = (L_, [a0, c1, c2, b0])
            if najb is None: INFO("PUT NIJE NAĐEN", p, q)
            sred = najb[1] if najb else [a0, b0]
        if pe and (pe - p).length < 0.15: sred[0] = p; pe = None           # kratki izlaz: krene ravno (bez cik-caka)
        if qe and (qe - q).length < 0.15: sred[-1] = q; qe = None
        tocke = ([p] if pe else []) + sred + ([q] if qe else [])
        tocke = [x for i, x in enumerate(tocke) if i == 0 or (x - tocke[i - 1]).length > 0.03]
        INFO("PUT", [(round(x.x, 2), round(x.y, 2)) for x in tocke])
        return tocke
    def zaobli(tocke):
        glat = [tocke[0]]                                                 # blago zaobljeni uglovi (najviše 25 cm)
        for i in range(1, len(tocke) - 1):
            a_, c_, b_ = tocke[i - 1], tocke[i], tocke[i + 1]
            rr = min(0.25, 0.45 * (c_ - a_).length, 0.45 * (b_ - c_).length)
            u1, u2 = c_ + (a_ - c_).normalized() * rr, c_ + (b_ - c_).normalized() * rr
            for j in range(7):
                s_ = j / 6; glat.append(u1 * (1 - s_) ** 2 + c_ * 2 * s_ * (1 - s_) + u2 * s_ * s_)
        glat.append(tocke[-1])
        return [T(x.x, x.y) for x in glat]
    def okret(cilj, k, od_prepreke=False):
        scn.frame_set(k); P = L903.matrix_world.translation.copy(); fw = L903.matrix_world.to_3x3() @ Vector((0, -1, 0))
        sm = Vector(cilj) - P; d = (math.atan2(sm.y, sm.x) - math.atan2(fw.y, fw.x) + math.pi) % (2 * math.pi) - math.pi
        if abs(d) < math.radians(8) or sm.length < 0.02: return k
        sm_ = None
        if od_prepreke and abs(d) > math.radians(100):                    # okreni se od pulta, ne kroz njega
            bl = Vector((min(max(P.x, PULT[0]), PULT[1]), min(max(P.y, PULT[2]), PULT[3]), P.z))
            lv = Vector((-fw.y, fw.x, 0))
            if (bl - P).length < 0.9: sm_ = -1 if (bl - P).dot(lv) > 0 else 1
        kut_ = (2 * math.pi - abs(d)) if (sm_ and d * sm_ < 0) else abs(d)
        return AN.A20_okreni_se(L903, cilj, k, trajanje=max(0.3 + 0.7 * kut_ / math.pi, 1.875 * math.degrees(kut_) / 8.0 / AN._fps()),   # v16: najviše ~8°/sl. (glava ne trza)
                                  smjer=sm_)
    # v12 (Kresimir): put je glatka krivulja (kvadratni B-spline / Bézier, Chaikin): počinje u smjeru u kojem lik gleda,
    # završava u smjeru u kojem treba stati (kraj); lik se okreće prateći krivulju, bez uglova i okreta na mjestu
    def krivulja(ctrl, n=5):
        for _ in range(n):
            nt = [ctrl[0]]
            for a_, b_ in zip(ctrl, ctrl[1:]): nt += [a_.lerp(b_, 0.25), a_.lerp(b_, 0.75)]
            nt.append(ctrl[-1]); ctrl = nt
        return ctrl
    def gleda(k):
        scn.frame_set(k); fw = L903.matrix_world.to_3x3() @ Vector((0, -1, 0)); fw.z = 0; return fw.normalized()
    def idi(p, q, k, nosi=False, kraj=None, kroz=None, **kw):
        r = 0.27 if nosi else 0.18
        tocke = put(p, q, k, r) if not kroz else [Vector((p.x, p.y, 0))] + [Vector((x[0], x[1], 0)) for x in kroz] + [Vector((q.x, q.y, 0))]
        p0 = tocke[0]; fw = gleda(k)
        d1 = Vector((tocke[1].x - p0.x, tocke[1].y - p0.y, 0)).normalized()
        kut = math.atan2(fw.x * d1.y - fw.y * d1.x, fw.dot(d1))
        if abs(kut) > math.radians(45):                                    # cilj iza leđa: prvo se okrene (postepeno) prema putu
            ost = kut - math.copysign(math.radians(15), kut)
            h_ = Matrix.Rotation(ost, 3, "Z") @ fw
            k = okret(p0 + h_, k, od_prepreke=nosi); fw = gleda(k)
        ob = prepreke(k, r - 0.07)
        qq = tocke[-1]; P0v = Vector((p0.x, p0.y, 0)); Qv = Vector((qq.x, qq.y, 0))
        def ostrina(kr):                                                  # najveća promjena smjera po metru (°/m)
            m = 0.0
            for i in range(1, len(kr) - 1):
                u1, u2 = kr[i] - kr[i - 1], kr[i + 1] - kr[i]
                if u1.length < 1e-4 or u2.length < 1e-4: continue
                m = max(m, math.degrees(u1.angle(u2, 0.0)) / max(0.01, (u1.length + u2.length) / 2))
            return m
        sred = [Vector((c.x, c.y, 0)) for c in tocke[1:-1]]
        podskupovi = ([sred] if kroz else [sred[:i] + sred[i + 1:] for i in range(len(sred))] + [sred, []]) if sred else [[]]
        najb = None
        for ss in podskupovi:
            for h in (0.55, 0.4, 0.3, 0.2, 0.12):
                c1 = ss[0] if ss else Qv; cp = ss[-1] if ss else P0v
                hs = max(0.05, min(h, 0.6 * (c1 - P0v).dot(fw)))
                ctrl = [P0v, P0v + fw * hs] + ss
                if kraj is not None:
                    inc = (Qv - cp).normalized(); kk = Vector(kraj).normalized(); kk.z = 0
                    if inc.dot(kk) < 0.5: kk = (inc + kk).normalized() if (inc + kk).length > 0.3 else inc
                    he = max(0.05, min(h, 0.6 * (Qv - cp).dot(kk)))
                    ctrl.append(Qv - kk * he)
                ctrl.append(Qv)
                kr = krivulja(ctrl)
                if any(unutra(x, o) for x in kr for o in ob if (x - kr[0]).length > 0.2 and (x - kr[-1]).length > 0.2): continue
                o_ = ostrina(kr)
                if najb is None or o_ < najb[0]: najb = (o_, kr, h, len(ss))
        if najb is None: INFO("KRIVULJA bez čistog puta - poligon"); kr = krivulja([P0v] + sred + [Qv])
        else: kr = najb[1]; INFO("KRIVULJA oštrina °/m", round(najb[0]), "h", najb[2], "vrhova", najb[3])
        return AN.A02_hoda(L903, [T(x.x, x.y) for x in kr], k + 1, **kw)
    # v8 (Kresimir): svaki korak malog ima svoju emociju; putevi obilaze hrpu i ugao pulta
    E = lambda ime, st, od, do, **kw: EM.emocija(L903, ime, st, od=od, do=max(od + 2, do), **kw)
    # v17 (Kresimir): komunikacija očima - popis pogleda malog (cilj, od, do, udio glave); upisuje se na kraju, preko
    # ostalih ključeva glave u tom rasponu, pa se glava zagladi. Cilj je točka ili funkcija (pomični cilj).
    POG = []; S = lambda s_: AN._kadrovi(s_)
    U_SANKERICU = lambda: oci(104)
    def GORE():                                                               # veselo, uzdignute glave: naprijed i gore
        scn.frame_set(scn.frame_current); fw = L903.matrix_world.to_3x3() @ Vector((0, -1, 0)); fw.z = 0
        return oci(903) + fw.normalized() * 1.0 + Vector((0, 0, 0.35))
    # 1. dođe do pulta - veseli se muffinu
    START = TV(W(-1.1, 0.3)); sm0 = GOST - START
    L903.matrix_world = Matrix.Translation(START) @ Matrix.Rotation(math.atan2(sm0.x, -sm0.y), 4, "Z")
    k = idi(START, GOST, 4, kraj=N); k = okret(GOST + N, k + 1)
    E("veseo", "jak", 4, k, glava=False)
    # 2. na prstima - ne vidi
    kp = k + 4
    k = AN.A187_propni_se(L903, kp, trajanje=0.35, do=kp + AN._kadrovi(1.3), udio=0.17); K["prsti"] = kp
    glava(L903, CILJ_MUF, kp + 2, 0.8); lik3_lice.pogled_u(r903, CILJ_MUF, kadar=kp + 2)
    E("fokus", "jak", kp, k - 6, glava=False)
    E("razocaran", "jak", k - 4, k + AN._kadrovi(0.8))
    # 3. sjeti se kutija (aha)
    # v12 (Kresimir): pogleda prema kutijama (glava i oči), pa krene prema njima
    CK = K1.location + Vector((0, 0, H1 * 0.6)); k_aha = k + AN._kadrovi(0.6); K["903_razocaran_0"] = k - 4; K["903_aha_1"] = k_aha
    for f_ in range(k_aha, k_aha + AN._kadrovi(0.9), 4):
        glava(L903, CK, f_, 0.75); lik3_lice.pogled_u(r903, CK, kadar=f_)
    k = k_aha + AN._kadrovi(0.9)
    E("iznenadjen", "jak", k_aha, k, glava=False)
    k_g = k + 2; POG.append((U_SANKERICU, k_g, k_g + S(1.0), 0.8)); K["903_gleda_nju_1"] = k_g   # smijem li?
    E("veseo", "jak", k_g, k_g + S(1.0), glava=False); k = k_g + S(1.0)
    # 4. po prvu kutiju (oko ugla pulta)
    P1s = TV(K1.location - N * (D1 / 2 + 0.24))
    k_h = k + 1; K["903_krene_1"] = k_h; k = idi(L903.matrix_world.translation.copy(), P1s, k_h, kraj=N, brzina=1.2)
    for f_ in range(k_h, k, 6):                                                # gleda u kutiju dok ide
        glava(L903, CK, f_, 0.5); lik3_lice.pogled_u(r903, CK, kadar=f_)
    k = okret(K1.location, k + 1)
    E("fokus", "jak", k_h, k, glava=False)
    # 5. digne prvu - napor
    k_p = k + 2; K["903_dize_1"] = k_p; k = AN.A147_podigni_predmet(L903, K1, k_p); K["kutija1_gore"] = k
    E("ljut", "jak", k_p, k, glava=False)
    # 6. v13 (Kresimir): kratki put - okret od pulta, kratki luk, licem prema mjestu; spusti je postrance (bez zakretanja)
    Sp1 = TV(B1 - N * (D1 / 2 + 0.24))
    k0 = k
    k_g = k + 2; POG.append((U_SANKERICU, k_g, k_g + S(1.1), 0.8)); K["903_gleda_nju_2"] = k_g   # s kutijom u rukama pogleda nju
    K["104_namig"] = k_g + S(0.35)                                            # ona mu namigne
    E("fokus", "jak", k_g, K["104_namig"] + 6, glava=False)
    E("veseo", "jak", K["104_namig"] + 8, k_g + S(1.1) + S(0.6), glava=False)
    k = k_g + S(1.1)
    CB = B1 + Vector((0, 0, 0.15))
    # 22. 12. (Gemini): stoji ukoso iza kutije (40° prema pultu) umjesto leđima kameri
    KOSO = Vector((math.cos(math.radians(-40)), math.sin(math.radians(-40)), 0))
    S1 = T(B1.x - KOSO.x * 0.47, B1.y - KOSO.y * 0.47); S2 = T(2.16, 2.76)
    k_n = k + 1; k = idi(P1s, S1, k_n, nosi=True, kraj=KOSO, brzina=0.9, njihanje_ruku=0.0)
    POG.append((CILJ_MUF, k_n + 2, k - 4, 1.0))     # v3: dok nosi gleda muffin - lice u profilu, ne potiljak
    # prije: GORE, 0.6                                    # veselo, uzdignute glave
    k = okret(B1, k + 1)
    AN.A146_nosi_predmet(L903, K1, k0, k)
    E("veseo", "jak", k_g + S(1.1) + S(0.6), k, glava=False)
    # 7. spusti - zadovoljan
    k_s = k + 1; k = AN.A148_spusti_predmet(L903, K1, B1, k_s, zakret=0.0); K["kutija1_dolje"] = k
    E("veseo", "jak", k_s + 8, k + 3, glava=False)
    # 7b. v15 (Kresimir): ostavi kutiju i odmah se penje sa strane (bez obilaženja)
    X = Vector((1, 0, 0))
    # 8. popne se - koncentriran
    k_c = k + 4; K["903_penje_1"] = k_c; k = AN.A197_penji_se_s_okretom(L903, VRH1, k_c, gleda=N); K["popeo1"] = k   # sa strane, usput se okrene prema muffinu
    E("fokus", "jak", k_c, k, glava=False)
    # 9. gleda, propne se - ne vidi ni sad
    glava(L903, CILJ_MUF, k + 2, 0.8); lik3_lice.pogled_u(r903, CILJ_MUF, kadar=k + 2)
    E("fokus", "jak", k + 1, k + AN._kadrovi(1.0), cilj=CILJ_MUF)
    k = AN.A187_propni_se(L903, k + AN._kadrovi(1.0), trajanje=0.3, do=k + AN._kadrovi(1.8), udio=0.135)
    E("razocaran", "jak", k, k + AN._kadrovi(0.9)); K["pokusaj1"] = k
    # 10. siđe u stranu (na istu stranu s koje se popeo) - rezigniran
    k_g = k + S(0.9); POG.append((U_SANKERICU, k_g, k_g + S(1.0), 0.8)); K["903_gleda_nju_3"] = k_g
    E("rezigniran", "jak", k_g, k_g + S(1.0), glava=False)
    CK2 = K2.location + Vector((0, 0, H2 * 0.6)); k_g2 = k_g + S(1.0) + 2
    POG.append((CK2, k_g2, k_g2 + S(0.8), 0.75)); K["903_gleda_kutiju_2"] = k_g2   # pa drugu kutiju - aha
    E("iznenadjen", "jak", k_g2, k_g2 + S(0.8), glava=False)
    k_d = k_g2 + S(0.8); k = AN.A198_sidji_s_okretom(L903, S1, k_d, gleda=N); K["sisao"] = k   # u stranu, licem već prema drugoj kutiji
    E("fokus", "jak", k_d + 2, k + 4, glava=False)
    # 11. ne odustaje - po drugu kutiju (najkraće, uz pult)
    P2s = TV(K2.location - N * ((SIR - 0.02) / 2 + 0.24))
    k_h2 = k + 2
    k = AN.A02_hoda(L903, [S1, P2s], k_h2, brzina=1.2)                       # već gleda prema njoj: ravno, bez obilaska
    POG.append((CK2, k_h2, k, 0.5))
    E("fokus", "jak", k_h2, k, glava=False)
    # 12. digne drugu - napor
    k_p = k + 2; K["903_dize_2"] = k_p; k = AN.A147_podigni_predmet(L903, K2, k_p); K["kutija2_gore"] = k
    E("ljut", "jak", k_p, k, glava=False)
    # 13. nosi je natrag istim najkraćim putem, stane postrance uz hrpu
    k0 = k
    k_g = k + 2; POG.append((U_SANKERICU, k_g, k_g + S(1.0), 0.95)); K["903_gleda_nju_4"] = k_g   # ona mu je skoro točno sa strane
    E("veseo", "jak", k_g + 4, k_g + S(1.0), glava=False); k = k_g + S(1.0)
    k_n = k + 1; k = idi(P2s, S2, k_n, nosi=True, kraj=KOSO, brzina=0.9, njihanje_ruku=0.0)
    POG.append((CILJ_MUF, k_n + 2, k - 4, 1.0))
    k = okret(B2, k + 1)
    AN.A146_nosi_predmet(L903, K2, k0, k)
    E("veseo", "jak", k_g + S(1.0), k, glava=False)
    # 14. stavi je na prvu (strana uz pult) - nada
    k_s = k + 1; k = AN.A148_spusti_predmet(L903, K2, B2, k_s, zakret=YAW); K["kutija2_na_prvoj"] = k
    E("veseo", "jak", k_s + 8, k + 3, glava=False)
    # 15. sa strane na slobodni dio prve, okrene se prema pultu, pa na drugu
    k_c = k + 4; K["903_penje_2"] = k_c; k = AN.A197_penji_se_s_okretom(L903, VRH_A, k_c, gleda=N, trajanje=1.6, nagib=12.0)
    E("fokus", "jak", k_c, k, glava=False)
    k_c2 = k + 2; k = AN.A185_penji_se_na(L903, VRH_B, k_c2, trajanje=1.4); K["popeo2"] = k
    E("iznenadjen", "jak", k_c2, k - 1, glava=False)                         # skoro gore - napeto
    # 16. vidi muffin - oduševljen, pa pogleda šankericu i smije se
    glava(L903, CILJ_MUF, k + 2, 0.9); lik3_lice.pogled_u(r903, CILJ_MUF, kadar=k + 2)
    E("odusevljen", "jak", k + 1, k + AN._kadrovi(1.2), cilj=CILJ_MUF); K["903_gleda_nju_5"] = k + AN._kadrovi(1.3)
    scn.frame_set(k + AN._kadrovi(1.3)); o104 = oci(104)
    E("veseo", "jak", k + AN._kadrovi(1.3), k + AN._kadrovi(2.5), cilj=o104)
    k_u = k + AN._kadrovi(0.6); lik3_lice.mrdni_usima(r903, k_u); K["903_usi"] = k_u
    KRAJ = k + AN._kadrovi(2.6); scn.frame_end = KRAJ
    for cilj, od, do, udio in POG:                                            # v17: pogledi malog
        AN._ocisti(r903, ("glava",), od - 1, do + 1)
        for f_ in list(range(od, do, 3)) + [do]:
            scn.frame_set(f_); c = cilj() if callable(cilj) else cilj
            glava(L903, c, f_, udio, najvise=70.0); lik3_lice.pogled_u(r903, c, kadar=f_)
    # barista: prati gosta pogledom (kapa, oči, pa gore), iznenađena kad ga vidi visoko, na kraju se smiješi
    AN.A01_disi(L104, 1, (KRAJ - 1) / AN._fps(), seed=104, treptanje=False)
    # v3 (Kresimir): barista očima i glavom prati malog cijelo vrijeme (svake 4 sličice), osim dok emocija vodi glavu
    E1 = (K["popeo2"] + 2, K["popeo2"] + AN._kadrovi(1.0))
    AN._ocisti(r104, ("glava",), 0, KRAJ + 1)                         # v10: disanje ne vodi glavu - inače trza
    for f in list(range(1, KRAJ + 1, 4)) + [KRAJ]:
        scn.frame_set(f); c = oci(903) + Vector((0, 0, 0.04)); glava(L104, c, f, 0.6); lik3_lice.pogled_u(r104, c, kadar=f)
    # v19 (Kresimir): na licu šankerice čita se svaki pogled i svaki postupak malog - izraz se mijenja s njim, uvijek jak.
    # (od, do, emocija) - redom kako se događa; namig i spori treptaj posebno
    def B(ime, od, do): EM.emocija(L104, ime, "jak", od=od, do=max(od + 3, do), prijelaz=4, glava=False)
    S_ = AN._kadrovi
    RAZM = []                                                                   # dok razmišlja, oči joj idu u stranu
    # Kresimirov luk: ne uspije - razočarana; smisli nešto - zamišljena; postavi prvu kutiju - vesela; opet ne uspije -
    # razočarana; druga kutija - znatiželjna; na kraju uspjeh. Između toga kratki odgovori na njegove poglede.
    B("zadovoljan", 2, K["prsti"] - 2)                                          # dolazi gost - ljubazni osmijeh
    B("iznenadjen", K["prsti"] + 2, K["903_razocaran_0"])                       # vidi samo kapu - tko je to?
    B("razocaran", K["903_razocaran_0"] + 2, K["903_aha_1"])                    # NE USPIJE - razočarana s njim
    B("razmislja", K["903_aha_1"] + 2, K["903_gleda_nju_1"]); RAZM.append((K["903_aha_1"], K["903_gleda_nju_1"]))   # SMISLI NEŠTO - zamišljena
    B("znatizeljan", K["903_gleda_nju_1"] + 2, K["903_dize_1"])                 # gleda je, krene po kutiju - što smjera?
    B("iznenadjen", K["903_dize_1"] + 2, K["104_namig"] - 2)                    # diže kutiju!
    lik3_lice.namigni(r104, K["104_namig"], strana="L", trajanje=14, osmijeh=0.9)                             # namig
    B("znatizeljan", K["104_namig"] + 15, K["kutija1_dolje"] - S_(0.6))         # nosi je - kamo s njom?
    B("veseo", K["kutija1_dolje"] - S_(0.5), K["pokusaj1"])                     # POSTAVI PRVU KUTIJU - vesela, prati penjanje
    B("razocaran", K["pokusaj1"] + 2, K["903_gleda_kutiju_2"])                  # OPET NE USPIJE - razočarana (i kad je pogleda)
    B("znatizeljan", K["903_gleda_kutiju_2"] + 2, K["903_dize_2"])              # DRUGA KUTIJA - znatiželjna
    B("iznenadjen", K["903_dize_2"] + 2, K["903_gleda_nju_4"] + 4)              # još jednu?!
    B("veseo", K["903_gleda_nju_4"] + 6, K["903_gleda_nju_4"] + S_(1.0))        # gleda je - nasmiješi mu se
    B("znatizeljan", K["903_gleda_nju_4"] + S_(1.0) + 2, K["popeo2"])           # nosi je, penje se dvaput - znatiželjna
    B("iznenadjen", E1[0], E1[1])                                               # USPJEH: sad je viši od nje!
    k_t = E1[1] + 2; lik3_lice.trepni(r104, k_t, trajanje=16)                  # sporo trepne
    B("odusevljen", k_t + 17, KRAJ)                                             # smije se s njim
    # oči ostaju na malom (emocija upiše zjenice samo na rubovima) - osim dok razmišlja
    for f in list(range(1, KRAJ + 1, 4)) + [KRAJ]:
        if any(a_ <= f <= b_ for a_, b_ in RAZM): continue
        scn.frame_set(f); lik3_lice.pogled_u(r104, oci(903) + Vector((0, 0, 0.04)), kadar=f)
    INFO("104 izrazi", sorted((v, k_) for k_, v in K.items()))
    INFO("glava trzaji prije: 903", AN.zagladi_kost(L903, "glava", 1, KRAJ, najvise=6.0), "104", AN.zagladi_kost(L104, "glava", 1, KRAJ))
    INFO("glave razmak (kraj) cm", round((oci(903) - oci(104)).length * 100, 1))
    INFO("kadrovi", K, "kraj", KRAJ)

# ---------------- 22. 12. (Gemini): 27,5 s umjesto 40 - hodanje i nošenje x0,6, ostalo ravnomjerno do cilja ----------------
if nacin != "scena":
    HOD = [(K["903_krene_1"], K["903_dize_1"]), (K["903_gleda_nju_2"] + AN._kadrovi(1.1), K["kutija1_dolje"] - AN._kadrovi(1.1)),
           (K["sisao"], K["903_dize_2"]), (K["903_gleda_nju_4"] + AN._kadrovi(1.0), K["kutija2_na_prvoj"] - AN._kadrovi(1.1))]
    W_ = sum(b_ - a_ for a_, b_ in HOD); OSTALO = (AN._kadrovi(27.5) - 0.6 * W_) / (KRAJ - 1 - W_)
    def vrijeme(x):
        y = 1 + (x - 1) * OSTALO
        for a_, b_ in HOD: y += (0.6 - OSTALO) * max(0.0, min(x, b_) - a_)
        return y
    def _krivulje(act):
        if hasattr(act, "layers"):
            for ly in act.layers:
                for st in ly.strips:
                    for cb in getattr(st, "channelbags", []): yield from cb.fcurves
        else: yield from act.fcurves
    for act in [a for a in bpy.data.actions if a.library is None]:
        for fc in _krivulje(act):
            for kp in fc.keyframe_points:
                for p in (kp.co, kp.handle_left, kp.handle_right): p.x = vrijeme(p.x)
            fc.update()
    KRAJ = int(round(vrijeme(KRAJ))); scn.frame_end = KRAJ
    INFO("sažeto: hod x0.6 (%d sl.), ostalo x%.2f, KRAJ %d = %.1f s" % (W_, OSTALO, KRAJ, KRAJ / AN._fps()))

import finalni; finalni.povezi()                                         # 21. 12.: finalni modeli (KATALOG_FINALNIH.md)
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
