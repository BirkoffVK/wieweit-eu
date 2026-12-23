# EP51 Nizak let u parku (23. 12. 2026., skeč SP51; kontekst Video-Sprint/V-51-Nizak-let.md).
# Golema sjena aviona dvaput prijeđe preko Wiea (100) i Little Q-a (903 -> 107). Wie se uhvati za glavu i čučne (A44), mali pokrije oči (A205).
# Weit (104 -> 127) iza njih izvadi iza leđa papirnati avion i baci ga (A182); on se u luku spusti pred Wieov nos. Wie ljut, mali se smije,
# Weit digne obrve i sporo trepne (A189). 360 sličica (15 s, 24 fps), jedan miran kadar, gornja trećina prazna (nebo, na kraju logo).
#   bash krug2.sh EP51 SC_07_Park ep51_nizak_let.py v1 "6 20 40 80 110 165 186 206 226 262 292 312 332 360"
import bpy, sys, math
from mathutils import Vector, Matrix, Quaternion
sys.path.insert(0, r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/blender/oglas/kompleti/")
import ep_alati as EA, trup3, alati, finalni, oglas_kamera as OK
from ep_alati import AN, KT, lik3_lice
EA.OUT = r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/Video -2 krug/_rad/blender/"
scn, _ = EA.pocetak(15.0); scn.render.fps = 24; KRAJ = 360; scn.frame_start, scn.frame_end = 1, KRAJ
t = lambda a, b: (b - a) / 24.0; V = lambda x, y, z=0.0: Vector((x, y, z)); INFO = lambda *a: print("EP51", *a)
for o in [o for o in scn.objects if not o.name.startswith("L3_") and o.type != "CAMERA"]: bpy.data.objects.remove(o, do_unlink=True)

# ---------------- likovi ----------------
L1, r1 = EA.lik(100, V(0.40, 0), (0.12, -1, 0)); LQ, rq = EA.lik(903, V(-0.45, -0.05), (-0.15, -1, 0)); L2, r2 = EA.lik(104, V(-0.07, 0.95), (-0.07, -1, 0))
SVI = (L1, LQ, L2)
for L in SVI: trup3.primijeni(L); AN._ruke_uz_tijelo(L); AN.kljuc(L, 1)
scn.frame_set(1); AN._osvjezi()

# ---------------- papirnati avion ----------------
m_, nema = finalni._ucitaj(finalni.put_modela("FP058"), ("FP058_Avion",)); assert not nema, nema
AV = bpy.data.objects.new("EP51_Avion", m_["FP058_Avion"]); scn.collection.objects.link(AV); AV.scale = (1.3,) * 3   # v3: natpis wieweit.com mora se čitati na mobitelu

# ---------------- sjena: silueta mlažnjaka visoko ispred kadra (kamera je ne vidi), sunce je baca na pod i likove ----------------
SMJER = V(-0.20, -0.75, 0.62).normalized()                               # prema suncu
def silueta():
    pola = [(0.0, -1.0), (0.10, -0.86), (0.12, -0.30), (0.95, 0.22), (0.95, 0.38), (0.12, 0.18), (0.09, 0.66), (0.38, 0.90), (0.38, 1.0), (0.0, 0.92)]
    me = bpy.data.meshes.new("EP51_Sjena"); tt = [V(x, y) for x, y in pola] + [V(-x, y) for x, y in pola[1:-1][::-1]]
    import mathutils.geometry as G
    me.from_pydata(tt, [], [tuple(tr) for tr in G.tessellate_polygon([tt])]); o = bpy.data.objects.new("EP51_Sjena", me); scn.collection.objects.link(o); return o
SJ = silueta(); SJ.visible_camera = False; SJ.rotation_mode = "XYZ"
def sjena(f0, f1, x0, x1, y, sk):
    """sjena na podu ide od x0 do x1 (nos naprijed); silueta je na zraki prema suncu, 3 m iznad poda"""
    for f in range(f0, f1 + 1):
        S = V(x0 + (x1 - x0) * (f - f0) / (f1 - f0), y); SJ.location = S + SMJER * (3.0 / SMJER.z); SJ.scale = (sk,) * 3
        SJ.rotation_euler = (0, 0, math.pi / 2 if x1 > x0 else -math.pi / 2); EA.kljuc(SJ, f, "location", "rotation_euler", "scale")
sjena(1, 46, 0.95, -2.4, 0.0, 0.95); SJ.location = V(0, 0, 60); EA.kljuc(SJ, 47, "location")      # Kresimir 23. 12.: sjena vidljiva od prve sličice; EA.kljuc(SJ, 57, "location")
sjena(58, 98, -2.9, 2.9, 0.02, 0.95); SJ.location = V(0, 0, 60); EA.kljuc(SJ, 99, "location")
for l_ in SJ.animation_data.action.layers:
    for st in l_.strips:
        for cb in st.channelbags:
            for fc in cb.fcurves:
                for k in fc.keyframe_points: k.interpolation = "CONSTANT" if k.co.x in (46, 47, 57, 98, 99) else "LINEAR"
def nebo(f):
    """zamišljeni avion iznad i ispred likova - ono u što gledaju"""
    if f < 58: u = min(1.0, max(0.0, (f - 1) / 45)); return V(1.6 - 3.4 * u, -2.0, 2.7)
    u = min(1.0, (f - 58) / 40); return V(-1.7 + 3.4 * u, -2.0, 2.6)

# ---------------- radnja ----------------
AN.A206_trzne_se(L1, 15, trajanje=t(15, 30), uzmak=0.12); AN.A206_trzne_se(LQ, 20, trajanje=t(20, 34), uzmak=0.12)
AN.A01_disi(L1, 32, t(32, 70), treptanje=False, seed=1); AN.A01_disi(LQ, 36, t(36, 78), treptanje=False, seed=2)
for L, k0, k1, b in ((L1, 24, 40, 1), (LQ, 28, 44, 1)):                  # zabačen trup dok gledaju u nebo
    AN._savij_trup(L, k0 - 8, 0, 0); AN._savij_trup(L, k1, -5, -7); AN._savij_trup(L, 68 if L is L1 else 76, -5, -7)
AN.A44_cucni(L1, 72, dubina=0.55, trajanje=0.5, do=284, ustaje=0.9, nagib=5, leda=3, ruke="glava", drhti=1.0)
AN._savij_trup(LQ, 88, 4, 6); AN._savij_trup(LQ, 272, 4, 6); AN._savij_trup(LQ, 286, 0, 0)
nq = AN._naprijed_lika(LQ); skq = rq.matrix_world.to_scale().x         # kao A205, šake više (pred same oči, ne na obraze)
AN._sake_kod_glave(LQ, 80, 1.0, lambda k: AN._oci_svijet(k) + nq * 0.6 * AN._glava_r(k) * skq + V(0, 0, 0.28 * AN._glava_r(k) * skq), 0.3, natrag=-4, kim=6, do=272)
AN.A209_poskakuje(LQ, 294, puta=5, visina=0.10, skok=0.34, ruke="prazno"); AN.A01_disi(LQ, 340, t(340, KRAJ), treptanje=False, seed=3)
AN._savij_trup(L1, 312, 0, 0); AN._savij_trup(L1, 322, 5, 7); AN._savij_trup(L1, KRAJ, 5, 7)      # ljut, ramena naprijed

AN.A01_disi(L2, 1, t(1, 138), treptanje=False, seed=4)                   # Weit: desna ruka s avionom iza leđa
AN._ocisti(r2, ("IK_saka_R",), 0, 160); iza = V(-0.05, 0.95 + 0.27, 0.56)
for f in (1, 70, 138): AN._saka_svijet(L2, "R", iza, f)
AN._saka_svijet(L2, "R", V(-0.34, 0.92, 0.55), 146); AN._saka_svijet(L2, "R", V(-0.30, 0.66, 0.72), 154)
FR, _p, _k = AN.A182_baci(L2, AV, V(0.5, -0.5, 0.0), 156, trajanje=1.0, ruka="R"); INFO("bačeno", FR)
scn.frame_set(FR); P0 = AV.matrix_world.translation.copy()
AV.animation_data_clear(); AN.A182b_u_saci(L2, AV, 1, 142, "R", V(0.6, 1, 0)); AN.A182b_u_saci(L2, AV, 143, FR, "R", V(0, -1, 0))
AN.A01_disi(L2, 184, t(184, 314), treptanje=False, seed=5)

# ---------------- let: gore iz kadra, pa se vrati, njiše i zabode se nosom u pod pred Wieom, natpisom prema kameri ----------------
KN, NAG = 264, math.radians(48)                                          # kadar uboda; nagib nosa prema dolje
NOS = V(-0.04 * math.cos(NAG), -math.cos(NAG), -math.sin(NAG)).normalized(); FIN = V(0.13, -0.60, -0.012) - NOS * 0.16 * 1.3
QF = NOS.to_track_quat("-Y", "Z")
KT_ = [(FR, P0), (FR + 8, V(0.02, 0.45, 1.75)), (FR + 18, V(0.20, 0.0, 2.75)), (FR + 27, V(-0.15, -0.35, 2.45)), (206, V(-0.50, -0.50, 1.80)), (222, V(0.42, -0.58, 1.42)),
       (238, V(-0.30, -0.64, 1.02)), (251, V(-0.04, -0.50, 0.72)), (KN, FIN), (KRAJ, FIN)]
def put(f):
    i = next((i for i in range(len(KT_) - 1) if f <= KT_[i + 1][0]), len(KT_) - 2)
    (a, p1), (b, p2) = KT_[i], KT_[i + 1]; (a0, p0) = KT_[max(0, i - 1)]; (b0, p3) = KT_[min(len(KT_) - 1, i + 2)]; h = b - a; u = (f - a) / h
    m1 = (p2 - p0) / max(1, b - a0) * h; m2 = (p3 - p1) / max(1, b0 - a) * h if b < KN else (p2 - p1) * 0.8 if b == KN else V(0, 0, 0)
    return p1 * (2 * u**3 - 3 * u**2 + 1) + m1 * (u**3 - 2 * u**2 + u) + p2 * (-2 * u**3 + 3 * u**2) + m2 * (u**3 - u**2)
AV.rotation_mode = "QUATERNION"; q = (V(0.1, -1, 0.35)).to_track_quat("-Y", "Z")
for f in (1, FR): AV.rotation_quaternion = q; AV.keyframe_insert("rotation_quaternion", frame=f)
for f in range(FR + 1, KRAJ + 1):
    P = put(f) if f < KN else FIN; AV.location = P; AV.keyframe_insert("location", frame=f)
    if f < KN:
        d = put(f + 1) - put(f - 1); ak = put(f + 3) - 2 * put(f) + put(max(FR, f - 3)); s_ = d.cross(V(0, 0, 1))
        d.z = max(-0.8 * d.to_2d().length, d.z) if f > FR + 26 else d.z    # u klizanju nos nikad strmo dolje
        bank = max(-0.7, min(0.7, 9.0 * ak.dot(s_.normalized()))) if s_.length > 1e-6 else 0.0
        c = d.to_track_quat("-Y", "Z") @ Quaternion((0, 1, 0), -bank)
        if f > 250: c = c.slerp(QF, min(1.0, (f - 250) / 10.0))
        if q.dot(c) < 0: c.negate()
        q = q.slerp(c, 0.35)
    else:                                                                 # zabio se: rep zatitra i smiri se, nos ostaje na mjestu
        u = (f - KN) / 24.0; q = QF @ Quaternion((1, 0, 0), math.radians(11) * math.exp(-3.2 * u) * math.sin(2 * math.pi * 4.0 * u))
        AV.location = V(0.13, -0.60, -0.012) - (q @ V(0, -1, 0)) * 0.16 * 1.3; AV.keyframe_insert("location", frame=f)
    AV.rotation_quaternion = q; AV.keyframe_insert("rotation_quaternion", frame=f)

for f, sk_ in ((1, 0.01), (139, 0.01), (140, 1.3)):                       # iza leđa se ne vidi (krila su šira od Weit)
    AV.scale = (sk_,) * 3; AV.keyframe_insert("scale", frame=f)
for l_ in AV.animation_data.action.layers:
    for st in l_.strips:
        for cb in st.channelbags:
            for fc in cb.fcurves:
                if fc.data_path == "scale":
                    for k in fc.keyframe_points: k.interpolation = "CONSTANT"

# ---------------- kamera: likovi u donje dvije trećine, gore nebo za let ----------------
T = []
for f in list(range(1, KRAJ, 12)) + [KRAJ]:
    scn.frame_set(f)
    for L in SVI:
        for o in L.children_recursive:
            if o.type == "MESH" and not o.hide_render: T += [o.matrix_world @ v_.co for v_ in list(o.data.vertices)[::9]]
T += [V(0.30, -0.95, 0.0), V(-0.4, -0.95, 0.0)]
KAM = OK.slozi("EP51_9x16", T, smjer=0.0, nagib=-7.0, lens=48, rub=0.95)
OK.upisi(KAM, zid_y=(V(0, 7.0) - KAM.location).to_2d().length, boja=(0.62, 0.78, 0.90))
INFO("kamera", tuple(round(x, 2) for x in KAM.location))
kam = lambda: KAM.matrix_world.translation.copy(); oci = lambda L: (lambda: EA.oci(L)); avion = lambda: AV.matrix_world.translation.copy()
gore = lambda: nebo(scn.frame_current)

# ---------------- pogledi i lice ----------------
EA.pogledi(L1, [(V(0.3, -3, 1.0), 1, 12), (gore, 16, 84), (V(0.35, -3, 1.5), 90, 250), (avion, 256, 312), (kam, 318, KRAJ)], udio=0.75)
EA.pogledi(LQ, [(V(-0.6, -3, 0.8), 1, 14), (gore, 20, 78), (avion, 282, 300), (oci(L1), 304, 334), (kam, 340, KRAJ)], udio=0.75)
EA.pogledi(L2, [(kam, 1, 36), (oci(L1), 44, 150), (avion, 158, 276), (oci(L1), 282, 304), (kam, 308, 317)], udio=0.6)
def drzi_lice(broj, od, do):
    """briše ključeve lica (usta, kapci, obrve) između od i do - izraz s ključa 'od' drži se do 'do'"""
    def krivulje(idb):
        ad = getattr(idb, "animation_data", None)
        if not ad or not ad.action: return []
        return [fc for l in ad.action.layers for st in l.strips for cb in st.channelbags for fc in cb.fcurves]
    for o in bpy.data.objects:
        if not o.name.startswith("L3_%d" % broj): continue
        sk_ = o.data.shape_keys if o.type == "MESH" and o.data.shape_keys else None
        for fc in (krivulje(sk_) if sk_ else []) + [fc for fc in krivulje(o) if any(b in fc.data_path for b in ('"kapak_', '"obrva_', '"usta"'))]:
            for k in [k for k in fc.keyframe_points if od < k.co.x < do][::-1]: fc.keyframe_points.remove(k)
            fc.update()
def izraz(L, ime, od, do):
    drzi_lice(int(L.name.split("_")[1]), od - 1, do + 1); EA.EM.emocija(L, ime, "jak", od=od, do=do, prijelaz=4, glava=False)
izraz(L1, "zadovoljan", 1, 11); izraz(L1, "iznenadjen", 14, 288); izraz(L1, "ljut", 298, KRAJ)
izraz(LQ, "zadovoljan", 1, 14); izraz(LQ, "iznenadjen", 18, 278); izraz(LQ, "odusevljen", 286, KRAJ)
izraz(L2, "zadovoljan", 1, 316)
lik3_lice.obrve(r2, 0.1, 0.0, kadar=290); lik3_lice.obrve(r2, 1.0, 0.0, kadar=297); lik3_lice.obrve(r2, 1.0, 0.0, kadar=315)
AN.A189_spori_treptaj(L2, 318); lik3_lice.pogled_u(r2, kam(), kadar=318); lik3_lice.pogled_u(r2, kam(), kadar=KRAJ)
for L in SVI: AN.zagladi_kost(L, "glava", 1, KRAJ, najvise=7.0)
for L in SVI: INFO("laktovi", L.name, alati.popravi_laktove(L, drzi=[AV] if L is L2 else [], pomak=0.0))

# ---------------- svjetlo: jako sunce (sjena je glumac), slabo okolno ----------------
w = bpy.data.worlds.new("EP51_Svijet"); w.use_nodes = True; scn.world = w; nt = w.node_tree
BG = nt.nodes.get("Background") or nt.nodes.new("ShaderNodeBackground"); BG.name = "Background"
if not BG.outputs[0].links:
    iz = next((n for n in nt.nodes if n.type == "OUTPUT_WORLD"), None) or nt.nodes.new("ShaderNodeOutputWorld"); nt.links.new(BG.outputs[0], iz.inputs[0])
for f in (1, KRAJ): BG.inputs["Strength"].default_value = 0.27; BG.inputs["Strength"].keyframe_insert("default_value", frame=f)
ld = bpy.data.lights.new("EP51_Sunce", "SUN"); ld.energy = 3.0; ld.angle = math.radians(0.6); ld.color = (1.0, 0.96, 0.88)
SU = bpy.data.objects.new("EP51_Sunce", ld); scn.collection.objects.link(SU); SU.location = SMJER * 8; SU.rotation_euler = SMJER.to_track_quat("Z", "Y").to_euler()
EA.spremi("EP51_Park_NizakLet", KAM)
