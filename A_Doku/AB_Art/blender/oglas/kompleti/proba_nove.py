# Video-Sprint (19. 12.): probe novih animacija na tri građe - 903 (mali, s ušima; zamjena za 107), 100, 104.
# Jedna proba po animaciji, u dnevnom boravku (SC_05, namještaj iz sredine sobe maknut samo u probi).
# Rekviziti kojih još nema (pokretna traka, kovčeg s poklopcem, papirnata kuglica, koš) su jednostavne zamjene;
# prave modele rade sprintovi epizoda (V-13, V-17, V-21).
#   A45   skok: zamah, rez, doskok u raskorak                      (V-06)
#   A179  sjedi za stolom, poseže za mobitelom izvan dosega       (V-02)
#   A180  drži stup, pusti ga, zanjiše se, opet uhvati            (V-03)
#   A181  sjedi u fotelji, nagne se u stranu i ostane             (V-12)
#   A182  baci kuglicu (s gestom A178) i ispusti drugu u koš      (V-13)
#   A183  hoda po pokretnoj traci, stane, traka ga nosi           (V-17)
#   A184  pritisne poklopac kovčega podlakticama, poklopac odskoči (V-21)
#   POTPISI  903 mrda ušima, 100 namigne (A178 namig=True), 104 spori treptaj (pojačani)
# Sprema Video-Out-blender/PROBA_<A..>_<ime>.blend, slike renderi/proba_<a..>_*.png, film renderi/proba_<a..>.mp4.
#   blender -b SC_05_Living_Room.blend --python proba_nove.py -- <A45|A179|...|POTPISI> [slike|film|spremi] [pct]
import bpy, bmesh, sys, math, random
from mathutils import Vector, Matrix
from mathutils.bvhtree import BVHTree
D = r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/blender/oglas/kompleti/"
OUT = r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/Video-Out-blender/"
sys.path.insert(0, D); sys.path.append(r"C:/B_U_26/LKU/A_Tools/blender/AK/gradnja")
import kontakti as KT, animacije as AN, lik3_uvezi, lik3_lice
MJ = KT.MJ
arg = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
PROBA = arg[0] if arg else "A45"; nacin = arg[1] if len(arg) > 1 else "slike"; pct = int(arg[2]) if len(arg) > 2 else 50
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
INFO = lambda *a: print("NOVE", PROBA, *a)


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

# ================= probe =================
if PROBA == "A45":
    KRAJ = s(4.5)
    for b in LIKOVI: L[b] = uvezi(b, T(X[b], Y0))
    for b, k in L.items():
        k1 = AN.A45_skok_zamah(k, s(0.6))
        kc = k1 + 4                                                        # rez: lik je u doskoku 0,9 m dalje
        scn.frame_set(kc - 1); p0 = k.location.copy(); k.keyframe_insert("location", frame=kc - 1)
        k.location = T(X[b], Y0 - 0.9); k.keyframe_insert("location", frame=kc)
        for fc in AN._fcurves(k):
            for kp in fc.keyframe_points:
                if kp.co.x in (kc - 1, kc): kp.interpolation = "CONSTANT"
        k2 = AN.A45b_skok_doskok(k, kc)
        scn.frame_set(k2); AN.A01_disi(k, k2, (KRAJ - k2) / 24, seed=b, treptanje=False)
        AN.A36_slegne_ramenima(k, k2 + 6)
        mjere[b] = dict(vrh=k1, rez=kc, doskok_kraj=k2)
    scn.frame_set(1)
    for b, k in L.items(): AN.A01_disi(k, 1, 0.55, seed=b, treptanje=False)
    m = mjere[100]
    SLIKE = [(KOSO, s(0.5), "mir"), (KOSO, round(s(0.6) + 0.45 * (m["vrh"] - s(0.6))), "cucanj"),
             (KOSO, m["vrh"], "vrh_zamaha"), (KOSO, m["rez"], "doskok"), (KOSO, m["rez"] + 7, "amortizira"), (KOSO, m["doskok_kraj"], "raskorak")]

elif PROBA == "A179":
    KRAJ = s(4.0)
    for b in LIKOVI:
        st = instanca("KU", "KU_Stolica", (X[b], Y0 + 0.35, 0.0), naziv="PN_Stolica_%d" % b)
        stol = instanca("KU", "KU_Stol", (X[b], Y0 + 0.35 - 0.18 - 0.375 - 0.04, 0.0), naziv="PN_Stol_%d" % b)
        AN._osvjezi()
        k = uvezi(b, T(X[b], Y0)); AN.A04_sjedni(k, st, 1, noge="auto"); AN._ruke_uz_tijelo(k); k["stol"] = stol.name
        x0, x1, y0, y1, vrh = AN._ploca_stola(stol)
        rig = AN.rig_od(k); AN._osvjezi()
        rame = rig.matrix_world @ rig.pose.bones["nadlaktica_R"].head
        a_w = k["ruka"] * rig.matrix_world.to_scale().x
        y_cilj = max(y0 + 0.06, rame.y - (a_w + 0.28))                    # i s nagibom trupa mora nedostajati vidljivo (V-02: 8 cm i više)
        tel = instanca("EK", "EK_Telefon", (rame.x - 0.02, y_cilj, vrh + 0.002), naziv="PN_Telefon_%d" % b)
        L[b] = k; mjere[b] = dict(stol=stol, tel=tel, vrh=vrh)
    for b, k in L.items():
        AN.A01_disi(k, 1, 4.0, seed=b, treptanje=False)
        k1, ned = AN.A179_posegni(k, mjere[b]["tel"].location, s(0.7), ploca=mjere[b]["vrh"])
        mjere[b].update(kraj=k1, nedostaje_cm=ned)
        scn.frame_set(k1); AN.A01_disi(k, k1, (KRAJ - k1) / 24, seed=b + 1, treptanje=False)
    m = mjere[100]; f = lambda t: round(s(0.7) + t * (m["kraj"] - s(0.7)))
    SLIKE = [(KOSO, s(0.5), "sjedi"), (KOSO, f(0.38), "ispruzen"), (SPRIJEDA, f(0.5), "treperi"), (KOSO, f(0.9), "klone"), (KOSO, m["kraj"] + 6, "ruka_na_stolu")]

elif PROBA == "A180":
    KRAJ = s(4.5)
    for b in LIKOVI:
        stup = instanca("BU", "BU_Stup", (X[b] - 0.35, Y0, 0.0), naziv="PN_Stup_%d" % b)
        AN._osvjezi()
        k = uvezi(b, T(X[b], Y0)); AN.A16_drzi_stup(k, stup, ruka="R", smjer=0.0); L[b] = k
        scn.frame_set(1); k.location.z = AN.tlo(k.location.x, k.location.y, iznad=1.2)
    for b, k in L.items():
        AN.A01_disi(k, 1, 1.0, seed=b, treptanje=False, njihanje=1.0)
        k1 = AN.A180_pusti_stup(k, s(1.0), kut=8.0)
        scn.frame_set(k1); AN.A01_disi(k, k1, (KRAJ - k1) / 24, seed=b + 1, treptanje=False, njihanje=1.0)
        mjere[b] = dict(kraj=k1)
    m = mjere[100]; f = lambda t: round(s(1.0) + t * (m["kraj"] - s(1.0)))
    SLIKE = [(KOSO, s(0.8), "drzi"), (KOSO, f(0.15), "pusti"), (KOSO, f(0.4), "zanjise"), (KOSO, f(0.56), "iskorak"),
             (KOSO, m["kraj"], "opet_drzi"), (SPRIJEDA, f(0.4), "zanjise_sprijeda")]

elif PROBA == "A181":
    KRAJ = s(4.0)
    for b in LIKOVI:
        fot = instanca("DB", "DB_Fotelja", (X[b], Y0 + 0.3, 0.0), naziv="PN_Fotelja_%d" % b)
        AN._osvjezi()
        k = uvezi(b, T(X[b], Y0)); AN.A04_sjedni(k, fot, 1); AN._ruke_uz_tijelo(k); L[b] = k; mjere[b] = dict(fot=fot)
    for b, k in L.items():
        AN.A01_disi(k, 1, 1.0, seed=b, treptanje=False)
        strana = "R" if b == 100 else "L"
        cilj = Vector((X[b] + (-1.2 if strana == "R" else 1.2), -4.0, 0.9))
        k1 = AN.A181_nagni_se_u_stranu(k, s(1.0), strana=strana, cilj=cilj)
        mjere[b].update(kraj=k1, strana=strana)
    m = mjere[100]
    SLIKE = [(SPRIJEDA, s(0.9), "sjedi"), (SPRIJEDA, m["kraj"], "nagnut"), (KOSO, m["kraj"] + 30, "nagnut_koso")]

elif PROBA == "A182":
    KRAJ = s(6.0)
    for b in LIKOVI: L[b] = uvezi(b, T(X[b], Y0))
    for b, k in L.items():
        rig = AN.rig_od(k); r_w = k["m_saka"] * rig.matrix_world.to_scale().x
        k1_ = kuglica("PN_Kuglica1_%d" % b, 0.75 * r_w, b); k2_ = kuglica("PN_Kuglica2_%d" % b, 0.75 * r_w, b + 7)
        AN.A01_disi(k, 1, 0.4, seed=b, treptanje=False)
        cilj1 = T(X[b] - 0.25, Y0 - 1.7)
        ko = AN.A178_odmjeri(k, cilj1 + Vector((0, 0, 0.05)), s(0.4), ruka="R")
        AN.A182b_u_saci(k, k1_, 1, s(0.4), "R")
        fr, fp, fk = AN.A182_baci(k, k1_, cilj1, ko, ruka="R")
        scn.frame_set(ko + 20); AN.A01_disi(k, ko + 20, 1.0, seed=b + 1, treptanje=False)
        # druga kuglica: ruka iznad koša, ispusti
        K2 = s(3.4); sakrij(k2_, K2 - 1)
        cilj_k = T(X[b] - 0.1, Y0 - 0.45)
        ko2 = AN.A178_odmjeri(k, cilj_k, K2, ruka="R", drzi=True)
        scn.frame_set(ko2); sk = AN._saka_tocka(k, "R")
        kos_ = kos("PN_Kos_%d" % b, (sk.x, sk.y - 0.02, T(sk.x, sk.y).z), 0.11, 0.24)
        AN.A182b_u_saci(k, k2_, K2, ko2 + 6, "R")
        fr2, fp2, fk2 = AN.A182_baci(k, k2_, Vector((sk.x, sk.y, T(sk.x, sk.y).z + 0.012)), ko2 + 6, ruka="R", zamah=False, odskok=0.0, kotrljanje=0.0)
        scn.frame_set(min(KRAJ, ko2 + 6 + AN._kadrovi(0.8))); AN.A01_disi(k, ko2 + 6 + AN._kadrovi(0.8), 1.0, seed=b + 2, treptanje=False)
        mjere[b] = dict(odmjeri=ko, pusti=fr, pad=fp, kraj_kotrljanja=fk, ispusti=fr2, u_kosu=fp2)
    m = mjere[100]
    SLIKE = [(KOSO, s(0.4) + 12, "nisani"), (KOSO, m["pusti"] - 4, "zamah"), (KOSO, m["pusti"] + 3, "let"),
             (KOSO, m["kraj_kotrljanja"], "na_podu"), (KOSO, m["ispusti"], "nad_kosem"), (KOSO, m["u_kosu"] + 2, "u_kosu")]

elif PROBA == "A183":
    KRAJ = s(6.5)
    V = 0.8 * MJ                                                           # brzina trake = brzina hoda (svijet)
    Z_TRAKA = 0.03; KORAK_SEG = 0.16; DULJ = 2.4; Y_POC = Y0 - 1.6
    n_seg = round(DULJ / KORAK_SEG)
    segmenti = []
    mt = mat("PN_Traka", (0.18, 0.19, 0.22), 0.7)
    for i in range(n_seg):
        segmenti.append(kutija("PN_Segment_%02d" % i, (3.3, KORAK_SEG - 0.012, Z_TRAKA - 0.006), (0.25, 0, 0.004), mt, (0, 0, -0.5)))
    rub = mat("PN_RubTrake", (0.55, 0.57, 0.6), 0.4)
    for j, y in enumerate((Y_POC - 0.07, Y_POC + DULJ + 0.07)):
        kutija("PN_Kapa_%d" % j, (3.4, 0.16, 0.05), (0.25, y, 0.003), rub, (0, 0, -0.5))
    for f in range(1, KRAJ + 1):
        for i, o in enumerate(segmenti):
            o.location.y = Y_POC + KORAK_SEG / 2 + (i * KORAK_SEG + V * (f - 1) / 24.0) % DULJ
            o.keyframe_insert("location", index=1, frame=f)
    for o in segmenti:
        for fc in AN._fcurves(o):
            for kp in fc.keyframe_points: kp.interpolation = "LINEAR"
    for b in LIKOVI: L[b] = uvezi(b, Vector((X[b], Y0, Z_TRAKA + 0.004)))
    for b, k in L.items():
        AN.A183b_pomakni_s_trakom(k, 1, s(0.5), V, (0, 1))
        kr = AN.A183_hoda_na_traci(k, s(0.5), 3.0, V, (0, -1))
        kr2 = AN.A183_hoda_na_traci(k, kr, 0.6, V, (0, -1), brzina=1.5)              # pokuša ubrzati
        kz = AN.A37_zaustavi_se(k, kr2)
        AN.A183b_pomakni_s_trakom(k, kr2, KRAJ, V, (0, 1))
        scn.frame_set(kz); AN.A01_disi(k, kz, (KRAJ - kz) / 24, seed=b, treptanje=False)
        mjere[b] = dict(hod=(s(0.5), kr), ubrza=(kr, kr2), stane=kz)
    # klizanje stopala prema traci: oslonjeno stopalo (najniže, na traci) mora ići brzinom trake
    for b, k in L.items():
        rig = AN.rig_od(k); pb = rig.pose.bones; naj = 0.0; prije = None
        for f in range(s(0.5), mjere[b]["hod"][1]):
            scn.frame_set(f); AN._osvjezi()
            st = {x: rig.matrix_world @ pb["IK_stopalo_" + x].head for x in ("L", "R")}
            x = min(st, key=lambda q: st[q].z)
            if prije and prije[0] == x:
                razlika = (st[x] - prije[1]) - Vector((0, V / 24.0, 0)); naj = max(naj, razlika.length)
            prije = (x, st[x])
        mjere[b]["klizanje_mm_po_kadru"] = round(naj * 1000, 2)
        scn.frame_set(s(0.5)); p0 = k.matrix_world.translation.copy(); scn.frame_set(mjere[b]["hod"][1] - 1)
        mjere[b]["pomak_u_hodu_cm"] = round((k.matrix_world.translation - p0).length * 100, 1)
    SLIKE = [(KOSO, s(1.0), "hoda"), (KOSO, s(2.5), "hoda2"), (KOSO, mjere[100]["ubrza"][0] + 6, "ubrza"),
             (KOSO, mjere[100]["stane"] + 20, "vozi_se")]
    ST = kamera("stopala", (1.0, -2.4, 0.35), (0.25, -0.9, 0.05), 35)
    SLIKE += [(ST, s(1.5), "stopala_a"), (ST, s(1.5) + 12, "stopala_b"), (ST, s(1.5) + 24, "stopala_c")]

elif PROBA == "A184":
    KRAJ = s(4.5)
    mk = mat("PN_Kofer", (0.62, 0.18, 0.16), 0.45); mp = mat("PN_Postolje", (0.55, 0.45, 0.35), 0.7)
    mkapa = mat("PN_Kapa", (0.2, 0.45, 0.75), 0.8)
    for b in LIKOVI:
        k = uvezi(b, T(X[b], Y0)); L[b] = k
        rig = AN.rig_od(k); AN._osvjezi()
        kuk = (rig.matrix_world @ rig.pose.bones["natkoljenica_L"].head).z
        H = (rig.matrix_world @ bpy.data.objects["L3_%d_ANCHOR_eyes" % b].matrix_world.translation).z if False else bpy.data.objects["L3_%d_ANCHOR_eyes" % b].matrix_world.translation.z
        sir, dub, vis, deb = 0.62 * H, 0.38 * H, 0.13 * H, 0.03 * H
        trbuh = rig.matrix_world @ Vector((0, k["m_sprijeda"] + rig.pose.bones["tijelo"].head.y, 0))
        y_pred = trbuh.y - 0.03                                           # prednji rub kovčega tik pred trbuhom
        rame = (rig.matrix_world @ rig.pose.bones["nadlaktica_L"].head).z
        vrh_post = kuk + 0.4 * (rame - kuk) - vis - deb                       # poklopac između kukova i ramena
        post = kutija("PN_Postolje_%d" % b, (sir * 0.9, dub * 0.9, vrh_post), (X[b], y_pred - dub / 2, 0.002), mp, (0, 0, -0.5))
        tijelo = kutija("PN_Kofer_%d" % b, (sir, dub, vis), (X[b], y_pred - dub / 2, vrh_post + 0.004), mk, (0, 0, -0.5))
        # poklopac: ishodište u šarki (stražnji gornji rub), pruža se prema liku (+y), otvoren 50°
        pok = kutija("PN_Poklopac_%d" % b, (sir, dub, deb), (X[b], y_pred - dub, vrh_post + 0.004 + vis + 0.003), mk, (0, -0.5, -0.5))
        pok.rotation_euler.x = math.radians(30 if b == 903 else 50); pok.keyframe_insert("rotation_euler", frame=1)   # 903: kratke ruke, otvoren 50° ne doseže prednji rub
        kapa = kutija("PN_KapaViri_%d" % b, (0.2 * H, 0.08 * H, 0.05 * H), (X[b] + 0.05 * H, y_pred - 0.03 * H, vrh_post + 0.004 + vis + 0.006), mkapa, (0, 0, -0.5))
        mjere[b] = dict(pok=pok, H=round(H, 3), vrh_kofera=round(vrh_post + vis, 3))
    for b, k in L.items():
        AN.A01_disi(k, 1, 0.8, seed=b, treptanje=False)
        k1 = AN.A184_pritisni_poklopac(k, mjere[b]["pok"], s(0.8))
        k2 = AN.A184b_odskoci_poklopac(k, mjere[b]["pok"], k1 + 12)
        scn.frame_set(k2); AN.A01_disi(k, k2, (KRAJ - k2) / 24, seed=b, treptanje=False)
        mjere[b].update(pritisnut=k1, odskok=k1 + 12, kraj=k2, nagib=[round(v, 2) for v in k["poklopac_nagib"]])
        # kontakt: kuglica šake na plohi poklopca kroz pritisak (cm) - stvarni kraj podlaktice prema točki na poklopcu
        rig = AN.rig_od(k); naj = 0.0; pok = mjere[b]["pok"]
        for f in range(s(0.8) + AN._kadrovi(1.1 * 0.3), k1 + 1):
            scn.frame_set(f); AN._osvjezi(); kut = pok.rotation_euler.x
            S = AN._sake_na_poklopcu(k, pok, kut)
            for x in ("L", "R"): naj = max(naj, (rig.pose.bones["podlaktica_" + x].tail - S[x]).length * rig.matrix_world.to_scale().x * 100)
        mjere[b]["kontakt_saka_poklopac_cm"] = round(naj, 1)
        del mjere[b]["pok"]
    m = mjere[100]
    SLIKE = [(KOSO, s(0.7), "otvoren"), (KOSO, s(0.8) + AN._kadrovi(0.4), "sake_na_poklopcu"), (KOSO, m["pritisnut"], "pritisnut"),
             (SPRIJEDA, m["pritisnut"], "pritisnut_sprijeda"), (KOSO, m["odskok"] + 3, "odskok"), (KOSO, m["odskok"] + 8, "trgne_se")]

elif PROBA == "POTPISI":
    KRAJ = s(4.0)
    for b in LIKOVI: L[b] = uvezi(b, T(X[b], Y0))
    for b, k in L.items(): AN.A01_disi(k, 1, 4.0, seed=b, treptanje=False)
    lik3_lice.mrdni_usima(AN.rig_od(L[903]), s(1.0))
    AN.A178_odmjeri(L[100], Vector((X[100] + 1.5, Y0 - 1.8, 0.9)), s(1.0), namig=True)
    AN.A189_spori_treptaj(L[104], s(1.0))
    oci = {b: bpy.data.objects["L3_%d_ANCHOR_eyes" % b].matrix_world.translation.copy() for b in LIKOVI}
    for b in LIKOVI:
        c = kamera("srednje_%d" % b, oci[b] + Vector((0, -1.45, -0.05)), oci[b] + Vector((0, 0, -0.22)), 35, 1080, 1920)
        SLIKE += [(c, s(1.0) + d, "srednje_%d_%02d" % (b, d)) for d in (0, 8, 14)]

# ---------------- zajedničke provjere ----------------
scn.frame_start, scn.frame_end = 1, KRAJ
for b, k in L.items():
    pred = []
    INFO("sudari", b, AN.popravi_sudare(k))
INFO("doseg najvise cm", doseg(L, korak=2))
if PROBA == "A181":
    for b, k in L.items():
        scn.frame_set(mjere[b]["kraj"] + 20)
        st_ = bvh_instance(mjere[b]["fot"]); mjere[b]["prodor_u_fotelju_cm"] = prodor(k, st_)
        scn.frame_set(s(0.9)); mjere[b]["prodor_prije_nagiba_cm"] = prodor(k, st_)
        del mjere[b]["fot"]
    for b, k in L.items():
        P = "L3_%d_ANCHOR_eyes" % b
        scn.frame_set(s(0.9)); a0 = bpy.data.objects[P].matrix_world.translation.copy()
        scn.frame_set(mjere[b]["kraj"] + 20); a1 = bpy.data.objects[P].matrix_world.translation.copy()
        mjere[b]["oci_pomak_cm"] = round((a1 - a0).x * 100, 1)
        e = [bpy.data.objects["L3_%d_ANCHOR_oko_%s" % (b, x)].matrix_world.translation for x in ("L", "R")]
        mjere[b]["nagib_ociju_deg"] = round(math.degrees(math.atan2(e[0].z - e[1].z, (e[0] - e[1]).xy.length)), 1)
if PROBA == "A179":
    for b in L: del mjere[b]["stol"]; del mjere[b]["tel"]
for b, v in mjere.items(): INFO(b, v)

AN.spremi_blend("PROBA_%s_nove" % PROBA, [("16x9", KOSO, (1920, 1080))], mapa=OUT)

# ---------------- slike i film ----------------
im = scn.render.image_settings
if nacin in ("slike", "film"):
    if hasattr(im, "media_type"): im.media_type = "IMAGE"
    im.file_format = "PNG"
    for kam, f, ime in SLIKE:
        scn.camera = kam; scn.render.resolution_x, scn.render.resolution_y = kam["rez"]
        scn.frame_set(f); scn.render.resolution_percentage = pct
        scn.render.filepath = D + "renderi/proba_%s_%s_%03d.png" % (PROBA.lower(), ime, f); bpy.ops.render.render(write_still=True)
if nacin == "film":
    scn.camera = KOSO if PROBA != "POTPISI" else SPRIJEDA
    scn.render.resolution_x, scn.render.resolution_y = scn.camera["rez"]; scn.render.resolution_percentage = 50
    if hasattr(im, "media_type"): im.media_type = "VIDEO"
    im.file_format = "FFMPEG"; scn.render.ffmpeg.format = "MPEG4"; scn.render.ffmpeg.codec = "H264"
    scn.render.filepath = D + "renderi/proba_%s.mp4" % PROBA.lower()
    bpy.ops.render.render(animation=True)
    INFO("FILM", scn.render.filepath)
