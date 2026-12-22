# EP24 Karta na podu (Video-Sprint V-24). Karta DACH (scena "Karta" iz scena_oglas_sve.blend) kao velika ploča na podu (10 m);
# likovi s maketama (pješak, vlak, bus, auto) otrče do svojih polazišta, postave makete, vrate se i sva trojica stisnu veliko
# zeleno dugme (play); vozila voze jedno za drugim, nakon svake vožnje tablet pokaže odgovor (≤ 1 s).
# v1 (stol 1:800): Arhiva/ep24_karta_na_stolu_v1_stol.py. Korak 2 (20. 12.): scena na podu, animacija nakon pregleda.
#   blender -b ../scena_oglas_sve.blend --python ep24_karta_na_podu.py -- spremi
import bpy, sys, math, os, bmesh
from mathutils import Vector, Matrix
D = r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/blender/oglas/kompleti/"
OUT = r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/Video-Karte/"          # Kresimir 20. 12.: gotova karta ide u Video-Karte
arg = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
nacin = arg[0] if arg else "spremi"
sys.path.insert(0, D); sys.path.append(r"C:/B_U_26/LKU/A_Tools/blender/AK/gradnja")
import lik3_uvezi
import alati as AL

scn = bpy.data.scenes["Karta"]
bpy.context.window.scene = scn if bpy.context.window else None
for s_ in [s_ for s_ in bpy.data.scenes if s_ != scn]:
    bpy.data.scenes.remove(s_)
scn.frame_start, scn.frame_end = 1, 240
scn.render.fps = 24
O = bpy.data.objects
for k in [k for k in bpy.data.collections if k.name.startswith("Lik3_")]:      # likovi iz scene Vozila_i_likovi
    for o in list(k.all_objects): bpy.data.objects.remove(o, do_unlink=True)
    bpy.data.collections.remove(k)
INFO = lambda *a: print("EP24", *a)


# ---------------- mjerilo karte: 10 m na podu ----------------
LIST = (-60.0, 900.0, -1160.0, -15.0)              # list karte u jedinicama karte: x od, do, y od, do
K = 10.0 / (LIST[3] - LIST[2])                     # dulja strana lista = 10 m (≈ 1 : 115); DACH ≈ 7,3 x 9,5 m
KZ = K * 0.3                                       # visine spljoštene: kopno 3 cm, Alpe do 12 cm (likovi hodaju po karti)
X0 = -(LIST[0] + LIST[1]) / 2 * K
Y0 = -(LIST[2] + LIST[3]) / 2 * K
Z0 = 0.004
JUG = LIST[2] * K + Y0                             # južni rub lista (prema kameri)
def na_kartu(mx, my, mz=10.0):
    """točka karte (jedinice karte) -> svijet"""
    return Vector((X0 + mx * K, Y0 + my * K, Z0 + mz * KZ))

M = O["Karta_Mjerilo"]
M.scale = (K, K, KZ); M.location = (X0, Y0, Z0)

# ---------------- što s karte ne treba ----------------
def sakrij(o):
    if o is None: return
    o.hide_render = o.hide_viewport = True
    for c in o.children_recursive:
        if c: c.hide_render = c.hide_viewport = True
for n in ("Vlak", "Pruge", "KD_Vlak", "ParnaLokomotiva.001", "PutnickiVagoni"):
    c = bpy.data.collections.get(n)
    if c:
        for o in c.all_objects: sakrij(o)
for c in bpy.data.collections:                                       # stari vlak s karte (sve inačice kolekcija)
    if c.name.startswith(("PutnickiVagoni", "ParnaLokomotiva", "KD_Vlak", "Vlak")):
        for o in c.all_objects: sakrij(o)
for o in scn.objects:
    if o.name.startswith(("PV_", "PL_")) and o.type == "MESH" and (o.matrix_world.to_scale().x > 0.01): sakrij(o)
for n in ("KD_Let_Avion", "KD_Let_Avion_Trag", "KD_Let_Raketa", "KD_Let_Raketa_Trag", "More", "Trag"):
    if n in O: sakrij(O[n])
for o in list(scn.objects):
    if o.type == "CAMERA": bpy.data.objects.remove(o, do_unlink=True)
for o in scn.objects:                              # avion i raketa na karti (stoje), stari vlakić
    if o.animation_data and o.animation_data.action and o.name.startswith(("Lok", "Vagon", "ParnaLok")): sakrij(o)

# ---------------- list karte: sve što viri izvan lista odreže se ----------------
dg = bpy.context.evaluated_depsgraph_get()
def u_mrezu(o):
    """krivulju (obris zemlje) pretvori u mrežu s istim imenom i materijalima"""
    if o.type == "MESH": return o
    me = bpy.data.meshes.new_from_object(o.evaluated_get(dg)); ime = o.name; Mw = o.matrix_world.copy(); par = o.parent
    kol = list(o.users_collection); bpy.data.objects.remove(o, do_unlink=True)
    n = bpy.data.objects.new(ime, me)
    for k in kol: k.objects.link(n)
    n.parent = par; n.matrix_world = Mw; return n
REZ = [(Vector((LIST[0], 0, 0)), Vector((-1, 0, 0))), (Vector((LIST[1], 0, 0)), Vector((1, 0, 0))),
       (Vector((0, LIST[2], 0)), Vector((0, -1, 0))), (Vector((0, LIST[3], 0)), Vector((0, 1, 0)))]
odrezano = 0
for o in list(scn.objects):
    if o.hide_render or o.type not in ("MESH", "CURVE") or o.parent != M: continue
    pts = [o.matrix_local @ Vector(c) for c in o.bound_box]
    if min(p.x for p in pts) >= LIST[0] and max(p.x for p in pts) <= LIST[1] and min(p.y for p in pts) >= LIST[2] and max(p.y for p in pts) <= LIST[3]:
        continue
    o = u_mrezu(o); bm = bmesh.new(); bm.from_mesh(o.data); ml = o.matrix_local; inv = ml.inverted()
    for co, no in REZ:                                    # ravnina u prostoru karte -> prostor objekta
        co_o = inv @ co; no_o = (inv.to_3x3().transposed().inverted() @ no) if False else (ml.to_3x3().transposed() @ no).normalized()
        g = bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=co_o, plane_no=no_o, clear_outer=True)
        rub = [e for e in g["geom_cut"] if isinstance(e, bmesh.types.BMEdge)]
        if rub:
            try: bmesh.ops.holes_fill(bm, edges=rub, sides=0)
            except Exception: pass
    bm.to_mesh(o.data); bm.free(); odrezano += 1
    if len(o.data.vertices) == 0: sakrij(o)
INFO("odrezano izvan lista", odrezano)
for o in scn.objects:                                    # drveće i pribadače izvan lista
    if o.parent == M and o.type == "EMPTY":
        p = o.matrix_local.translation
        if not (LIST[0] <= p.x <= LIST[1] and LIST[2] <= p.y <= LIST[3]): sakrij(o)

# ---------------- materijali, pod, zid ----------------
def mat(ime, boja, hrap=0.6):
    m = bpy.data.materials.new(ime); m.use_nodes = True; m.diffuse_color = boja + (1.0,)
    pb = m.node_tree.nodes["Principled BSDF"]; pb.inputs["Base Color"].default_value = boja + (1.0,); pb.inputs["Roughness"].default_value = hrap
    return m
def kutija(ime, vel, sredina, m):
    me = bpy.data.meshes.new(ime); bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts: v.co = Vector((v.co.x * vel[0], v.co.y * vel[1], v.co.z * vel[2]))
    bm.to_mesh(me); bm.free(); me.materials.append(m)
    o = bpy.data.objects.new(ime, me); scn.collection.objects.link(o); o.location = sredina; return o
M_ZID, M_POD = mat("EP24_Zid", (0.92, 0.92, 0.9), 0.9), mat("EP24_Pod", (0.75, 0.72, 0.68), 0.8)
more = O["More"].active_material if "More" in O else mat("EP24_More", (0.45, 0.65, 0.85))
a, b = na_kartu(LIST[0], LIST[2], 0), na_kartu(LIST[1], LIST[3], 0)
kutija("EP24_ListKarte", (b.x - a.x, b.y - a.y, 0.003), ((a.x + b.x) / 2, (a.y + b.y) / 2, 0.0015), more)
kutija("EP24_Pod", (30, 30, 0.02), (0, 0, -0.01), M_POD)
kutija("EP24_Zid", (30, 0.1, 6), (0, b.y + 1.5, 3.0), M_ZID)

# ---------------- veliko zeleno dugme (play) ispred karte ----------------
M_ZEL, M_SIVO, M_BIJ = mat("EP24_Dugme", (0.1, 0.75, 0.2), 0.25), mat("EP24_Stalak", (0.25, 0.25, 0.28), 0.5), mat("EP24_Play", (0.97, 0.97, 0.97), 0.3)
DUGME_XY = Vector((0.0, JUG - 1.3))
DUGME_Z = 0.42                                     # vrh dugmeta u visini ruku sva tri lika (mali 0,97 m), ne skriva malog
def valjak(ime, r, h, z0, m, seg=48):
    me = bpy.data.meshes.new(ime); bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, segments=seg, radius1=r, radius2=r, depth=h)
    for v in bm.verts: v.co.z += h / 2
    bm.to_mesh(me); bm.free(); me.materials.append(m)
    for p in me.polygons: p.use_smooth = True
    o = bpy.data.objects.new(ime, me); scn.collection.objects.link(o); o.location = (DUGME_XY.x, DUGME_XY.y, z0); return o
valjak("EP24_DugmeStalak", 0.24, DUGME_Z - 0.081, 0, M_SIVO)
valjak("EP24_DugmeRub", 0.27, 0.03, DUGME_Z - 0.08, M_SIVO)
DUGME = valjak("EP24_Dugme", 0.22, 0.075, DUGME_Z - 0.055, M_ZEL)      # pritisne se 3 cm (animacija u koraku 3)
me = bpy.data.meshes.new("EP24_PlayZnak"); bm = bmesh.new()
for x, y in ((-0.05, 0.08), (-0.05, -0.08), (0.095, 0.0)): bm.verts.new((x, y, 0))
bm.faces.new(bm.verts); bm.to_mesh(me); bm.free(); me.materials.append(M_BIJ)
pz = bpy.data.objects.new("EP24_PlayZnak", me); scn.collection.objects.link(pz); pz.parent = DUGME
pz.location = (0, 0, 0.0755); pz.rotation_euler = (0, 0, math.radians(90))   # trokut pokazuje prema karti

# ---------------- makete (naša vozila, umanjena) ----------------
GRAD = {"Hamburg": (318.7, -200.9), "Hannover": (290.0, -330.0), "Frankfurt": (222.4, -603.9), "Muenchen": (440.5, -829.5), "Wien": (792.0, -821.0)}
def igracka(ime, kol, mjerilo):
    e = bpy.data.objects.new(ime, None); e.instance_type = "COLLECTION"; e.instance_collection = bpy.data.collections[kol]
    scn.collection.objects.link(e); e.scale = (mjerilo,) * 3; return e
def obujam(e):
    """stvarni obujam makete (iz depsgrapha: kolekcije vozila nisu u ishodištu)"""
    bpy.context.view_layer.update(); dg_ = bpy.context.evaluated_depsgraph_get(); P = []
    for inst in dg_.object_instances:
        if inst.is_instance and inst.parent and inst.parent.name == e.name and inst.object.type == "MESH":
            P += [inst.matrix_world @ Vector(c) for c in inst.object.bound_box]
    return Vector([min(p[i] for p in P) for i in range(3)]), Vector([max(p[i] for p in P) for i in range(3)])
def postavi(e, mjesto):
    """sredina makete na mjesto (x, y), kotači na pod"""
    lo, hi = obujam(e)
    e.location += Vector((mjesto.x - (lo.x + hi.x) / 2, mjesto.y - (lo.y + hi.y) / 2, 0.004 - lo.z))
# likovi stoje iza dugmeta (između dugmeta i karte), licem prema kameri; makete na podu uz njih
POZ = {"cura": (-0.6, DUGME_XY.y + 0.5), "mali": (0.0, DUGME_XY.y + 0.42), "srednji": (0.6, DUGME_XY.y + 0.5)}
VLAK = igracka("EP24_Vlak", "ModerniVlak", 0.07)
BUS = igracka("EP24_Bus", "Autobus", 0.14)
AUTO = igracka("EP24_Auto", "Auto", 0.2)
for e_, mj_ in ((VLAK, Vector((-1.3, POZ["cura"][1] + 0.05, 0))), (BUS, Vector((1.2, POZ["srednji"][1] + 0.35, 0))),
                (AUTO, Vector((1.0, POZ["srednji"][1] - 0.15, 0)))):
    postavi(e_, mj_)
    lo_, hi_ = obujam(e_); INFO("maketa", e_.name, "dulj", round(hi_.x - lo_.x, 3), "vis", round(hi_.z - lo_.z, 3))

# ---------------- likovi ----------------
LIK = {"cura": 127, "mali": 107, "srednji": 100, "pjesak": 110}
L = {}
for uloga, (x, y) in POZ.items():
    kor = lik3_uvezi.uvezi_lika(LIK[uloga], scena=scn)[0]
    kor.matrix_world = Matrix.Translation((x, y, 0))                     # lik gleda -y (prema kameri)
    L[uloga] = kor
PJ = lik3_uvezi.uvezi_lika(LIK["pjesak"], scena=scn)[0]                 # maketa pješaka: umanjeni lik ≈ 25 cm
PJ.matrix_world = Matrix.Translation((-0.3, POZ["mali"][1] - 0.2, 0)) @ Matrix.Scale(0.22, 4)
bpy.context.view_layer.update()
for uloga, kor in L.items():
    INFO("lik", uloga, LIK[uloga], "visina", round(max((o.matrix_world @ Vector(v)).z for o in kor.children_recursive if o.type == "MESH" for v in o.bound_box), 2))

# ---------------- tablet s našom app na stalku uz dugme, ekranom prema kameri ----------------
with bpy.data.libraries.load(D + "kitovi/EK_Kit.blend", link=True) as (f, t):
    t.collections = ["EK_Tablet"]
TAB = bpy.data.objects.new("EP24_Tablet", None); TAB.instance_type = "COLLECTION"; TAB.instance_collection = t.collections[0]
scn.collection.objects.link(TAB); TAB.scale = (2.2,) * 3
kutija("EP24_TabletStalak", (0.35, 0.3, 0.62), (DUGME_XY.x + 1.6, DUGME_XY.y - 0.1, 0.31), M_SIVO)
TAB.location = (DUGME_XY.x + 1.6, DUGME_XY.y - 0.1, 0.62)

# ---------------- svjetlo ----------------
if "Sunce" in O:
    O["Sunce"].rotation_euler = (math.radians(40), 0, math.radians(-25)); O["Sunce"].data.angle = math.radians(3); O["Sunce"].data.energy = 2.0
sv = bpy.data.lights.new("EP24_Ispuna", "AREA"); sv.energy = 300; sv.size = 6
o = bpy.data.objects.new("EP24_Ispuna", sv); scn.collection.objects.link(o); o.location = (0, JUG - 4.0, 5.0); o.rotation_euler = (math.radians(40), 0, 0)

# ---------------- mirna kamera 9:16: cijela karta, likovi, dugme, tablet; rub 5 % ----------------
bpy.context.view_layer.update()
tocke = [na_kartu(*p, 0) for p in GRAD.values()]                   # cijele vožnje (polazišta i ciljevi), ne cijeli list
for kor in L.values():
    tocke += [o.matrix_world @ Vector(v) for o in kor.children_recursive if o.type == "MESH" for v in o.bound_box]
tocke += [TAB.matrix_world @ Vector((x, y, z)) for x in (-0.09, 0.09) for y in (-0.1, 0.1) for z in (0, 0.26)]
tocke += [Vector((DUGME_XY.x + x, DUGME_XY.y + y, z)) for x in (-0.27, 0.27) for y in (-0.27, 0.27) for z in (0, DUGME_Z)]
for e_ in (VLAK, BUS, AUTO):
    lo_, hi_ = obujam(e_); tocke += [lo_, hi_]
LENS = 24.0
d = Vector((0, math.cos(math.radians(34)), -math.sin(math.radians(34)))).normalized()
cd = bpy.data.cameras.new("CAM_EP24_9x16"); cd.lens = LENS; cd.clip_start = 0.01; cd.clip_end = 300
cam = bpy.data.objects.new("CAM_EP24_9x16", cd); scn.collection.objects.link(cam)
rot = d.to_track_quat("-Z", "Y"); R = rot.to_matrix(); Ri = R.inverted()
tv = 0.95 * 18.0 / LENS; th = tv * 1080 / 1920
T = sum(tocke, Vector()) / len(tocke)
for _ in range(4):
    lok = [Ri @ (p - T) for p in tocke]
    dist = max(max(abs(q.x) / th, abs(q.y) / tv) + q.z for q in lok)
    C = T - d * dist
    lc = [Ri @ (p - C) for p in tocke]
    sx = [q.x / -q.z for q in lc]; sy = [q.y / -q.z for q in lc]
    T = T + R @ Vector(((max(sx) + min(sx)) / 2 * dist, (max(sy) + min(sy)) / 2 * dist, 0))
lok = [Ri @ (p - T) for p in tocke]; dist = max(max(abs(q.x) / th, abs(q.y) / tv) + q.z for q in lok)
cam.location = T - d * dist; cam.rotation_euler = rot.to_euler()
INFO("kamera", tuple(round(x, 2) for x in cam.location), "udaljenost", round(dist, 2))
scn.camera = cam
scn.render.resolution_x, scn.render.resolution_y = 1080, 1920; scn.render.resolution_percentage = 50
INFO("gradovi", {g: tuple(round(x, 2) for x in na_kartu(*p)) for g, p in GRAD.items()}, "list", tuple(round(x, 2) for x in a), tuple(round(x, 2) for x in b))
if nacin == "spremi":
    AL.spremi_blend("EP24_Karta_Pod", [("9x16", cam, (1080, 1920))], mapa=OUT)
