# EP41 Dijaspora: 1 pitanje, 2 jezika (22. 12. 2026., oglas; kontekst Video-Sprint/V-41-Dijaspora-dva-jezika.md).
# Srednji (100, Wie) i cura (104 -> 127, Weit) sjede u čekaonici, svatko sa svojim mobitelom. Wie odmjeri curu i namigne (A178),
# brzo tipka (A07) i pokaže joj svoj odgovor (A09); ona mirno pogleda (A10), sporo trepne (A189) i utipka svoj (A07).
# Njezin odgovor je raketa: slavi (A14), Wie se trzne (A221 s mobitelom), pogrbi i ostane ljut do kraja; oboje pogledaju u kameru.
# 408 sličica (17 s, 24 fps), jedan miran kadar, gornja trećina prazna za natpise. Finalni: FL100, FL127, FP009, FP047, FP049.
#   bash krug2.sh EP41 SC_08_Airport ep41_dijaspora.py v1 "14 40 74 104 134 156 180 240 300 400"
import bpy, sys, math
from mathutils import Vector, Matrix
sys.path.insert(0, r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/blender/oglas/kompleti/")
import ep_alati as EA, trup3, alati, oglas_kamera as OK
from ep_alati import AN, KT, lik3_lice
EA.OUT = r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/Video -2 krug/_rad/blender/"
scn, _ = EA.pocetak(17.0); scn.render.fps = 24; KRAJ = 408; scn.frame_start, scn.frame_end = 1, KRAJ
O = EA.O; MJ = KT.MJ; t = lambda a, b: (b - a) / 24.0
INFO = lambda *a: print("EP41", *a)
if "EK_Telefon" not in bpy.data.collections:
    with bpy.data.libraries.load(EA.D + "kitovi/EK_Kit.blend", link=True, relative=True) as (src, dst): dst.collections = ["EK_Telefon"]
    KT.dodaj_kontakte()

# ---------------- red sjedala, likovi (gledaju -y, prema kameri): Wie na 1., Weit na 3. mjestu ----------------
SJ = O["I_AE_Sjedala3"]; EA.sakrij(*[o.name for o in list(O) if o.name.startswith("I_AE_Sjedala3") and o != SJ])
S0 = SJ.matrix_world.translation.copy(); KUT = SJ.matrix_world.to_euler().z; INFO("sjedala", tuple(round(v, 2) for v in S0), "kut", round(KUT, 2))
W1, W3 = (KT.kt(SJ, "Sjedalo_%d" % m).translation.copy() for m in (1, 3))
if W1.x > W3.x: raise SystemExit("mjesta obrnuto")
napr = lambda P: P + Vector((0, -2, 0))
L1, r1 = EA.lik(100, Vector((W1.x, S0.y - 0.6, S0.z)), napr(W1)); trup3.primijeni(L1); AN._osvjezi()
L2, r2 = EA.lik(104, Vector((W3.x, S0.y - 0.6, S0.z)), napr(W3))
scn.frame_set(1)
AN.A04_sjedni(L1, SJ, 1, kadar=1, noge="na_rubu"); AN.A04_sjedni(L2, SJ, 3, kadar=1)

# ---------------- koferi na podu između njih (grimizni njegov, oker njezin) ----------------
def kofer(n, x, y, rot, boja):
    k = EA.kutija("EP41_Kofer_%d" % n, (0.34, 0.2, 0.62), (x, y, S0.z), boja, ishodiste=(0, -0.5, -0.5), rot=rot); k.scale = (0.72,) * 3
    r = EA.kutija("EP41_Rucka_%d" % n, (0.13, 0.03, 0.03), (0, 0.08, 0.62), (0.1, 0.1, 0.1)); r.parent = k
    k.color = tuple(boja) + (1.0,); return k
sred = (W1 + W3) / 2
K1 = kofer(1, sred.x - 0.135, S0.y - 0.42, 0.12, (0.38, 0.034, 0.042)); K2 = kofer(2, sred.x + 0.135, S0.y - 0.36, -0.10, (0.54, 0.30, 0.040))

# ---------------- radnja ----------------
scn.frame_set(1); M1 = AN.A06_drzi_mobitel(L1, kadar=1); M2 = AN.A06_drzi_mobitel(L2, kadar=1)
m1 = lambda: M1.matrix_world.translation.copy(); m2 = lambda: M2.matrix_world.translation.copy()
o1 = lambda: EA.oci(L1); o2 = lambda: EA.oci(L2)
EA.disi(L2, 1, 56, seed=3)
AN._postavi_stanje(L1, L="prazno")                                       # gesta lijevom (prema njoj); desna za to vrijeme drži mobitel
AN.A178_odmjeri(L1, o2(), 3, trajanje=t(3, 25), ruka="L", oko="R", namig=True)
AN._postavi_stanje(L1, L="mobitel")
AN.A07_tipkaj(L1, 27, trajanje=t(27, 50), drzi="R", brzina=1.7)
rez = AN.A09_pokazi_mobitel(L1, L2, 54, trajanje=t(54, 94), ruka="L", otvori=0.9); INFO("A09", rez)
scn.frame_set(72); ekr = AN.ekran_mobitela(L1)
AN.A10_gledaj_tudji(L2, ekr, 58, trajanje=t(58, 90), susjedi=(L1,))
EA.disi(L1, 95, 146, seed=1)
AN.A189_spori_treptaj(L2, 91)
AN.A07_tipkaj(L2, 122, trajanje=t(122, 143), drzi="L", brzina=1.0, seed=2)
AN.A14_pobjeda(L2, 146, trajanje=t(146, 208), intenzitet=0.55, ruka_mobitel="L")
AN.A221_razbudi_se(L1, 148, trajanje=t(148, 172), natrag=9.0, ruke=0.08)
for f, a, b in ((176, 0, 0), (198, 11, 12), (KRAJ, 11, 12)): AN._savij_trup(L1, f, a, b)     # uvrijeđen, pogrbljen do kraja
EA.disi(L1, 200, KRAJ, seed=4); EA.disi(L2, 209, KRAJ, seed=5)

# ---------------- kamera: sprijeda, malo s njezine strane (kad se Wie ljuti na nju, vidi mu se lice) ----------------
T = []
for f in list(range(1, KRAJ, 12)) + [KRAJ]:
    scn.frame_set(f)
    for o in list(L1.children_recursive) + list(L2.children_recursive) + ([K1, K2] if f == 1 else []):
        if o.type == "MESH" and not o.hide_render:
            for v in list(o.data.vertices)[::9]: p = o.matrix_world @ v.co; p.z = max(p.z, S0.z + 0.2); T.append(p)
KAM = OK.slozi("EP41_9x16", T, smjer=16.0, nagib=-5.0, lens=45, rub=0.97)
OK.upisi(KAM, zid_y=(sred - KAM.location).to_2d().length + 1.7, boja=(0.010, 0.070, 0.115), odjeca={   # prigušeni HR tonovi (Wie) i DE tonovi (Weit), V-41
    "L3_100_Majica": "#2B466E", "L3_100_Rukavi": "#2B466E", "L3_100_Hlace": "#E4DFD6", "L3_100_panama_Boja": "#A6343A",
    "L3_127_Majica": "#2E323A", "L3_127_Rukavi": "#2E323A", "L3_127_Hlace": "#C29638"})
kam = lambda: KAM.matrix_world.translation.copy()

# ---------------- pogledi i lice (svaki dio svoj izraz; ljutnja bez prekida do kraja) ----------------
EA.pogledi(L1, [(m1, 27, 50), (o2, 97, 146), (o2, 176, 288), (kam, 292, KRAJ)], udio=0.5)
EA.pogledi(L2, [(m2, 1, 30), (o1, 33, 56), (m2, 123, 143), (o1, 212, 288), (kam, 292, KRAJ)], udio=0.5)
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
izraz(L1, "veseo", 30, 143); izraz(L1, "iznenadjen", 147, 186); izraz(L1, "ljut", 191, KRAJ)
izraz(L2, "neutralan", 1, 88); izraz(L2, "razmislja", 119, 142)
izraz(L2, "odusevljen", 145, 212); izraz(L2, "veseo", 216, 290); izraz(L2, "zadovoljan", 294, KRAJ)
lik3_lice.mrdni_usima(r1, 330)
for L in (L1, L2): AN.zagladi_kost(L, "glava", 209, KRAJ, najvise=3.0)
for L in (L1, L2): INFO("laktovi", L.name, alati.popravi_laktove(L, pomak=0.15))

# ---------------- svjetlo: mirno, toplo sprijeda, rubno straga ----------------
w = bpy.data.worlds.new("EP41_Svijet"); w.use_nodes = True; scn.world = w; nt = w.node_tree
BG = nt.nodes.get("Background") or nt.nodes.new("ShaderNodeBackground"); BG.name = "Background"
if not BG.outputs[0].links:
    iz = next((n for n in nt.nodes if n.type == "OUTPUT_WORLD"), None) or nt.nodes.new("ShaderNodeOutputWorld"); nt.links.new(BG.outputs[0], iz.inputs[0])
for f in (1, KRAJ): BG.inputs["Strength"].default_value = 0.5; BG.inputs["Strength"].keyframe_insert("default_value", frame=f)
for o in [o for o in scn.objects if o.type == "LIGHT"]: bpy.data.objects.remove(o, do_unlink=True)
def povrsina(ime, loc, cilj, vel, boja, e):
    ld = bpy.data.lights.new(ime, "AREA"); ld.size = vel; ld.color = boja; ld.energy = e
    o = bpy.data.objects.new(ime, ld); scn.collection.objects.link(o); o.location = Vector(loc)
    o.rotation_euler = (Vector(cilj) - o.location).to_track_quat("-Z", "Y").to_euler(); return o
G = Vector((sred.x, S0.y - 0.2, S0.z + 0.75)); d = kam() - G; d.z = 0; d.normalize(); b = d.cross(Vector((0, 0, 1)))
povrsina("EP41_SvjetloSprijeda", G + d * 2.4 + b * 1.2 + Vector((0, 0, 1.3)), G, 1.8, (1.0, 0.96, 0.90), 46.0)
povrsina("EP41_SvjetloStraga", G - d * 1.3 - b * 1.2 + Vector((0, 0, 1.3)), G, 1.0, (1.0, 0.88, 0.68), 18.0)
EA.spremi("EP41_Aerodrom_Dijaspora", KAM)
