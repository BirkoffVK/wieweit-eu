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
scn.frame_start, scn.frame_end = 1, 900
scn.render.fps = 24
O = bpy.data.objects
for k in [k for k in bpy.data.collections if k.name.startswith("Lik3_")]:      # likovi iz scene Vozila_i_likovi
    for o in list(k.all_objects): bpy.data.objects.remove(o, do_unlink=True)
    bpy.data.collections.remove(k)
INFO = lambda *a: print("EP24", *a)


# ---------------- mjerilo karte: 10 m na podu ----------------
LIST = (-60.0, 900.0, -1160.0, -15.0)              # list karte u jedinicama karte: x od, do, y od, do
K = 10.0 / (LIST[3] - LIST[2])                     # dulja strana lista = 10 m (≈ 1 : 115); DACH ≈ 7,3 x 9,5 m
KZ = K * 0.15                                      # visine spljoštene: kopno 1,3 cm, Alpe do 6 cm (likovi hodaju i trče po karti)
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

# ---------------- tablet s našom app na stalku uz dugme, ekranom prema kameri ----------------
with bpy.data.libraries.load(D + "kitovi/EK_Kit.blend", link=True) as (f, t):
    t.collections = ["EK_Tablet"]
TAB = bpy.data.objects.new("EP24_Tablet", None); TAB.instance_type = "COLLECTION"; TAB.instance_collection = t.collections[0]
scn.collection.objects.link(TAB); TAB.scale = (5.0,) * 3                 # veliki tablet (ekran ≈ 1,3 m): odgovor se čita i iz visoke kamere
kutija("EP24_TabletStalak", (0.7, 0.6, 0.1), (DUGME_XY.x + 1.45, DUGME_XY.y + 0.05, 0.05), M_SIVO)
TAB.location = (DUGME_XY.x + 1.45, DUGME_XY.y + 0.05, 0.1)


# ---------------- makete: naša vozila umanjena, kao prave mreže (A147/A148 mjere bound_box) ----------------
GRAD = {"Hamburg": (318.7, -200.9), "Hannover": (290.0, -330.0), "Frankfurt": (222.4, -603.9), "Muenchen": (440.5, -829.5),
        "Salzburg": (548.0, -868.0), "Wien": (792.0, -821.0)}
def maketa(ime, kol, mjerilo):
    """mreža iz kolekcije vozila (svi dijelovi, materijali), ishodište = sredina dna, naprijed +x"""
    e = bpy.data.objects.new("_tmp", None); e.instance_type = "COLLECTION"; e.instance_collection = bpy.data.collections[kol]
    scn.collection.objects.link(e); e.scale = (mjerilo,) * 3; bpy.context.view_layer.update()
    dg_ = bpy.context.evaluated_depsgraph_get(); bm = bmesh.new(); mats = []; dijelovi = []
    for inst in dg_.object_instances:                                   # prvo popis (ništa se ne stvara dok traje petlja)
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
    me = bpy.data.meshes.new(ime); bm.to_mesh(me); bm.free()
    for m in mats: me.materials.append(m)
    o = bpy.data.objects.new(ime, me); scn.collection.objects.link(o); o.rotation_mode = "XYZ"
    INFO("maketa", ime, "dulj", round(hi.x - lo.x, 3), "sir", round(hi.y - lo.y, 3), "vis", round(hi.z - lo.z, 3))
    return o
VLAK = maketa("EP24_Vlak", "ModerniVlak", 0.07)
BUS = maketa("EP24_Bus", "Autobus", 0.14)
AUTO = maketa("EP24_Auto", "Auto", 0.2)

# ---------------- likovi i pješak ----------------
import animacije as AN, lik3_lice, emocije as EM
s = lambda sek: 1 + AN._kadrovi(sek)
LIK = {"cura": 127, "mali": 107, "srednji": 100, "pjesak": 110}
POZ = {"mali": Vector((-0.42, DUGME_XY.y + 0.43, 0)), "cura": Vector((0.0, DUGME_XY.y + 0.38, 0)), "srednji": Vector((0.42, DUGME_XY.y + 0.43, 0))}
L = {}
for uloga, p in POZ.items():
    kor = lik3_uvezi.uvezi_lika(LIK[uloga], scena=scn)[0]
    kor.matrix_world = Matrix.Translation(p)                             # lik gleda -y (prema kameri)
    AN._mjere(kor); L[uloga] = kor
RIG = {u: AN.rig_od(k) for u, k in L.items()}
PJ = lik3_uvezi.uvezi_lika(LIK["pjesak"], scena=scn)[0]; PJ_SK = 0.22
# kutija oko figurice (nevidljiva): nju likovi nose; figurica je dijete kutije dok ne krene
me = bpy.data.meshes.new("EP24_PjesakKutija"); bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0)
for v in bm.verts: v.co = Vector((v.co.x * 0.11, v.co.y * 0.08, (v.co.z + 0.5) * 0.27))
bm.to_mesh(me); bm.free(); PK = bpy.data.objects.new("EP24_PjesakKutija", me); scn.collection.objects.link(PK)
PK.hide_render = True; PK.display_type = "WIRE"; PK.rotation_mode = "XYZ"

# ---------------- početni raspored: makete na podu iza likova (između njih i karte) ----------------
NA_PODU = {"mali": (PK, Vector((-0.45, POZ["mali"].y + 0.5, 0)), 0.0), "cura": (VLAK, Vector((0.0, POZ["cura"].y + 0.62, 0)), 0.0),
           "srednji": (BUS, Vector((0.55, POZ["srednji"].y + 0.48, 0)), 0.0)}
for u, (o, p, kut) in NA_PODU.items():
    o.location = p + Vector((0, 0, 0.004)); o.rotation_euler = (0, 0, kut)
PJ.parent = PK; PJ.matrix_parent_inverse = Matrix.Identity(4)
PJ.location = (0, 0, 0); PJ.rotation_euler = (0, 0, math.radians(180)); PJ.scale = (PJ_SK,) * 3   # figurica gleda +y (prema karti) dok je u kutiji
bpy.context.view_layer.update()
AUTO_NA_BUSU = Matrix.Translation((0.0, 0.0, max((BUS.matrix_world @ Vector(c)).z for c in BUS.bound_box) - BUS.location.z + 0.002))
def auto_na_busu(f0, f1):
    """auto leži na krovu busa (složene makete) - prati bus po kadru"""
    for f in range(f0, f1 + 1):
        scn.frame_set(f); bpy.context.view_layer.update()
        AUTO.matrix_world = BUS.matrix_world @ AUTO_NA_BUSU
        AUTO.keyframe_insert("location", frame=f); AUTO.keyframe_insert("rotation_euler", frame=f)

# ---------------- polazišta vožnji na karti (V-24) ----------------
Z_KOPNO = na_kartu(0, 0, 10).z
def ruta(ime):
    o = O[ime]; sp = o.data.splines[0]
    return [Vector((X0 + (o.matrix_world @ p.co.xyz).x * K, Y0 + (o.matrix_world @ p.co.xyz).y * K, Z_KOPNO)) for p in sp.points]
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
RUTA = ruta("Ruta"); RUTA_L = duljine(RUTA)
VL = VLAK.dimensions.x
l_m = min(range(len(RUTA)), key=lambda i: (RUTA[i] - na_kartu(*GRAD["Muenchen"])).length); L_M = RUTA_L[l_m]
L_VC = L_M - VL / 2 - 0.05                                               # sredina vlaka: stražnji kraj u Münchenu, vlak gleda prema Hamburgu
VC, vsm = na_duljini(RUTA, RUTA_L, L_VC); V_KUT = math.atan2(-vsm.y, -vsm.x)   # smjer vožnje = prema manjoj duljini
CILJ = {"mali": Vector((-0.75, -2.2, Z_KOPNO)), "cura": Vector((VC.x, VC.y, Z_KOPNO)), "bus": Vector((0.85, -2.15, Z_KOPNO)),
        "auto": Vector((1.2, -2.5, Z_KOPNO))}
KUT = {"mali": 0.0, "cura": V_KUT, "bus": 0.0, "auto": math.pi}
STOJI = {"mali": CILJ["mali"] - Vector((0, 0.3, 0)), "cura": CILJ["cura"] + Vector((0.36, 0, 0)), "srednji": CILJ["bus"] - Vector((0, 0.33, 0))}
for k_, v_ in STOJI.items(): v_.z = 0.0
INFO("vlak sredina", tuple(round(x, 2) for x in VC), "kut", round(math.degrees(V_KUT)), "L_M", round(L_M, 2), "ruta", round(RUTA_L[-1], 2))

# ---------------- radnja: dohvati maketu, otrči, postavi, vrati se, dugme ----------------
KD = {}
def put(a, b, *sred):
    return [Vector((p.x, p.y, AN.tlo(p.x, p.y, iznad=1.0))) for p in (a,) + sred + (b,)]
def otrci_s_maketom(u, mak, k0, cilj_poz, okret_k=0.7):
    kor = L[u]
    k = AN.A20_okreni_se(kor, mak.matrix_world.translation, k0, trajanje=okret_k)
    k = AN.A147_podigni_predmet(kor, mak, k + 1, trajanje=1.0)
    scn.frame_set(k); start = kor.matrix_world.translation.copy()
    k2 = AN.A173_trci(kor, put(start, STOJI[u] if cilj_poz is None else cilj_poz), k + 1, njihanje_ruku=0.0, brzina_trka=2.6, po_tlu=True)
    AN.A146_nosi_predmet(kor, mak, k, k2)
    return k2
def natrag(u, k0):
    kor = L[u]; scn.frame_set(k0); start = kor.matrix_world.translation.copy()
    k = AN.A20_okreni_se(kor, POZ[u] + Vector((0, 0, 0)), k0, trajanje=0.7)
    return AN.A173_trci(kor, put(start, POZ[u]), k + 1, brzina_trka=3.0, po_tlu=True)

if True:
    for u, kor in L.items(): AN.kljuc(kor, 1)
    K0 = s(1.0)                                                           # 0-1 s: pogled u kameru, uši, osmijeh
    # mali: pješak
    km = otrci_s_maketom("mali", PK, K0, None)
    km = AN.A148_spusti_predmet(L["mali"], PK, CILJ["mali"], km + 1, trajanje=0.9, zakret=KUT["mali"], simetrican=False)
    KD["mali_postavio"] = km
    km_n = natrag("mali", km + 2)
    # cura: vlak (kreće 4 sličice poslije)
    kc = otrci_s_maketom("cura", VLAK, K0 + 4, None)
    kc = AN.A20_okreni_se(L["cura"], CILJ["cura"], kc + 1, trajanje=0.6)
    kc = AN.A148_spusti_predmet(L["cura"], VLAK, CILJ["cura"], kc + 1, trajanje=1.1, zakret=KUT["cura"], simetrican=False)
    KD["cura_postavila"] = kc
    kc_n = natrag("cura", kc + 2)
    # srednji: bus s autom na krovu; spusti bus, skine auto, okrene se desno i postavi auto
    ks = otrci_s_maketom("srednji", BUS, K0 + 2, None)
    ks = AN.A148_spusti_predmet(L["srednji"], BUS, CILJ["bus"], ks + 1, trajanje=1.0, zakret=KUT["bus"], simetrican=False)
    auto_na_busu(1, ks)
    ks = AN.A147_podigni_predmet(L["srednji"], AUTO, ks + 2, trajanje=0.9)
    ks = AN.A20_okreni_se(L["srednji"], CILJ["auto"] + Vector((0, 0.0, 0)), ks + 1, trajanje=0.7)
    AN.A146_nosi_predmet(L["srednji"], AUTO, ks - AN._kadrovi(0.7), ks)
    ks = AN.A148_spusti_predmet(L["srednji"], AUTO, CILJ["auto"], ks + 1, trajanje=0.9, zakret=KUT["auto"], simetrican=False)
    KD["srednji_postavio"] = ks
    ks_n = natrag("srednji", ks + 2)
    KD["natrag"] = {"mali": km_n, "cura": kc_n, "srednji": ks_n}
    # dugme: sva trojica zajedno, čim stigne zadnji
    K_D = max(km_n, kc_n, ks_n) + AN._kadrovi(0.5)
    RUKA = {"mali": "L", "cura": "R", "srednji": "R"}
    TOCKA = {"mali": Vector((-0.1, DUGME_XY.y + 0.05, DUGME_Z)), "cura": Vector((0.03, DUGME_XY.y + 0.1, DUGME_Z)), "srednji": Vector((0.12, DUGME_XY.y + 0.04, DUGME_Z))}
    pritisak, kraj_p = {}, {}
    for u in L:
        scn.frame_set(KD["natrag"][u]); AN.A01_disi(L[u], KD["natrag"][u] + 1, (K_D - KD["natrag"][u]) / AN._fps(), seed=LIK[u], treptanje=False)
        pritisak[u], kraj_p[u] = AN.A201_pritisni_dugme(L[u], TOCKA[u], K_D, trajanje=0.9, ruka=RUKA[u], dubina=0.03)
    K_P = max(pritisak.values()); KD["dugme"] = K_P
    DUGME.keyframe_insert("location", frame=K_P - 3); DUGME.location.z -= 0.03; DUGME.keyframe_insert("location", frame=K_P)
    DUGME.keyframe_insert("location", frame=K_P + AN._kadrovi(0.3)); DUGME.location.z += 0.03; DUGME.keyframe_insert("location", frame=K_P + AN._kadrovi(0.3) + 4)
    K_V = K_P + AN._kadrovi(0.4)                                          # vožnje kreću

# ---------------- vožnje jedna za drugom (v4, Kresimir 20. 12.: svaka 1,5-2 s; kamera prati jedno po jedno vozilo) ----------------
# po vožnji: kamera doleti do vozila (LET) - vožnja - kamera se vrati likovima (LET) - tablet s odgovorom 1 s - sljedeća
def vozi(o, P, k0, trajanje, kut0=None):
    """predmet po putu P (svijet) od k0, ubrza i uspori; smjer = smjer puta (naprijed +x)"""
    Lr = duljine(P); n = AN._kadrovi(trajanje)
    for i in range(n + 1):
        u = i / n; e = u * u * (3 - 2 * u)
        p, sm = na_duljini(P, Lr, e * Lr[-1])
        o.location = p; o.rotation_euler = (0, 0, math.atan2(sm.y, sm.x))
        o.keyframe_insert("location", frame=k0 + i); o.keyframe_insert("rotation_euler", frame=k0 + i)
    return k0 + n
if True:
    T_ODG = AN._kadrovi(1.0); LET = AN._kadrovi(0.8)
    VOZNJE = []                                                            # (ime, kA dolijeće, k0 kreće, k1 stoji, t0 tablet, t1 kraj tableta)
    def zapisi(ime, kA, k0, k1):
        t0 = k1 + LET; VOZNJE.append((ime, kA, k0, k1, t0, t0 + T_ODG)); return t0 + T_ODG
    # 1 pješak: figurica izađe iz kutije, okrene se i hoda 20 cm (≈ 1,5 s)
    kA = K_V; k = kA + LET
    scn.frame_set(k); bpy.context.view_layer.update(); Mp = PJ.matrix_world.copy()
    PJ.parent = None; PJ.matrix_world = Mp
    PJ.keyframe_insert("location", frame=k); PJ.keyframe_insert("rotation_euler", frame=k); PJ.keyframe_insert("scale", frame=k)
    p0 = Mp.translation.copy(); p1 = p0 + Vector((0.2, 0, 0))
    AN._mjere(PJ)
    k1 = AN.A20_okreni_se(PJ, p1 + Vector((0.2, 0, 0)), k + 1, trajanje=0.3)
    k1 = AN.A02_hoda(PJ, [Vector((p0.x, p0.y, p0.z)), Vector((p1.x, p1.y, p0.z))], k1 + 1, brzina_hoda=0.4)
    kA = zapisi("pjesak", kA, k, k1)
    # 2 vlak: iz Münchena po pruzi do Hamburga (2 s)
    k = kA + LET
    l0 = L_VC; Pv = [na_duljini(RUTA, RUTA_L, l)[0] for l in [l0 - i * 0.05 for i in range(int((l0 - VL / 2 - 0.1) / 0.05) + 1)]]
    k1 = vozi(VLAK, Pv, k, 2.0); kA = zapisi("vlak", kA, k, k1)
    # 3 bus: do Salzburga (1,6 s)
    k = kA + LET
    Sb = na_kartu(*GRAD["Salzburg"])
    k1 = vozi(BUS, [CILJ["bus"], CILJ["bus"] + Vector((0.12, 0, 0)), Vector((Sb.x - 0.05, Sb.y + 0.12, Z_KOPNO)), Vector((Sb.x, Sb.y, Z_KOPNO))], k, 1.6)
    kA = zapisi("bus", kA, k, k1)
    # 4 auto: kroz München autocestom do Frankfurta (2 s)
    k = kA + LET
    PA = list(reversed(ruta("KD_Put_Auto")))
    Pa = [CILJ["auto"], CILJ["auto"] + Vector((-0.25, 0, 0)), Vector((0.45, -2.42, Z_KOPNO))] + PA
    k1 = vozi(AUTO, Pa, k, 2.0); kA = zapisi("auto", kA, k, k1)
    KRAJ = kA + AN._kadrovi(2.0)
    scn.frame_end = KRAJ
    INFO("voznje", VOZNJE, "kraj", KRAJ, round(KRAJ / AN._fps(), 1), "s")
    INFO("trajanje voznji s", {v[0]: round((v[3] - v[2]) / AN._fps(), 2) for v in VOZNJE})

# ---------------- tablet: odgovor iz app 1 s poslije svake vožnje (kad se kamera vrati likovima) ----------------
ODG = r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/Video-Karte/odgovori/"
bpy.context.view_layer.update(); dg_ = bpy.context.evaluated_depsgraph_get(); EKR = None
for inst in dg_.object_instances:
    if inst.is_instance and inst.parent and inst.parent.name == "EP24_Tablet" and inst.object.name.startswith("EK_Tablet_Ekran"):
        EKR = [inst.matrix_world @ Vector(c) for c in inst.object.bound_box]; break
lo = Vector([min(p[i] for p in EKR) for i in range(3)]); hi = Vector([max(p[i] for p in EKR) for i in range(3)])
for i, (ime, kA, k0, k1, t0, t1) in enumerate(VOZNJE, 1):
    put_ = ODG + "odgovor_%d.png" % i
    if not os.path.exists(put_): put_ = r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/blender/oglas/ekrani/tablet.png"
    m = bpy.data.materials.new("EP24_Odgovor_%d" % i); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    tx = nt.nodes.new("ShaderNodeTexImage"); tx.image = bpy.data.images.load(put_, check_existing=True)
    em = nt.nodes.new("ShaderNodeEmission"); em.inputs["Strength"].default_value = 1.2; out = nt.nodes.new("ShaderNodeOutputMaterial")
    nt.links.new(tx.outputs["Color"], em.inputs["Color"]); nt.links.new(em.outputs["Emission"], out.inputs["Surface"])
    me = bpy.data.meshes.new("EP24_Odgovor_%d" % i); bm = bmesh.new()
    y_ = lo.y - 0.003
    vs = [bm.verts.new((lo.x, y_, lo.z)), bm.verts.new((hi.x, y_, lo.z)), bm.verts.new((hi.x, y_, hi.z)), bm.verts.new((lo.x, y_, hi.z))]
    fc = bm.faces.new(vs); uv = bm.loops.layers.uv.new()
    for lp, (a_, b_) in zip(fc.loops, ((0, 0), (1, 0), (1, 1), (0, 1))): lp[uv].uv = (a_, b_)
    bm.to_mesh(me); bm.free(); me.materials.append(m)
    ob = bpy.data.objects.new("EP24_Odgovor_%d" % i, me); scn.collection.objects.link(ob)
    for f, sk in ((1, True), (t0, False), (t1, True)):
        ob.hide_render = ob.hide_viewport = sk
        ob.keyframe_insert("hide_render", frame=f); ob.keyframe_insert("hide_viewport", frame=f)
    KD["odgovor_%d" % i] = (t0, t1 - 1)

# ---------------- kamera 9:16: mirna dok trče i stišću dugme, pa prati jedno po jedno vozilo; bez reza ----------------
LENS = 24.0
d = Vector((0, math.cos(math.radians(44)), -math.sin(math.radians(44)))).normalized()
cd = bpy.data.cameras.new("CAM_EP24_9x16"); cd.lens = LENS; cd.clip_start = 0.01; cd.clip_end = 300
cam = bpy.data.objects.new("CAM_EP24_9x16", cd); scn.collection.objects.link(cam)
rot = d.to_track_quat("-Z", "Y"); R = rot.to_matrix(); Ri = R.inverted()
tv = 0.95 * 18.0 / LENS; th = tv * 1080 / 1920
def let(a, b, u):
    """let kamere u luku: na pola puta odmakne se unatrag (iznad likova, ne kroz njih)"""
    return a.lerp(b, gl(u)) - d * (math.sin(math.pi * u) * max(1.0, 0.35 * (a - b).length))
def fit(tocke):
    T = sum(tocke, Vector()) / len(tocke)
    for _ in range(4):
        lok = [Ri @ (p - T) for p in tocke]; dist = max(max(abs(q.x) / th, abs(q.y) / tv) + q.z for q in lok)
        C = T - d * dist; lc = [Ri @ (p - C) for p in tocke]
        sx = [q.x / -q.z for q in lc]; sy = [q.y / -q.z for q in lc]
        T = T + R @ Vector(((max(sx) + min(sx)) / 2 * dist, (max(sy) + min(sy)) / 2 * dist, 0))
    lok = [Ri @ (p - T) for p in tocke]; dist = max(max(abs(q.x) / th, abs(q.y) / tv) + q.z for q in lok)
    return T - d * dist
VIS = {"cura": 1.45, "mali": 1.0, "srednji": 1.32}
def likovi_tocke():
    pts = []
    for u, kor in L.items():
        p = kor.matrix_world.translation
        pts += [p + Vector((x, y, z)) for x in (-0.25, 0.25) for y in (-0.2, 0.2) for z in (0, VIS[u])]
    return pts
STALNO = [TAB.matrix_world @ Vector((x, y, z)) for x in (-0.09, 0.09) for y in (-0.1, 0.1) for z in (0, 0.26)]
STALNO += [Vector((DUGME_XY.x + x, DUGME_XY.y + y, z)) for x in (-0.27, 0.27) for y in (-0.27, 0.27) for z in (0, DUGME_Z)]
# 1) mirni kadar: likovi cijelim putem (do makete i natrag), makete, dugme, tablet
pts = list(STALNO)
for f in range(1, K_V + 1, 4):
    scn.frame_set(f); bpy.context.view_layer.update(); pts += likovi_tocke()
    for o in (PK, VLAK, BUS, AUTO): pts += [o.matrix_world @ Vector(c) for c in o.bound_box]
C_SIROKO = fit(pts)
# 2) likovi s tabletom (odgovor i reakcije)
scn.frame_set(VOZNJE[0][4]); bpy.context.view_layer.update()
C_LIKOVI = fit(STALNO + likovi_tocke())
# 3) praćenje vozila: vozilo + malo karte oko njega
VOZ = {"pjesak": (PJ, 0.4), "vlak": (VLAK, 0.75), "bus": (BUS, 0.6), "auto": (AUTO, 0.6)}
def prati(ime, f):
    o, r = VOZ[ime]; scn.frame_set(f); bpy.context.view_layer.update()
    if ime == "pjesak": c = PJ.matrix_world.translation.copy()
    else: c = o.matrix_world.translation.copy()
    return fit([c + Vector((x, y, z)) for x in (-r, r) for y in (-r * 0.8, r * 0.8) for z in (0, 0.25)])
gl = lambda u: u * u * (3 - 2 * u)
CAMR = {}
for f in range(1, VOZNJE[0][1] + 1): CAMR[f] = C_SIROKO
pret = C_SIROKO
for ime, kA, k0, k1, t0, t1 in VOZNJE:
    c0 = prati(ime, k0)
    for f in range(kA, k0 + 1): CAMR[f] = let(pret, c0, (f - kA) / max(1, k0 - kA))
    for f in range(k0, k1 + 1): CAMR[f] = prati(ime, f)
    c1 = CAMR[k1]
    for f in range(k1, t0 + 1): CAMR[f] = let(c1, C_LIKOVI, (f - k1) / max(1, t0 - k1))
    for f in range(t0, t1 + 1): CAMR[f] = C_LIKOVI
    pret = C_LIKOVI
for f in range(VOZNJE[-1][5], KRAJ + 1): CAMR[f] = C_LIKOVI
# lagano zaglađivanje (±3 sličice) da praćenje ne trza
for f in range(1, KRAJ + 1):
    w = [(g, math.exp(-((g - f) / 3.0) ** 2)) for g in range(max(1, f - 6), min(KRAJ, f + 6) + 1)]
    p = sum((CAMR[g] * w_ for g, w_ in w), Vector()) / sum(w_ for _, w_ in w)
    cam.location = p; cam.keyframe_insert("location", frame=f)
cam.rotation_euler = rot.to_euler(); cam.keyframe_insert("rotation_euler", frame=1)
scn.camera = cam
INFO("kamera siroko", tuple(round(x, 2) for x in C_SIROKO), "likovi", tuple(round(x, 2) for x in C_LIKOVI))

# ---------------- scenarij pogleda i emocije (jak) ----------------
KAM_T = lambda: scn.camera.matrix_world.translation.copy()
TAB_T = lambda: (lo + hi) / 2
def predmet_t(o): return lambda: o.matrix_world.translation.copy() + Vector((0, 0, 0.05))
def lik_t(u): return lambda: O["L3_%d_ANCHOR_eyes" % LIK[u]].matrix_world.translation.copy()
def E(u, ime, od, do):
    if do > od: EM.emocija(L[u], ime, "jak", od=od, do=max(od + 3, do), prijelaz=4, glava=False)
V = {v[0]: v[1:] for v in VOZNJE}                                         # ime: (kA, k0, k1, t0, t1)
POG = {u: [] for u in L}
for u in L:
    POG[u] += [(KAM_T, 1, K0 - 2, 0.6)]                                    # početak: u kameru
    POG[u] += [(predmet_t(PK), K_D - 1, K_D, 0.5)]
for u in ("mali", "cura"):                                                # čekanje na dugmetu: gledaju srednjeg koji kasni
    POG[u] += [(lik_t("srednji"), KD["natrag"][u] + 2, K_D - 4, 0.6)]
pv = lambda ime: predmet_t({"pjesak": PJ, "vlak": VLAK, "bus": BUS, "auto": AUTO}[ime])
for ime, (kA, k0, k1, t0, t1) in V.items():
    for u in L:
        POG[u] += [(pv(ime), kA, k1 + 2, 0.7), (KAM_T, k1 + 3, t0 + 2, 0.6), (TAB_T, t0 + 3, t1 - 1, 0.6)]   # vozilo - u kameru dok se vraća - tablet
for u in L:
    POG[u] += [(KAM_T, V["auto"][4], KRAJ, 0.6)]
for u, lst in POG.items():
    rig = RIG[u]; kor = L[u]
    for cilj, od, do, udio in lst:
        if do <= od: continue
        AN._ocisti(rig, ("glava",), od - 1, do + 1)
        for f_ in list(range(od, do, 3)) + [do]:
            scn.frame_set(f_); cc = cilj(); AN.A174_gledaj(kor, cc, glava=udio, najvise=70.0, kadar=f_); rig.pose.bones["glava"].keyframe_insert("rotation_euler", frame=f_)
            if f_ % 6 == 0: lik3_lice.pogled_u(rig, cc, kadar=f_)
KD["namig_srednji"] = KRAJ - AN._kadrovi(1.4)                             # srednji: namig u kameru na kraju (potpis)
lik3_lice.namigni(RIG["srednji"], KD["namig_srednji"], strana="L", trajanje=12, osmijeh=0.9)
lik3_lice.mrdni_usima(RIG["mali"], 8); lik3_lice.mrdni_usima(RIG["mali"], V["vlak"][3] + 2)
AN.A189_spori_treptaj(L["cura"], V["pjesak"][3] + 4)
AN.A189_spori_treptaj(L["cura"], KRAJ - AN._kadrovi(0.8))
# emocije: svaki korak svoja; promatrači reagiraju na svaku vožnju
pj, vl, bu, au = V["pjesak"], V["vlak"], V["bus"], V["auto"]
for u in L: E(u, "veseo", 1, K0 - 1)
E("mali", "fokus", K0, KD["mali_postavio"]); E("mali", "veseo", KD["mali_postavio"] + 1, K_D - 1)
E("cura", "fokus", K0 + 4, KD["cura_postavila"]); E("cura", "zadovoljan", KD["cura_postavila"] + 1, K_D - 1)
E("srednji", "fokus", K0 + 2, KD["srednji_postavio"]); E("srednji", "veseo", KD["srednji_postavio"] + 1, K_D - 1)
for u in L: E(u, "fokus", K_D, K_P + 4); E(u, "znatizeljan", K_P + 5, pj[1] + 6)
E("mali", "razocaran", pj[1] + 7, pj[4]); E("cura", "zadovoljan", pj[1] + 7, pj[4]); E("srednji", "odusevljen", pj[1] + 7, pj[4])
E("cura", "fokus", vl[0], vl[1] + 8); E("cura", "zadovoljan", vl[1] + 9, vl[4])
E("mali", "iznenadjen", vl[0], vl[1] + 12); E("mali", "odusevljen", vl[1] + 13, vl[4])
E("srednji", "iznenadjen", vl[0], vl[4])
E("srednji", "veseo", bu[0], bu[1] + 6); E("srednji", "razocaran", bu[1] + 7, bu[2] + 4); E("srednji", "ljut", bu[2] + 5, bu[4])
E("mali", "znatizeljan", bu[0], bu[1] + 10); E("mali", "veseo", bu[1] + 11, bu[4])
E("cura", "znatizeljan", bu[0], bu[1] + 10); E("cura", "iznenadjen", bu[1] + 11, bu[4])
E("srednji", "fokus", au[0], au[1] + 10); E("srednji", "odusevljen", au[1] + 11, KRAJ)
E("mali", "iznenadjen", au[0], au[1] + 20); E("mali", "veseo", au[1] + 21, KRAJ)
E("cura", "znatizeljan", au[0], au[1] + 20); E("cura", "zadovoljan", au[1] + 21, KRAJ)
for u, kor in L.items(): INFO("glava", u, AN.zagladi_kost(kor, "glava", 1, KRAJ, najvise=6.0 if u != "cura" else 4.0))
INFO("kadrovi", KD)

# ---------------- svjetlo ----------------
if "Sunce" in O:
    O["Sunce"].rotation_euler = (math.radians(40), 0, math.radians(-25)); O["Sunce"].data.angle = math.radians(3); O["Sunce"].data.energy = 2.0
sv = bpy.data.lights.new("EP24_Ispuna", "AREA"); sv.energy = 300; sv.size = 6
o = bpy.data.objects.new("EP24_Ispuna", sv); scn.collection.objects.link(o); o.location = (0, JUG - 4.0, 5.0); o.rotation_euler = (math.radians(40), 0, 0)

# ---------------- dodatne kamere (Kresimir 20. 12.: „samo napravi dovoljno različitih kadrova“, on bira koji kadar gdje) ----------------
# CAM_EP24_9x16 = režija (mirno, pa praćenje vozila); ostale su imenovane CAM_NN_<kadar>, sve 9:16
def kam_smjer(az, pitch):
    """smjer pogleda: az = stupnjevi od sjevera (0 = kamera gleda prema sjeveru), pitch = nagib dolje"""
    a, p = math.radians(az), math.radians(pitch)
    return Vector((math.sin(a) * math.cos(p), math.cos(a) * math.cos(p), -math.sin(p))).normalized()
def nova_kamera(ime, dd, lens, tocke=None, mjesto=None, rub=0.95):
    cd_ = bpy.data.cameras.new(ime); cd_.lens = lens; cd_.clip_start = 0.01; cd_.clip_end = 300
    c_ = bpy.data.objects.new(ime, cd_); scn.collection.objects.link(c_)
    q_ = dd.to_track_quat("-Z", "Y"); R_ = q_.to_matrix(); Ri_ = R_.inverted(); c_.rotation_euler = q_.to_euler()
    if tocke:
        tv_ = rub * 18.0 / lens; th_ = tv_ * 1080 / 1920; T_ = sum(tocke, Vector()) / len(tocke)
        for _ in range(4):
            lok_ = [Ri_ @ (p - T_) for p in tocke]; ds_ = max(max(abs(q.x) / th_, abs(q.y) / tv_) + q.z for q in lok_)
            C_ = T_ - dd * ds_; lc_ = [Ri_ @ (p - C_) for p in tocke]
            sx_ = [q.x / -q.z for q in lc_]; sy_ = [q.y / -q.z for q in lc_]
            T_ = T_ + R_ @ Vector(((max(sx_) + min(sx_)) / 2 * ds_, (max(sy_) + min(sy_)) / 2 * ds_, 0))
        lok_ = [Ri_ @ (p - T_) for p in tocke]; ds_ = max(max(abs(q.x) / th_, abs(q.y) / tv_) + q.z for q in lok_)
        c_.location = T_ - dd * ds_
    if mjesto is not None: c_.location = mjesto
    return c_
def prati_kamera(ime, meta, dd, lens, udaljenost, gore=0.05):
    """kamera ide s predmetom (Copy Location s pomakom), smjer pogleda stalan - vozilo uvijek u sredini"""
    c_ = nova_kamera(ime, dd, lens, mjesto=Vector((0, 0, gore)) - dd * udaljenost)
    k_ = c_.constraints.new("COPY_LOCATION"); k_.target = meta; k_.use_offset = True
    return c_
KARTA_SVE = [na_kartu(*p, 0) for p in ((14, -23), (845, -23), (14, -1107), (845, -1107))]
scn.frame_set(1); bpy.context.view_layer.update()
LIKOVI_DUGME = STALNO + likovi_tocke()
scn.frame_set(KD["dugme"]); bpy.context.view_layer.update()
LIKOVI_DUGME_P = STALNO + likovi_tocke()
GLAVE = []
for u, kor in L.items():
    p_ = kor.matrix_world.translation
    GLAVE += [p_ + Vector((x, 0, z)) for x in (-0.22, 0.22) for z in (VIS[u] - 0.55, VIS[u] + 0.05)]
TAB_SR = TAB.matrix_world @ Vector((0, 0, 0.13))
KAMERE = [
    nova_kamera("CAM_01_Siroko_Karta_i_likovi", kam_smjer(0, 45), 24, KARTA_SVE + LIKOVI_DUGME),
    nova_kamera("CAM_02_Odozgo_Karta", kam_smjer(0, 89), 24, KARTA_SVE),
    nova_kamera("CAM_03_Likovi_Dugme_Tablet", kam_smjer(0, 14), 35, LIKOVI_DUGME_P),
    nova_kamera("CAM_04_Likovi_Lica_Blizu", kam_smjer(0, 6), 50, GLAVE),
    nova_kamera("CAM_05_Tablet_Ekran", kam_smjer(0, 8), 50, [lo, hi, TAB_SR + Vector((0, 0, 0.45))]),
    nova_kamera("CAM_06_Nisko_Preko_Karte", kam_smjer(0, 9), 18, None, mjesto=Vector((0.3, JUG - 2.6, 0.55))),
    nova_kamera("CAM_07_Iza_Likova_Na_Kartu", kam_smjer(0, 30), 28, [CILJ[c_] for c_ in CILJ] + [na_kartu(*GRAD["Hamburg"], 0)], mjesto=None),
    nova_kamera("CAM_08_Bocno_Istok_Trcanje", kam_smjer(-90, 22), 28, LIKOVI_DUGME + [CILJ[c_] for c_ in CILJ]),
    nova_kamera("CAM_09_Bocno_Zapad_Trcanje", kam_smjer(90, 22), 28, LIKOVI_DUGME + [CILJ[c_] for c_ in CILJ]),
    nova_kamera("CAM_10_Dijagonala_JZ", kam_smjer(35, 35), 24, KARTA_SVE + LIKOVI_DUGME),
    prati_kamera("CAM_11_Prati_Pjesak", PJ, kam_smjer(0, 35), 35, 1.0, gore=0.06),
    prati_kamera("CAM_12_Prati_Vlak", VLAK, kam_smjer(0, 40), 35, 2.0),
    prati_kamera("CAM_13_Prati_Vlak_Nisko_Bocno", VLAK, kam_smjer(90, 8), 35, 1.4, gore=0.06),
    prati_kamera("CAM_14_Prati_Bus", BUS, kam_smjer(0, 38), 35, 1.6),
    prati_kamera("CAM_15_Prati_Bus_Nisko", BUS, kam_smjer(-30, 10), 35, 1.3, gore=0.07),
    prati_kamera("CAM_16_Prati_Auto", AUTO, kam_smjer(0, 38), 35, 1.4),
    prati_kamera("CAM_17_Prati_Auto_Nisko", AUTO, kam_smjer(60, 9), 35, 1.1, gore=0.05),
]
INFO("dodatne kamere", [c_.name for c_ in KAMERE])

scn.frame_set(1)
scn.render.resolution_x, scn.render.resolution_y = 1080, 1920; scn.render.resolution_percentage = 50
if nacin == "spremi":
    AL.spremi_blend("EP24_Karta_Pod", [("9x16", cam, (1080, 1920))], mapa=OUT)
