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
scn, KRAJ = EA.pocetak(16.5)
INFO = lambda *a: print("EP30", *a)
O = EA.O
DX = -0.95
for o in (O["I_UR_RadniStol.002"], O["I_UR_Racunalo.002"], O["I_UR_SitniceStol.002"], O["I_UR_Stolica.002"]):
    o.location.x += DX
AN._osvjezi()

# ---------------- svjetla ureda, zasloni, stropna lampa sa senzorom, prekidač ----------------
SVJ = [O["SC10_Svjetlo_-25"], O["SC10_Svjetlo_25"], O["Sunce_SC10_Kamere_Svjetlo"]]
BG = scn.world.node_tree.nodes.get("Background") if scn.world and scn.world.use_nodes else None
def mrak(f, upaljeno, prije=None):
    EA.svjetlo_kljuc(SVJ, f, 1.0 if upaljeno else 0.02, prije=prije)
    if BG:
        if "s0" not in scn.world: scn.world["s0"] = BG.inputs["Strength"].default_value
        if prije is not None: BG.inputs["Strength"].keyframe_insert("default_value", frame=prije)
        BG.inputs["Strength"].default_value = scn.world["s0"] * (1.0 if upaljeno else 0.03)
        BG.inputs["Strength"].keyframe_insert("default_value", frame=f)
    LM.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 4.0 if upaljeno else 0.0
    LM.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].keyframe_insert("default_value", frame=f)
    if prije is not None:
        LM.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 0.0 if upaljeno else 4.0
        LM.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].keyframe_insert("default_value", frame=prije)
for i, rn in enumerate(("I_UR_Racunalo", "I_UR_Racunalo.002")):
    R = O[rn]; E = KT.kt(R, "Ekran")
    z = EA.kutija("EP30_Zaslon_%d" % i, (0.5, 0.006, 0.3), (0, 0, 0), EA.mat("EP30_Zaslon", (0.45, 0.7, 1.0), 0.3, emisija=3.0), ishodiste=(0, 0, 0))
    z.matrix_world = E @ Matrix.Translation((0, -0.012, 0))
    ld = bpy.data.lights.new("EP30_ZasSvj_%d" % i, "AREA"); ld.energy = 18.0; ld.size = 0.45; ld.color = (0.55, 0.75, 1.0)
    sv = bpy.data.objects.new("EP30_ZasSvj_%d" % i, ld); scn.collection.objects.link(sv)
    sv.matrix_world = E @ Matrix.Translation((0, -0.12, 0)) @ Matrix.Rotation(math.radians(90), 4, "X")
X_L, Y_L = -0.7, -0.35
LM = EA.mat("EP30_Lampa_Svjetli", (1.0, 0.97, 0.88), 0.3, emisija=4.0)
EA.valjak("EP30_Kabel", 0.006, 0.9, (X_L, Y_L, 2.55), (0.1, 0.1, 0.1))
EA.valjak("EP30_Sjenilo", 0.26, 0.12, (X_L, Y_L, 2.43), (0.92, 0.92, 0.9), r2=0.1)
EA.valjak("EP30_Lampa", 0.2, 0.015, (X_L, Y_L, 2.415), LM)
EA.kugla("EP30_Senzor", 0.035, (X_L + 0.15, Y_L, 2.405), (0.95, 0.95, 0.95), skala=(1, 1, 0.6))
TOCKA = EA.mat("EP30_Senzor_Tocka", (1.0, 0.05, 0.05), 0.3, emisija=2.0)
EA.kugla("EP30_Senzor_Tocka", 0.008, (X_L + 0.15, Y_L, 2.385), TOCKA)
ZID = O["I_UR_ZidLijevo"]                                                 # zid s prekidačem (ostaje u _clean)
ST2 = O["I_UR_Stolica.002"]; YP = ST2.location.y + 0.1; ZP = 1.0
EA.kutija("EP30_Prekidac", (0.012, 0.08, 0.12), (-3.43 + 0.006 + 0.001, YP, ZP), (0.95, 0.95, 0.93), ishodiste=(0, 0, 0))
EA.kutija("EP30_Prekidac_Tipka", (0.01, 0.045, 0.07), (-3.43 + 0.012 + 0.006, YP, ZP), (0.9, 0.9, 0.88), ishodiste=(0, 0, 0))
EA.kugla("EP30_Prekidac_Tocka", 0.006, (-3.43 + 0.024, YP, ZP + 0.022), TOCKA)
PREK = Vector((-3.43 + 0.03, YP, ZP))

# ---------------- likovi ----------------
L100, r100 = EA.lik(100, EA.tlo(-1.23, 0.4), (-1.23, 1.5, 0))
AN.A17b_za_racunalo(L100, O["I_UR_Racunalo"], O["I_UR_Stolica"])
L104, r104 = EA.lik(104, EA.tlo(ST2.location.x, ST2.location.y - 0.4), (ST2.location.x, 1.0, 0))
AN.A17b_za_racunalo(L104, O["I_UR_Racunalo.002"], ST2)
kam = lambda: O["CAM_EP30_9x16"].matrix_world.translation.copy() if "CAM_EP30_9x16" in O else Vector((0.6, -4.2, 1.6))
lampa = lambda: Vector((X_L + 0.15, Y_L, 2.4))
K = {}
K_MRAK = s(2.2)
AN.A17_tipkaj_racunalo(L100, 1, trajanje=2.1, seed=100); AN.A17_tipkaj_racunalo(L104, 1, trajanje=5.5, seed=104)
mrak(1, True); mrak(K_MRAK, False, prije=K_MRAK - 1); K["mrak"] = K_MRAK
k = AN.A206_trzne_se(L100, K_MRAK + 2, trajanje=0.6, uzmak=0.0); AN.A206_trzne_se(L104, K_MRAK + 3, trajanje=0.6, uzmak=0.0)
k_n = k + s(0.5); lik3_lice.namigni(r100, k_n, strana="L", trajanje=14, osmijeh=1.0); K["namig"] = k_n
k = AN.A190_odmakni_se_od_stola(L100, O["I_UR_RadniStol"], k_n + 16, trajanje=0.6)
k = AN.A05b_ustaje(L100, k + 1, trajanje=0.8)
k = AN.korijen_pod_noge(L100, k + 1)                                     # 21. 12.: korijen sa sjedala pod stopala (bez skoka unatrag)
P = L100.matrix_world.translation.copy(); POD = EA.tlo(X_L - 0.05, Y_L - 0.15)
k = AN.A02_hoda(L100, [P, POD], k + 1, brzina=1.2)
k = AN.A20_okreni_se(L100, kam(), k + 1, trajanje=0.5)
k = AN.A18_mase(L100, k + 2, trajanje=1.3, broj=4, mah=1.3); K["mase"] = k
k = AN.A209_poskakuje(L100, k + 3, puta=4, visina=0.22, skok=0.42, ruke="gore", mlatara=True); K["skace"] = k
k = AN.A13_razocaranje(L100, k + 3, trajanje=1.6); K["klone"] = k
EA.disi(L100, k, KRAJ, seed=101)
# 104 pritisne prekidač sjedeći
EA.disi(L104, s(6.0), K["klone"] - s(0.3), seed=105)
kd, k4 = AN.A202_gurne_rukom(L104, PREK, K["klone"] - s(0.2), trajanje=0.9, ruka="L", dubina=0.02, drzi=0.12); K["prekidac"] = kd
mrak(kd, True, prije=kd - 1)
AN.A206_trzne_se(L100, kd + 3, trajanje=0.6, uzmak=0.1); K["trzaj100"] = kd + 3
EA.disi(L104, k4, KRAJ, seed=106)
k_t = kd + s(1.4); AN.A189_spori_treptaj(L104, k_t); K["treptaj"] = k_t

# ---------------- pogledi i emocije ----------------
EA.pogledi(L100, [(lambda: KT.kt(O["I_UR_Racunalo"], "Ekran").translation, 1, K_MRAK), (lampa, K_MRAK + 2, K["namig"] - 2), (kam, K["namig"], K["namig"] + 14),
                  (lampa, K["namig"] + 16, K["klone"] - 10), (lambda: EA.oci(L104), K["trzaj100"], K["treptaj"] + 4), (kam, K["treptaj"] + 6, KRAJ)])
EA.pogledi(L104, [(lambda: KT.kt(O["I_UR_Racunalo.002"], "Ekran").translation, 1, K_MRAK), (lampa, K_MRAK + 3, K_MRAK + 20), (lambda: EA.oci(L100), K_MRAK + 21, K["prekidac"] - 14),
                  (lambda: PREK, K["prekidac"] - 13, K["prekidac"] + 2), (lambda: EA.oci(L100), K["prekidac"] + 3, K["treptaj"] - 2), (kam, K["treptaj"], KRAJ)], udio=0.6)
EA.emocije(L100, [("fokus", 1), ("iznenadjen", K_MRAK), ("veseo", K["namig"] - 2), ("fokus", K["namig"] + 16), ("ljut", K["skace"] - s(1.0)),
                  ("razocaran", K["klone"] - 10), ("iznenadjen", K["trzaj100"])], KRAJ)
EA.emocije(L104, [("fokus", 1), ("iznenadjen", K_MRAK + 1), ("znatizeljan", K_MRAK + 20), ("veseo", K["skace"] - s(1.0)), ("zadovoljan", K["prekidac"])], KRAJ)
EA.zagladi([L100, L104], KRAJ, glavni=L100)
INFO("kadrovi", K, "KRAJ", KRAJ)

KAM = EA.kamera("EP30", [L100, L104, O["EP30_Sjenilo"], O["EP30_Prekidac"]], KRAJ, smjer=-20.0, nagib=-0.12)
EA.spremi("EP30_Ured_Senzor", KAM)
