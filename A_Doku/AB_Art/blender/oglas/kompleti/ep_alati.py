# ep_alati.py - zajedničko za skripte epizoda kruga 2 (priče 25-33, 20. 12. 2026.): početak skripte, likovi,
# jednostavni rekviziti s materijalom, pogledi, emocije, mirna kamera iz cijelog filma, spremanje.
# Pomoćno bez pokreta (pokreti su u animacije.py sa šifrom).
import bpy, sys, math, bmesh
from mathutils import Vector, Matrix
D = r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/blender/oglas/kompleti/"
sys.path.insert(0, D); sys.path.append(r"C:/B_U_26/LKU/A_Tools/blender/AK/gradnja")
import kontakti as KT, animacije as AN, lik3_uvezi, lik3_lice, emocije as EM

OUT = r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/Video-Out-blender/"
ULOGA = {100: 100, 104: 127, 903: 107}                                 # uloga -> lik iz LKU-a (V-00, 19. 12.)
s = lambda sek: 1 + AN._kadrovi(sek)
O = bpy.data.objects


def pocetak(trajanje):
    """scena: 16 uzoraka, raspon kadrova, kontakti, bez starih likova. Vrati (scn, KRAJ)."""
    scn = bpy.context.scene; scn.eevee.taa_render_samples = 16
    scn.frame_start, scn.frame_end = 1, s(trajanje) - 1
    KT.dodaj_kontakte()
    for k in [k for k in bpy.data.collections if k.name.startswith("Lik3_")]:
        for o in list(k.all_objects): bpy.data.objects.remove(o, do_unlink=True)
        bpy.data.collections.remove(k)
    return scn, scn.frame_end


def tlo(x, y, iznad=0.6, bez=()):
    return Vector((x, y, AN.tlo(x, y, iznad=iznad, bez=bez)))


def lik(uloga, P, gleda):
    """uvezi lika za ulogu, postavi u P (svijet), okreni prema točki gleda. Vrati (korijen, rig)."""
    L = lik3_uvezi.uvezi_lika(ULOGA[uloga], scena=bpy.context.scene)[0]; AN._mjere(L)
    d = Vector(gleda) - Vector(P); d.z = 0
    L.matrix_world = Matrix.Translation(Vector(P)) @ Matrix.Rotation(math.atan2(d.x, -d.y), 4, "Z")
    AN._osvjezi(); return L, AN.rig_od(L)


def oci(L):
    return O["L3_%d_ANCHOR_eyes" % int(L.name.split("_")[1])].matrix_world.translation.copy()


def mat(ime, boja, hrap=0.6, emisija=0.0, alfa=1.0):
    m = bpy.data.materials.get(ime) or bpy.data.materials.new(ime); m.use_nodes = True; m.diffuse_color = tuple(boja) + (1.0,)
    pb = m.node_tree.nodes["Principled BSDF"]; pb.inputs["Base Color"].default_value = tuple(boja) + (1.0,)
    pb.inputs["Roughness"].default_value = hrap
    if emisija:
        pb.inputs["Emission Color"].default_value = tuple(boja) + (1.0,); pb.inputs["Emission Strength"].default_value = emisija
    if alfa < 1.0:
        pb.inputs["Alpha"].default_value = alfa; pb.inputs["Transmission Weight"].default_value = 0.9
        pb.inputs["Coat Weight"].default_value = 1.0
        try: m.surface_render_method = "BLENDED"
        except Exception: pass
    return m


def _obj(ime, bm, boja, hrap=0.6, **kw):
    me = bpy.data.meshes.new(ime); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(ime, me); bpy.context.scene.collection.objects.link(o)
    if boja is not None: me.materials.append(boja if isinstance(boja, bpy.types.Material) else mat(ime, boja, hrap, **kw))
    return o


def kutija(ime, dim, loc, boja=None, ishodiste=(0, 0, -0.5), rot=0.0, hrap=0.6, **kw):
    """kvadar dim (svijet), ishodište u udjelu dimenzija (0,0,-0.5 = sredina dna)"""
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts: v.co = Vector(((v.co.x - ishodiste[0]) * dim[0], (v.co.y - ishodiste[1]) * dim[1], (v.co.z - ishodiste[2]) * dim[2]))
    o = _obj(ime, bm, boja, hrap, **kw); o.location = Vector(loc); o.rotation_euler.z = rot; return o


def valjak(ime, r, h, loc, boja=None, r2=None, seg=24, hrap=0.6, os="Z", **kw):
    bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=seg, radius1=r, radius2=r if r2 is None else r2, depth=h)
    for v in bm.verts:
        v.co.z += h / 2
        if os == "X": v.co = Vector((v.co.z, v.co.y, v.co.x))
        if os == "Y": v.co = Vector((v.co.x, v.co.z, v.co.y))
    o = _obj(ime, bm, boja, hrap, **kw); o.location = Vector(loc); return o


def kugla(ime, r, loc, boja=None, skala=(1, 1, 1), hrap=0.6, **kw):
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=24, v_segments=14, radius=r)
    for v in bm.verts: v.co = Vector((v.co.x * skala[0], v.co.y * skala[1], v.co.z * skala[2]))
    o = _obj(ime, bm, boja, hrap, **kw); o.location = Vector(loc); return o


def spoji(ime, dijelovi):
    """spoji objekte u jedan (prvi ostaje, materijali se zadržavaju)"""
    bpy.ops.object.select_all(action="DESELECT")
    for d in dijelovi: d.select_set(True)
    bpy.context.view_layer.objects.active = dijelovi[0]; bpy.ops.object.join(); dijelovi[0].name = ime
    return dijelovi[0]


def kljuc(o, f, *atributi):
    for a in (atributi or ("location", "rotation_euler")): o.keyframe_insert(a, frame=f)


def sakrij(*imena):
    for n in imena:
        if n in O: O[n].hide_render = O[n].hide_viewport = True


def emocije(L, tijek, KRAJ, glava=False):
    """tijek = [(ime, od), ...]: svaka emocija traje do sljedeće (zadnja do kraja), uvijek jak (V-00 5.3a)"""
    for i, (ime, od) in enumerate(tijek):
        do = tijek[i + 1][1] - 1 if i + 1 < len(tijek) else KRAJ
        EM.emocija(L, ime, "jak", od=od, do=max(od + 3, do), prijelaz=4, glava=glava)


def pogledi(L, plan, udio=0.7):
    """plan = [(cilj (točka ili funkcija), od, do), ...] - glava (do 70°) i oči u cilj (V-00 5.8 pravilo 13)"""
    scn = bpy.context.scene; rig = AN.rig_od(L)
    n = L.name.split("_")[1]                                              # 20. 12.: lik sa šeširom/kapom glavu nagne najviše 12° (šešir ne strši)
    kapa = any(o.name.startswith("L3_%s_" % n) and o.name.rsplit("_", 1)[-1] in ("panama", "kapa", "sesir", "pletena") for o in bpy.data.objects)
    for cilj, od, do in plan:
        if do <= od: continue
        AN._ocisti(rig, ("glava",), od - 1, do + 1)
        for f_ in list(range(od, do, 3)) + [do]:
            scn.frame_set(f_); c = cilj() if callable(cilj) else Vector(cilj)
            AN.A174_gledaj(L, c, glava=udio, najvise=70.0, kadar=f_)
            if kapa: pb = rig.pose.bones["glava"]; pb.rotation_euler.x = max(-math.radians(12), min(math.radians(12), pb.rotation_euler.x))
            rig.pose.bones["glava"].keyframe_insert("rotation_euler", frame=f_)
            if f_ % 6 == 0: lik3_lice.pogled_u(rig, c, kadar=f_)


def zagladi(likovi, KRAJ, glavni=None):
    for L in likovi:
        AN.zagladi_kost(L, "glava", 1, KRAJ, najvise=6.0 if L is glavni else 3.0)


def kamera(ime, objekti, KRAJ, smjer=0.0, nagib=-0.18, lens=35):
    """mirna kamera 9:16 iz cijelog filma (V-00 5.8 pravilo 14): sve točke objekata (svaka 6. sličica) u kadru uz
    rub 5 %, smjer = zakret pogleda oko okomice (° od +y), nagib = z smjera."""
    scn = bpy.context.scene
    cd = bpy.data.cameras.new(ime); cd.lens = lens; cd.clip_start = 0.02; cd.clip_end = 2000
    KAM = bpy.data.objects.new("CAM_%s_9x16" % ime, cd); scn.collection.objects.link(KAM)
    PTS = []
    for f_ in list(range(1, KRAJ, 6)) + [KRAJ]:
        scn.frame_set(f_)
        for o in objekti:
            dd = [o] + [c for c in o.children_recursive if c.type == "MESH"]
            for x in dd:
                if x.type == "MESH" and x.visible_get(): PTS += [x.matrix_world @ Vector(c) for c in x.bound_box]
    lo = Vector([min(p[i] for p in PTS) for i in range(3)]); hi = Vector([max(p[i] for p in PTS) for i in range(3)])
    Tc = (lo + hi) / 2; d = Vector((-math.sin(math.radians(smjer)), math.cos(math.radians(smjer)), nagib)).normalized()
    r_ = d.cross(Vector((0, 0, 1))).normalized(); u_ = r_.cross(d); tv = 0.95 * 18.0 / cd.lens; th = tv * 1080 / 1920
    for _ in range(3):
        dist = max(max(abs((p - Tc).dot(r_)) / th, abs((p - Tc).dot(u_)) / tv) - (p - Tc).dot(d) for p in PTS)
        C = Tc - d * dist
        xs = [(p - C).dot(r_) / (p - C).dot(d) for p in PTS]; ys = [(p - C).dot(u_) / (p - C).dot(d) for p in PTS]
        d = (d + r_ * (max(xs) + min(xs)) / 2 + u_ * (max(ys) + min(ys)) / 2).normalized(); r_ = d.cross(Vector((0, 0, 1))).normalized(); u_ = r_.cross(d)
        Tc = C + d * dist
    dist = max(max(abs((p - Tc).dot(r_)) / th, abs((p - Tc).dot(u_)) / tv) - (p - Tc).dot(d) for p in PTS)
    KAM.location = Tc - d * dist; KAM.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
    scn.camera = KAM; scn.render.resolution_x, scn.render.resolution_y = 1080, 1920; scn.render.resolution_percentage = 50
    print(ime, "kamera", tuple(round(x, 2) for x in KAM.location), "udaljenost", round(dist, 2))
    return KAM


def spremi(ime, KAM):
    bpy.context.scene.frame_set(1)
    AN.spremi_blend(ime, [("9x16", KAM, (1080, 1920))], mapa=OUT)


def svjetlo_kljuc(svjetla, f, faktor, prije=None):
    """energija svjetala (lista) na kadru f = početna × faktor (početna se pamti u ["e0"]); prije: kadar prije f bez promjene"""
    for sv in svjetla:
        if "e0" not in sv: sv["e0"] = sv.data.energy
        if prije is not None:
            sv.data.keyframe_insert("energy", frame=prije)
        sv.data.energy = sv["e0"] * faktor; sv.data.keyframe_insert("energy", frame=f)


def sjedni(L, sjedalo, k, mjesto=1, trci=False, brzina=1.0, stol=None, sjedanje=1.0, okret=0.4, preko=(), noge="auto",
           primakni=0.6):
    """lik od trenutnog mjesta ide (ili trči) do sjedala, okrene se leđima prema njemu i sjedne (A02/A173, A20,
    korijen_na_sjedalo, A05a; za stolom A191 primakne). Stolica pod stolom mora prije biti izvučena (A214) ili
    odmaknuta (A190). Vrati završni kadar.
    21. 12. (EP26): korijen_na_sjedalo prije A05a - bez njega je lik sjeo pomaknut naprijed za stani_pred (u stol)."""
    bpy.context.scene.frame_set(k)
    PRED, KUT = AN.tocka_pred(L, sjedalo, mjesto)
    P = L.matrix_world.translation.copy()
    if (PRED - P).to_2d().length > 0.05:
        put = [P] + [Vector((q[0], q[1], P.z)) for q in preko] + [Vector((PRED.x, PRED.y, P.z))]
        k = (AN.A173_trci if trci else AN.A02_hoda)(L, put, k + 1, brzina=brzina)
    k = AN.A20_okreni_se(L, PRED + Matrix.Rotation(KUT, 3, "Z") @ Vector((0, -1.0, 0)), k + 1, trajanje=okret)
    k = AN.korijen_na_sjedalo(L, sjedalo, k + 1, mjesto)
    k = AN.A05a_sjeda(L, sjedalo, mjesto, k, trajanje=sjedanje, noge=noge)
    if stol is not None: k = AN.A191_primakni_se_stolu(L, stol, k + 1, trajanje=primakni)
    return k


def disi(L, od, do, seed=0):
    if do - od > 2: AN.A01_disi(L, od, (do - od) / AN._fps(), seed=seed, treptanje=False)


def slozi(ime, dijelovi, loc, boja=None, rot=0.0, hrap=0.6):
    """jedan objekt od više kvadara: dijelovi = [(dim, središte (lokalno))]; ishodište lokalno (0,0,0) = loc"""
    bm = bmesh.new()
    for dim, c in dijelovi:
        g = bmesh.ops.create_cube(bm, size=1.0)
        for v in g["verts"]: v.co = Vector((v.co.x * dim[0] + c[0], v.co.y * dim[1] + c[1], v.co.z * dim[2] + c[2]))
    o = _obj(ime, bm, boja, hrap); o.location = Vector(loc); o.rotation_euler.z = rot; return o


def kamera_fiksna(ime, loc, smjer, nagib, lens=35):
    """kamera 9:16 zadana ručno (npr. po Kresimirovoj slici): smjer = zakret pogleda (° od +y, kao kamera()), nagib = ° (− dolje)"""
    scn = bpy.context.scene
    cd = bpy.data.cameras.new(ime); cd.lens = lens; cd.clip_start = 0.02; cd.clip_end = 2000
    KAM = bpy.data.objects.new("CAM_%s_9x16" % ime, cd); scn.collection.objects.link(KAM)
    a, b = math.radians(smjer), math.radians(nagib)
    d = Vector((-math.sin(a) * math.cos(b), math.cos(a) * math.cos(b), math.sin(b)))
    KAM.location = Vector(loc); KAM.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
    scn.camera = KAM; scn.render.resolution_x, scn.render.resolution_y = 1080, 1920; scn.render.resolution_percentage = 50
    print(ime, "kamera (fiksna)", tuple(round(x, 2) for x in KAM.location), "lens", lens)
    return KAM
