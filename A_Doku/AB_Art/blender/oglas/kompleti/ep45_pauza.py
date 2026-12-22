# EP45 Kratka pauza (22. 12. 2026., oglas; kontekst Video-Sprint/V-45-*.md).
# Ured, dva stola u dubinu. Srednji (100, Wie) sprijeda pogrbljen i pospan tromo tipka (A17). Uspravi se, provjeri gleda li ga tko,
# odgurne se na stolici (noge vise), izvadi mobitel (A08a) i namigne. Tri kratke vožnje (A07), tiho veselje (A12), spremi mobitel (A08b),
# vrati se stolicom točno na mjesto i tipka kao najmarljiviji (A17). Cura (104 -> 127, Weit) za stolom iza njega sve je vidjela:
# pogleda ga, digne obrve i sporo trepne u kameru (A189).
# 408 sličica (17 s, 24 fps), jedan miran kadar, gornja trećina prazna. Finalni: FL100, FL127, FP040, FP041, FP042, FP043, FP047.
#   bash krug2.sh EP45 SC_10_Office ep45_pauza.py v1 "20 56 74 92 102 126 170 214 250 272 290 330 350 400"
import bpy, sys, math
from mathutils import Vector, Matrix
sys.path.insert(0, r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/blender/oglas/kompleti/")
import ep_alati as EA, trup3, alati, oglas_kamera as OK
from ep_alati import AN, KT, lik3_lice
EA.OUT = r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/Video -2 krug/_rad/blender/"
scn, _ = EA.pocetak(17.0); scn.render.fps = 24; KRAJ = 408; scn.frame_start, scn.frame_end = 1, KRAJ
O = EA.O; MJ = KT.MJ; t = lambda a, b: (b - a) / 24.0; V = lambda x, y, z=0.0: Vector((x, y, z))
INFO = lambda *a: print("EP45", *a)

# ---------------- dva radna mjesta: stol + računalo + stolica (+ sitnice) ----------------
STOL1, RAC1, STO1 = O["I_UR_RadniStol"], O["I_UR_Racunalo"], O["I_UR_Stolica"]
STOL2, RAC2, STO2, SIT2 = O["I_UR_RadniStol.002"], O["I_UR_Racunalo.002"], O["I_UR_Stolica.002"], O["I_UR_SitniceStol.002"]
POD = O["I_UR_Pod"]
EA.sakrij(*[o.name for o in list(O) if o.name.startswith("I_") and o not in (STOL1, RAC1, STO1, STOL2, RAC2, STO2, SIT2)])
def mjesto(stol, rac, sto, sit, P, smjer):
    """radno mjesto oko točke P (sredina stola); smjer = kamo gleda onaj tko sjedi"""
    f = math.atan2(-smjer.x, smjer.y); R = Matrix.Rotation(f, 3, "Z")
    for o, d, k in ((stol, V(0, 0, 0), 0), (rac, V(0, 0.04, 0.52), 0), (sto, V(-0.13, -0.51, 0), math.pi), (sit, V(-0.42, 0.03, 0.52), 0)):
        if o: o.location = P + R @ d; o.rotation_euler = (0, 0, f + k)
D1, D2 = V(-math.sin(math.radians(56)), -math.cos(math.radians(56))), V(0.30, -0.954)
mjesto(STOL1, RAC1, STO1, None, V(0.02, -0.26), D1); mjesto(STOL2, RAC2, STO2, SIT2, V(-0.36, 1.12), D2); AN._osvjezi()
L1, r1 = EA.lik(100, STO1.location + V(0.6, 0.5), STOL1.location); L2, r2 = EA.lik(104, STO2.location + V(0, 0.6), STOL2.location)
for L in (L1, L2): trup3.primijeni(L)
AN.A17b_za_racunalo(L1, RAC1, STO1); AN.A17b_za_racunalo(L2, RAC2, STO2); AN._osvjezi(); scn.frame_set(1)
RUKE = ("IK_saka_L", "IK_saka_R", "glava"); TIPKE1 = AN._snimak(r1, RUKE)

# ---------------- vožnja na stolici: lik i stolica zajedno, natrag i malo prema kameri ----------------
K0, S0, C0 = L1.matrix_world.copy(), STO1.matrix_world.copy(), STO1.matrix_world.translation.copy()
ODMAK, OKRET = -D1 * 0.30 + V(0.14, -0.12), math.radians(20)
def vozi(k0, k1, a, b):
    """a, b = udio puta (0 = za stolom, 1 = odmaknut); ubrza i uspori"""
    for f in range(k0, k1 + 1):
        u = (f - k0) / (k1 - k0); u = a + (b - a) * u * u * (3 - 2 * u)
        M = Matrix.Translation(C0 + ODMAK * u) @ Matrix.Rotation(OKRET * u, 4, "Z") @ Matrix.Translation(-C0)
        for o, B in ((L1, K0), (STO1, S0)):
            o.matrix_world = M @ B; o.keyframe_insert("location", frame=f)
            o.keyframe_insert("rotation_quaternion" if o.rotation_mode == "QUATERNION" else "rotation_euler", frame=f)
    AN._osvjezi()

# ---------------- radnja ----------------
AN.A17_tipkaj_racunalo(L1, 1, trajanje=t(1, 56), brzina=0.45, seed=2); AN.A17_tipkaj_racunalo(L2, 1, trajanje=t(1, 292), brzina=0.8, seed=5)
vozi(1, 2, 0, 0); vozi(68, 84, 0, 1)
AN.A08a_vadi_mobitel(L1, 84, trajanje=t(84, 102), ruka="R")
for i, (a, b) in enumerate(((112, 140), (148, 184), (192, 232))): AN.A07_tipkaj(L1, a, trajanje=t(a, b), drzi="L", brzina=1.7, seed=i + 1)
AN.A12_veselje(L1, 238, trajanje=t(238, 262), ruka="R", intenzitet=0.45)
AN.A08b_spremi_mobitel(L1, 264, trajanje=t(264, 280), ruka="R")
vozi(280, 294, 1, 0)
scn.frame_set(300); AN._postavi(r1, TIPKE1, 300); L1["racunalo"] = RAC1.name
AN.A17_tipkaj_racunalo(L1, 300, trajanje=t(300, KRAJ), brzina=1.7, seed=9)
AN.A17_tipkaj_racunalo(L2, 366, trajanje=t(366, KRAJ), brzina=0.8, seed=6)
for f, a, b in ((1, 8, 9), (30, 10, 11), (56, 10, 11), (64, -2, -2), (84, 2, 2), (112, 7, 6), (232, 7, 6), (240, -2, -3), (264, 0, 0), (296, 1, 1), (KRAJ, 1, 1)): AN._savij_trup(L1, f, a, b)     # klonuo, pa živ
AN.A189_spori_treptaj(L2, 342)

# ---------------- kamera ----------------
T = []
for f in list(range(1, KRAJ, 10)) + [KRAJ]:
    scn.frame_set(f)
    for L in (L1, L2):
        for o in L.children_recursive:
            if o.type == "MESH" and not o.hide_render:
                for v in list(o.data.vertices)[::9]:
                    p = o.matrix_world @ v.co
                    if L is L1 or p.z > 0.6: T.append(p)
T += [STOL1.matrix_world @ V(0.0, 0.0, 0.52)]
KAM = OK.slozi("EP45_9x16", T, smjer=0.0, nagib=-9.0, lens=48, rub=0.97)
KAM.data.shift_y -= 0.07; AN._osvjezi()                                  # likovi malo više: noge iznad zone koju na mobitelu prekriva opis
OK.upisi(KAM, zid_y=(V(0, 1.9) - KAM.location).to_2d().length + 1.0, boja=(0.010, 0.070, 0.115))
kam = lambda: KAM.matrix_world.translation.copy()

# ---------------- pogledi i lice ----------------
mobil = next(o for o in L1.children_recursive if "obitel" in o.name or "elefon" in o.name); INFO("mobitel", mobil.name)
ekr1, ekr2 = (lambda: KT.kt(RAC1, "Ekran").translation.copy()), (lambda: KT.kt(RAC2, "Ekran").translation.copy())
nad = lambda: ekr1() + V(0.0, 0.0, 0.16)                              # malo iznad zaslona, da šešir ne sakrije lice
oci = lambda L: (lambda: EA.oci(L)); mob = lambda: mobil.matrix_world.translation.copy()
EA.pogledi(L1, [(nad, 1, 54), (kam, 62, 82), (kam, 101, 110), (mob, 114, 234), (kam, 240, 262), (nad, 296, KRAJ)], udio=0.5)
EA.pogledi(L2, [(ekr2, 1, 290), (oci(L1), 298, 332), (kam, 338, 364), (ekr2, 372, KRAJ)], udio=0.6)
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
    drzi_lice(int(L.name.split("_")[1]), od - 1, do + 1); rg = AN.rig_od(L)
    if ime == "pospan": lik3_lice.izraz(rg, "pospan", kadar=od); lik3_lice.izraz(rg, "pospan", kadar=do)
    else: EA.EM.emocija(L, ime, "jak", od=od, do=do, prijelaz=4, glava=False)
izraz(L1, "pospan", 1, 56); izraz(L1, "znatizeljan", 62, 84); izraz(L1, "veseo", 90, 100); izraz(L1, "veseo", 112, 234); izraz(L1, "odusevljen", 238, 264); izraz(L1, "zadovoljan", 296, KRAJ)
lik3_lice.namigni(r1, 101, strana="L", trajanje=11, osmijeh=1.0)
izraz(L2, "neutralan", 1, 290); izraz(L2, "znatizeljan", 298, 334); izraz(L2, "zadovoljan", 366, KRAJ)
for L, a, b in ((L1, 296, KRAJ), (L2, 292, KRAJ)): AN.zagladi_kost(L, "glava", a, b, najvise=4.0)
for L in (L1, L2): INFO("laktovi", L.name, alati.popravi_laktove(L, drzi=[], pomak=0.0))

# ---------------- svjetlo: jutarnji ured ----------------
w = bpy.data.worlds.new("EP45_Svijet"); w.use_nodes = True; scn.world = w; nt = w.node_tree
BG = nt.nodes.get("Background") or nt.nodes.new("ShaderNodeBackground"); BG.name = "Background"
if not BG.outputs[0].links:
    iz = next((n for n in nt.nodes if n.type == "OUTPUT_WORLD"), None) or nt.nodes.new("ShaderNodeOutputWorld"); nt.links.new(BG.outputs[0], iz.inputs[0])
for f in (1, KRAJ): BG.inputs["Strength"].default_value = 0.5; BG.inputs["Strength"].keyframe_insert("default_value", frame=f)
for o in [o for o in scn.objects if o.type == "LIGHT"]: bpy.data.objects.remove(o, do_unlink=True)
def povrsina(ime, loc, cilj, vel, boja, e):
    ld = bpy.data.lights.new(ime, "AREA"); ld.size = vel; ld.color = boja; ld.energy = e
    o = bpy.data.objects.new(ime, ld); scn.collection.objects.link(o); o.location = Vector(loc)
    o.rotation_euler = (Vector(cilj) - o.location).to_track_quat("-Z", "Y").to_euler(); return o
G = V(0.0, 0.4, 0.75)
povrsina("EP45_SvjetloSprijeda", G + V(-1.2, -2.4, 1.4), G, 1.8, (1.0, 0.97, 0.92), 52.0)
povrsina("EP45_SvjetloStraga", G + V(1.4, 1.6, 1.4), G, 1.0, (1.0, 0.90, 0.72), 22.0)
EA.spremi("EP45_Ured_Pauza", KAM)
