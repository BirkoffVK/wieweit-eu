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
D1, D2, SIR = 0.36, 0.25, 0.36                                         # v13: prva kvadratna (spusti je postrance, bez zakretanja)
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
    # v14 (Kresimir): okret tijela najviše 2° po sličici - i na mjestu i u hodu
    OMEGA = math.radians(2.0)
    def okret_kadrova(deg):                                               # A20: tijelo se okreće u 80 % trajanja, glatko (vrh 1,5x)
        return max(6, int(math.ceil(1.875 * deg / math.degrees(OMEGA))) + 1)
    def okret(cilj, k, od_prepreke=False, smjer=None):
        scn.frame_set(k); P = L903.matrix_world.translation.copy(); fw = L903.matrix_world.to_3x3() @ Vector((0, -1, 0))
        sm = Vector(cilj) - P; d = (math.atan2(sm.y, sm.x) - math.atan2(fw.y, fw.x) + math.pi) % (2 * math.pi) - math.pi
        if abs(d) < math.radians(3) or sm.length < 0.02: return k
        sm_ = smjer
        if sm_ is None and od_prepreke and abs(d) > math.radians(100):    # okreni se od pulta, ne kroz njega
            bl = Vector((min(max(P.x, PULT[0]), PULT[1]), min(max(P.y, PULT[2]), PULT[3]), P.z))
            lv = Vector((-fw.y, fw.x, 0))
            if (bl - P).length < 0.9: sm_ = -1 if (bl - P).dot(lv) > 0 else 1
        kut_ = (2 * math.pi - abs(d)) if (sm_ and d * sm_ < 0) else abs(d)
        return AN.A20_okreni_se(L903, cilj, k, trajanje=okret_kadrova(math.degrees(kut_)) / AN._fps(), smjer=sm_)
    # v14 (Kresimir): najkraći put uz zadani najveći zavoj = Dubinsov put (luk - ravno - luk) od položaja i smjera
    # lika do cilja i smjera dolaska; polumjer R = brzina / (2° po sličici). Ako udari u prepreku: preko jedne
    # međutočke; prije hoda smije se okrenuti na mjestu (isto 2°/sl.) ako je tako ukupno brže.
    def m2p(x): return x % (2 * math.pi)
    def gleda(k):
        scn.frame_set(k); fw = L903.matrix_world.to_3x3() @ Vector((0, -1, 0)); fw.z = 0; return fw.normalized()
    def dubins(x0, y0, t0, x1, y1, t1, R):
        dx, dy = x1 - x0, y1 - y0; Dd = math.hypot(dx, dy); d = Dd / R; th = math.atan2(dy, dx)
        al, be = m2p(t0 - th), m2p(t1 - th); sa, sb, ca, cb = math.sin(al), math.sin(be), math.cos(al), math.cos(be); cab = math.cos(al - be)
        out = []
        p2 = 2 + d * d - 2 * cab + 2 * d * (sa - sb)
        if p2 >= 0:
            tmp = math.atan2(cb - ca, d + sa - sb); out.append(("LSL", m2p(-al + tmp), math.sqrt(p2), m2p(be - tmp)))
        p2 = 2 + d * d - 2 * cab + 2 * d * (sb - sa)
        if p2 >= 0:
            tmp = math.atan2(ca - cb, d - sa + sb); out.append(("RSR", m2p(al - tmp), math.sqrt(p2), m2p(-be + tmp)))
        p2 = -2 + d * d + 2 * cab + 2 * d * (sa + sb)
        if p2 >= 0:
            p = math.sqrt(p2); tmp = math.atan2(-ca - cb, d + sa + sb) - math.atan2(-2.0, p); out.append(("LSR", m2p(-al + tmp), p, m2p(-be + tmp)))
        p2 = -2 + d * d + 2 * cab - 2 * d * (sa + sb)
        if p2 >= 0:
            p = math.sqrt(p2); tmp = math.atan2(ca + cb, d - sa - sb) - math.atan2(2.0, p); out.append(("RSL", m2p(al - tmp), p, m2p(be - tmp)))
        tmp = (6 - d * d + 2 * cab + 2 * d * (sa - sb)) / 8
        if abs(tmp) <= 1:
            p = m2p(2 * math.pi - math.acos(tmp)); tt = m2p(al - math.atan2(ca - cb, d - sa + sb) + p / 2); out.append(("RLR", tt, p, m2p(al - be - tt + p)))
        tmp = (6 - d * d + 2 * cab + 2 * d * (sb - sa)) / 8
        if abs(tmp) <= 1:
            p = m2p(2 * math.pi - math.acos(tmp)); tt = m2p(-al - math.atan2(ca - cb, d + sa - sb) + p / 2); out.append(("LRL", tt, p, m2p(m2p(be) - al - tt + p)))
        return [(R * (a_ + b_ + c_), vr, (a_, b_, c_)) for vr, a_, b_, c_ in out]
    def dubins_tocke(x0, y0, t0, vr, seg, R, ds=0.01):
        x, y, th = x0, y0, t0; pts = [(x, y, th)]
        for ch, ln in zip(vr, seg):
            L_ = ln * R if ch != "S" else ln * R; n_ = max(1, int(L_ / ds)); s_ = L_ / n_
            for _ in range(n_):
                if ch == "S": x += s_ * math.cos(th); y += s_ * math.sin(th)
                else:
                    sg = 1 if ch == "L" else -1; th2 = th + sg * s_ / R
                    x += R * sg * (math.sin(th2) - math.sin(th)); y += -R * sg * (math.cos(th2) - math.cos(th)); th = th2
                pts.append((x, y, th))
        return pts
    def najkraci(x0, y0, t0, x1, y1, t1, R):
        """sve valjane Dubinsove varijante (provjereno: kraj se poklapa), od najkraće"""
        r_ = []
        for L_, vr, seg in dubins(x0, y0, t0, x1, y1, t1, R):
            pts = dubins_tocke(x0, y0, t0, vr, seg, R, ds=0.03)
            if math.hypot(pts[-1][0] - x1, pts[-1][1] - y1) < 0.03: r_.append((L_, vr, seg))
        return sorted(r_)
    def cisto(pts, ob_t, ob_k, nosi, poc, kraj_):
        for x, y, th in pts[::2]:
            v = Vector((x, y, 0))
            if (v - poc).length > 0.2 and (v - kraj_).length > 0.2 and any(unutra(v, o) for o in ob_t): return False
            if nosi:
                bx = v + Vector((math.cos(th), math.sin(th), 0)) * 0.42
                if (v - kraj_).length > 0.5 and (v - poc).length > 0.15 and any(unutra(bx, o) for o in ob_k): return False
        return True
    def idi(p, q, k, nosi=False, kraj=None, brzina=1.0, **kw):
        fps = AN._fps(); v = 0.8 * AN.KT.MJ * brzina / fps; R = v / OMEGA      # m po sličici; najmanji polumjer
        scn.frame_set(k); fw = gleda(k); t0 = math.atan2(fw.y, fw.x)
        P0 = Vector((p.x, p.y, 0)); Q = Vector((q.x, q.y, 0))
        t1 = math.atan2(kraj[1], kraj[0]) if kraj is not None else math.atan2(Q.y - P0.y, Q.x - P0.x)
        ob_t = prepreke(k, 0.15 if nosi else 0.18); ob_k = prepreke(k, 0.22) if nosi else []
        kand = []                                                         # (kadrova, okret na mjestu, put)
        for dk in (0, 20, -20, 45, -45, 70, -70, 90, -90, 120, -120, 150, -150, 180):
            ts = t0 + math.radians(dk); tk = okret_kadrova(abs(dk)) if dk else 0
            for L_, vr, seg in najkraci(P0.x, P0.y, ts, Q.x, Q.y, t1, R):
                kand.append((tk + L_ / v, dk, [(vr, seg, P0.x, P0.y, ts)]))
        kand.sort(key=lambda c: c[0]); izbor = None
        for c in kand[:60]:
            vr, seg, x0, y0, ts = c[2][0]; pts = dubins_tocke(x0, y0, ts, vr, seg, R)
            if cisto(pts, ob_t, ob_k, nosi, P0, Q): izbor = (c, pts); break
        if izbor is None:                                                 # preko jedne međutočke (mreža 15 cm, 12 smjerova)
            mreza = [(x_ / 100, y_ / 100, math.radians(h_)) for x_ in range(80, 380, 15) for y_ in range(120, 440, 15) for h_ in range(0, 360, 30)]
            mreza = [m for m in mreza if not any(unutra(Vector((m[0], m[1], 0)), o) for o in ob_t)]
            kand2 = []
            for dk in (0, 45, -45, 90, -90, 135, -135, 180):
                ts = t0 + math.radians(dk); tk = okret_kadrova(abs(dk)) if dk else 0
                for mx, my, mh in mreza:
                    a1 = najkraci(P0.x, P0.y, ts, mx, my, mh, R)
                    if not a1: continue
                    a2 = najkraci(mx, my, mh, Q.x, Q.y, t1, R)
                    if not a2: continue
                    kand2.append((tk + (a1[0][0] + a2[0][0]) / v, dk, (a1[0], a2[0], mx, my, mh, ts)))
            kand2.sort(key=lambda c: c[0])
            for c in kand2[:400]:
                (L1, vr1, s1), (L2, vr2, s2), mx, my, mh, ts = c[2]
                pts = dubins_tocke(P0.x, P0.y, ts, vr1, s1, R) + dubins_tocke(mx, my, mh, vr2, s2, R)[1:]
                if cisto(pts, ob_t, ob_k, nosi, P0, Q): izbor = (c, pts); break
        if izbor is None:
            INFO("PUT: nema čistog Dubinsovog puta - ravno"); izbor = ((0, 0, None), [(P0.x, P0.y, t0), (Q.x, Q.y, t1)])
        (cost, dk, _), pts = izbor
        duz = sum(math.hypot(b_[0] - a_[0], b_[1] - a_[1]) for a_, b_ in zip(pts, pts[1:]))
        INFO("PUT Dubins R %.2f m, okret na mjestu %d°, duljina %.2f m, kadrova ~%d" % (R, dk, duz, cost))
        if dk:
            k = okret(P0 + Vector((math.cos(t0 + math.radians(dk)), math.sin(t0 + math.radians(dk)), 0)), k, smjer=(1 if dk > 0 else -1))
        tocke_ = [T(x, y) for x, y, _ in pts[::2]] + [T(pts[-1][0], pts[-1][1])]
        return AN.A02_hoda(L903, tocke_, k + 1, brzina=brzina, **kw)
    # v8 (Kresimir): svaki korak malog ima svoju emociju; putevi obilaze hrpu i ugao pulta
    E = lambda ime, st, od, do, **kw: EM.emocija(L903, ime, st, od=od, do=max(od + 2, do), **kw)
    # 1. dođe do pulta - veseli se muffinu
    START = TV(W(-1.1, 0.3)); sm0 = GOST - START
    L903.matrix_world = Matrix.Translation(START) @ Matrix.Rotation(math.atan2(sm0.x, -sm0.y), 4, "Z")
    k = idi(START, GOST, 4, kraj=N); k = okret(GOST + N, k + 1)
    E("veseo", "slab", 4, k, glava=False)
    # 2. na prstima - ne vidi
    kp = k + 4
    k = AN.A187_propni_se(L903, kp, trajanje=0.35, do=kp + AN._kadrovi(1.3), udio=0.17); K["prsti"] = kp
    glava(L903, CILJ_MUF, kp + 2, 0.8); lik3_lice.pogled_u(r903, CILJ_MUF, kadar=kp + 2)
    E("fokus", "srednji", kp, k - 6, glava=False)
    E("razocaran", "srednji", k - 4, k + AN._kadrovi(0.8))
    # 3. sjeti se kutija (aha)
    # v12 (Kresimir): pogleda prema kutijama (glava i oči), pa krene prema njima
    CK = K1.location + Vector((0, 0, H1 * 0.6)); k_aha = k + AN._kadrovi(0.6)
    for f_ in range(k_aha, k_aha + AN._kadrovi(0.9), 4):
        glava(L903, CK, f_, 0.75); lik3_lice.pogled_u(r903, CK, kadar=f_)
    k = k_aha + AN._kadrovi(0.9)
    E("iznenadjen", "srednji", k_aha, k, glava=False)
    # 4. po prvu kutiju (oko ugla pulta)
    P1s = TV(K1.location - N * (D1 / 2 + 0.24))
    k_h = k + 1; k = idi(L903.matrix_world.translation.copy(), P1s, k_h, kraj=N, brzina=1.2)
    for f_ in range(k_h, k, 6):                                                # gleda u kutiju dok ide
        glava(L903, CK, f_, 0.5); lik3_lice.pogled_u(r903, CK, kadar=f_)
    k = okret(K1.location, k + 1)
    E("fokus", "srednji", k_h, k, glava=False)
    # 5. digne prvu - napor
    k_p = k + 2; k = AN.A147_podigni_predmet(L903, K1, k_p); K["kutija1_gore"] = k
    E("ljut", "srednji", k_p, k, glava=False)
    # 6. v13 (Kresimir): kratki put - okret od pulta, kratki luk, licem prema mjestu; spusti je postrance (bez zakretanja)
    Sp1 = TV(B1 - N * (D1 / 2 + 0.24))
    k0 = k
    CB = B1 + Vector((0, 0, 0.15)); glava(L903, CB, k + 6, 0.45); lik3_lice.pogled_u(r903, CB, kadar=k + 6)
    S1 = T(B1.x - 0.42, B1.y)
    k = idi(P1s, S1, k + 1, nosi=True, kraj=Vector((1, 0, 0)), brzina=0.9, njihanje_ruku=0.0); k = okret(B1, k + 1)
    AN.A146_nosi_predmet(L903, K1, k0, k)
    E("fokus", "jak", k0 + 1, k, glava=False)
    # 7. spusti - zadovoljan
    k_s = k + 1; k = AN.A148_spusti_predmet(L903, K1, B1, k_s); K["kutija1_dolje"] = k
    E("veseo", "srednji", k_s + 8, k + 3, glava=False)
    # 7b. ostavi kutiju, u luku iza nje i pokuša se popeti
    k = idi(L903.matrix_world.translation.copy(), Sp1, k + 3, kraj=N, brzina=1.1); k = okret(B1 + N, k + 1)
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
    k = idi(Sp1, P2s, k_h2, kraj=N, brzina=1.2); k = okret(K2.location, k + 1)
    E("ljut", "slab", k_h2, k, glava=False)
    # 12. digne drugu - napor
    k_p = k + 2; k = AN.A147_podigni_predmet(L903, K2, k_p); K["kutija2_gore"] = k
    E("ljut", "srednji", k_p, k, glava=False)
    # 13. nosi je natrag
    Sp2 = TV(B1 - N * (D1 / 2 + 0.16))
    k0 = k
    # v13 (Kresimir): s drugom kutijom dulji i puno blaži luk na mjestu gdje skreće (oko hrpe odozgo)
    k = idi(P2s, Sp2, k + 1, nosi=True, kraj=N, brzina=0.9, njihanje_ruku=0.0); k = okret(B1 + N, k + 1)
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
    AN._ocisti(r104, ("glava",), 0, KRAJ + 1)                         # v10: disanje ne vodi glavu - inače trza
    for f in list(range(1, KRAJ + 1, 4)) + [KRAJ]:
        scn.frame_set(f); c = oci(903) + Vector((0, 0, 0.04)); glava(L104, c, f, 0.6); lik3_lice.pogled_u(r104, c, kadar=f)
    EM.emocija(L104, "iznenadjen", "slab", od=K["prsti"] + 4, do=K["kutija1_gore"], glava=False)          # što to radi?
    EM.emocija(L104, "veseo", "slab", od=K["kutija1_gore"] + 2, do=K["popeo1"], glava=False)               # smiješi se
    EM.emocija(L104, "iznenadjen", "srednji", od=K["popeo1"] + 2, do=K["pokusaj1"] + AN._kadrovi(0.8), glava=False)
    EM.emocija(L104, "veseo", "srednji", od=K["sisao"], do=K["popeo2"], glava=False)
    EM.emocija(L104, "iznenadjen", "jak", od=E1[0], do=E1[1], glava=False)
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
