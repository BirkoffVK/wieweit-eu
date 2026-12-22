# EP47 Kočenje u busu (22. 12. 2026., oglas; kontekst Video-Sprint/V-47-*.md).
# Srednji (100, Wie) stoji u busu, pusti stup i objema rukama tipka riječ (A07). Bus naglo zakoči: ulica iza prozora stane, Wie se zanjiše,
# maše po zraku i u zadnji čas uhvati stup, šešir se nakrivi (A223). Mali (903 -> 107, Little Q) na sjedalu iza njega od šoka stavi ruke
# na usta (A203). Riječ je ipak točna: Wie slavi s mobitelom u ruci, jednom rukom namjesti šešir (A224) i zadovoljno gleda u kameru.
# 408 sličica (17 s, 24 fps), jedan miran kadar, gornja trećina prazna. Finalni: FL100, FL107, FP047, FP052, FP053, FP054, FP055.
#   bash krug2.sh EP47 SC_02_Bus_Interior ep47_kocenje.py v1 "4 40 66 72 78 84 92 104 140 190 236 250 330 400"
import bpy, sys, math
from mathutils import Vector, Matrix
sys.path.insert(0, r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/blender/oglas/kompleti/")
import ep_alati as EA, trup3, alati, finalni, oglas_kamera as OK
from ep_alati import AN, KT, lik3_lice
EA.OUT = r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/Video -2 krug/_rad/blender/"
scn, _ = EA.pocetak(17.0); scn.render.fps = 24; KRAJ = 408; scn.frame_start, scn.frame_end = 1, KRAJ
O = EA.O; MJ = KT.MJ; t = lambda a, b: (b - a) / 24.0; V = lambda x, y, z=0.0: Vector((x, y, z))
INFO = lambda *a: print("EP47", *a)

# ---------------- bus: stijenka s prozorima straga, sjedalo uz nju, stup sprijeda; vozi prema desno (+x) ----------------
STUP, SJED = O["I_BU_Stup.002"], O["I_BU_Sjedalo2_BezStupa.003"]
for o in [o for o in scn.objects if o not in (STUP, SJED) and not o.name.startswith("L3_") and o.type != "CAMERA"]: bpy.data.objects.remove(o, do_unlink=True)
if "EK_Telefon" not in bpy.data.collections:
    with bpy.data.libraries.load(EA.D + "kitovi/EK_Kit.blend", link=True, relative=True) as (src, dst): dst.collections = ["EK_Telefon"]
ZID = 0.62
def model(ime, sifra, objekt, sk, loc):
    m, nema = finalni._ucitaj(finalni.put_modela(sifra), (objekt,)); assert not nema, nema
    o = bpy.data.objects.new(ime, m[objekt]); scn.collection.objects.link(o); o.scale = (sk,) * 3; o.location = loc; o["fin"] = objekt; return o
model("EP47_Bus", "FP054", "FP054_KomadBusa", MJ, V(0.1, ZID)); model("EP47_Nebo", "FP055", "FP055_Nebo", 0.2, V(0, ZID + 2.6, 0.6))
STUP.location = V(-0.30, -0.22); STUP.rotation_euler = (0, 0, 0)
SJED.location = V(0.50, ZID - 0.31 * MJ - 0.02); SJED.rotation_euler = (0, 0, -math.pi / 2); AN._osvjezi()
# ulica klizi ulijevo, zakoči na f 62-80, stoji, pa od f 172 opet kreće
NIZ = 36 * 0.2; put, v = [0.0], 0.0
for f in range(1, KRAJ + 1):
    v = 2.3 if f < 62 else max(0.0, 2.3 * (1 - (f - 62) / 16.0)) if f < 172 else min(2.0, 2.0 * (f - 172) / 50.0); put.append(put[-1] + v / 24.0)
for i in range(-1, int(put[-1] / NIZ) + 2):
    U = model("EP47_Ulica_%d" % (i + 1), "FP055", "FP055_Ulica", 0.2, V(0, ZID + 1.0, 0.004))
    for f in range(1, KRAJ + 1): U.location.x = i * NIZ - put[f]; U.keyframe_insert("location", index=0, frame=f)

# ---------------- likovi ----------------
L1, r1 = EA.lik(100, V(0, 0), (0, -1, 0)); L2, r2 = EA.lik(903, V(0.5, 0), (0.5, -1, 0)); trup3.primijeni(L1)
AN.A16_drzi_stup(L1, STUP, "R", smjer=0.16); HVAT = r1.pose.bones["IK_saka_R"].head.copy(); AN._ruke_uz_tijelo(L1, ruke=("L",)); AN._postavi_stanje(L1, R="prazno")
AN.kljuc(L1, 1); MOB = AN.A06_drzi_mobitel(L1, kadar=1)
AN.A04_sjedni(L2, SJED, 1); AN._ruke_uz_tijelo(L2, naprijed=0.25); AN.kljuc(L2, 1); scn.frame_set(1)
KAPA = O["L3_100_panama"]

# ---------------- radnja ----------------
sr = r1.pose.bones["IK_saka_R"].head.copy()
AN._saka_na(r1, "R", HVAT, 1); AN._saka_na(r1, "R", HVAT, 12); AN._saka_na(r1, "R", sr, 24); scn.frame_set(24)          # hrabro pusti stup
AN.A01_disi(L1, 1, t(1, 60), njihanje=0.9, treptanje=False, seed=1); AN.A01_disi(L2, 1, t(1, 62), njihanje=0.8, treptanje=False, seed=2)
AN.A07_tipkaj(L1, 26, trajanje=t(26, 61), drzi="L", brzina=1.7, seed=3)
K1 = AN.A223_zanjise_se_i_uhvati_stup(L1, STUP, HVAT, 62, trajanje=t(62, 110), smjer=(1, 0), ruka="R", kapa=KAPA, nakrivi=11.0); INFO("uhvatio", K1)
AN.A188_trzaj(L2, 62, jacina=1.3); AN.A203_ruke_na_usta(L2, 70, do=150)
gore = V(0.04, -0.06, 0.20); st = ((0.2, gore), (0.36, gore * 0.45), (0.52, gore), (0.68, gore * 0.5), (0.82, gore * 0.9))
AN.A01_disi(L1, K1 + 1, t(K1 + 1, KRAJ), njihanje=0.5, treptanje=False, seed=4)
AN._mahni_s_mobitelom(L1, 174, t(174, 214), "L", st, ((0.2, -7, 0), (0.6, -6, 0))).zavrsi()
AN.A12_veselje(L2, 184, trajanje=t(184, 214), ruka="L", intenzitet=0.6)
AN.A224_popravi_kapu_jednom(L1, 226, KAPA, trajanje=t(226, 264), ruka="L")
AN.A01_disi(L2, 216, t(216, KRAJ), njihanje=0.6, treptanje=False, seed=6)

# ---------------- kamera ----------------
T = []
for f in list(range(1, KRAJ, 10)) + [KRAJ]:
    scn.frame_set(f)
    for L in (L1, L2):
        for o in L.children_recursive:
            if o.type == "MESH" and not o.hide_render: T += [o.matrix_world @ v_.co for v_ in list(o.data.vertices)[::9]]
KAM = OK.slozi("EP47_9x16", T, smjer=0.0, nagib=-4.0, lens=48, rub=0.97)
OK.upisi(KAM, zid_y=(V(0, ZID + 3.4) - KAM.location).to_2d().length, boja=(0.010, 0.070, 0.115))
kam = lambda: KAM.matrix_world.translation.copy(); mob = lambda: MOB.matrix_world.translation.copy()
oci = lambda L: (lambda: EA.oci(L)); stup = lambda: r1.matrix_world @ HVAT

# ---------------- pogledi i lice ----------------
EA.pogledi(L1, [(mob, 1, 60), (stup, 84, 104), (kam, 112, 138), (mob, 146, 172), (kam, 178, 222), (kam, 268, KRAJ)], udio=0.5)
EA.pogledi(L2, [(oci(L1), 1, 60), (oci(L1), 72, 180), (oci(L1), 216, 330), (kam, 340, KRAJ)], udio=0.6)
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
izraz(L1, "razmislja", 1, 60); izraz(L1, "iznenadjen", 64, 134); izraz(L1, "znatizeljan", 146, 170); izraz(L1, "odusevljen", 175, 218); izraz(L1, "zadovoljan", 226, KRAJ)
izraz(L2, "znatizeljan", 1, 60); izraz(L2, "iznenadjen", 64, 168); izraz(L2, "odusevljen", 176, 300); izraz(L2, "veseo", 306, KRAJ)
for L in (L1, L2): AN.zagladi_kost(L, "glava", 268, KRAJ, najvise=4.0); INFO("laktovi", L.name, alati.popravi_laktove(L, drzi=[], pomak=0.0))

# ---------------- svjetlo: danje, kroz prozor i sprijeda ----------------
w = bpy.data.worlds.new("EP47_Svijet"); w.use_nodes = True; scn.world = w; nt = w.node_tree
BG = nt.nodes.get("Background") or nt.nodes.new("ShaderNodeBackground"); BG.name = "Background"
if not BG.outputs[0].links:
    iz = next((n for n in nt.nodes if n.type == "OUTPUT_WORLD"), None) or nt.nodes.new("ShaderNodeOutputWorld"); nt.links.new(BG.outputs[0], iz.inputs[0])
for f in (1, KRAJ): BG.inputs["Strength"].default_value = 0.5; BG.inputs["Strength"].keyframe_insert("default_value", frame=f)
def povrsina(ime, loc, cilj, vel, boja, e):
    ld = bpy.data.lights.new(ime, "AREA"); ld.size = vel; ld.color = boja; ld.energy = e
    o = bpy.data.objects.new(ime, ld); scn.collection.objects.link(o); o.location = Vector(loc)
    o.rotation_euler = (Vector(cilj) - o.location).to_track_quat("-Z", "Y").to_euler(); return o
G = V(0.1, 0.2, 0.7)
povrsina("EP47_SvjetloSprijeda", G + V(-1.3, -2.2, 1.3), G, 1.8, (1.0, 0.97, 0.92), 50.0)
povrsina("EP47_SvjetloUlica", V(0, ZID + 0.35, 2.6), V(0, ZID + 1.2, 0.4), 2.5, (1.0, 0.96, 0.88), 40.0)
EA.spremi("EP47_Bus_Kocenje", KAM)
