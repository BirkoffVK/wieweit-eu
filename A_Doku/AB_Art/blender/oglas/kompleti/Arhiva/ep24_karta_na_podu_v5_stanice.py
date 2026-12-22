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

# ---------------- likovi (v5, Kresimir 20. 12.: bez pješaka, svatko jedno vozilo) ----------------
import animacije as AN, lik3_lice, emocije as EM
s = lambda sek: 1 + AN._kadrovi(sek)
LIK = {"cura": 127, "mali": 107, "srednji": 100}
POZ = {"mali": Vector((-0.42, DUGME_XY.y + 0.43, 0)), "cura": Vector((0.0, DUGME_XY.y + 0.38, 0)), "srednji": Vector((0.42, DUGME_XY.y + 0.43, 0))}
L = {}
for uloga, p in POZ.items():
    kor = lik3_uvezi.uvezi_lika(LIK[uloga], scena=scn)[0]
    kor.matrix_world = Matrix.Translation(p)                             # lik gleda -y (prema kameri)
    AN._mjere(kor); L[uloga] = kor
RIG = {u: AN.rig_od(k) for u, k in L.items()}
MAK = {"mali": BUS, "cura": AUTO, "srednji": VLAK}                       # mali bus (Frankfurt), cura auto (Nürnberg), srednji vlak (München)
VLASNIK = {"bus": "mali", "auto": "cura", "vlak": "srednji"}

# ---------------- početni raspored: makete na podu iza likova, uzdužno prema karti ----------------
for u, o in MAK.items():
    o.location = POZ[u] + Vector((-0.03 if u == "mali" else 0.0, 0.62, 0.004)); o.rotation_euler = (0, 0, math.pi / 2)
bpy.context.view_layer.update()

# ---------------- stanice i putevi (lanac): bus 2 stanice, auto 1 dolje, vlak 3 gore ----------------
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
ST = {"Frankfurt": na_kartu(222, -604), "Wuerzburg": na_kartu(316, -641), "Nuernberg": na_kartu(399, -681), "Muenchen": na_kartu(435, -835)}
for v_ in ST.values(): v_.z = Z_KOPNO
L_ST = {n: RUTA_L[min(range(len(RUTA)), key=lambda i: (RUTA[i] - p).length)] for n, p in ST.items()}
def dionica(La, Lb, pomak=0.0, korak=0.04):
    """točke po pruzi od La do Lb (oba smjera), pomaknute ulijevo od smjera vožnje za pomak (cesta uz prugu)"""
    n = max(2, int(abs(Lb - La) / korak) + 1); P = []
    for i in range(n + 1):
        l = La + (Lb - La) * i / n; p, sm = na_duljini(RUTA, RUTA_L, l)
        if Lb < La: sm = -sm
        P.append(p + Vector((-sm.y, sm.x, 0)) * pomak)
    return P
VL, BL, AL_ = VLAK.dimensions.x, BUS.dimensions.x, AUTO.dimensions.x
# bus: Frankfurt - Würzburg - Nürnberg (cesta sjeverno uz prugu); stražnji kraj na stanici Frankfurt
P_BUS = dionica(L_ST["Frankfurt"] + BL / 2 + 0.03, L_ST["Nuernberg"] - 0.05, 0.16)           # stane ravno uz prugu (vlak poslije prođe pored)
# auto: Nürnberg - München (cesta istočno uz prugu), parkira uz München
A0 = ST["Nuernberg"] + Vector((0.22, -0.15, 0))
P_AUTO = [A0] + dionica(L_ST["Nuernberg"] + 0.3, L_ST["Muenchen"] - 0.05, 0.22) + [ST["Muenchen"] + Vector((0.25, 0.02, 0))]
# vlak: München - Nürnberg - Würzburg - Frankfurt (3 stanice gore); stražnji kraj u Münchenu, prednji stane u Frankfurtu
L_TS, L_TE = L_ST["Muenchen"] - VL / 2 - 0.05, L_ST["Frankfurt"] + VL / 2 + 0.05
P_VLAK = dionica(L_TS, L_TE)
smjer = lambda P: math.atan2(P[1].y - P[0].y, P[1].x - P[0].x)
CILJ = {"bus": P_BUS[0], "auto": P_AUTO[0], "vlak": P_VLAK[0]}
KUT = {"bus": smjer(P_BUS), "auto": smjer(P_AUTO), "vlak": smjer(P_VLAK)}
STOJI = {"mali": CILJ["bus"] + Vector((0, -0.34, 0)), "cura": CILJ["auto"] + Vector((-0.34, 0, 0)), "srednji": CILJ["vlak"] + Vector((0.34, 0, 0))}
for k_, v_ in STOJI.items(): v_.z = 0.0
PUT_DO = {"mali": [], "cura": [Vector((-0.28, -2.0, 0))], "srednji": []}  # cura zaobiđe vlak sa zapada
INFO("stanice L", {k: round(v, 2) for k, v in L_ST.items()}, "kutovi", {k: round(math.degrees(v)) for k, v in KUT.items()})

# ---------------- radnja: dohvati maketu, otrči, postavi, vrati se, dugme ----------------
KD = {}
def put(a, b, *sred):
    return [Vector((p.x, p.y, AN.tlo(p.x, p.y, iznad=1.0))) for p in (a,) + sred + (b,)]
def otrci_s_maketom(u, mak, k0):
    kor = L[u]
    k = AN.A20_okreni_se(kor, mak.matrix_world.translation, k0, trajanje=0.7)
    k = AN.A147_podigni_predmet(kor, mak, k + 1, trajanje=1.0)
    scn.frame_set(k); start = kor.matrix_world.translation.copy()
    k2 = AN.A173_trci(kor, put(start, STOJI[u], *PUT_DO[u]), k + 1, njihanje_ruku=0.0, brzina_trka=2.6, po_tlu=True)
    AN.A146_nosi_predmet(kor, mak, k, k2)
    return k2
def natrag(u, k0):
    kor = L[u]; scn.frame_set(k0); start = kor.matrix_world.translation.copy()
    k = AN.A20_okreni_se(kor, POZ[u], k0, trajanje=0.7)
    return AN.A173_trci(kor, put(start, POZ[u], *reversed(PUT_DO[u])), k + 1, brzina_trka=3.0, po_tlu=True)

if True:
    for u, kor in L.items(): AN.kljuc(kor, 1)
    K0 = s(1.0)                                                           # 0-1 s: pogled u kameru, uši, osmijeh
    POCETAK = {"mali": K0, "cura": K0 + 4, "srednji": K0 + 2}
    VOZ_IME = {"mali": "bus", "cura": "auto", "srednji": "vlak"}
    nazad = {}
    for u in ("mali", "cura", "srednji"):
        v_ = VOZ_IME[u]
        k = otrci_s_maketom(u, MAK[u], POCETAK[u])
        k = AN.A20_okreni_se(L[u], CILJ[v_], k + 1, trajanje=0.6)
        k = AN.A148_spusti_predmet(L[u], MAK[u], CILJ[v_], k + 1, trajanje=1.0, zakret=KUT[v_], simetrican=False)
        KD[u + "_postavio"] = k
        nazad[u] = natrag(u, k + 2)
    KD["natrag"] = nazad
    # dugme: sva trojica zajedno, čim stigne zadnji
    K_D = max(nazad.values()) + AN._kadrovi(0.5)
    RUKA = {"mali": "L", "cura": "R", "srednji": "R"}
    TOCKA = {"mali": Vector((-0.1, DUGME_XY.y + 0.05, DUGME_Z)), "cura": Vector((0.03, DUGME_XY.y + 0.1, DUGME_Z)), "srednji": Vector((0.12, DUGME_XY.y + 0.04, DUGME_Z))}
    pritisak, kraj_p = {}, {}
    for u in L:
        scn.frame_set(nazad[u]); AN.A01_disi(L[u], nazad[u] + 1, (K_D - nazad[u]) / AN._fps(), seed=LIK[u], treptanje=False)
        pritisak[u], kraj_p[u] = AN.A201_pritisni_dugme(L[u], TOCKA[u], K_D, trajanje=0.9, ruka=RUKA[u], dubina=0.03)
    K_P = max(pritisak.values()); KD["dugme"] = K_P
    DUGME.keyframe_insert("location", frame=K_P - 3); DUGME.location.z -= 0.03; DUGME.keyframe_insert("location", frame=K_P)
    DUGME.keyframe_insert("location", frame=K_P + AN._kadrovi(0.3)); DUGME.location.z += 0.03; DUGME.keyframe_insert("location", frame=K_P + AN._kadrovi(0.3) + 4)
    K_V = K_P + AN._kadrovi(0.4)                                          # vožnje kreću

# ---------------- vožnje jedna za drugom: bus, auto, vlak; kamera prati vozilo, vrati se likovima, tablet 1 s ----------------
def vozi(o, P, k0, trajanje, kut0=None):
    """predmet po putu P (svijet) od k0, ubrza i uspori; smjer = smjer puta (naprijed +x)"""
    Lr = duljine(P); n = AN._kadrovi(trajanje)
    scn.frame_set(k0); bpy.context.view_layer.update(); pret = o.rotation_euler.z      # kut bez skoka za 360° (nastavlja se na postavljanje)
    for i in range(n + 1):
        u = i / n; e = u * u * (3 - 2 * u)
        p, sm = na_duljini(P, Lr, e * Lr[-1])
        a = math.atan2(sm.y, sm.x); a = pret + ((a - pret + math.pi) % (2 * math.pi) - math.pi); pret = a
        o.location = p; o.rotation_euler = (0, 0, a)
        o.keyframe_insert("location", frame=k0 + i); o.keyframe_insert("rotation_euler", frame=k0 + i)
    return k0 + n
if True:
    T_ODG = AN._kadrovi(1.0); LET = AN._kadrovi(0.8)
    VOZNJE = []                                                            # (ime, kA dolijeće, k0 kreće, k1 stoji, t0 tablet, t1 kraj tableta)
    def zapisi(ime, kA, k0, k1):
        t0 = k1 + LET; VOZNJE.append((ime, kA, k0, k1, t0, t0 + T_ODG)); return t0 + T_ODG
    kA = K_V
    for ime, o, P, tr in (("bus", BUS, P_BUS, 2.2), ("auto", AUTO, P_AUTO, 1.8), ("vlak", VLAK, P_VLAK, 2.6)):
        k = kA + LET; k1 = vozi(o, P, k, tr); kA = zapisi(ime, kA, k, k1)
    KRAJ = kA + AN._kadrovi(2.0)
    scn.frame_end = KRAJ
    INFO("voznje", VOZNJE, "kraj", KRAJ, round(KRAJ / AN._fps(), 1), "s")
    INFO("trajanje voznji s", {v[0]: round((v[3] - v[2]) / AN._fps(), 2) for v in VOZNJE})

# ---------------- tablet: odgovor iz app 1 s poslije svake vožnje (kad se kamera vrati likovima) ----------------
ODG = r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/Video-Karte/odgovori/"
bpy.context.view_layer.update(); dg_ = bpy.context.evaluated_depsgraph_get(); EKR = None
for inst in dg_.object_instances:
    if inst.is_instance and inst.parent and inst.parent.name == "EP24_Tablet" and inst.object.name.startswith("EK_Tablet_Ekran"):
        EKR = (inst.matrix_world.copy(), [Vector(c) for c in inst.object.bound_box]); break
MW_E, BB_E = EKR
elo = Vector([min(p[i] for p in BB_E) for i in range(3)]); ehi = Vector([max(p[i] for p in BB_E) for i in range(3)])
OS = min(range(3), key=lambda a: ehi[a] - elo[a])                         # tanka os ekrana = normala
lice = min((elo[OS], ehi[OS]), key=lambda v: (MW_E @ Vector([v if a == OS else (elo[a] + ehi[a]) / 2 for a in range(3)])).y)   # strana prema kameri (jug)
iz = (1 if lice == ehi[OS] else -1) * 0.0003                              # 0,3 mm iznad stakla (u mjerilu kita)
OSI = [a for a in range(3) if a != OS]
def kut_e(u_, v_):
    c = [0.0, 0.0, 0.0]; c[OS] = lice + iz; c[OSI[0]] = elo[OSI[0]] + (ehi[OSI[0]] - elo[OSI[0]]) * u_; c[OSI[1]] = elo[OSI[1]] + (ehi[OSI[1]] - elo[OSI[1]]) * v_
    return MW_E @ Vector(c)
KUTEVI = [kut_e(0, 0), kut_e(1, 0), kut_e(1, 1), kut_e(0, 1)]
if (KUTEVI[1] - KUTEVI[0]).x < 0: KUTEVI = [KUTEVI[1], KUTEVI[0], KUTEVI[3], KUTEVI[2]]       # lijevo-desno gledano iz kamere
if (KUTEVI[3] - KUTEVI[0]).z < 0: KUTEVI = [KUTEVI[3], KUTEVI[2], KUTEVI[1], KUTEVI[0]]       # dolje-gore
lo = Vector([min(p[i] for p in KUTEVI) for i in range(3)]); hi = Vector([max(p[i] for p in KUTEVI) for i in range(3)])
for i, (ime, kA, k0, k1, t0, t1) in enumerate(VOZNJE, 1):
    put_ = ODG + "odgovor_%d.png" % i
    if not os.path.exists(put_): put_ = r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/blender/oglas/ekrani/tablet.png"
    m = bpy.data.materials.new("EP24_Odgovor_%d" % i); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    tx = nt.nodes.new("ShaderNodeTexImage"); tx.image = bpy.data.images.load(put_, check_existing=True)
    em = nt.nodes.new("ShaderNodeEmission"); em.inputs["Strength"].default_value = 1.2; out = nt.nodes.new("ShaderNodeOutputMaterial")
    nt.links.new(tx.outputs["Color"], em.inputs["Color"]); nt.links.new(em.outputs["Emission"], out.inputs["Surface"])
    me = bpy.data.meshes.new("EP24_Odgovor_%d" % i); bm = bmesh.new()
    vs = [bm.verts.new(p_) for p_ in KUTEVI]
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
    for o in (VLAK, BUS, AUTO): pts += [o.matrix_world @ Vector(c) for c in o.bound_box]
C_SIROKO = fit(pts)
# 2) likovi s tabletom (odgovor i reakcije)
scn.frame_set(VOZNJE[0][4]); bpy.context.view_layer.update()
C_LIKOVI = fit(STALNO + likovi_tocke())
# 3) praćenje vozila: vozilo + malo karte oko njega
VOZ = {"vlak": (VLAK, 0.75), "bus": (BUS, 0.6), "auto": (AUTO, 0.6)}
def prati(ime, f):
    o, r = VOZ[ime]; scn.frame_set(f); bpy.context.view_layer.update()
    c = o.matrix_world.translation.copy()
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
    POG[u] += [(TAB_T, K_D - 1, K_D, 0.5)]
for u in ("mali", "cura"):                                                # čekanje na dugmetu: gledaju srednjeg koji kasni
    POG[u] += [(lik_t("srednji"), KD["natrag"][u] + 2, K_D - 4, 0.6)]
pv = lambda ime: predmet_t({"vlak": VLAK, "bus": BUS, "auto": AUTO}[ime])
for ime, (kA, k0, k1, t0, t1) in V.items():
    for u in L:
        POG[u] += [(pv(ime), kA, k1 + 2, 0.7), (KAM_T, k1 + 3, t0 + 2, 0.6), (TAB_T, t0 + 3, t1 - 1, 0.6)]   # vozilo - u kameru dok se vraća - tablet
for u in L:
    POG[u] += [(KAM_T, VOZNJE[-1][5], KRAJ, 0.6)]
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
AN.A189_spori_treptaj(L["cura"], V["bus"][3] + 4)
AN.A189_spori_treptaj(L["cura"], KRAJ - AN._kadrovi(0.8))
# emocije: svaki korak svoja; vlasnik vozila je napet pa oduševljen, ostali reagiraju
for u in L: E(u, "veseo", 1, K0 - 1)
for u in L: E(u, "fokus", POCETAK[u], KD[u + "_postavio"]); E(u, "veseo" if u != "cura" else "zadovoljan", KD[u + "_postavio"] + 1, K_D - 1)
for u in L: E(u, "fokus", K_D, K_P + 4); E(u, "znatizeljan", K_P + 5, V["bus"][1] - 1)
REAK = {"bus": {"cura": "iznenadjen", "srednji": "veseo"}, "auto": {"mali": "odusevljen", "srednji": "razmislja"}, "vlak": {"mali": "iznenadjen", "cura": "odusevljen"}}
for ime, (kA, k0, k1, t0, t1) in V.items():
    vl_ = VLASNIK[ime]; kraj_ = t1 if ime != "vlak" else KRAJ
    E(vl_, "fokus", kA, k0 + 8); E(vl_, "odusevljen", k0 + 9, kraj_)
    for u, em_ in REAK[ime].items(): E(u, "znatizeljan", kA, k0 + 10); E(u, em_, k0 + 11, kraj_)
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
def prati_vozila(ime, dd, lens, udaljenost, gore=0.05):
    """jedna kamera prati vozila redom (pješak, vlak, bus, auto); između vožnji preleti s jednog na drugo"""
    c_ = nova_kamera(ime, dd, lens)
    pom = Vector((0, 0, gore)) - dd * udaljenost
    def mjesto(o, f):
        scn.frame_set(f); bpy.context.view_layer.update(); return o.matrix_world.translation.copy() + pom
    VO = [(VOZ[v[0]][0], v[1], v[2]) for v in VOZNJE]                     # (predmet, kA, k0)
    for f in range(1, KRAJ + 1):
        n = max([i_ for i_, (o, kA_, k0_) in enumerate(VO) if f >= kA_] or [0])
        o, kA_, k0_ = VO[n]
        p = mjesto(o, f)
        if n > 0 and f < k0_:                                              # prelijeće s prethodnog vozila
            u = (f - kA_) / max(1, k0_ - kA_); p = mjesto(VO[n - 1][0], f).lerp(p, gl(u))
        c_.location = p; c_.keyframe_insert("location", frame=f)
    return c_
KAMERE = [
    nova_kamera("CAM_01_Siroko_Karta_i_likovi", kam_smjer(0, 45), 24, KARTA_SVE + LIKOVI_DUGME),
    nova_kamera("CAM_02_Likovi_Dugme_Tablet", kam_smjer(0, 14), 35, LIKOVI_DUGME_P),
    nova_kamera("CAM_03_Lica_Blizu", kam_smjer(0, 6), 50, GLAVE),
    nova_kamera("CAM_04_Odozgo_Karta", kam_smjer(0, 89), 24, KARTA_SVE),
    prati_vozila("CAM_05_Prati_Vozila", kam_smjer(0, 38), 35, 1.6),
    nova_kamera("CAM_06_Nisko_Uz_Kartu", kam_smjer(0, 9), 18, None, mjesto=Vector((0.3, JUG - 2.6, 0.55))),
]
INFO("dodatne kamere", [c_.name for c_ in KAMERE])

scn.frame_set(1)
scn.render.resolution_x, scn.render.resolution_y = 1080, 1920; scn.render.resolution_percentage = 50
if nacin == "spremi":
    AL.spremi_blend("EP24_Karta_Pod", [("9x16", cam, (1080, 1920))], mapa=OUT)
