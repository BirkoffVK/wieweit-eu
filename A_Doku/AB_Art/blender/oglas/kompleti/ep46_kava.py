# EP46 Mozak prije i poslije prve kave (22. 12. 2026., oglas; kontekst Video-Sprint/V-46-Prije-i-poslije-kave.md).
# Srednji (100) sam za kuhinjskim stolom: pogrbljen i pospan tromo tapne (A07), klone (A13), odloži mobitel (A26); popije
# kavu (A15), "električno" se ispravi (A221), uzme mobitel (A27), brzo tipka (A07), slavi (A14) i zadovoljno gleda u kameru.
# 408 sličica (17 s, 24 fps), jedan miran kadar, gornja trećina prazna za natpise (2D sloj je poseban).
# Finalni: FL100, FP028, FP029, FP005, FP047, FP048.
#   bash krug2.sh EP46 SC_09_Kitchen ep46_kava.py v1 "20 70 100 150 200 250 290 400"
import bpy, sys, math
from mathutils import Vector, Matrix
sys.path.insert(0, r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/blender/oglas/kompleti/")
import ep_alati as EA, trup3, alati, oglas_kamera as OK
from ep_alati import AN, KT, lik3_lice
EA.OUT = r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/Video -2 krug/_rad/blender/"
scn, _ = EA.pocetak(17.0); scn.render.fps = 24; KRAJ = 408; scn.frame_start, scn.frame_end = 1, KRAJ
O = EA.O; MJ = KT.MJ; t = lambda a, b: (b - a) / 24.0                    # trajanje od sličice a do b
INFO = lambda *a: print("EP46", *a)
if "EK_Telefon" not in bpy.data.collections:
    with bpy.data.libraries.load(EA.D + "kitovi/EK_Kit.blend", link=True, relative=True) as (src, dst): dst.collections = ["EK_Telefon"]
    KT.dodaj_kontakte()

# ---------------- stol, stolica, lik (gleda -y, prema kameri) ----------------
ST = O["I_KH_Stolica.001"]; KS = O["I_KH_" + "Stol"]                    # kitov stol ima trkač i tulipane (kriva visina ploče): odmah finalni
import finalni
m_, nema = finalni._ucitaj(finalni.put_modela("FP029"), ("FP029_KuhinjskiStol",)); assert not nema, nema
PL = bpy.data.objects.new("EP46_StolPloca", m_["FP029_KuhinjskiStol"]); PL.scale = (MJ,) * 3; PL["fin"] = "FP029_KuhinjskiStol"
SK = bpy.data.collections.new("EP46_StolKolekcija"); SK.objects.link(PL)                 # _ploca_stola traži instancu kolekcije
STOL = bpy.data.objects.new("EP46_Stol", None); STOL.instance_type = "COLLECTION"; STOL.instance_collection = SK
scn.collection.objects.link(STOL); STOL.location = KS.location.copy(); STOL.rotation_euler = KS.rotation_euler
EA.sakrij(KS.name)
EA.sakrij("I_KH_" + "Stolica", *["I_KH_Stolica.00%d" % n for n in (2, 3)])
ST.location.x = STOL.location.x; AN._osvjezi()
L, rig = EA.lik(100, ST.location + Vector((0, 0.6, 0)), STOL.location); trup3.primijeni(L); AN._osvjezi()
INFO("stolica odmaknuta", AN.A04b_odmakni_od_stola(L, ST, STOL)); AN._ruke_uz_tijelo(L, naprijed=0.3)
AN._savij_trup(L, 1, 17, 13); AN._savij_trup(L, 84, 17, 13); AN._savij_trup(L, 104, 8, 9)      # klonuo; za gutljaj malo uspravniji
VRH = AN._ploca_stola(STOL)[4]

# ---------------- šalica i tanjurić na lijevoj strani lika (kamera gleda s njegove desne) ----------------
SAL = EA.valjak("EP46_Salica", 0.049, 0.06, (0, 0, VRH), (0.7, 0.1, 0.1)); SAL.scale = (MJ,) * 3        # -> FP048
scn.frame_set(104); AN.salica_pred(L, SAL, "L", stol=STOL, strana=0.55, daljina=0.66); sk = SAL.scale.x
x0, x1, y0, y1, _ = AN._ploca_stola(STOL)                                # 22. 12. (Kresimir): šalica s tanjurićem cijela na stolu, dalje od ruba
SAL.location.y = min(SAL.location.y, y1 - 0.0765 * sk - 0.11); SAL.location.x = min(SAL.location.x, x1 - 0.0765 * sk - 0.05)
TAN = EA.valjak("EP46_Tanjuric", 0.0765, 0.013, SAL.location, (0.9, 0.9, 0.9)); TAN.scale = (sk,) * 3   # -> FP005
TAN.location.z = VRH + 0.0005; SAL.location.z = VRH + 0.0005 + 0.0098 * sk
INFO("salica", tuple(round(v, 3) for v in SAL.location), "vrh stola", round(VRH, 3))

# ---------------- radnja ----------------
scn.frame_set(1); MOB = AN.A06_drzi_mobitel(L, kadar=1)
EA.disi(L, 1, 50)
AN.A07_tipkaj(L, 8, trajanje=t(8, 50), drzi="L", brzina=0.45)            # tromo
AN.A13_razocaranje(L, 54, trajanje=t(54, 82))
AN.A26_odlozi_mobitel(L, STOL, 84, trajanje=t(84, 106), ruka="R")
# prazne šake leže na stolu (22. 12.): desna uz mobitel, lijeva uz tanjurić; sljedeći pokreti kreću od te poze i vraćaju se u nju
def na_stol(ruka, tocka, *kadrovi):
    P = L.matrix_world.inverted() @ Vector((*tocka, VRH + L["m_saka"] * L.matrix_world.to_scale().x + 0.004))
    for f in kadrovi: scn.frame_set(f); AN._saka_na(rig, ruka, P, f)
scn.frame_set(106); xm = min((MOB.matrix_world.translation.x), L.location.x - 0.1)
na_stol("L", (min(x1 - 0.05, SAL.location.x + 0.0765 * sk + 0.055), y1 - 0.09), 92, 106)
na_stol("R", (xm - 0.115, MOB.matrix_world.translation.y + 0.02), 106)
AN.A15_pije_kavu(L, SAL, 108, trajanje=t(108, 192), ruka="L")
AN.A221_razbudi_se(L, 192, trajanje=t(192, 214))
AN.A27_uzmi_mobitel(L, 214, trajanje=t(214, 232), ruka="R")
AN.A07_tipkaj(L, 232, trajanje=t(232, 262), drzi="L", brzina=1.6, seed=3)
AN.A14_pobjeda(L, 264, trajanje=t(264, 326), intenzitet=0.68)
EA.disi(L, 327, KRAJ, seed=2)

# ---------------- kamera: 3/4 s njegove desne, blizu; donje dvije trećine kadra ----------------
T = []
for f in list(range(1, KRAJ, 12)) + [KRAJ]:
    scn.frame_set(f)
    for o in list(L.children_recursive) + [SAL, TAN]:
        if o.type == "MESH" and not o.hide_render:
            for v in list(o.data.vertices)[::9]: p = o.matrix_world @ v.co; p.z = max(p.z, VRH - 0.10); T.append(p)
KAM = OK.slozi("EP46_9x16", T, smjer=-26.0, nagib=-5.0, lens=45)
OK.upisi(KAM, zid_y=(L.location - KAM.location).length + 1.6, boja=(0.010, 0.070, 0.115))          # tamniji petrolej
kam = lambda: KAM.matrix_world.translation.copy()
mob = lambda: MOB.matrix_world.translation.copy()

# ---------------- pogledi i lice (svaki dio svoj izraz, bez povratka u osnovno usred dijela) ----------------
EA.pogledi(L, [(mob, 1, 50), (mob, 233, 262), (kam, 330, KRAJ)], udio=0.6)
def drzi_lice(broj, od, do):
    """briše ključeve lica (usta, kapci, obrve) između od i do - izraz s ključa 'od' drži se do 'do'"""
    def krivulje(idb):
        ad = getattr(idb, "animation_data", None)
        if not ad or not ad.action: return []
        try: return list(ad.action.fcurves)
        except Exception: return [fc for l in ad.action.layers for st in l.strips for cb in st.channelbags for fc in cb.fcurves]
    for o in bpy.data.objects:
        if not o.name.startswith("L3_%d" % broj): continue
        sk_ = o.data.shape_keys if o.type == "MESH" and o.data.shape_keys else None
        for fc in (krivulje(sk_) if sk_ else []) + [fc for fc in krivulje(o) if any(b in fc.data_path for b in ('"kapak_', '"obrva_', '"usta"'))]:
            for k in [k for k in fc.keyframe_points if od < k.co.x < do][::-1]: fc.keyframe_points.remove(k)
            fc.update()
def izraz(ime, od, do):
    """lice 'ime' od kadra od (za 4 sličice) do kadra do; tuđi ključevi lica u tom dijelu van"""
    drzi_lice(100, od - 1, do + 1)
    if ime == "pospan": lik3_lice.izraz(rig, "pospan", kadar=od); lik3_lice.izraz(rig, "pospan", kadar=do)
    else: EA.EM.emocija(L, ime, "jak", od=od, do=do, prijelaz=4, glava=False)
izraz("pospan", 1, 54); izraz("razocaran", 57, 98); izraz("pospan", 102, 112)
izraz("iznenadjen", 191, 202); izraz("veseo", 205, 260); izraz("odusevljen", 263, 326); izraz("zadovoljan", 330, KRAJ)
# glava se u klonulom dijelu malo digne naspram trupa, da šešir ne sakrije lice (leđa ostaju pogrbljena)
def digni_glavu(od, do, kut):
    ad = rig.animation_data; fcs = [fc for l in ad.action.layers for st in l.strips for cb in st.channelbags for fc in cb.fcurves]
    for fc in fcs:
        if fc.data_path == 'pose.bones["glava"].rotation_euler' and fc.array_index == 0:
            for k in fc.keyframe_points:
                if od <= k.co.x <= do: k.co.y -= math.radians(kut); k.handle_left.y -= math.radians(kut); k.handle_right.y -= math.radians(kut)
            fc.update()
digni_glavu(1, 100, 26)
for f in (300, 372): lik3_lice.mrdni_usima(rig, f)
AN.zagladi_kost(L, "glava", 327, KRAJ, najvise=3.0)

INFO("laktovi", alati.popravi_laktove(L, drzi=[SAL]))                        # zadnji korak s likom

# ---------------- svjetlo: prije kave prigušeno, poslije kave svijetlo i toplo ----------------
w = bpy.data.worlds.new("EP46_Svijet"); w.use_nodes = True; scn.world = w; nt = w.node_tree
BG = nt.nodes.get("Background") or nt.nodes.new("ShaderNodeBackground"); BG.name = "Background"
if not BG.outputs[0].links:
    iz = next((n for n in nt.nodes if n.type == "OUTPUT_WORLD"), None) or nt.nodes.new("ShaderNodeOutputWorld"); nt.links.new(BG.outputs[0], iz.inputs[0])
for o in [o for o in scn.objects if o.type == "LIGHT"]: bpy.data.objects.remove(o, do_unlink=True)
def povrsina(ime, loc, cilj, vel, boja):
    ld = bpy.data.lights.new(ime, "AREA"); ld.size = vel; ld.color = boja
    o = bpy.data.objects.new(ime, ld); scn.collection.objects.link(o); o.location = Vector(loc)
    o.rotation_euler = (Vector(cilj) - o.location).to_track_quat("-Z", "Y").to_euler(); return o
G = L.location + Vector((0, 0, 0.95)); d = (kam() - G); d.z = 0; d.normalize(); b = d.cross(Vector((0, 0, 1)))
PRED = povrsina("EP46_SvjetloSprijeda", G + d * 2.0 + b * 1.1 + Vector((0, 0, 1.0)), G, 1.6, (1.0, 0.96, 0.90))
RUB = povrsina("EP46_SvjetloStraga", G - d * 1.2 - b * 1.0 + Vector((0, 0, 1.2)), G, 0.9, (1.0, 0.88, 0.68))
for ob, put, prije, poslije in ((BG.inputs["Strength"], "default_value", 0.40, 0.55), (PRED.data, "energy", 19.0, 30.0), (RUB.data, "energy", 5.0, 16.0)):
    for f, v in ((1, prije), (190, prije), (200, poslije)): setattr(ob, put, v); ob.keyframe_insert(put, frame=f)
EA.spremi("EP46_Kuhinja_Kava", KAM)
