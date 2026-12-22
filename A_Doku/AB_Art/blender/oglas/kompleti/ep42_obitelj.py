# EP42 Obiteljska piramida: mali pobjeđuje sve (22. 12. 2026., oglas; kontekst Video-Sprint/V-42-Obiteljska-piramida.md).
# Srednji (100, Wie) i cura (104 -> 127, Weit) sjede na kauču, gost (106) stoji iza naslona, mali (903 -> 107, Little Q) sjedi
# naprijed na stoliću s tabletom. Svi tipkaju (A07). Odrasli redom dobiju svoj rezultat i odlože mobitele (A222, gost A08b).
# Mali odloži tablet u krilo (A222) i slavi raketu (A14); odrasli: ruke na glavu (A204), na usta (A203), na oči (A205).
# 408 sličica (17 s, 24 fps), jedan miran kadar, gornja trećina prazna. Finalni: FL100, FL106, FL107, FL127, FP011, FP021, FP023, FP047.
#   bash krug2.sh EP42 SC_05_Living_Room ep42_obitelj.py v1 "10 60 110 140 172 200 230 280 330 400"
import bpy, sys, math
from mathutils import Vector, Matrix
sys.path.insert(0, r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/blender/oglas/kompleti/")
import ep_alati as EA, trup3, alati, oglas_kamera as OK
from ep_alati import AN, KT, lik3_lice
EA.OUT = r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/Video -2 krug/_rad/blender/"
EA.ULOGA[106] = 106
scn, _ = EA.pocetak(17.0); scn.render.fps = 24; KRAJ = 408; scn.frame_start, scn.frame_end = 1, KRAJ
O = EA.O; MJ = KT.MJ; t = lambda a, b: (b - a) / 24.0
INFO = lambda *a: print("EP42", *a)

# ---------------- kauč licem prema kameri (-y), stolić ispred njega ----------------
KAUC, STOLIC = O["I_DB_Kauc"], O["I_DB_Stolic"]
EA.sakrij(*[o.name for o in list(O) if o.name.startswith("I_") and o not in (KAUC, STOLIC)])
KAUC.location = (0, 0, 0); KAUC.rotation_euler = (0, 0, 0); STOLIC.location = (0, -0.80, 0); STOLIC.rotation_euler = (0, 0, 0); AN._osvjezi()
VRH, RUB = 0.36, -0.80 - 0.205                                          # ploča stolića (svijet) i njezin prednji rub
k = bpy.data.collections.new("EP42_MjestoMali"); e = bpy.data.objects.new("EP42_MjestoMali_KT", None); e["kt"] = "Sjedalo_1"; e["rub"] = 0.26
e.location = (0, 0, VRH); k.objects.link(e)
MJESTO = bpy.data.objects.new("EP42_SjedaloMali", None); MJESTO.instance_type = "COLLECTION"; MJESTO.instance_collection = k
scn.collection.objects.link(MJESTO); MJESTO.location = (0, RUB + 0.26, 0); AN._osvjezi()

napr = lambda P: P + Vector((0, -2, 0))
W1, W3 = (KT.kt(KAUC, "Sjedalo_%d" % m).translation.copy() for m in (1, 3))
if W1.x > W3.x: raise SystemExit("mjesta obrnuto")
def novi(uloga, P):
    L, r = EA.lik(uloga, P, napr(P))
    if uloga in (100, 106): trup3.primijeni(L); AN._osvjezi()
    return L, r
L1, r1 = novi(100, Vector((W1.x, -0.6, 0))); L2, r2 = novi(104, Vector((W3.x, -0.6, 0)))
G, rg = novi(106, Vector((0.0, 0.60, 0))); Q, rq = novi(903, Vector((0, -1.4, 0)))
scn.frame_set(1)
AN.A04_sjedni(L1, KAUC, 1, kadar=1, noge="na_rubu"); AN.A04_sjedni(L2, KAUC, 3, kadar=1, noge="na_rubu"); AN.A04_sjedni(Q, MJESTO, 1, kadar=1, noge="na_rubu")

# ---------------- radnja ----------------
scn.frame_set(1)
M1, M2, MG = (AN.A06_drzi_mobitel(L, kadar=1) for L in (L1, L2, G)); MQ = AN.A06_drzi_mobitel(Q, kadar=1, uredjaj="EK_Tablet_Lezi")
poz = lambda o: (lambda: o.matrix_world.translation.copy())
oci = lambda L: (lambda: EA.oci(L))
AN.A07_tipkaj(L1, 4, trajanje=t(4, 62), drzi="R", brzina=1.5, seed=1)
AN.A07_tipkaj(L2, 10, trajanje=t(10, 86), drzi="L", brzina=1.0, seed=2)
AN.A07_tipkaj(G, 6, trajanje=t(6, 110), drzi="R", brzina=1.2, seed=3)
AN.A07_tipkaj(Q, 12, trajanje=t(12, 146), drzi="R", brzina=0.8, seed=4)
AN.A222_odlozi_u_krilo(L1, 78, trajanje=t(78, 94)); AN.A222_odlozi_u_krilo(L2, 102, trajanje=t(102, 118))
AN.A08b_spremi_mobitel(G, 126, trajanje=t(126, 146)); AN.A222_odlozi_u_krilo(Q, 150, trajanje=t(150, 165))
AN.A14_pobjeda(Q, 166, trajanje=t(166, 236), intenzitet=0.5)
# nagib trupa PRIJE gesti: šake se računaju prema položaju glave u toj slici
for f, a, b in ((1, -3, -3), (170, -3, -3), (182, -8, -6), (200, 2, 3), (326, 2, 3), (346, 11, 11), (KRAJ, 11, 11)): AN._savij_trup(L1, f, a, b)
for f, a, b in ((1, 4, 4), (188, 4, 4), (200, 9, 9), (288, 9, 9), (304, 2, 2), (KRAJ, 2, 2)): AN._savij_trup(G, f, a, b)      # nagnut preko naslona
n1 = AN._naprijed_lika(L1); sk1 = r1.matrix_world.to_scale().x         # A204 uz šešir: šake na sljepoočnice, ispod oboda
AN._sake_kod_glave(L1, 178, 1.0, lambda k: AN._oci_svijet(k) - n1 * 0.25 * AN._glava_r(k) * sk1 + Vector((0, 0, 0.1 * AN._glava_r(k) * sk1)), 1.05, natrag=4, kim=-5, do=322)
AN.A203_ruke_na_usta(L2, 186, do=306); AN.A205_pokrije_oci(G, 194, do=288)
for L, od, do, s in ((L1, 95, 176, 1), (L1, 336, KRAJ, 2), (L2, 119, 184, 3), (L2, 320, KRAJ, 4), (G, 147, 192, 5), (G, 302, KRAJ, 6), (Q, 238, KRAJ, 7)):
    EA.disi(L, od, do, seed=s)

# ---------------- kamera: sprijeda i malo odozgo (piramida u dubinu) ----------------
T = []
T += [Vector((x, y, 0.0)) for x in (-0.36, 0.36) for y in (-1.0, -0.62)]                  # noge stolića
for f in list(range(1, KRAJ, 12)) + [KRAJ]:
    scn.frame_set(f)
    for L in (L1, L2, G, Q):
        for o in L.children_recursive:
            if o.type == "MESH" and not o.hide_render:
                for v in list(o.data.vertices)[::9]: p = o.matrix_world @ v.co; p.z = max(p.z, 0.1); T.append(p)
KAM = OK.slozi("EP42_9x16", T, smjer=7.0, nagib=-9.0, lens=45, rub=0.97)
OK.upisi(KAM, zid_y=(Vector((0, 0, 0)) - KAM.location).to_2d().length + 2.0, boja=(0.010, 0.070, 0.115), odjeca={
    "L3_106_Majica": "#7C4A5C", "L3_106_Rukavi": "#7C4A5C", "L3_107_Majica": "#EDB02C", "L3_107_Rukavi": "#EDB02C"})   # mali žut (pobjednik), gost ljubičast
kam = lambda: KAM.matrix_world.translation.copy()

# ---------------- pogledi i lice ----------------
EA.pogledi(L1, [(poz(M1), 1, 60), (kam, 66, 92), (oci(L2), 100, 140), (oci(Q), 150, 178), (oci(Q), 326, KRAJ)], udio=0.5)
EA.pogledi(L2, [(poz(M2), 1, 86), (oci(L1), 92, 118), (oci(G), 124, 144), (oci(Q), 152, 186), (oci(Q), 312, KRAJ)], udio=0.5)
EA.pogledi(G, [(poz(MG), 1, 110), (oci(L2), 116, 144), (oci(Q), 152, 194), (oci(Q), 294, KRAJ)], udio=0.5)
EA.pogledi(Q, [(poz(MQ), 1, 148), (kam, 238, KRAJ)], udio=0.5)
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
izraz(L1, "zadovoljan", 1, 60); izraz(L1, "veseo", 65, 160); izraz(L1, "iznenadjen", 168, 212); izraz(L1, "ljut", 218, KRAJ)
izraz(L2, "neutralan", 1, 84); izraz(L2, "zadovoljan", 90, 160); izraz(L2, "iznenadjen", 170, KRAJ)
izraz(G, "zadovoljan", 1, 108); izraz(G, "veseo", 114, 160); izraz(G, "iznenadjen", 172, KRAJ)
izraz(Q, "razmislja", 1, 146); izraz(Q, "odusevljen", 160, 238); izraz(Q, "veseo", 243, KRAJ)
for f in (170, 256, 330): lik3_lice.mrdni_usima(rq, f)
for L in (L1, L2, G, Q): AN.zagladi_kost(L, "glava", 238, KRAJ, najvise=3.0)
for L in (L1, L2, G, Q): INFO("laktovi", L.name, alati.popravi_laktove(L, pomak=0.0))

# ---------------- svjetlo ----------------
w = bpy.data.worlds.new("EP42_Svijet"); w.use_nodes = True; scn.world = w; nt = w.node_tree
BG = nt.nodes.get("Background") or nt.nodes.new("ShaderNodeBackground"); BG.name = "Background"
if not BG.outputs[0].links:
    iz = next((n for n in nt.nodes if n.type == "OUTPUT_WORLD"), None) or nt.nodes.new("ShaderNodeOutputWorld"); nt.links.new(BG.outputs[0], iz.inputs[0])
for f in (1, KRAJ): BG.inputs["Strength"].default_value = 0.5; BG.inputs["Strength"].keyframe_insert("default_value", frame=f)
for o in [o for o in scn.objects if o.type == "LIGHT"]: bpy.data.objects.remove(o, do_unlink=True)
def povrsina(ime, loc, cilj, vel, boja, e):
    ld = bpy.data.lights.new(ime, "AREA"); ld.size = vel; ld.color = boja; ld.energy = e
    o = bpy.data.objects.new(ime, ld); scn.collection.objects.link(o); o.location = Vector(loc)
    o.rotation_euler = (Vector(cilj) - o.location).to_track_quat("-Z", "Y").to_euler(); return o
C = Vector((0, -0.3, 0.8)); d = kam() - C; d.z = 0; d.normalize(); b = d.cross(Vector((0, 0, 1)))
povrsina("EP42_SvjetloSprijeda", C + d * 2.8 + b * 1.3 + Vector((0, 0, 1.4)), C, 1.9, (1.0, 0.96, 0.90), 58.0)
povrsina("EP42_SvjetloStraga", C - d * 1.7 - b * 1.2 + Vector((0, 0, 1.5)), C, 1.0, (1.0, 0.88, 0.68), 24.0)
EA.spremi("EP42_Dnevni_Obitelj", KAM)
