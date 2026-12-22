# EP24 PROMO (21. 12. 2026., Geminijev prompt „Opcija A“, Kresimir: tekstovi zasad iz spremljenih odgovora, ispravni kasnije).
# Reklamni spot 9:16, 17 s (408 sl., 24 fps), jedan miran kadar bez rezova. Karta DACH (scena "Karta" iz scena_oglas_sve.blend)
# na stolu, sva tri vozila od 1. sličice na startu (Hamburg): srednji (100) bus, cura (127) auto, mali (107) raketa.
# Bus krene i stane nakon ~15 % rute, auto glatko do ~55 %, raketa zadrhti 0,3 s i u visokom luku (1,8 s) s tragom preleti do
# cilja (München) i sleti. Likovi iza karte licem prema kameri, prate vozila (A174), emocije jak.
# Gornjih ~35 % kadra: tamna mirna pozadina za 2D natpise (compose_ep24_promo.py) - kamera s pomakom (shift_y), likovi niže.
# Odobreni EP24 (ep24_karta_na_podu.py, Video-Karte/EP24_Karta_Pod.blend) se ne dira.
#   blender -b ../scena_oglas_sve.blend --python ep24_promo.py -- spremi
import bpy, sys, math, bmesh, random
from mathutils import Vector, Matrix, Quaternion
D = r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/blender/oglas/kompleti/"
OUT = r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/Video -2 krug/"
sys.path.insert(0, D); sys.path.append(r"C:/B_U_26/LKU/A_Tools/blender/AK/gradnja")
arg = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
nacin = arg[0] if arg else "spremi"

scn = bpy.data.scenes["Karta"]
if bpy.context.window: bpy.context.window.scene = scn
for s_ in [s_ for s_ in bpy.data.scenes if s_ != scn]:
    bpy.data.scenes.remove(s_)
scn.render.fps = 24
KRAJ = 408
scn.frame_start, scn.frame_end = 1, KRAJ
O = bpy.data.objects
for k in [k for k in bpy.data.collections if k.name.startswith("Lik3_")]:
    for o in list(k.all_objects): bpy.data.objects.remove(o, do_unlink=True)
    bpy.data.collections.remove(k)
INFO = lambda *a: print("EP24P", *a)
import lik3_uvezi, alati as AL, animacije as AN, lik3_lice, emocije as EM
import ep_alati as EA
s = lambda sek: 1 + AN._kadrovi(sek)

# ---------------- karta na stolu (mjerilo 1 : 800, list 1,20 x 1,43 m) ----------------
LIST = (-60.0, 900.0, -1160.0, -15.0)
K = 1.0 / 800.0; KZ = K * 0.3
STOL_Z = 0.50
X0 = -(LIST[0] + LIST[1]) / 2 * K; Y0 = -(LIST[2] + LIST[3]) / 2 * K; Z0 = STOL_Z + 0.004
def na_kartu(mx, my, mz=10.0):
    return Vector((X0 + mx * K, Y0 + my * K, Z0 + mz * KZ))
M = O["Karta_Mjerilo"]; M.scale = (K, K, KZ); M.location = (X0, Y0, Z0)
SJEVER = LIST[3] * K + Y0; JUG = LIST[2] * K + Y0

def sakrij(o):
    if o is None: return
    o.hide_render = o.hide_viewport = True
    for c in o.children_recursive:
        if c: c.hide_render = c.hide_viewport = True
for c in bpy.data.collections:
    if c.name.startswith(("PutnickiVagoni", "ParnaLokomotiva", "KD_Vlak", "Vlak", "Pruge")):
        for o in c.all_objects: sakrij(o)
for o in scn.objects:
    if o.name.startswith(("PV_", "PL_")) and o.type == "MESH" and (o.matrix_world.to_scale().x > 0.01): sakrij(o)
for n in ("KD_Let_Avion", "KD_Let_Avion_Trag", "KD_Let_Raketa", "KD_Let_Raketa_Trag", "More", "Trag", "Ruta"):
    if n in O: sakrij(O[n])
for o in list(scn.objects):
    if o.type in ("CAMERA",): bpy.data.objects.remove(o, do_unlink=True)
for o in scn.objects:
    if o.animation_data and o.animation_data.action and o.name.startswith(("Lok", "Vagon", "ParnaLok")): sakrij(o)

# list karte: sve što viri izvan lista odreže se (kao ep24_karta_na_podu.py)
dg = bpy.context.evaluated_depsgraph_get()
def u_mrezu(o):
    if o.type == "MESH": return o
    me = bpy.data.meshes.new_from_object(o.evaluated_get(dg)); ime = o.name; Mw = o.matrix_world.copy(); par = o.parent
    kol = list(o.users_collection); bpy.data.objects.remove(o, do_unlink=True)
    n = bpy.data.objects.new(ime, me)
    for k_ in kol: k_.objects.link(n)
    n.parent = par; n.matrix_world = Mw; return n
REZ = [(Vector((LIST[0], 0, 0)), Vector((-1, 0, 0))), (Vector((LIST[1], 0, 0)), Vector((1, 0, 0))),
       (Vector((0, LIST[2], 0)), Vector((0, -1, 0))), (Vector((0, LIST[3], 0)), Vector((0, 1, 0)))]
for o in list(scn.objects):
    if o.hide_render or o.type not in ("MESH", "CURVE") or o.parent != M: continue
    pts = [o.matrix_local @ Vector(c) for c in o.bound_box]
    if min(p.x for p in pts) >= LIST[0] and max(p.x for p in pts) <= LIST[1] and min(p.y for p in pts) >= LIST[2] and max(p.y for p in pts) <= LIST[3]:
        continue
    o = u_mrezu(o); bm = bmesh.new(); bm.from_mesh(o.data); ml = o.matrix_local; inv = ml.inverted()
    for co, no in REZ:
        co_o = inv @ co; no_o = (ml.to_3x3().transposed() @ no).normalized()
        g = bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=co_o, plane_no=no_o, clear_outer=True)
        rub = [e for e in g["geom_cut"] if isinstance(e, bmesh.types.BMEdge)]
        if rub:
            try: bmesh.ops.holes_fill(bm, edges=rub, sides=0)
            except Exception: pass
    bm.to_mesh(o.data); bm.free()
    if len(o.data.vertices) == 0: sakrij(o)
for o in scn.objects:
    if o.parent == M and o.type == "EMPTY":
        p = o.matrix_local.translation
        if not (LIST[0] <= p.x <= LIST[1] and LIST[2] <= p.y <= LIST[3]): sakrij(o)

# ---------------- stol, pod, tamna pozadina (gornja trećina kadra za natpise) ----------------
more = O["More"].active_material if "More" in O else EA.mat("EP24P_More", (0.45, 0.65, 0.85))
a, b = na_kartu(LIST[0], LIST[2], 0), na_kartu(LIST[1], LIST[3], 0)
EA.kutija("EP24P_ListKarte", (b.x - a.x, b.y - a.y, 0.003), ((a.x + b.x) / 2, (a.y + b.y) / 2, STOL_Z + 0.0005), more, ishodiste=(0, 0, -0.5))
STOL_W, STOL_D = 1.5, 1.75
EA.kutija("EP24P_StolPloca", (STOL_W, STOL_D, 0.05), (0, 0, STOL_Z - 0.05), (0.55, 0.38, 0.22), ishodiste=(0, 0, -0.5), hrap=0.5)
for sx in (-1, 1):
    for sy in (-1, 1):
        EA.kutija("EP24P_StolNoga", (0.07, 0.07, STOL_Z - 0.05), (sx * (STOL_W / 2 - 0.1), sy * (STOL_D / 2 - 0.1), 0.0), (0.45, 0.3, 0.17))
EA.kutija("EP24P_Pod", (12, 12, 0.02), (0, 0, -0.02), (0.30, 0.31, 0.36), hrap=0.85)
EA.kutija("EP24P_Pozadina", (14, 0.1, 7), (0, SJEVER + 1.6, -0.2), (0.07, 0.09, 0.15), hrap=0.95)   # tamna, jednolična

# ---------------- makete vozila (kolekcije iz scena_oglas_sve.blend), ishodište sredina dna ----------------
def maketa(ime, kol, duljina):
    e = bpy.data.objects.new("_tmp", None); e.instance_type = "COLLECTION"; e.instance_collection = bpy.data.collections[kol]
    scn.collection.objects.link(e); bpy.context.view_layer.update()
    dg_ = bpy.context.evaluated_depsgraph_get(); bm = bmesh.new(); mats = []; dijelovi = []
    for inst in dg_.object_instances:
        if inst.is_instance and inst.parent and inst.parent.name == "_tmp" and inst.object.type == "MESH":
            dijelovi.append((inst.object.original.data, inst.matrix_world.copy()))
    for me_, Mw in dijelovi:
        mapa = []
        for m in me_.materials:
            if m not in mats: mats.append(m)
            mapa.append(mats.index(m))
        b2 = bmesh.new(); b2.from_mesh(me_); b2.transform(Mw)
        for f_ in b2.faces: f_.material_index = mapa[f_.material_index] if mapa else 0
        tmp = bpy.data.meshes.new("_t"); b2.to_mesh(tmp); b2.free(); bm.from_mesh(tmp); bpy.data.meshes.remove(tmp)
    bpy.data.objects.remove(e, do_unlink=True)
    lo = Vector([min(v.co[i] for v in bm.verts) for i in range(3)]); hi = Vector([max(v.co[i] for v in bm.verts) for i in range(3)])
    sr = Vector(((lo.x + hi.x) / 2, (lo.y + hi.y) / 2, lo.z))
    for v in bm.verts: v.co -= sr
    dim = hi - lo; mj = duljina / max(dim)
    for v in bm.verts: v.co *= mj
    me = bpy.data.meshes.new(ime); bm.to_mesh(me); bm.free()
    for m in mats: me.materials.append(m)
    o = bpy.data.objects.new(ime, me); scn.collection.objects.link(o); o.rotation_mode = "QUATERNION"
    INFO("maketa", ime, "dim", tuple(round(x * mj, 3) for x in dim)); return o, dim * mj
BUS, DB = maketa("EP24P_Bus", "Autobus", 0.25)                          # Gemini 2: bus i auto ~25 % veći, raketa 2x
AUTO, DA = maketa("EP24P_Auto", "Auto", 0.1625)
RAK, DR = maketa("EP24P_Raketa", "Raketa", 0.34)
for i_, m_ in enumerate(RAK.data.materials):                              # raketa jarko crvena (svijetli / sivi dijelovi), ostalo ostaje
    if not (m_ and m_.use_nodes): continue
    bs_ = next((n_ for n_ in m_.node_tree.nodes if n_.type == "BSDF_PRINCIPLED"), None)
    if not bs_: continue
    c_ = bs_.inputs["Base Color"].default_value
    if max(c_[:3]) - min(c_[:3]) < 0.15 and max(c_[:3]) > 0.3:
        m2 = m_.copy(); m2.name = "EP24P_Raketa_Crvena"; b2_ = next(n_ for n_ in m2.node_tree.nodes if n_.type == "BSDF_PRINCIPLED")
        for l_ in list(b2_.inputs["Base Color"].links): m2.node_tree.links.remove(l_)     # boja je bila iz atributa (bijela) - odspoji
        b2_.inputs["Base Color"].default_value = (0.85, 0.03, 0.02, 1.0); RAK.data.materials[i_] = m2
OS_RAK = Vector((0, 0, 1)) if DR.z >= max(DR.x, DR.y) else (Vector((1, 0, 0)) if DR.x >= DR.y else Vector((0, 1, 0)))   # duža os rakete

def smjer_q(o_os, smjer):
    return o_os.rotation_difference(smjer.normalized())

# ---------------- rute (jedinice karte), start Hamburg, cilj München ----------------
H = (318.7, -200.9); CILJ_M = (440.5, -829.5)
Z_K = na_kartu(0, 0, 10).z
pt = lambda mx, my: Vector((X0 + mx * K, Y0 + my * K, Z_K))
R_BUS = [pt(H[0] - 80, H[1]), pt(232, -310), pt(212, -440), pt(222.4, -603.9), pt(320, -745), pt(*CILJ_M)]      # zapad (Frankfurt)
R_AUTO = [pt(H[0], H[1] - 5), pt(338, -320), pt(352, -455), pt(340, -570), pt(399, -681), pt(*CILJ_M)]          # sredina (Nürnberg)
S_RAK = pt(H[0] + 85, H[1]); G_RAK = pt(*CILJ_M)                                                                # raketa: luk zrakom
def duljine(P):
    Lr = [0.0]
    for i in range(1, len(P)): Lr.append(Lr[-1] + (P[i] - P[i - 1]).length)
    return Lr
def na_duljini(P, Lr, l):
    l = max(0.0, min(Lr[-1], l))
    for i in range(1, len(P)):
        if Lr[i] >= l:
            u = (l - Lr[i - 1]) / max(1e-9, Lr[i] - Lr[i - 1]); return P[i - 1].lerp(P[i], u), (P[i] - P[i - 1]).normalized()
    return P[-1], (P[-1] - P[-2]).normalized()
def gusto(P, korak=0.01):
    Lr = duljine(P); n = max(2, int(Lr[-1] / korak)); return [na_duljini(P, Lr, Lr[-1] * i / n)[0] for i in range(n + 1)]

def traka(ime, P, sirina, boja, crtkano=False, emisija=0.6):
    """ravna traka po putu P (na karti), crtkano: komadi 2 cm s razmakom 1,5 cm"""
    bm = bmesh.new(); Pg = gusto(P, 0.005); Lr = duljine(Pg)
    for i in range(len(Pg) - 1):
        if crtkano and (Lr[i] % 0.035) > 0.02: continue
        a_, b_ = Pg[i], Pg[i + 1]; d = (b_ - a_); d.z = 0
        if d.length < 1e-6: continue
        n_ = Vector((-d.y, d.x, 0)).normalized() * sirina / 2; z = Vector((0, 0, 0.0025))
        vs = [bm.verts.new(p + z) for p in (a_ - n_, a_ + n_, b_ + n_, b_ - n_)]; bm.faces.new(vs)
    return EA._obj(ime, bm, EA.mat(ime, boja, 0.5, emisija=emisija))
traka("EP24P_TrakaBus", R_BUS, 0.012, (1.0, 0.55, 0.1))
traka("EP24P_TrakaAuto", R_AUTO, 0.012, (0.15, 0.75, 0.55))
traka("EP24P_TrakaRaketa", [S_RAK, G_RAK], 0.010, (1.0, 0.82, 0.15), crtkano=True)
# cilj: zastavica na Münchenu, start: svjetleći krug ispod vozila
EA.valjak("EP24P_CiljStup", 0.004, 0.11, G_RAK + Vector((0.035, 0.035, 0)), (0.85, 0.85, 0.85))
EA.kutija("EP24P_CiljZastava", (0.06, 0.004, 0.04), G_RAK + Vector((0.065, 0.035, 0.07)), (0.95, 0.15, 0.15), ishodiste=(0, 0, -0.5))
for i, (p_, bo) in enumerate(((R_BUS[0], (1.0, 0.55, 0.1)), (R_AUTO[0], (0.15, 0.75, 0.55)), (S_RAK, (1.0, 0.82, 0.15)))):
    kr = EA.valjak("EP24P_Start%d" % i, 0.065, 0.002, p_ + Vector((0, 0, 0.0015)), bo, emisija=2.0)
    mat_ = kr.data.materials[0]; ems = mat_.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
    for f_, e_ in ((1, 0.5), (12, 3.0), (24, 0.8), (36, 3.0), (48, 0.6)): ems.default_value = e_; ems.keyframe_insert("default_value", frame=f_)

# vozila na startu (gledaju niz rutu)
def postavi(o, p, smjer, os_=Vector((1, 0, 0))):
    o.location = p; o.rotation_quaternion = smjer_q(os_, smjer)
    o.keyframe_insert("location", frame=1); o.keyframe_insert("rotation_quaternion", frame=1)
OS_BUS = Vector((1, 0, 0)) if DB.x >= DB.y else Vector((0, 1, 0))
OS_AUTO = Vector((1, 0, 0)) if DA.x >= DA.y else Vector((0, 1, 0))
postavi(BUS, R_BUS[0], R_BUS[1] - R_BUS[0], OS_BUS)
postavi(AUTO, R_AUTO[0], R_AUTO[1] - R_AUTO[0], OS_AUTO)
Z_RAK = S_RAK + Vector((0, 0, 0.002))                                    # raketa stoji na karti (rampa 0,12 m bila bi viša od nje)
postavi(RAK, Z_RAK, Vector((0, 0, 1)), OS_RAK)

def vozi(o, P, os_, k0, trajanje, udio):
    """o po putu P do udio duljine, ubrza i uspori (smoothstep). Vrati završni kadar."""
    Lr = duljine(P); n = AN._kadrovi(trajanje); cilj = udio * Lr[-1]
    for i in range(n + 1):
        u = i / n; e = u * u * (3 - 2 * u); p, sm = na_duljini(P, Lr, e * cilj)
        o.location = p; o.rotation_quaternion = smjer_q(os_, Vector((sm.x, sm.y, 0)))
        o.keyframe_insert("location", frame=k0 + i); o.keyframe_insert("rotation_quaternion", frame=k0 + i)
    return k0 + n

K_ = {}
# bus: krene, ~15 % pa naglo stane uz trzaj
K_["bus0"] = s(4.0)
Lb = duljine(R_BUS); nb = AN._kadrovi(0.9)
for i in range(nb + 1):
    u = i / nb; e = u * u; p, sm = na_duljini(R_BUS, Lb, 0.15 * Lb[-1] * e)            # ubrzava i - stane naglo
    BUS.location = p; BUS.rotation_quaternion = smjer_q(OS_BUS, Vector((sm.x, sm.y, 0)))
    BUS.keyframe_insert("location", frame=K_["bus0"] + i); BUS.keyframe_insert("rotation_quaternion", frame=K_["bus0"] + i)
K_["bus_stao"] = K_["bus0"] + nb
q0 = BUS.rotation_quaternion.copy(); osb = (q0 @ OS_BUS).cross(Vector((0, 0, 1))).normalized()
for j, kut in enumerate((-6, 3, -1.5, 0)):                              # trzaj: nagne se naprijed i vrati
    BUS.rotation_quaternion = Quaternion(osb, math.radians(kut)) @ q0; BUS.keyframe_insert("rotation_quaternion", frame=K_["bus_stao"] + 2 + j * 3)
# auto: glatko do ~55 %
K_["auto0"] = s(7.0); K_["auto_stao"] = vozi(AUTO, R_AUTO, OS_AUTO, K_["auto0"], 1.9, 0.55)
# raketa: zadrhti 0,3 s (plamen), visoki luk 1,8 s s tragom, sleti uspravno na cilj
K_["rak_drhti"] = s(10.4); nd = AN._kadrovi(0.3); rnd = random.Random(24)
for i in range(nd + 1):
    RAK.location = Z_RAK + Vector((rnd.uniform(-1, 1) * 0.003, rnd.uniform(-1, 1) * 0.003, 0)); RAK.keyframe_insert("location", frame=K_["rak_drhti"] + i)
K_["rak0"] = K_["rak_drhti"] + nd + 1; nl = AN._kadrovi(1.8); K_["rak_sletio"] = K_["rak0"] + nl
VIS = 0.62                                                                # vrh luka iznad stola
CILJ_R = G_RAK + Vector((0, 0, 0.002))
def luk(u):
    p = Z_RAK.lerp(CILJ_R, u); p.z += 4 * VIS * u * (1 - u); return p
TRAG = []
for i in range(1, nl + 1):
    u = i / nl; p = luk(u); d_ = luk(min(1, u + 0.01)) - luk(max(0, u - 0.01))
    q = smjer_q(OS_RAK, d_)
    if u > 0.86:                                                          # zadnjih 14 %: uspravi se i sleti
        w = (u - 0.86) / 0.14; q = q.slerp(smjer_q(OS_RAK, Vector((0, 0, 1))), w * w * (3 - 2 * w))
    RAK.location = p; RAK.rotation_quaternion = q
    RAK.keyframe_insert("location", frame=K_["rak0"] + i); RAK.keyframe_insert("rotation_quaternion", frame=K_["rak0"] + i)
    if u < 0.95: TRAG.append((K_["rak0"] + i, p - d_.normalized() * DR.length * 0.45))
# plamen (svjetleći stožac na dnu rakete) i trag (kuglice koje iskrsnu za raketom i nestanu)
bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=16, radius1=0.034, radius2=0.0, depth=0.14)
for v in bm.verts: v.co.z -= 0.07
PL = EA._obj("EP24P_Plamen", bm, EA.mat("EP24P_Plamen", (1.0, 0.42, 0.02), 0.4, emisija=6.0))        # jaka emisija u AgX ispadne bijela
PL.parent = RAK; PL.rotation_mode = "QUATERNION"; PL.rotation_quaternion = OS_RAK.rotation_difference(Vector((0, 0, -1)))
PL.location = -OS_RAK * 0.002
for f_, sk in ((1, 0.0), (K_["rak_drhti"] - 1, 0.0), (K_["rak_drhti"] + 2, 0.7), (K_["rak0"], 1.0), (K_["rak_sletio"] - 6, 1.2), (K_["rak_sletio"] + 2, 0.0)):
    PL.scale = (sk, sk, sk); PL.keyframe_insert("scale", frame=f_)
for f_ in range(K_["rak_drhti"] + 2, K_["rak_sletio"] - 6, 2):
    sk = 1.0 + 0.25 * math.sin(f_ * 1.7); PL.scale = (1.0, 1.0, sk); PL.keyframe_insert("scale", frame=f_)
M_TRAG = EA.mat("EP24P_Trag", (1.0, 0.55, 0.02), 0.4, emisija=3.5)       # narančasto-zlatno (ton bedža SUPER SELTEN!), umjerena emisija da ne pobijeli     # Gemini 2: deblji, jače narančasti trag (vidljiv na žutoj karti)
for j, (f_, p) in enumerate(TRAG):
    t_ = EA.kugla("EP24P_Trag_%02d" % j, 0.016, p, M_TRAG)
    for ff, sk in ((1, 0.0), (f_ - 1, 0.0), (f_, 1.0), (f_ + AN._kadrovi(1.2), 0.0)):
        t_.scale = (sk, sk, sk); t_.keyframe_insert("scale", frame=ff)

# ---------------- likovi iza karte, licem prema kameri (3/4 prema karti) ----------------
Y_LIK = SJEVER + 0.32
K_C = na_kartu(420, -560, 10)                                             # sredina karte
L100, r100 = EA.lik(100, Vector((-0.42, Y_LIK, 0)), K_C + Vector((-0.15, 0, 0)))    # srednji lijevo (bus)
L127, r127 = EA.lik(104, Vector((0.02, Y_LIK + 0.04, 0)), K_C)                       # cura sredina (auto)
L107, r107 = EA.lik(903, Vector((0.44, Y_LIK - 0.05, 0)), K_C + Vector((0.15, 0, 0)))   # mali desno (raketa)
import trup3
for L_ in (L100, L127, L107): trup3.primijeni(L_)                         # savitljivi trup (finalni modeli FL1xx v5)

# ---------------- kamera: mirna, odozgo sprijeda; sadržaj u donjih 65 % kadra (shift_y), gore pozadina ----------------
cd = bpy.data.cameras.new("CAM_EP24P_9x16"); cd.lens = 35.0; cd.sensor_width = 36.0; cd.sensor_fit = "AUTO"; cd.clip_start = 0.02; cd.clip_end = 200
KAM = bpy.data.objects.new("CAM_EP24P_9x16", cd); scn.collection.objects.link(KAM)
NAGIB = math.radians(38.0); UDIO = 0.65
d = Vector((0, math.cos(NAGIB), -math.sin(NAGIB))).normalized()
r_ = d.cross(Vector((0, 0, 1))).normalized(); u_ = r_.cross(d)
tv = 18.0 / cd.lens; th = tv * 1080 / 1920; tvs = tv * UDIO
PTS = [Vector((a.x, a.y, STOL_Z)), Vector((b.x, a.y, STOL_Z)), Vector((a.x, b.y, STOL_Z)), Vector((b.x, b.y, STOL_Z))]
for L_, h_ in ((L100, 1.42), (L127, 1.5), (L107, 1.1)):
    p_ = L_.matrix_world.translation; PTS += [p_ + Vector((x, y, z)) for x in (-0.2, 0.2) for y in (-0.15, 0.15) for z in (0.6, h_)]
PTS += [luk(0.5) + Vector((0, 0, 0.05))]
Tc = sum(PTS, Vector()) / len(PTS)
for _ in range(6):
    dist = max(max(abs((p - Tc).dot(r_)) / th, abs((p - Tc).dot(u_)) / tvs) - (p - Tc).dot(d) for p in PTS) * 1.05
    C = Tc - d * dist
    xs = [(p - C).dot(r_) / (p - C).dot(d) for p in PTS]; ys = [(p - C).dot(u_) / (p - C).dot(d) for p in PTS]
    Tc = Tc + r_ * ((max(xs) + min(xs)) / 2) * dist + u_ * ((max(ys) + min(ys)) / 2) * dist
KAM.location = C; KAM.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
cd.shift_y = (1 - UDIO) / 2                                              # sadržaj se spusti u donjih 65 %
scn.camera = KAM
INFO("kamera", tuple(round(x, 2) for x in C), "dist", round(dist, 2))
# blago prednje svjetlo za lica
sv = bpy.data.lights.new("EP24P_Lica", "AREA"); sv.energy = 120.0; sv.size = 1.5
svo = bpy.data.objects.new("EP24P_Lica", sv); scn.collection.objects.link(svo)
svo.location = C + Vector((0.6, 0.3, 0.4)); svo.rotation_euler = (Vector((0, Y_LIK, 1.2)) - svo.location).to_track_quat("-Z", "Y").to_euler()

# ---------------- radnja likova ----------------
kam = lambda: KAM.matrix_world.translation.copy()
kc = lambda: K_C.copy()
bus = lambda: BUS.matrix_world.translation + Vector((0, 0, 0.04))
auto = lambda: AUTO.matrix_world.translation + Vector((0, 0, 0.03))
rak = lambda: RAK.matrix_world.translation + Vector((0, 0, 0.05))
# srednji: odmjeri bus (A178), namig u kameru; bus stane - iznenađen, razočaran (A13), ljut; raketa - rezigniran (A13)
# Gemini 2: samouvjeren pogled i namig u kameru na 0:02-0:03, tek onda odmjeri bus (prije polaska busa)
K_["namig"] = s(2.3); lik3_lice.namigni(r100, K_["namig"], strana="L", trajanje=12, osmijeh=1.0)
k = AN.A178_odmjeri(L100, bus(), s(3.1), trajanje=0.75, ruka="R"); K_["odmjeri"] = s(3.1)
EA.disi(L100, 1, s(3.1) - 1); EA.disi(L100, k, K_["bus_stao"] + 6)
k = AN.A13_razocaranje(L100, K_["bus_stao"] + 8, trajanje=1.2); K_["100_a13"] = K_["bus_stao"] + 8
EA.disi(L100, k, K_["rak_sletio"] + 2)
k = AN.A13_razocaranje(L100, K_["rak_sletio"] + 4, trajanje=1.3)
EA.disi(L100, k, KRAJ)
# cura: kimne (A57) kad auto krene, spori treptaj u kameru kad auto stigne daleko; nakon rakete opet, i na kraju
EA.disi(L127, 1, K_["auto0"] - 12)
k = AN.A57_kimni(L127, K_["auto0"] - 10, trajanje=0.4, puta=1); EA.disi(L127, k, KRAJ)
AN.A189_spori_treptaj(L127, K_["auto_stao"] + 6); K_["treptaj1"] = K_["auto_stao"] + 6
AN.A189_spori_treptaj(L127, s(14.6)); K_["treptaj2"] = s(14.6)
# mali: fokus, pa A14 kad raketa sleti, uši u kameru
EA.disi(L107, 1, K_["rak_sletio"] - 2)
k = AN.A14_pobjeda(L107, K_["rak_sletio"] - 1, trajanje=1.6); K_["pobjeda"] = K_["rak_sletio"] - 1
EA.disi(L107, k, KRAJ)
for f_ in (K_["rak_sletio"] + 6, s(14.4), s(15.9)): lik3_lice.mrdni_usima(r107, f_)

# pogledi (glava do 70°, oči) - nitko ne stoji ukočeno, svi prate vozilo koje se kreće
EA.pogledi(L100, [(kc, 1, s(1.6)), (kam, s(1.6) + 1, K_["odmjeri"] - 2), (bus, K_["odmjeri"] - 1, K_["auto0"] - 4), (auto, K_["auto0"] - 3, K_["auto_stao"] + 8), (bus, K_["auto_stao"] + 9, K_["rak_drhti"] - 2),
                  (rak, K_["rak_drhti"] - 1, K_["rak_sletio"] + 10), (bus, K_["rak_sletio"] + 11, s(13.5)), (kam, s(13.5) + 1, KRAJ)])
EA.pogledi(L127, [(kc, 1, 18), (kam, 19, K_["bus0"] - 6), (bus, K_["bus0"] - 5, K_["auto0"] - 12), (auto, K_["auto0"] - 11, K_["treptaj1"] - 2),
                  (kam, K_["treptaj1"] - 1, K_["rak_drhti"] - 2), (rak, K_["rak_drhti"] - 1, K_["rak_sletio"] + 8), (lambda: EA.oci(L107), K_["rak_sletio"] + 9, K_["treptaj2"] - 4),
                  (kam, K_["treptaj2"] - 3, KRAJ)], udio=0.6)
EA.pogledi(L107, [(kc, 1, 14), (kam, 15, K_["bus0"] - 8), (bus, K_["bus0"] - 7, K_["auto0"] - 6), (auto, K_["auto0"] - 5, K_["auto_stao"] + 6),
                  (rak, K_["auto_stao"] + 7, K_["rak_sletio"] + 4), (kam, K_["rak_sletio"] + 5, KRAJ)])
EA.emocije(L100, [("zadovoljan", 1), ("veseo", s(1.8)), ("iznenadjen", K_["bus_stao"] - 2), ("ljut", K_["bus_stao"] + 10),
                  ("iznenadjen", K_["rak0"]), ("rezigniran", K_["rak_sletio"] + 4), ("ljut", s(13.5))], KRAJ)       # ljut od 0:13,5 kroz cijeli CTA
EA.emocije(L127, [("fokus", 1), ("veseo", K_["bus_stao"]), ("fokus", K_["auto0"] - 12), ("zadovoljan", K_["auto_stao"] - 4),
                  ("iznenadjen", K_["rak0"]), ("veseo", K_["rak_sletio"] + 4), ("zadovoljan", K_["treptaj2"] - 6)], KRAJ)
EA.emocije(L107, [("znatizeljan", 1), ("veseo", K_["bus_stao"]), ("iznenadjen", K_["auto0"] + 10), ("znatizeljan", K_["auto_stao"] + 6),
                  ("fokus", K_["rak_drhti"] - 10), ("odusevljen", K_["rak_sletio"] - 4)], KRAJ)
EA.zagladi([L100, L127, L107], KRAJ, glavni=L107)

def drzi_lice(broj, od, do):
    """briše ključeve lica (usta, kapci, obrve) lika L3_<broj> između od i do - izraz s ključa 'od' drži se do 'do'
    (A13 na kraju vraća lice u osnovno pa se srednji usred ljutnje nasmiješi)"""
    def krivulje(idb):
        ad = getattr(idb, "animation_data", None)
        if not ad or not ad.action: return []
        try: return list(ad.action.fcurves)
        except Exception: return [fc for l in ad.action.layers for st in l.strips for cb in st.channelbags for fc in cb.fcurves]
    for o in bpy.data.objects:
        if not o.name.startswith("L3_%d" % broj): continue
        sk_ = o.data.shape_keys if o.type == "MESH" and o.data.shape_keys else None
        fcs = krivulje(sk_) if sk_ else []
        fcs += [fc for fc in krivulje(o) if any(b in fc.data_path for b in ('"kapak_', '"obrva_', '"usta"'))]
        for fc in fcs:
            for k in [k for k in fc.keyframe_points if od < k.co.x < do][::-1]: fc.keyframe_points.remove(k)
            fc.update()
drzi_lice(100, s(13.5) + 6, KRAJ)                                        # Gemini 3: srednji ljut neprekinuto od 0:13,5 do kraja
INFO("kadrovi", K_, "KRAJ", KRAJ)

# ---------------- izlaz: postavke probe (Kresimir 21. 12.: mp4_proba.py, 540 x 960 -> AB_Art/Video-MPEG-proba/EP24-Promo_) ----------------
scn.render.resolution_x, scn.render.resolution_y = 1080, 1920
scn.eevee.taa_render_samples = 16
import finalni; finalni.povezi()
_argv = sys.argv; sys.argv = ["blender"]
exec(compile(open(D + "mp4_proba.py", encoding="utf-8").read(), "mp4_proba.py", "exec")); sys.argv = _argv
scn.render.filepath = "//..\\Video-MPEG-proba\\EP24-Promo_"         # ime iz ciljne datoteke (scena se gradi iz scena_oglas_sve.blend)
scn.frame_set(1)
if nacin == "spremi":
    AL.spremi_blend("EP24_Promo_3D", [("9x16", KAM, (1080, 1920))], mapa=OUT)
