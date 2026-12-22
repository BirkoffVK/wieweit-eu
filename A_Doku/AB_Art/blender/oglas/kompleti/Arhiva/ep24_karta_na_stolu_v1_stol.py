# EP24 Karta na stolu (Video-Sprint V-24). Karta DACH (scena "Karta" iz scena_oglas_sve.blend) kao ploča na velikom stolu;
# likovi postave pješaka, vlak, bus i auto u Hamburg, svako vozi svoju rutu, nakon svake vožnje tablet pokaže odgovor (≤ 1 s).
# Korak 1 (20. 12.): scena - stol, karta u mjerilu, igračke, likovi, tablet, mirna kamera. Animacija tek nakon pregleda.
#   blender -b ../scena_oglas_sve.blend --python ep24_karta_na_stolu.py -- spremi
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

# ---------------- mjerilo karte ----------------
K = 1.0 / 800.0                                   # 1 m karte (≈ 1,3 km) = 1,25 mm na stolu; DACH ≈ 1,04 x 1,36 m
STOL_Z = 0.50                                      # ploča stola (likovi 0,97-1,41 m)
STOL = (2.4, 2.0)                                  # širina (x) i dubina (y) stola
SJEVER = STOL[1] / 2                               # sjeverni rub stola, uz njega stoje likovi
LIST = (-60.0, 900.0, -1160.0, -15.0)              # list karte u jedinicama karte: x od, do, y od, do
X0 = -(LIST[0] + LIST[1]) / 2 * K
Y0 = SJEVER - 0.02 - LIST[3] * K
Z0 = STOL_Z + 0.004
def na_stol(mx, my, mz=10.0):
    """točka karte (jedinice karte) -> svijet"""
    return Vector((X0 + mx * K, Y0 + my * K, Z0 + mz * K))

M = O["Karta_Mjerilo"]
M.scale = (K, K, K); M.location = (X0, Y0, Z0)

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

# ---------------- materijali, stol, pod, zid ----------------
def mat(ime, boja, hrap=0.6):
    m = bpy.data.materials.new(ime); m.use_nodes = True; m.diffuse_color = boja + (1.0,)
    pb = m.node_tree.nodes["Principled BSDF"]; pb.inputs["Base Color"].default_value = boja + (1.0,); pb.inputs["Roughness"].default_value = hrap
    return m
def kutija(ime, vel, sredina, m):
    me = bpy.data.meshes.new(ime); bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts: v.co = Vector((v.co.x * vel[0], v.co.y * vel[1], v.co.z * vel[2]))
    bm.to_mesh(me); bm.free(); me.materials.append(m)
    o = bpy.data.objects.new(ime, me); scn.collection.objects.link(o); o.location = sredina; return o
M_DRVO = mat("EP24_Stol", (0.55, 0.36, 0.2), 0.45)
M_ZID, M_POD = mat("EP24_Zid", (0.92, 0.92, 0.9), 0.9), mat("EP24_Pod", (0.75, 0.72, 0.68), 0.8)
more = O["More"].active_material if "More" in O else mat("EP24_More", (0.45, 0.65, 0.85))
kutija("EP24_StolPloca", (STOL[0], STOL[1], 0.05), (0, 0, STOL_Z - 0.025), M_DRVO)
for sx in (-1, 1):
    for sy in (-1, 1):
        kutija("EP24_StolNoga", (0.08, 0.08, STOL_Z - 0.05), (sx * (STOL[0] / 2 - 0.1), sy * (STOL[1] / 2 - 0.1), (STOL_Z - 0.05) / 2), M_DRVO)
a, b = na_stol(LIST[0], LIST[2], 0), na_stol(LIST[1], LIST[3], 0)
list_ = kutija("EP24_ListKarte", (b.x - a.x, b.y - a.y, 0.003), ((a.x + b.x) / 2, (a.y + b.y) / 2, STOL_Z + 0.0015), more)
kutija("EP24_Pod", (8, 8, 0.02), (0, 0, -0.01), M_POD)
kutija("EP24_Zid", (8, 0.1, 4), (0, SJEVER + 1.1, 2.0), M_ZID)

# ---------------- igračke (naša vozila, umanjena) ----------------
GRAD = {"Hamburg": (318.7, -200.9), "Bremen": None, "Hannover": None}
HAMBURG = na_stol(*GRAD["Hamburg"])
def igracka(ime, kol, mjerilo, mjesto, kut):
    e = bpy.data.objects.new(ime, None); e.instance_type = "COLLECTION"; e.instance_collection = bpy.data.collections[kol]
    scn.collection.objects.link(e); c = bpy.data.collections[kol]
    zmin = min((o.matrix_world @ Vector(v)).z for o in c.all_objects if o.type == "MESH" for v in o.bound_box)
    e.scale = (mjerilo,) * 3; e.rotation_euler = (0, 0, math.radians(kut))
    e.location = Vector((mjesto.x, mjesto.y, STOL_Z + 0.004 - zmin * mjerilo)); return e
def obujam(e):
    """stvarni obujam igračke (iz depsgrapha: kolekcije vozila nisu u ishodištu)"""
    bpy.context.view_layer.update(); dg_ = bpy.context.evaluated_depsgraph_get(); P = []
    for inst in dg_.object_instances:
        if inst.is_instance and inst.parent and inst.parent.name == e.name and inst.object.type == "MESH":
            P += [inst.matrix_world @ Vector(c) for c in inst.object.bound_box]
    return Vector([min(p[i] for p in P) for i in range(3)]), Vector([max(p[i] for p in P) for i in range(3)])
def postavi(e, mjesto):
    """sredina igračke na mjesto (x, y), kotači na ploču"""
    lo, hi = obujam(e)
    e.location += Vector((mjesto.x - (lo.x + hi.x) / 2, mjesto.y - (lo.y + hi.y) / 2, STOL_Z + 0.004 - lo.z))
# parkirane na sjevernom rubu lista (more / Danska), ispred likova; svaka u dosegu svog lika
Y_PARK = SJEVER - 0.09
VLAK = igracka("EP24_Vlak", "ModerniVlak", 0.045, Vector((-0.42, Y_PARK, 0)), 0)
BUS = igracka("EP24_Bus", "Autobus", 0.065, Vector((0.22, Y_PARK, 0)), 0)
AUTO = igracka("EP24_Auto", "Auto", 0.085, Vector((0.48, Y_PARK, 0)), 0)
for e_, x_ in ((VLAK, -0.38), (BUS, 0.22), (AUTO, 0.48)):
    postavi(e_, Vector((x_, Y_PARK, 0)))
    lo_, hi_ = obujam(e_); INFO("igracka", e_.name, "dulj", round(hi_.x - lo_.x, 3), "vis", round(hi_.z - lo_.z, 3))

# ---------------- likovi ----------------
LIK = {"cura": 127, "mali": 107, "srednji": 100, "pjesak": 110}
POZ = {"cura": (-0.55, SJEVER + 0.2), "mali": (-0.12, SJEVER + 0.17), "srednji": (0.42, SJEVER + 0.2)}
L = {}
for uloga, (x, y) in POZ.items():
    kor = lik3_uvezi.uvezi_lika(LIK[uloga], scena=scn)[0]
    kor.matrix_world = Matrix.Translation((x, y, 0))                     # lik gleda -y (prema kameri)
    L[uloga] = kor
PJ = lik3_uvezi.uvezi_lika(LIK["pjesak"], scena=scn)[0]                 # figurica pješaka (umanjeni lik)
PJ.matrix_world = Matrix.Translation((-0.12, Y_PARK, STOL_Z + 0.004)) @ Matrix.Scale(0.08, 4)
bpy.context.view_layer.update()
for uloga, kor in L.items():
    rig = O["L3_%d_RIG" % LIK[uloga]]
    INFO("lik", uloga, LIK[uloga], "visina", round(max((o.matrix_world @ Vector(v)).z for o in kor.children_recursive if o.type == "MESH" for v in o.bound_box), 2))

# ---------------- tablet s našom app (stoji na stolu, ekranom prema kameri) ----------------
with bpy.data.libraries.load(D + "kitovi/EK_Kit.blend", link=True) as (f, t):
    t.collections = ["EK_Tablet"]
TAB = bpy.data.objects.new("EP24_Tablet", None); TAB.instance_type = "COLLECTION"; TAB.instance_collection = t.collections[0]
scn.collection.objects.link(TAB); TAB.location = (0.42, -0.62, STOL_Z); TAB.scale = (1.4,) * 3

# ---------------- svjetlo ----------------
if "Sunce" in O:
    O["Sunce"].rotation_euler = (math.radians(40), 0, math.radians(-25)); O["Sunce"].data.angle = math.radians(3); O["Sunce"].data.energy = 2.6
sv = bpy.data.lights.new("EP24_Ispuna", "AREA"); sv.energy = 60; sv.size = 3
o = bpy.data.objects.new("EP24_Ispuna", sv); scn.collection.objects.link(o); o.location = (0, -2.5, 3.0); o.rotation_euler = (math.radians(40), 0, 0)

# ---------------- mirna kamera 9:16: cijeli list karte, likovi, tablet; rub 5 % ----------------
bpy.context.view_layer.update()
tocke = [na_stol(x, y, 0) for x in (LIST[0], LIST[1]) for y in (LIST[2], LIST[3])]
for kor in L.values():
    tocke += [o.matrix_world @ Vector(v) for o in kor.children_recursive if o.type == "MESH" for v in o.bound_box]
tocke += [TAB.matrix_world @ Vector((x, y, z)) for x in (-0.09, 0.09) for y in (-0.1, 0.1) for z in (0, 0.26)]
LENS = 35.0
d = Vector((0, math.cos(math.radians(48)), -math.sin(math.radians(48)))).normalized()
cd = bpy.data.cameras.new("CAM_EP24_9x16"); cd.lens = LENS; cd.clip_start = 0.01; cd.clip_end = 100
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
    pomak = R @ Vector(((max(sx) + min(sx)) / 2 * dist, (max(sy) + min(sy)) / 2 * dist, 0))
    T = T + pomak
lok = [Ri @ (p - T) for p in tocke]; dist = max(max(abs(q.x) / th, abs(q.y) / tv) + q.z for q in lok)
cam.location = T - d * dist; cam.rotation_euler = rot.to_euler()
INFO("kamera", tuple(round(x, 2) for x in cam.location), "udaljenost", round(dist, 2))
scn.camera = cam
scn.render.resolution_x, scn.render.resolution_y = 1080, 1920; scn.render.resolution_percentage = 50
INFO("Hamburg", tuple(round(x, 3) for x in HAMBURG), "list", tuple(round(x, 3) for x in a), tuple(round(x, 3) for x in b))
if nacin == "spremi":
    AL.spremi_blend("EP24_Karta_Stol", [("9x16", cam, (1080, 1920))], mapa=OUT)
