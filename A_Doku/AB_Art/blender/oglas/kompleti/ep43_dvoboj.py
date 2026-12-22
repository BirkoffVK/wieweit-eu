# EP43 Dvoboj za zadnji muffin (22. 12. 2026., oglas; kontekst Video-Sprint/V-43-Dvoboj-za-muffin.md).
# Srednji (100, Wie) i cura (104 -> 127, Weit) sjede za stolićem u kafiću, između njih zadnji muffin. Oboje tipkaju (A07).
# Wie je prvi gotov: odloži mobitel (A26), odmjeri muffin i namigne (A178), posegne i drži ruku uz njega (A179).
# Weit mirno dovrši, odloži mobitel (A26), pogleda ga i sporo trepne (A189), pa mu muffin odvuče ispred ruke (A213).
# Wie se trzne (A221), uhvati se za glavu i ostane ljut do kraja; Weit zadovoljno gleda u kameru.
# 408 sličica (17 s, 24 fps), jedan miran kadar, gornja trećina prazna. Finalni: FL100, FL127, FP004, FP005, FP017, FP018, FP047.
#   bash krug2.sh EP43 SC_06_Cafe_Interior ep43_dvoboj.py v1 "10 74 112 160 178 230 246 262 320 400"
import bpy, sys, math
from mathutils import Vector, Matrix
sys.path.insert(0, r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/blender/oglas/kompleti/")
import ep_alati as EA, trup3, alati, finalni, oglas_kamera as OK
from ep_alati import AN, KT, lik3_lice
EA.OUT = r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/Video -2 krug/_rad/blender/"
scn, _ = EA.pocetak(17.0); scn.render.fps = 24; KRAJ = 408; scn.frame_start, scn.frame_end = 1, KRAJ
O = EA.O; MJ = KT.MJ; t = lambda a, b: (b - a) / 24.0
INFO = lambda *a: print("EP43", *a)

# ---------------- stolić i dvije stolice iza njega, u luku: oba lica u 3/4 prema kameri (-y) ----------------
STOL, S1, S2 = O["I_KU_Stol.004"], O["I_KU_Stolica.006"], O["I_KU_Stolica.007"]
EA.sakrij(*[o.name for o in list(O) if o.name.startswith("I_") and o not in (STOL, S1, S2)])
C = Vector((STOL.location.x, STOL.location.y, 0)); LUK = math.radians(52); R0 = 0.40
for S, z in ((S1, -1), (S2, 1)):
    d = Vector((z * math.cos(LUK), math.sin(LUK), 0)); S.location = C + d * R0
    S.rotation_euler = (0, 0, math.atan2(-d.y, -d.x) + math.pi / 2)
AN._osvjezi()
L1, r1 = EA.lik(100, S1.location + Vector((0, 0.5, 0)), C); trup3.primijeni(L1)
L2, r2 = EA.lik(104, S2.location + Vector((0, 0.5, 0)), C); AN._osvjezi(); scn.frame_set(1)
for L, S in ((L1, S1), (L2, S2)): INFO("odmak", L.name, AN.A04b_odmakni_od_stola(L, S, STOL)); AN._ruke_uz_tijelo(L, naprijed=0.3)
VRH = AN._ploca_stola(STOL)[4]

# ---------------- tanjurić s muffinom (finalni modeli, isto ishodište), malo bliže kameri ----------------
def model(ime, sifra, objekt, sk, roditelj=None):
    m, nema = finalni._ucitaj(finalni.put_modela(sifra), (objekt,)); assert not nema, nema
    o = bpy.data.objects.new(ime, m[objekt]); scn.collection.objects.link(o); o.scale = (sk,) * 3; o["fin"] = objekt; o.parent = roditelj; return o
TAN = model("EP43_Tanjuric", "FP005", "FP005_Tanjuric", MJ * 1.35); TAN.location = (C.x - 0.03, C.y - 0.09, VRH + 0.0005)
for d_ in ("Kosarica", "Kapica"): model("EP43_Muffin_" + d_, "FP004", "FP004_" + d_, 1.35, TAN)
AN._osvjezi(); poz = lambda o, dz=0.0: (lambda: o.matrix_world.translation + Vector((0, 0, dz)))
muf = poz(TAN, 0.06); oci = lambda L: (lambda: EA.oci(L))

# ---------------- radnja: Wie dira muffin desnom, Weit lijevom rukom (obje na strani kamere) ----------------
def na_stolu(korijen, stol, ruka, **kw):
    """mobiteli leže cijeli na maloj ploči, iza muffina, svaki na svojoj strani (vrh od lika)"""
    z = -1 if korijen is L1 else 1; y = AN._naprijed_lika(korijen); x = y.cross(Vector((0, 0, 1)))
    R = Matrix((x, y, Vector((0, 0, 1)))).transposed().to_4x4()
    return korijen.matrix_world.inverted() @ Matrix.Translation((C.x + z * 0.135, C.y + 0.115, VRH + 0.002 * MJ)) @ R
AN._mjesto_na_stolu = na_stolu
scn.frame_set(1); M1 = AN.A06_drzi_mobitel(L1, kadar=1); M2 = AN.A06_drzi_mobitel(L2, kadar=1)
AN.A07_tipkaj(L1, 3, trajanje=t(3, 40), drzi="L", brzina=1.7, seed=1)
AN.A07_tipkaj(L2, 6, trajanje=t(6, 126), drzi="R", brzina=0.9, seed=2)
AN.A26_odlozi_mobitel(L1, STOL, 42, trajanje=t(42, 58), ruka="L")
AN.A178_odmjeri(L1, muf(), 60, trajanje=t(60, 86), ruka="R", namig=True)
kraj, fali = AN.A179_posegni(L1, muf(), 90, trajanje=t(90, 128), ruka="R", ploca=VRH); INFO("posegni", kraj, "nedostaje cm", round(fali, 1))
AN.A26_odlozi_mobitel(L2, STOL, 128, trajanje=t(128, 146), ruka="R")
AN.A189_spori_treptaj(L2, 168)
CILJ = C + Vector((0.145, -0.10, 0)); CILJ.z = TAN.location.z
f1, f2, f3 = AN.A213_premjesti_rukom(L2, TAN, CILJ, 212, trajanje=t(212, 262), ruka="L", hvat=0.035, podigni=0.02, bok=(0.095, 0.0, 0)); INFO("premjesti", f1, f2, f3)
AN.A221_razbudi_se(L1, 236, trajanje=t(236, 254))
for f, a, b in ((254, 2, 2), (268, 10, 8), (322, 10, 8), (340, 13, 12), (KRAJ, 13, 12)): AN._savij_trup(L1, f, a, b)     # nagib prije geste
n1 = AN._naprijed_lika(L1); sk1 = r1.matrix_world.to_scale().x
AN._sake_kod_glave(L1, 256, 1.0, lambda k: AN._sredina_glave(k) + n1 * 0.15 * AN._glava_r(k) * sk1 + Vector((0, 0, 0.1 * AN._glava_r(k) * sk1)), 1.05, natrag=4, kim=-5, do=330)
for L, od, do, s in ((L1, 130, 234, 1), (L1, 346, KRAJ, 2), (L2, 200, 210, 3), (L2, 266, KRAJ, 4)): EA.disi(L, od, do, seed=s)

# ---------------- kamera ----------------
T = [C + Vector((x, y, 0.30)) for x in (-0.2, 0.2) for y in (-0.2, 0.2)]
for f in list(range(1, KRAJ, 10)) + [KRAJ]:
    scn.frame_set(f)
    for o in list(L1.children_recursive) + list(L2.children_recursive) + [TAN]:
        if o.type == "MESH" and not o.hide_render:
            for v in list(o.data.vertices)[::9]: p = o.matrix_world @ v.co; p.z = max(p.z, 0.30); T.append(p)
KAM = OK.slozi("EP43_9x16", T, smjer=0.0, nagib=-10.0, lens=45, rub=0.97)
OK.upisi(KAM, zid_y=(C - KAM.location).to_2d().length + 2.8, boja=(0.010, 0.070, 0.115), odjeca={"FP004_Tijesto": "#4A2817", "FP004_Kosarica": "#EDB02C"})   # tamni čokoladni muffin u žutoj košarici
kam = lambda: KAM.matrix_world.translation.copy()

# ---------------- pogledi i lice ----------------
EA.pogledi(L1, [(poz(M1), 1, 40), (muf, 130, 150), (oci(L2), 158, 208), (muf, 214, 234), (muf, 338, 362), (kam, 370, KRAJ)], udio=0.5)
EA.pogledi(L2, [(poz(M2), 1, 126), (oci(L1), 149, 166), (oci(L1), 200, 210), (kam, 272, KRAJ)], udio=0.5)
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
izraz(L1, "zadovoljan", 1, 58); izraz(L1, "veseo", 90, 208); izraz(L1, "iznenadjen", 226, 250); izraz(L1, "ljut", 256, KRAJ)
izraz(L2, "neutralan", 1, 164); izraz(L2, "veseo", 204, 268); izraz(L2, "zadovoljan", 274, KRAJ)
for L in (L1, L2): AN.zagladi_kost(L, "glava", 336 if L is L1 else 268, KRAJ, najvise=3.0)
# šake na sljepoočnicama prema stvarnoj, gotovoj pozi glave (držanje 265-330)
for f in (265, 280, 300, 330):
    scn.frame_set(f); AN._osvjezi(); g = AN._glava_r(L1) * sk1; c = AN._sredina_glave(L1) + Vector((0, 0, 0.05 * g))
    for s, z in (("L", 0.84), ("R", -1.0)): AN._saka_svijet(L1, s, c + AN._lijevo_lika(L1) * z * g, f)     # lijeva (dalja od kamere) bliže, da se ne odvoji od glave
for L in (L1, L2): INFO("laktovi", L.name, alati.popravi_laktove(L, drzi=[TAN], pomak=0.0))

# ---------------- svjetlo: topli kafić ----------------
w = bpy.data.worlds.new("EP43_Svijet"); w.use_nodes = True; scn.world = w; nt = w.node_tree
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
povrsina("EP43_SvjetloSprijeda", G + d * 2.3 + b * 1.1 + Vector((0, 0, 1.2)), G, 1.7, (1.0, 0.95, 0.87), 42.0)
povrsina("EP43_SvjetloStraga", G - d * 1.4 - b * 1.1 + Vector((0, 0, 1.3)), G, 1.0, (1.0, 0.86, 0.64), 20.0)
EA.spremi("EP43_Kafic_Dvoboj", KAM)
