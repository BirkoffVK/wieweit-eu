# EP48 Pobjegao im bus (22. 12. 2026., oglas; kontekst Video-Sprint/V-48-*.md).
# Stajalište: Wie (100) čeka, izvadi mobitel i tipka, mali (903 -> 107, Little Q) se propinje da vidi ekran. Pogode super rijedak odgovor
# i slave (A14, A209), a iza njih autobus dođe, stane, nitko ne uđe i ode. Wie spremi mobitel, pogleda praznu cestu, trzne se (A206),
# uhvati se za glavu (A204) i ostaje ljut do kraja; Little Q slegne ramenima u kameru (A36).
# 408 sličica (17 s, 24 fps), jedan miran kadar, gornja trećina prazna. Finalni: FL100, FL107, FP047, FP014 (autobus), FP056, FP057.
#   bash krug2.sh EP48 SC_01_City_Bus_Stop ep48_bus.py v1 "4 28 60 92 118 146 166 190 206 236 252 280 330 400"
import bpy, sys, math
from mathutils import Vector, Matrix
sys.path.insert(0, r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/blender/oglas/kompleti/")
import ep_alati as EA, trup3, alati, finalni, oglas_kamera as OK
from ep_alati import AN, KT, lik3_lice
EA.OUT = r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/Video -2 krug/_rad/blender/"
scn, _ = EA.pocetak(17.0); scn.render.fps = 24; KRAJ = 408; scn.frame_start, scn.frame_end = 1, KRAJ
O = EA.O; MJ = KT.MJ; t = lambda a, b: (b - a) / 24.0; V = lambda x, y, z=0.0: Vector((x, y, z))
INFO = lambda *a: print("EP48", *a)

# ---------------- ulica: pločnik (vrh na z = 0), cesta iza likova, znak; autobus vozi prema desno (+x) ----------------
for o in [o for o in scn.objects if not o.name.startswith("L3_") and o.type != "CAMERA"]: bpy.data.objects.remove(o, do_unlink=True)
if "EK_Telefon" not in bpy.data.collections:
    with bpy.data.libraries.load(EA.D + "kitovi/EK_Kit.blend", link=True, relative=True) as (src, dst): dst.collections = ["EK_Telefon"]
def model(ime, sifra, objekt, sk, loc):
    m, nema = finalni._ucitaj(finalni.put_modela(sifra), (objekt,)); assert not nema, nema
    o = bpy.data.objects.new(ime, m[objekt]); scn.collection.objects.link(o); o.scale = (sk,) * 3; o.location = loc; o["fin"] = objekt; return o
RUB, ZC = 0.50, -0.12 * MJ                                                # rub pločnika prema cesti; visina dna ceste
model("EP48_Cesta", "FP056", "FP056_Cesta", MJ, V(0, RUB, ZC)); model("EP48_Znak", "FP057", "FP057_ZnakStajalista", 0.60, V(0.53, RUB - 0.16))
SB = 1.55; BUS = bpy.data.objects.new("EP48_Bus", None); scn.collection.objects.link(BUS); BUS.scale = (SB,) * 3; BUS.location = V(-9, RUB + 0.45 + 0.48 * SB, ZC + 0.012)
KOT = []
for n, l in (("AB_Karoserija", (0, 0, 0)), ("AB_Oprema", (0, 0, 0)), ("AB_Kotac_P_D", (1.3, -0.4, 0.17)), ("AB_Kotac_P_L", (1.3, 0.4, 0.17)), ("AB_Kotac_S_D", (-1.15, -0.4, 0.17)), ("AB_Kotac_S_L", (-1.15, 0.4, 0.17))):
    o = model("EP48_" + n, "FP014", n, 1.0, V(*l)); o.parent = BUS; o.rotation_mode = "XYZ"
    if "Kotac" in n: KOT.append(o)
def x_bus(f):
    """dođe (f 104-146), stoji na stajalištu, ode (f 178-226)"""
    if f < 146: u = max(0.0, (146 - f) / 42.0); return 0.15 - 6.0 * u * u
    return 0.15 if f < 178 else 0.15 + 6.6 * ((f - 178) / 48.0) ** 2
for f in range(1, KRAJ + 1):
    x = max(-9.0, x_bus(f)) if f < 240 else 12.0; BUS.location.x = x; BUS.keyframe_insert("location", index=0, frame=f)
    for k in KOT: k.rotation_euler.y = x / (0.17 * SB); k.keyframe_insert("rotation_euler", index=1, frame=f)

# ---------------- likovi ----------------
L1, r1 = EA.lik(100, V(-0.30, 0), (-0.12, -1, 0)); L2, r2 = EA.lik(903, V(0.42, -0.06), (0.24, -1, 0))
for L in (L1, L2): trup3.primijeni(L); AN._ruke_uz_tijelo(L); AN.kljuc(L, 1)
scn.frame_set(1); AN._osvjezi()

# ---------------- radnja ----------------
AN.A01_disi(L1, 1, t(1, 100), treptanje=False, seed=1); AN.A01_disi(L2, 1, t(1, 90), treptanje=False, seed=2)
AN.A03_ceka(L1, 2, trajanje=t(2, 36), ruka="L", ulica=(-4, 0.2, 0.8))
AN.A08a_vadi_mobitel(L1, 38, trajanje=t(38, 54)); AN.A07_tipkaj(L1, 56, trajanje=t(56, 84), drzi="L", brzina=1.6, seed=3)
AN.A187_propni_se(L2, 44, do=80)
AN.A14_pobjeda(L1, 88, trajanje=t(88, 128), ruka_mobitel="L", intenzitet=0.6)
AN.A209_poskakuje(L2, 90, puta=4, visina=0.16, skok=0.42, ruke="prazno")
AN.A09_pokazi_mobitel(L1, L2, 132, trajanje=t(132, 166))
AN.A12_veselje(L2, 136, trajanje=t(136, 164), ruka="L", intenzitet=0.7)
AN.A14_pobjeda(L1, 170, trajanje=t(170, 208), ruka_mobitel="L", intenzitet=0.6)
AN.A209_poskakuje(L2, 168, puta=4, visina=0.16, skok=0.42, ruke="prazno")
AN.A08b_spremi_mobitel(L1, 212, trajanje=t(212, 228))
AN.A206_trzne_se(L1, 246, trajanje=t(246, 260), uzmak=0.15)
AN.A204_ruke_na_glavu(L1, 264, trajanje=t(264, 340), do=330)
AN.A01_disi(L1, 344, t(344, KRAJ), treptanje=False, seed=4); AN.A01_disi(L2, 216, t(216, 314), treptanje=False, seed=5)
AN.A36_slegne_ramenima(L2, 320, trajanje=t(320, 352)); AN.A01_disi(L2, 354, t(354, KRAJ), treptanje=False, seed=6)

# ---------------- kamera ----------------
T = []
for f in list(range(1, KRAJ, 12)) + [KRAJ]:
    scn.frame_set(f)
    for L in (L1, L2):
        for o in L.children_recursive:
            if o.type == "MESH" and not o.hide_render: T += [o.matrix_world @ v_.co for v_ in list(o.data.vertices)[::9]]
KAM = OK.slozi("EP48_9x16", T, smjer=0.0, nagib=-5.0, lens=48, rub=0.97)
OK.upisi(KAM, zid_y=(V(0, RUB + 7.4 * MJ) - KAM.location).to_2d().length, boja=(0.010, 0.070, 0.115))
kam = lambda: KAM.matrix_world.translation.copy()
oci = lambda L: (lambda: EA.oci(L)); lijevo = lambda: V(-3, -0.6, 0.8); desno = lambda: V(3, -0.5, 0.8)
def mob(): m = AN._mob_obj(L1); return m.matrix_world.translation.copy()

# ---------------- pogledi i lice ----------------
EA.pogledi(L1, [(mob, 54, 84), (oci(L2), 92, 126), (oci(L2), 134, 164), (oci(L2), 172, 206), (desno, 230, 262), (desno, 268, 300), (kam, 310, KRAJ)], udio=0.55)
EA.pogledi(L2, [(kam, 1, 34), (mob, 42, 84), (oci(L1), 92, 128), (mob, 134, 164), (oci(L1), 172, 210), (desno, 234, 262), (oci(L1), 268, 312), (kam, 320, KRAJ)], udio=0.6)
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
izraz(L1, "zadovoljan", 54, 82); izraz(L1, "odusevljen", 86, 210); izraz(L1, "znatizeljan", 222, 242); izraz(L1, "iznenadjen", 246, 258); izraz(L1, "ljut", 262, KRAJ)
izraz(L2, "veseo", 1, 82); izraz(L2, "odusevljen", 86, 212); izraz(L2, "iznenadjen", 236, 304); izraz(L2, "zadovoljan", 314, KRAJ)
for L in (L1, L2): AN.zagladi_kost(L, "glava", 354, KRAJ, najvise=4.0); INFO("laktovi", L.name, alati.popravi_laktove(L, drzi=[], pomak=0.0))

# ---------------- svjetlo: danje ----------------
w = bpy.data.worlds.new("EP48_Svijet"); w.use_nodes = True; scn.world = w; nt = w.node_tree
BG = nt.nodes.get("Background") or nt.nodes.new("ShaderNodeBackground"); BG.name = "Background"
if not BG.outputs[0].links:
    iz = next((n for n in nt.nodes if n.type == "OUTPUT_WORLD"), None) or nt.nodes.new("ShaderNodeOutputWorld"); nt.links.new(BG.outputs[0], iz.inputs[0])
for f in (1, KRAJ): BG.inputs["Strength"].default_value = 0.5; BG.inputs["Strength"].keyframe_insert("default_value", frame=f)
def povrsina(ime, loc, cilj, vel, boja, e):
    ld = bpy.data.lights.new(ime, "AREA"); ld.size = vel; ld.color = boja; ld.energy = e
    o = bpy.data.objects.new(ime, ld); scn.collection.objects.link(o); o.location = Vector(loc)
    o.rotation_euler = (Vector(cilj) - o.location).to_track_quat("-Z", "Y").to_euler(); return o
G = V(0.05, 0.1, 0.7)
povrsina("EP48_SvjetloSprijeda", G + V(-1.4, -2.3, 1.5), G, 1.8, (1.0, 0.97, 0.92), 60.0)
povrsina("EP48_SvjetloUlica", V(-1.0, -0.6, 4.2), V(0, RUB + 1.0, 0.6), 3.0, (1.0, 0.96, 0.88), 130.0)
EA.spremi("EP48_Bus_Stajaliste", KAM)
