# EP49 Brzina ili rijetkost (22. 12. 2026., oglas; kontekst Video-Sprint/V-49-*.md).
# Kafić: Wie (100, desno) lupa po mobitelu, prvi odgovori, odloži mobitel i namigne Weit (104, lijevo). Ona u miru popije kavu, uzme mobitel,
# razmisli i jednom dodirne ekran. Wie pogleda njezin rezultat, trzne se (A221), uhvati se za glavu i ostaje ljut; Weit polako trepne u kameru.
# 408 sličica (17 s, 24 fps), jedan miran kadar, gornja trećina prazna. Finalni: FL100, FL127, FP005, FP017, FP018, FP047, FP048.
#   bash krug2.sh EP49 SC_06_Cafe_Interior ep49_brzina.py v1 "4 36 52 76 100 136 180 204 240 256 280 340 372 400"
import bpy, sys, math
from mathutils import Vector, Matrix
sys.path.insert(0, r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/blender/oglas/kompleti/")
import ep_alati as EA, trup3, alati, finalni, oglas_kamera as OK
from ep_alati import AN, KT, lik3_lice
EA.OUT = r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/Video -2 krug/_rad/blender/"
scn, _ = EA.pocetak(17.0); scn.render.fps = 24; KRAJ = 408; scn.frame_start, scn.frame_end = 1, KRAJ
O = EA.O; MJ = KT.MJ; t = lambda a, b: (b - a) / 24.0
INFO = lambda *a: print("EP49", *a)

# ---------------- stolić i dvije stolice iza njega, u luku: oba lica u 3/4 prema kameri (-y); Weit lijevo, Wie desno ----------------
STOL, S2, S1 = O["I_KU_Stol.004"], O["I_KU_Stolica.006"], O["I_KU_Stolica.007"]
EA.sakrij(*[o.name for o in list(O) if o.name.startswith("I_") and o not in (STOL, S1, S2)])
C = Vector((STOL.location.x, STOL.location.y, 0)); LUK = math.radians(52); R0 = 0.40
for S, z in ((S1, 1), (S2, -1)):
    d = Vector((z * math.cos(LUK), math.sin(LUK), 0)); S.location = C + d * R0
    S.rotation_euler = (0, 0, math.atan2(-d.y, -d.x) + math.pi / 2)
AN._osvjezi()
L1, r1 = EA.lik(100, S1.location + Vector((0, 0.5, 0)), C); L2, r2 = EA.lik(104, S2.location + Vector((0, 0.5, 0)), C)
for L in (L1, L2): trup3.primijeni(L)
AN._osvjezi(); scn.frame_set(1)
for L, S in ((L1, S1), (L2, S2)): INFO("odmak", L.name, AN.A04b_odmakni_od_stola(L, S, STOL)); AN._ruke_uz_tijelo(L, naprijed=0.3)
VRH = AN._ploca_stola(STOL)[4]
def model(ime, sifra, objekt, sk, roditelj=None):
    m, nema = finalni._ucitaj(finalni.put_modela(sifra), (objekt,)); assert not nema, nema
    o = bpy.data.objects.new(ime, m[objekt]); scn.collection.objects.link(o); o.scale = (sk,) * 3; o["fin"] = objekt; o.parent = roditelj; return o
SK = MJ * 1.35; TAN = model("EP49_Tanjuric", "FP005", "FP005_Tanjuric", SK); SAL = model("EP49_Salica", "FP048", "FP048_Salica", SK)
AN.salica_pred(L2, SAL, "R", stol=STOL); SAL.location = (C.x - 0.075, C.y - 0.085, VRH + 0.0005 + 0.0098 * SK); TAN.location = (SAL.location.x, SAL.location.y, VRH + 0.0005)
AN._osvjezi(); poz = lambda o, dz=0.0: (lambda: o.matrix_world.translation + Vector((0, 0, dz))); oci = lambda L: (lambda: EA.oci(L))

# ---------------- radnja ----------------
def na_stolu(korijen, stol, ruka, **kw):
    """mobiteli leže cijeli na maloj ploči, svaki na svojoj strani (vrh od lika)"""
    z = 1 if korijen is L1 else -1; y = AN._naprijed_lika(korijen); x = y.cross(Vector((0, 0, 1)))
    R = Matrix((x, y, Vector((0, 0, 1)))).transposed().to_4x4()
    return korijen.matrix_world.inverted() @ Matrix.Translation((C.x + z * 0.135, C.y + (0.06 if z > 0 else 0.115), VRH + 0.002 * MJ)) @ R
AN._mjesto_na_stolu = na_stolu
scn.frame_set(1); M1 = AN.A06_drzi_mobitel(L1, kadar=1)
scn.frame_set(-30); M2 = AN.A06_drzi_mobitel(L2, kadar=-30); AN.A26_odlozi_mobitel(L2, STOL, -28, trajanje=t(-28, -6), ruka="L")      # prije filma: mobitel već leži na stolu
AN.A07_tipkaj(L1, 3, trajanje=t(3, 42), drzi="R", brzina=2.1, seed=1)
AN.A15_pije_kavu(L2, SAL, 2, trajanje=t(2, 82), ruka="R", nagib=30.0)
AN.A26_odlozi_mobitel(L1, STOL, 44, trajanje=t(44, 60), ruka="R")
AN.A178_odmjeri(L1, EA.oci(L2), 62, trajanje=t(62, 90), ruka="L", namig=True)
AN.A27_uzmi_mobitel(L2, 88, trajanje=t(88, 106), ruka="L")
AN.A11_razmisli(L2, 108, trajanje=t(108, 172), ruka="R")
AN.A07_tipkaj(L2, 176, trajanje=t(176, 200), drzi="L", brzina=0.6, seed=2)
EKR = AN.A09_pokazi_mobitel(L2, L1, 222, trajanje=t(222, 296))
AN.A10_gledaj_tudji(L1, M2.matrix_world.translation.copy(), 226, trajanje=t(226, 250), nagib=7.0, susjedi=(L2,))
AN.A221_razbudi_se(L1, 252, trajanje=t(252, 268))
for f, a, b in ((268, 2, 2), (282, 10, 8), (334, 10, 8), (350, 9, 6), (KRAJ, 9, 6)): AN._savij_trup(L1, f, a, b)     # nagib prije geste
n1 = AN._naprijed_lika(L1); sk1 = r1.matrix_world.to_scale().x
AN._sake_kod_glave(L1, 270, 1.0, lambda k: AN._sredina_glave(k) + n1 * 0.15 * AN._glava_r(k) * sk1 + Vector((0, 0, 0.1 * AN._glava_r(k) * sk1)), 1.05, natrag=4, kim=-5, do=340)
AN.A189_spori_treptaj(L2, 322)
for L, od, do, s in ((L1, 94, 224, 1), (L1, 356, KRAJ, 2), (L2, 202, 220, 3), (L2, 298, 320, 4), (L2, 354, KRAJ, 5)): EA.disi(L, od, do, seed=s)

# ---------------- kamera ----------------
T = [C + Vector((x, y, 0.30)) for x in (-0.2, 0.2) for y in (-0.2, 0.2)]
for f in list(range(1, KRAJ, 10)) + list(range(252, 270, 3)) + [KRAJ]:
    scn.frame_set(f)
    for o in list(L1.children_recursive) + list(L2.children_recursive) + [TAN, SAL]:
        if o.type == "MESH" and not o.hide_render:
            for v in list(o.data.vertices)[::9]: p = o.matrix_world @ v.co; p.z = max(p.z, 0.30); T.append(p)
KAM = OK.slozi("EP49_9x16", T, smjer=0.0, nagib=-10.0, lens=45, rub=0.97)
OK.upisi(KAM, zid_y=(C - KAM.location).to_2d().length + 2.8, boja=(0.010, 0.070, 0.115))
kam = lambda: KAM.matrix_world.translation.copy()

# ---------------- pogledi i lice ----------------
EA.pogledi(L1, [(poz(M1), 1, 42), (oci(L2), 94, 150), (kam, 158, 190), (oci(L2), 196, 224), (poz(M2), 226, 262), (poz(M2), 342, 362), (kam, 370, KRAJ)], udio=0.5)
EA.pogledi(L2, [(poz(M2), 88, 108), (poz(M2), 174, 206), (oci(L1), 212, 224), (oci(L1), 240, 312), (kam, 350, KRAJ)], udio=0.5)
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
izraz(L1, "razmislja", 1, 44); izraz(L1, "zadovoljan", 92, 154); izraz(L1, "veseo", 158, 222); izraz(L1, "iznenadjen", 236, 266); izraz(L1, "ljut", 270, KRAJ)
izraz(L2, "razmislja", 108, 170); izraz(L2, "veseo", 200, 318); izraz(L2, "zadovoljan", 354, KRAJ)
for L in (L1, L2): AN.zagladi_kost(L, "glava", 350 if L is L1 else 354, KRAJ, najvise=3.0)
# šake na sljepoočnicama prema stvarnoj, gotovoj pozi glave
for f in (279, 294, 314, 340):
    scn.frame_set(f); AN._osvjezi(); g = AN._glava_r(L1) * sk1; c = AN._sredina_glave(L1) + Vector((0, 0, 0.05 * g))
    for s, z in (("L", 1.0), ("R", -0.84)): AN._saka_svijet(L1, s, c + AN._lijevo_lika(L1) * z * g, f)
for L in (L1, L2): INFO("laktovi", L.name, alati.popravi_laktove(L, drzi=[SAL], pomak=0.0))

# ---------------- svjetlo: topli kafić ----------------
w = bpy.data.worlds.new("EP49_Svijet"); w.use_nodes = True; scn.world = w; nt = w.node_tree
BG = nt.nodes.get("Background") or nt.nodes.new("ShaderNodeBackground"); BG.name = "Background"
if not BG.outputs[0].links:
    iz = next((n for n in nt.nodes if n.type == "OUTPUT_WORLD"), None) or nt.nodes.new("ShaderNodeOutputWorld"); nt.links.new(BG.outputs[0], iz.inputs[0])
for f in (1, KRAJ): BG.inputs["Strength"].default_value = 0.5; BG.inputs["Strength"].keyframe_insert("default_value", frame=f)
for o in [o for o in scn.objects if o.type == "LIGHT"]: bpy.data.objects.remove(o, do_unlink=True)
def povrsina(ime, loc, cilj, vel, boja, e):
    ld = bpy.data.lights.new(ime, "AREA"); ld.size = vel; ld.color = boja; ld.energy = e
    o = bpy.data.objects.new(ime, ld); scn.collection.objects.link(o); o.location = Vector(loc)
    o.rotation_euler = (Vector(cilj) - o.location).to_track_quat("-Z", "Y").to_euler(); return o
G = C + Vector((0, 0.1, 0.8)); d = kam() - G; d.z = 0; d.normalize(); b = d.cross(Vector((0, 0, 1)))
povrsina("EP49_SvjetloSprijeda", G + d * 2.3 + b * 1.1 + Vector((0, 0, 1.2)), G, 1.7, (1.0, 0.95, 0.87), 42.0)
povrsina("EP49_SvjetloStraga", G - d * 1.4 - b * 1.1 + Vector((0, 0, 1.3)), G, 1.0, (1.0, 0.86, 0.64), 20.0)
EA.spremi("EP49_Kafic_Brzina", KAM)
