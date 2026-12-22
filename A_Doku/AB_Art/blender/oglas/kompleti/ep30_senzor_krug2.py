# EP30 KRUG 2 (22. 12., priča ista): finalni modeli FP040-FP046 i nova postava. Prije su oboje cijeli film bili leđima
# kameri, prekidač se nije vidio, a mrak je bio siv. Sada: kamera SPRIJEDA (stolovi jedan uz drugi, licem prema kameri),
# 100 iz razmaka među stolovima stane ispod lampe sa senzorom, 104 je desno uz komad zida s prekidačem; u mraku zasloni
# plavo osvjetljavaju lica. Zaslon je dio računala (FP042), lampa se gasi alfom boje objekta (FP044_Svjetli).
#   blender -b SC_10_Office.blend --python ep30_senzor_krug2.py -- spremi
# EP30 Senzor u mraku (fond priča 30, Gemini krug 2 EP29). Ured: 100 i 104 tipkaju. Svjetlo se naglo ugasi (senzor
# pokreta istekao), ostanu samo plavi zasloni. 100 namigne u kameru, ustane (A190, A05b), stane pod stropnu lampu sa
# senzorom, maše prema stropu (A18) pa poskakuje i mlatara rukama (A209) - ništa. Klone (A13). 104 sjedeći pritisne
# prekidač na zidu kraj sebe (A202) - svjetlo se upali; 100 se trgne (A206), 104 sporo trepne u kameru (A189).
# Stol 104 (RadniStol.002 s računalom, sitnicama i stolicom) pomaknut uz lijevi zid, da prekidač dohvati sjedeći.
#   blender -b SC_10_Office.blend --python ep30_senzor_u_mraku.py -- spremi
import bpy, sys, math
from mathutils import Vector, Matrix
sys.path.insert(0, r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/blender/oglas/kompleti/")
import ep_alati as EA
from ep_alati import AN, KT, lik3_lice, s
import finalni
EA.OUT = r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/Video -2 krug/_rad/blender/"
scn, KRAJ = EA.pocetak(20.0)                                              # pravi kraj se izračuna iz radnje
INFO = lambda *a: print("EP30", *a)
O = EA.O
OSTAJE = {"I_UR_Pod"} | {"I_UR_%s%s" % (a, b) for a in ("RadniStol", "Racunalo", "Stolica") for b in ("", ".002")} | {"I_UR_SitniceStol.002"}
for o in [o for o in scn.objects if o.name.startswith("I_") and o.name not in OSTAJE]: bpy.data.objects.remove(o, do_unlink=True)
for o in (O["I_UR_RadniStol.002"], O["I_UR_Racunalo.002"], O["I_UR_SitniceStol.002"], O["I_UR_Stolica.002"]): o.location.x -= 0.95
POMAK = Vector((0.38, -2.38, 0))                                         # stol 100 uz stol 104 (razmak 0,86 m, tu 100 izlazi)
for o in (O["I_UR_RadniStol"], O["I_UR_Racunalo"], O["I_UR_Stolica"]): o.location += POMAK
AN._osvjezi()

# ---------------- finalni dijelovi: lampa sa senzorom, prekidač, zid ----------------
MJ = KT.MJ
def fin(dio, ime, loc, rz=0.0):
    """dio finalnog modela (povezana mreža) kao objekt epizode; stvarna veličina x MJ"""
    m, nema = finalni._ucitaj(finalni.put_modela(dio.split("_")[0]), (dio,)); assert not nema, nema
    o = bpy.data.objects.new(ime, m[dio]); scn.collection.objects.link(o)
    o.scale = (MJ,) * 3; o.location = Vector(loc); o.rotation_euler.z = rz; o["fin"] = dio; return o
X_L, Y_L, Z_L = -1.70, -0.55, 2.0
for d_ in ("Sjenilo", "Kabel", "Svjetli", "Senzor", "Tocka"): fin("FP044_" + d_, "EP30_Lampa_" + d_, (X_L, Y_L, Z_L), math.pi)   # senzor prema kameri
SVJETLI = O["EP30_Lampa_Svjetli"]
ST2 = O["I_UR_Stolica.002"]; X_Z, YP, ZP = -3.43, ST2.location.y + 0.1, 1.0
fin("FP046_ZidUreda", "EP30_Zid", (X_Z, YP + 0.1, 0.0), math.pi / 2)
for d_, dx in (("Ploca", 0.0), ("Tipka", 0.016 * MJ), ("Tocka", 0.0)): fin("FP045_" + d_, "EP30_Prekidac_" + d_, (X_Z + 0.0085 + dx, YP, ZP), math.pi / 2)
TIPKA = O["EP30_Prekidac_Tipka"]; PREK = Vector((X_Z + 0.04, YP, ZP))

# ---------------- svjetla: ured, lampa, svjetlo sprijeda; u mraku samo slab plavi odsjaj i zasloni ----------------
w = bpy.data.worlds.new("EP30_Svijet"); w.use_nodes = True; scn.world = w
BG = w.node_tree.nodes.get("Background") or w.node_tree.nodes.new("ShaderNodeBackground"); BG.name = "Background"
if not BG.outputs[0].links:
    iz = next((n for n in w.node_tree.nodes if n.type == "OUTPUT_WORLD"), None) or w.node_tree.nodes.new("ShaderNodeOutputWorld")
    w.node_tree.links.new(BG.outputs[0], iz.inputs[0])
BG.inputs["Color"].default_value = (0.9, 0.9, 0.9, 1.0)
def povrsina(ime, loc, cilj, snaga, vel, boja):
    ld = bpy.data.lights.new(ime, "AREA"); ld.energy = snaga; ld.size = vel; ld.color = boja
    o = bpy.data.objects.new(ime, ld); scn.collection.objects.link(o); o.location = Vector(loc)
    o.rotation_euler = (Vector(cilj) - o.location).to_track_quat("-Z", "Y").to_euler(); return o
SVJ = [O["SC10_Svjetlo_-25"], O["SC10_Svjetlo_25"], O["Sunce_SC10_Kamere_Svjetlo"],
       povrsina("EP30_SvjetloLampe", (X_L, Y_L, Z_L - 0.03), (X_L, Y_L, 0), 45.0, 0.4, (1.0, 0.90, 0.72)),
       povrsina("EP30_SvjetloSprijeda", (0.8, 4.2, 3.2), (-1.9, -1.0, 0.8), 22.0, 2.0, (1.0, 0.98, 0.95))]
SVJ[0].data.energy = SVJ[1].data.energy = 14.0; SVJ[2].data.energy = 1.2           # ured slabije: lampa je glavno svjetlo
NOC = povrsina("EP30_SvjetloNoc", (-0.7, 1.7, 2.1), (X_L, Y_L, 0.75), 16.0, 1.0, (0.35, 0.5, 1.0))
def mrak(f, upaljeno, prije=None):
    EA.svjetlo_kljuc(SVJ, f, 1.0 if upaljeno else 0.0, prije=prije)
    for ob, put_, ind, da, ne in ((BG.inputs["Strength"], "default_value", -1, 0.55, 0.012), (NOC.data, "energy", -1, 0.0, 16.0), (SVJETLI, "color", 3, 1.0, 0.0)):
        for f_, uk in ((prije, not upaljeno), (f, upaljeno)):
            if f_ is None: continue
            if put_ == "color": ob.color[3] = da if uk else ne
            else: setattr(ob, put_, da if uk else ne)
            ob.keyframe_insert(put_, index=ind, frame=f_)

# ---------------- likovi ----------------
L100, r100 = EA.lik(100, EA.tlo(-0.85, -1.98), (-0.85, -0.9, 0))
AN.A17b_za_racunalo(L100, O["I_UR_Racunalo"], O["I_UR_Stolica"])
L104, r104 = EA.lik(104, EA.tlo(ST2.location.x, ST2.location.y - 0.4), (ST2.location.x, 1.0, 0))
AN.A17b_za_racunalo(L104, O["I_UR_Racunalo.002"], ST2)
AN._osvjezi()
for i, rn in enumerate(("I_UR_Racunalo", "I_UR_Racunalo.002")):          # sjaj zaslona na licu: iz zaslona prema liku, 20° gore
    ld = bpy.data.lights.new("EP30_ZasSvj_%d" % i, "AREA"); ld.energy = 2.2; ld.size = 0.4; ld.color = (0.5, 0.72, 1.0)
    sv = bpy.data.objects.new("EP30_ZasSvj_%d" % i, ld); scn.collection.objects.link(sv)
    sv.matrix_world = KT.kt(O[rn], "Ekran") @ Matrix.Translation((0, -0.03, 0)) @ Matrix.Rotation(math.radians(-110), 4, "X")
kam = lambda: O["CAM_EP30_9x16"].matrix_world.translation.copy() if "CAM_EP30_9x16" in O else Vector((0.0, 4.8, 1.8))
lampa = lambda: Vector((X_L, Y_L + 0.2 * MJ, Z_L))
K = {}
K_MRAK = s(2.2)
AN.A17_tipkaj_racunalo(L100, 1, trajanje=2.1, seed=100); AN.A17_tipkaj_racunalo(L104, 1, trajanje=5.5, seed=104)
mrak(1, True); mrak(K_MRAK, False, prije=K_MRAK - 1); K["mrak"] = K_MRAK
k = AN.A206_trzne_se(L100, K_MRAK + 2, trajanje=0.6, uzmak=0.0); AN.A206_trzne_se(L104, K_MRAK + 3, trajanje=0.6, uzmak=0.0)
k_n = k + s(0.5); lik3_lice.namigni(r100, k_n, strana="L", trajanje=14, osmijeh=1.0); K["namig"] = k_n
k = AN.A190_odmakni_se_od_stola(L100, O["I_UR_RadniStol"], k_n + 16, trajanje=0.6)
k = AN.A05b_ustaje(L100, k + 1, trajanje=0.8)
k = AN.korijen_pod_noge(L100, k + 1)                                     # 21. 12.: korijen sa sjedala pod stopala (bez skoka unatrag)
P = L100.matrix_world.translation.copy(); POD = EA.tlo(X_L, Y_L)
k = AN.A02_hoda(L100, [P, EA.tlo(-1.62, P.y + 0.02), POD], k + 1, brzina=1.9)   # između stolova pod lampu
k = AN.A20_okreni_se(L100, Vector((kam().x, kam().y, 0)), k + 1, trajanje=0.4)
k = AN.A18_mase(L100, k + 2, trajanje=1.3, broj=4, mah=1.3); K["mase"] = k
k = AN.A209_poskakuje(L100, k + 3, puta=4, visina=0.22, skok=0.42, ruke="gore", mlatara=True); K["skace"] = k
k = AN.A13_razocaranje(L100, k + 3, trajanje=1.6); K["klone"] = k
EA.disi(L100, k, KRAJ, seed=101)
# 104 pritisne prekidač sjedeći
EA.disi(L104, s(6.0), K["klone"] - s(0.3), seed=105)
kd, k4 = AN.A202_gurne_rukom(L104, PREK, K["klone"] - s(0.2), trajanje=0.9, ruka="L", dubina=0.02, drzi=0.12); K["prekidac"] = kd
mrak(kd, True, prije=kd - 1)
TIPKA.rotation_euler.x = math.radians(-9); TIPKA.keyframe_insert("rotation_euler", index=0, frame=1); TIPKA.keyframe_insert("rotation_euler", index=0, frame=kd - 2)
TIPKA.rotation_euler.x = math.radians(9); TIPKA.keyframe_insert("rotation_euler", index=0, frame=kd)
AN.A206_trzne_se(L100, kd + 3, trajanje=0.6, uzmak=0.1); K["trzaj100"] = kd + 3
EA.disi(L104, k4, KRAJ, seed=106)
k_t = kd + s(1.4); AN.A189_spori_treptaj(L104, k_t); K["treptaj"] = k_t
KRAJ = k_t + s(1.9); scn.frame_end = KRAJ

# ---------------- kamera sprijeda (prije pogleda, da likovi gledaju baš u nju) ----------------
KAM = EA.kamera("EP30", [L100, L104, O["EP30_Lampa_Sjenilo"], O["EP30_Prekidac_Ploca"]], KRAJ, smjer=162.0, nagib=-0.14)

# ---------------- pogledi i emocije ----------------
EA.pogledi(L100, [(lambda: KT.kt(O["I_UR_Racunalo"], "Ekran").translation, 1, K_MRAK), (lampa, K_MRAK + 2, K["namig"] - 2), (kam, K["namig"], K["namig"] + 14),
                  (lampa, K["namig"] + 16, K["klone"] - 10), (lambda: EA.oci(L104), K["trzaj100"], K["treptaj"] + 4), (kam, K["treptaj"] + 6, KRAJ)])
EA.pogledi(L104, [(lambda: KT.kt(O["I_UR_Racunalo.002"], "Ekran").translation, 1, K_MRAK), (lampa, K_MRAK + 3, K_MRAK + 20), (lambda: EA.oci(L100), K_MRAK + 21, K["prekidac"] - 14),
                  (lambda: PREK, K["prekidac"] - 13, K["prekidac"] + 2), (lambda: EA.oci(L100), K["prekidac"] + 3, K["treptaj"] - 2), (kam, K["treptaj"], KRAJ)], udio=0.6)
EA.emocije(L100, [("fokus", 1), ("iznenadjen", K_MRAK), ("veseo", K["namig"] - 2), ("fokus", K["namig"] + 16), ("ljut", K["skace"] - s(1.0)),
                  ("razocaran", K["klone"] - 10), ("iznenadjen", K["trzaj100"]), ("rezigniran", K["treptaj"] + 6)], KRAJ)
EA.emocije(L104, [("fokus", 1), ("iznenadjen", K_MRAK + 1), ("znatizeljan", K_MRAK + 20), ("veseo", K["skace"] - s(1.0)), ("zadovoljan", K["prekidac"])], KRAJ)
EA.zagladi([L100, L104], KRAJ, glavni=L100)
INFO("kadrovi", K, "KRAJ", KRAJ, "s", round(KRAJ / AN._fps(), 1))

EA.spremi("EP30_Ured_Senzor", KAM)
