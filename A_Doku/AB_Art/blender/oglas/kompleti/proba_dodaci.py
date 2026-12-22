# Video-Sprint (19. 12.): probe četiri dodatka postojećim animacijama, na tri građe - 903 (mali), 100, 104.
#   TRZAJ    trzaj pri kočenju: 903 sjedi leđima u smjeru vožnje (natrag), 100 sjedi licem (naprijed), 104 stoji uz stup   (V-02)
#   STOLICA  ustaje s uredske stolice, stolica klizne unatrag (ustaje odgurni=)                                           (V-04)
#   RUBNIK   hod gore na rubnik i dolje s njega (hoda po_tlu=True), rubnik 0,15 u jedinicama modela                       (V-11)
#   MAH      jedan mali mah (mase broj=1); 104 za usporedbu tri puta kao dosad                                              (V-23)
# Sprema <OUT>/PROBA_<P>_dodaci.blend, slike <REN>/proba_<p>_*.png, film <REN>/proba_<p>.mp4.
#   blender -b SC_05_Living_Room.blend --python proba_dodaci.py -- <TRZAJ|STOLICA|RUBNIK|MAH> [slike|film|spremi] [pct] [radna_mapa]
import bpy, bmesh, sys, math, random, os
from mathutils import Vector, Matrix
from mathutils.bvhtree import BVHTree
D = r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/blender/oglas/kompleti/"
arg = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
PROBA = arg[0] if arg else "TRZAJ"; nacin = arg[1] if len(arg) > 1 else "slike"; pct = int(arg[2]) if len(arg) > 2 else 50
RAD = arg[3] if len(arg) > 3 else None                                     # radna mapa (kopija animacije.py); bez nje kompleti/
OUT = (RAD + "/out/") if RAD else r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/Video-Out-blender/"
REN = (RAD + "/renderi/") if RAD else D + "renderi/"
sys.path.insert(0, D); sys.path.append(r"C:/B_U_26/LKU/A_Tools/blender/AK/gradnja")
if RAD: sys.path.insert(0, RAD)
import kontakti as KT, animacije as AN, lik3_uvezi, lik3_lice
print("ANIMACIJE IZ", AN.__file__)
MJ = KT.MJ
s = lambda sek: 1 + AN._kadrovi(sek)
scn = bpy.context.scene
scn.eevee.taa_render_samples = 16
KT.dodaj_kontakte()
for k in [k for k in bpy.data.collections if k.name.startswith("Lik3_")]:
    for o in list(k.all_objects): bpy.data.objects.remove(o, do_unlink=True)
    bpy.data.collections.remove(k)
for n in ("I_DB_Stolic", "I_DB_Tepih", "I_EK_Telefon", "I_EK_Tablet_Lezi", "I_UL_Salica", "I_UL_Salica.001", "I_DB_Fotelja"):
    o = bpy.data.objects.get(n)
    if o: bpy.data.objects.remove(o, do_unlink=True)
LIKOVI = (903, 100, 104)
X = {903: -0.85, 100: 0.25, 104: 1.35}; Y0 = -0.9                               # svijet
mjere = {}
INFO = lambda *a: print("DOD", PROBA, *a)


# ---------------- pomoćno: rekviziti ----------------
def kit(kit, ime):
    if ime not in bpy.data.collections:
        with bpy.data.libraries.load(D + "kitovi/%s_Kit.blend" % kit, link=True, relative=True) as (src, dst): dst.collections = [ime]
    return bpy.data.collections[ime]


def instanca(kit_, ime, loc, rz=0.0, naziv=None):
    o = bpy.data.objects.new(naziv or "PN_" + ime, None); o.instance_type = "COLLECTION"; o.instance_collection = kit(kit_, ime)
    o.location = Vector(loc); o.rotation_euler = (0, 0, rz); scn.collection.objects.link(o); return o


def mat(ime, boja, hrap=0.6):
    m = bpy.data.materials.get(ime) or bpy.data.materials.new(ime); m.use_nodes = True
    p = m.node_tree.nodes.get("Principled BSDF"); p.inputs["Base Color"].default_value = (*boja, 1); p.inputs["Roughness"].default_value = hrap
    return m


def kutija(ime, dim, loc, materijal, ishodiste=(0, 0, 0)):
    """kvadar dim (x, y, z); ishodiste = točka kvadra (udio -0.5..0.5) koja je u ishodištu objekta"""
    me = bpy.data.meshes.new(ime); bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts: v.co = Vector(((v.co.x - ishodiste[0]) * dim[0], (v.co.y - ishodiste[1]) * dim[1], (v.co.z - ishodiste[2]) * dim[2]))
    bm.to_mesh(me); bm.free(); o = bpy.data.objects.new(ime, me); o.data.materials.append(materijal)
    o.location = Vector(loc); scn.collection.objects.link(o); return o


def kuglica(ime, polumjer, seed):
    """zgužvana papirnata kuglica"""
    me = bpy.data.meshes.new(ime); bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=2, radius=polumjer)
    rnd = random.Random(seed)
    for v in bm.verts: v.co *= 1.0 + rnd.uniform(-0.16, 0.1)
    bm.to_mesh(me); bm.free(); o = bpy.data.objects.new(ime, me); o.data.materials.append(mat("PN_Papir", (0.93, 0.92, 0.88), 0.9))
    for p in me.polygons: p.use_smooth = False
    scn.collection.objects.link(o); return o


def kos(ime, loc, polumjer, visina):
    """koš za papir: otvoreni valjak s debljinom stijenke (bez ploha u istoj ravnini)"""
    me = bpy.data.meshes.new(ime); bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, segments=20, radius1=polumjer * 0.85, radius2=polumjer, depth=visina)
    gore = [f for f in bm.faces if f.calc_center_median().z > visina / 2 - 1e-5]
    bmesh.ops.delete(bm, geom=gore, context="FACES_ONLY")
    for v in bm.verts: v.co.z += visina / 2 + 0.002
    bm.to_mesh(me); bm.free(); o = bpy.data.objects.new(ime, me)
    o.data.materials.append(mat("PN_Kos", (0.25, 0.42, 0.55), 0.5))
    sol = o.modifiers.new("debljina", "SOLIDIFY"); sol.thickness = 0.008; sol.offset = -1.0
    o.location = Vector(loc); scn.collection.objects.link(o); return o


def sakrij(o, do_kadra):
    """objekt nevidljiv do kadra (uključivo), poslije vidljiv"""
    for v, f in ((True, 1), (True, do_kadra), (False, do_kadra + 1)):
        o.hide_render = v; o.hide_viewport = v; o.keyframe_insert("hide_render", frame=f); o.keyframe_insert("hide_viewport", frame=f)


def uvezi(lik, loc, rz=0.0):
    k = lik3_uvezi.uvezi_lika(lik, scena=scn)[0]
    k.matrix_world = Matrix.Translation(Vector(loc)) @ Matrix.Rotation(rz, 4, "Z"); AN._mjere(k); return k


T = lambda x, y: Vector((x, y, AN.tlo(x, y, iznad=1.2)))


# ---------------- pomoćno: mjerenja ----------------
def doseg(L, k0=1, k1=None, korak=1):
    k1 = k1 or scn.frame_end; out = {}
    for b, k in L.items():
        naj = 0.0
        for f in range(k0, k1 + 1, korak):
            scn.frame_set(f); naj = max(naj, max(v for kk, v in AN.provjera(k).items() if kk != "stanje"))
        out[b] = round(naj, 1)
    return out


def bvh_instance(inst):
    dg = bpy.context.evaluated_depsgraph_get(); out = []
    for oi in dg.object_instances:
        if oi.is_instance and oi.parent and oi.parent.original == inst and oi.object.type == "MESH":
            M = oi.matrix_world.copy(); me = oi.object.data
            out.append(BVHTree.FromPolygons([M @ v.co for v in me.vertices], [p.vertices[:] for p in me.polygons]))
    return out


def prodor(korijen, stabla, objekti=None):
    """najveći prodor (cm) točaka trupa lika u stabla (lista BVH) - točka iza plohe (normala van)"""
    rig = AN.rig_od(korijen); AN._osvjezi(); naj = 0.0
    tijelo = objekti or [o for o in rig.children if o.type == "MESH" and o.parent_type == "BONE" and o.parent_bone in ("tijelo",)]
    dg = bpy.context.evaluated_depsgraph_get()
    for o in tijelo:
        oe = o.evaluated_get(dg); me = oe.to_mesh(); M = o.matrix_world
        for v in list(me.vertices)[::3]:
            w = M @ v.co
            for t in stabla:
                hit, nrm, _, dist = t.find_nearest(w)
                if hit is not None and dist < 0.05 and (w - hit).dot(nrm) < 0: naj = max(naj, dist)
        oe.to_mesh_clear()
    return round(naj * 100, 1)


def kamera(ime, lok, cilj, lens, w=1920, h=1080):
    cd = bpy.data.cameras.new(ime); cd.lens = lens; cd.clip_end = 200
    c = bpy.data.objects.new("CAM_nove_" + ime, cd); scn.collection.objects.link(c)
    c.location = Vector(lok); c.rotation_euler = (Vector(cilj) - c.location).to_track_quat("-Z", "Y").to_euler()
    c["rez"] = (w, h); return c


KOSO = kamera("koso", (1.9, -4.4, 1.3), (0.2, -0.9, 0.5), 30)
SPRIJEDA = kamera("sprijeda", (0.25, -4.6, 1.0), (0.25, -0.9, 0.55), 30)
scn.camera = KOSO
SLIKE = []                                                                  # (kamera, kadar, ime)
KRAJ = s(5.0)
L = {}

LIKOVI = (903, 100, 104)
if PROBA == "TRZAJ":
    KRAJ = s(4.0); K0 = s(1.5)
    smjer = {903: "natrag", 100: "naprijed", 104: "naprijed"}
    for b in (903, 100):
        st = instanca("KU", "KU_Stolica", (X[b], Y0 + 0.35, 0.0), naziv="PN_Stolica_%d" % b); AN._osvjezi()
        k = uvezi(b, T(X[b], Y0)); AN.A04_sjedni(k, st, 1, noge="auto"); AN._ruke_uz_tijelo(k); L[b] = k
    stup = instanca("BU", "BU_Stup", (X[104] - 0.35, Y0, 0.0), naziv="PN_Stup_104"); AN._osvjezi()
    k = uvezi(104, T(X[104], Y0)); AN.A16_drzi_stup(k, stup, ruka="R", smjer=0.0); L[104] = k
    for b, k in L.items():
        AN.A01_disi(k, 1, (KRAJ - 1) / 24, seed=b, treptanje=False, njihanje=1.0)
        k1 = AN.A188_trzaj(k, K0, smjer=smjer[b]); mjere[b] = dict(smjer=smjer[b], kraj=k1)
    for b, k in L.items():
        P_ = bpy.data.objects["L3_%d_ANCHOR_eyes" % b]
        scn.frame_set(K0); a0 = P_.matrix_world.translation.copy(); naj = mi = 0.0
        for f in range(K0, mjere[b]["kraj"] + 1):
            scn.frame_set(f); d = -(P_.matrix_world.translation - a0).y * 100       # + = prema licu (lik gleda -y)
            naj = max(naj, d); mi = min(mi, d)
        mjere[b].update(oci_naprijed_cm=round(naj, 1), oci_natrag_cm=round(mi, 1))
    f = lambda t: round(K0 + t * (mjere[100]["kraj"] - K0))
    SLIKE = [(KOSO, K0, "prije"), (KOSO, f(0.22), "trzaj"), (SPRIJEDA, f(0.22), "trzaj_sprijeda"), (KOSO, f(0.47), "natrag"), (KOSO, mjere[100]["kraj"] + 6, "smiren")]

elif PROBA == "STOLICA":
    KRAJ = s(4.0); K0 = s(1.0)
    for b in LIKOVI:
        st = instanca("UR", "UR_Stolica", (X[b], Y0 + 0.30, 0.0), naziv="PN_Stolica_%d" % b); AN._osvjezi()
        k = uvezi(b, T(X[b], Y0)); AN.A04_sjedni(k, st, 1); AN._ruke_uz_tijelo(k); L[b] = k; mjere[b] = dict(st=st)
    for b, k in L.items():
        AN.A01_disi(k, 1, (K0 - 1) / 24, seed=b, treptanje=False)
        p0 = mjere[b]["st"].location.copy()
        k1 = AN.A05b_ustaje(k, K0, odgurni=0.25)
        scn.frame_set(k1); AN.A01_disi(k, k1, (KRAJ - k1) / 24, seed=b + 1, treptanje=False)
        scn.frame_set(KRAJ); mjere[b].update(kraj=k1, stolica_pomak_cm=round((mjere[b]["st"].location - p0).length * 100, 1))
    f = lambda t: round(K0 + t * (mjere[100]["kraj"] - K0))
    SLIKE = [(KOSO, s(0.8), "sjedi"), (KOSO, f(0.45), "dize_se"), (KOSO, f(0.75), "stolica_klizi"), (KOSO, mjere[100]["kraj"] + 12, "stoji"), (SPRIJEDA, f(0.75), "sprijeda")]

elif PROBA == "RUBNIK":
    HK = 0.15 * MJ; Y_GORE, Y_DOLJE = -0.45, -1.15                     # rubnik: od Y_GORE do Y_DOLJE
    rub = kutija("PN_Rubnik", (3.4, Y_GORE - Y_DOLJE, HK), (0.25, (Y_GORE + Y_DOLJE) / 2, 0.0), mat("PN_Beton", (0.62, 0.62, 0.6)), ishodiste=(0, 0, -0.5))
    AN._osvjezi()
    rub_bvh = [BVHTree.FromPolygons([rub.matrix_world @ v.co for v in rub.data.vertices], [p.vertices[:] for p in rub.data.polygons])]
    INFO("rubnik visina", round(HK, 3), "vrh", round(AN.tlo(0.25, -0.8, iznad=1.2), 3))
    Y1, Y2 = 0.25, -1.75
    for b in LIKOVI: L[b] = uvezi(b, T(X[b], Y1))
    kraj_h = 1
    for b, k in L.items():
        k1 = AN.A02_hoda(k, [T(X[b], Y1), T(X[b], Y2)], s(0.5), po_tlu=True, seed=b)
        k2 = AN.A37_zaustavi_se(k, k1); mjere[b] = dict(hod_kraj=k1); kraj_h = max(kraj_h, k2)
    KRAJ = kraj_h + s(0.8)
    for b, k in L.items():
        rig = AN.rig_od(k)
        noge = [o for o in rig.children if o.type == "MESH" and o.parent_type == "BONE" and ("stopal" in o.parent_bone or "potkolj" in o.parent_bone)]
        naj = 0.0; fn = None
        for f in range(s(0.5), mjere[b]["hod_kraj"] + 1):
            scn.frame_set(f); p = prodor(k, rub_bvh, noge)
            if p > naj: naj, fn = p, f
        mjere[b].update(prodor_noge_u_rubnik_cm=naj, kadar=fn, noge_obj=len(noge))
    m = mjere[100]; f = lambda t: round(s(0.5) + t * (m["hod_kraj"] - s(0.5)))
    SLIKE = [(KOSO, s(0.4), "mir"), (KOSO, f(0.22), "gore"), (KOSO, f(0.32), "na_rubniku"), (KOSO, f(0.62), "dolje"), (KOSO, f(0.75), "sisao"), (SPRIJEDA, f(0.25), "gore_sprijeda")]
    BOK = kamera("bok", (0.95, -2.7, 0.22), (0.2, -0.8, 0.12), 35)        # nisko, koso sprijeda na stopala lika 100
    SLIKE += [(BOK, f(t), "bok_%02d" % round(t * 100)) for t in (0.18, 0.25, 0.32, 0.58, 0.66)]

elif PROBA == "MAH":
    KRAJ = s(3.5); K0 = s(1.0)
    for b in LIKOVI: L[b] = uvezi(b, T(X[b], Y0))
    for b, k in L.items():
        AN.A01_disi(k, 1, (K0 - 1) / 24, seed=b, treptanje=False)
        if b == 104: k1 = AN.A18_mase(k, K0)                                   # usporedba: tri puta kao dosad
        else: k1 = AN.A18_mase(k, K0, trajanje=0.8, broj=1, mah=0.6, intenzitet=0.75)
        scn.frame_set(k1); AN.A01_disi(k, k1, (KRAJ - k1) / 24, seed=b + 1, treptanje=False)
        mjere[b] = dict(kraj=k1)
    f = lambda t: round(K0 + t * (mjere[100]["kraj"] - K0))
    SLIKE = [(KOSO, s(0.8), "mir"), (SPRIJEDA, f(0.3), "ruka_gore"), (SPRIJEDA, f(0.5), "mah"), (SPRIJEDA, f(0.7), "natrag"), (KOSO, mjere[100]["kraj"] + 4, "kraj")]

# ---------------- zajedničke provjere ----------------
scn.frame_start, scn.frame_end = 1, KRAJ
for b, k in L.items(): INFO("sudari", b, AN.popravi_sudare(k))
INFO("doseg najvise cm", doseg(L, korak=2))
for b in L: mjere[b].pop("st", None)
for b, v in mjere.items(): INFO(b, v)
AN.spremi_blend("PROBA_%s_dodaci" % PROBA, [("16x9", KOSO, (1920, 1080))], mapa=OUT)

# ---------------- slike i film ----------------
im = scn.render.image_settings
if nacin in ("slike", "film"):
    if hasattr(im, "media_type"): im.media_type = "IMAGE"
    im.file_format = "PNG"
    for kam, f, ime in SLIKE:
        scn.camera = kam; scn.render.resolution_x, scn.render.resolution_y = kam["rez"]
        scn.frame_set(f); scn.render.resolution_percentage = pct
        scn.render.filepath = REN + "proba_%s_%s_%03d.png" % (PROBA.lower(), ime, f); bpy.ops.render.render(write_still=True)
if nacin == "film":
    scn.camera = KOSO if PROBA != "MAH" else SPRIJEDA
    scn.render.resolution_x, scn.render.resolution_y = scn.camera["rez"]; scn.render.resolution_percentage = 50
    if hasattr(im, "media_type"): im.media_type = "VIDEO"
    im.file_format = "FFMPEG"; scn.render.ffmpeg.format = "MPEG4"; scn.render.ffmpeg.codec = "H264"
    scn.render.filepath = REN + "proba_%s.mp4" % PROBA.lower()
    bpy.ops.render.render(animation=True)
    INFO("FILM", scn.render.filepath)
