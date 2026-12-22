# EP28 Cijeli kauč je moj (fond priča 28, Gemini krug 2 EP27). Dnevni boravak: 100 se raširio po kauču (A04, A210),
# gleda TV. 903 se ugura na rub (A05a) i ispadne (A05b, A176); popne se na naslon za ruku (A185) i prevrne se natrag
# (A186) - 100 namigne u kameru. 903 uzme daljinski sa stolića (A147) i ugasi TV (A211). 100 skoči (A05b), obiđe stolić
# i lupka po televizoru (A207); 903 sjedne na sredinu i raširi se (A05a, A210), upali TV (A211) i mrda ušima u kameru.
# 100 se okrene (A20) i klone (A13).
#   blender -b SC_05_Living_Room.blend --python ep28_cijeli_kauc.py -- spremi
import bpy, sys, math
from mathutils import Vector, Matrix
sys.path.insert(0, r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/blender/oglas/kompleti/")
import ep_alati as EA
from ep_alati import AN, KT, lik3_lice, s
scn, KRAJ = EA.pocetak(26.5)
INFO = lambda *a: print("EP28", *a)
O = EA.O
KAUC = O["I_DB_Kauc"]; TV = O["I_DB_TVKomoda"]; STOLIC = O["I_DB_Stolic"]
EA.sakrij("I_EK_Telefon", "I_EK_Tablet_Lezi", "I_UL_Salica", "I_UL_Salica.001")
EKRAN = KT.kt(TV, "Ekran").translation.copy()

# ---------------- zaslon TV-a (svijetli), svjetlo zaslona, daljinski ----------------
ZM = EA.mat("EP28_Zaslon", (0.55, 0.75, 1.0), 0.3, emisija=6.0)
ZAS = EA.kutija("EP28_Zaslon", (0.015, 0.62, 0.36), EKRAN + Vector((-0.012, 0, -0.18)), ZM)
ld = bpy.data.lights.new("EP28_TVSvjetlo", "AREA"); ld.energy = 120.0; ld.size = 0.6; ld.color = (0.7, 0.8, 1.0)
SV = bpy.data.objects.new("EP28_TVSvjetlo", ld); scn.collection.objects.link(SV)
SV.location = EKRAN + Vector((-0.3, 0, 0)); SV.rotation_euler = (0, -math.pi / 2, 0)
def tv(f, upaljen, prije=None):
    em = ZM.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; bc = ZM.node_tree.nodes["Principled BSDF"].inputs["Base Color"]
    if prije is not None:
        em.keyframe_insert("default_value", frame=prije); bc.keyframe_insert("default_value", frame=prije); ld.keyframe_insert("energy", frame=prije)
    em.default_value = 6.0 if upaljen else 0.0; bc.default_value = (0.55, 0.75, 1.0, 1) if upaljen else (0.02, 0.02, 0.03, 1)
    ld.energy = 120.0 if upaljen else 0.0
    em.keyframe_insert("default_value", frame=f); bc.keyframe_insert("default_value", frame=f); ld.keyframe_insert("energy", frame=f)
tv(1, True)
scn.frame_set(1); AN._osvjezi()
bb = [STOLIC.matrix_world @ Vector(c) for c in STOLIC.instance_collection.all_objects[0].bound_box] if STOLIC.instance_collection else []
DALJ = EA.kutija("EP28_Daljinski", (0.05, 0.15, 0.025), (-0.33, -0.12, 0.362), (0.85, 0.1, 0.1), hrap=0.4)

# ---------------- likovi ----------------
L100, r100 = EA.lik(100, EA.tlo(-1.0, -0.1), (1.0, -0.1, 0))
AN.A04_sjedni(L100, KAUC, 2, noge="ispruzene")
L903, r903 = EA.lik(903, EA.tlo(-0.6, -1.15), (-1.2, -0.6, 0))
kam = lambda: O["CAM_EP28_9x16"].matrix_world.translation.copy() if "CAM_EP28_9x16" in O else Vector((1.4, -2.6, 1.1))
ekr = lambda: EKRAN.copy()
K = {}
AN.A210_rasiri_se(L100, 1, trajanje=0.05)
EA.disi(L903, 1, s(0.2), seed=903)
# pokušaj 1: ugura se na rub (mjesto 1) i ispadne
k = EA.sjedni(L903, KAUC, s(0.2), mjesto=1, brzina=1.3, sjedanje=0.7, okret=0.35); K["sjeo"] = k
k = AN.A05b_ustaje(L903, k + 2, trajanje=0.5); K["ispao"] = k
k = AN.korijen_pod_noge(L903, k + 1)                                     # 21. 12.: korijen sa sjedala pod stopala (bez skoka)
k = AN.A176_padne(L903, k, trajanje=0.4, lezi=0.4, ustaje=0.7); K["pao1"] = k
# pokušaj 2: naslon za ruku
NASLON = EA.tlo(-1.72, -0.8, iznad=1.2); INFO("naslon", [round(v, 2) for v in NASLON])
P = L903.matrix_world.translation.copy(); PRED_N = EA.tlo(-1.12, -0.8)
k = AN.A02_hoda(L903, [P, PRED_N], k + 1, brzina=1.2)
k = AN.A20_okreni_se(L903, NASLON, k + 1, trajanje=0.4)
k = AN.A185_penji_se_na(L903, NASLON, k + 1, trajanje=1.2); K["na_naslonu"] = k
k = AN.A186_sidji_s(L903, EA.tlo(-0.95, -0.85), k + 4, trajanje=0.5); K["pao2"] = k
k_n = K["pao2"] + 2; lik3_lice.namigni(r100, k_n, strana="L", trajanje=14, osmijeh=1.0); K["namig100"] = k_n
k = AN.A13_razocaranje(L903, k + 1, trajanje=1.0)
# daljinski: obiđe stolić s prednje strane
P = L903.matrix_world.translation.copy()
k = AN.A02_hoda(L903, [P, EA.tlo(-0.3, -0.85), EA.tlo(0.02, -0.12)], k + 2, brzina=1.2)
k = AN.A20_okreni_se(L903, DALJ.location, k + 1, trajanje=0.6)
k = AN.A147_podigni_predmet(L903, DALJ, k + 1, trajanje=0.9); K["daljinski"] = k
k = AN.A20_okreni_se(L903, ekr(), k + 1, trajanje=0.7)
k_n9 = k + 2; lik3_lice.namigni(r903, k_n9, strana="L", trajanje=12, osmijeh=0.9); K["namig903"] = k_n9
fk, k = AN.A211_klikne(L903, DALJ, ekr(), k_n9 + 12, trajanje=0.7); K["ugasi"] = fk
tv(fk, False, prije=fk - 1)
# 100 skoči i ode lupkati po TV-u (obilazi stolić straga)
EA.disi(L100, 2, fk + 3, seed=100)
k1 = AN.A05b_ustaje(L100, fk + 4, trajanje=0.6); K["100_ustao"] = k1
k1 = AN.korijen_pod_noge(L100, k1 + 1)                                   # 21. 12.: korijen sa sjedala pod stopala (bez skoka)
PRED_TV = EA.tlo(EKRAN.x - 0.45, EKRAN.y - 0.05)
k1 = AN.A02_hoda(L100, [L100.matrix_world.translation.copy(), EA.tlo(-0.9, 0.6), EA.tlo(0.6, 0.6), PRED_TV], k1 + 1, brzina=1.6)
k1 = AN.A20_okreni_se(L100, ekr(), k1 + 1, trajanje=0.4)
kt, k1 = AN.A207_potapsa(L100, EKRAN + Vector((0.0, 0.0, 0.22)), k1 + 1, puta=3, trajanje=1.2); K["lupka"] = kt
# 903 na kauč (obilazi stolić straga, iza 100), raširi se, upali TV
k = AN.A02_hoda(L903, [L903.matrix_world.translation.copy(), EA.tlo(0.0, 0.5)], max(k, K["100_ustao"] + 6) + 1, brzina=1.4)
AN._postavi_stanje(L903, L="prazno", R="prazno")                       # daljinski ostaje u desnoj šaci (A182b na kraju)
k = EA.sjedni(L903, KAUC, k, mjesto=2, brzina=1.4, sjedanje=0.7, okret=0.4, preko=((-0.9, 0.5),)); K["903_sjeo"] = k
k = AN.A210_rasiri_se(L903, k + 1, trajanje=0.6)
fk2, k = AN.A211_klikne(L903, DALJ, ekr(), max(k + 4, kt + 6), trajanje=0.7); K["upali"] = fk2
tv(fk2, True, prije=fk2 - 1)
k_u = fk2 + 8; lik3_lice.mrdni_usima(r903, k_u); lik3_lice.mrdni_usima(r903, k_u + s(1.0)); K["usi"] = k_u
EA.disi(L903, k, KRAJ, seed=904)
k1 = AN.A20_okreni_se(L100, EA.oci(L903), max(k1, fk2) + 2, trajanje=0.7); K["100_okrenut"] = k1
k1 = AN.A13_razocaranje(L100, k1 + 3, trajanje=1.5)
EA.disi(L100, k1, KRAJ, seed=101)

AN.A182b_u_saci(L903, DALJ, K["daljinski"], KRAJ, ruka="R")

# ---------------- pogledi i emocije ----------------
EA.pogledi(L100, [(ekr, 1, K["sjeo"] - 4), (lambda: EA.oci(L903), K["sjeo"] - 3, K["pao2"]), (kam, K["namig100"], K["namig100"] + 14),
                  (lambda: EA.oci(L903), K["namig100"] + 15, K["ugasi"] - 1), (ekr, K["ugasi"], K["lupka"] + 30),
                  (lambda: EA.oci(L903), K["upali"] + 4, KRAJ)])
EA.pogledi(L903, [(lambda: EA.oci(L100), 1, K["ispao"]), (lambda: NASLON, K["pao1"], K["na_naslonu"]), (lambda: EA.oci(L100), K["pao2"] + 2, K["daljinski"] - 20),
                  (lambda: DALJ.matrix_world.translation, K["daljinski"] - 19, K["daljinski"]), (kam, K["namig903"], K["namig903"] + 12), (ekr, K["namig903"] + 13, K["ugasi"] + 6),
                  (lambda: EA.oci(L100), K["ugasi"] + 7, K["903_sjeo"] - 20), (ekr, K["upali"] - 6, K["upali"] + 4), (kam, K["usi"] - 2, KRAJ)], udio=0.6)
EA.emocije(L100, [("zadovoljan", 1), ("veseo", K["ispao"]), ("odusevljen", K["pao2"]), ("iznenadjen", K["ugasi"] + 2), ("ljut", K["ugasi"] + 10),
                  ("iznenadjen", K["upali"] + 2), ("ljut", K["100_okrenut"])], KRAJ)
EA.emocije(L903, [("veseo", 1), ("iznenadjen", K["ispao"] - 4), ("ljut", K["pao1"]), ("razocaran", K["pao2"]), ("fokus", K["daljinski"] - 20),
                  ("veseo", K["namig903"]), ("odusevljen", K["ugasi"] + 8)], KRAJ)
EA.zagladi([L100, L903], KRAJ, glavni=L903)
INFO("kadrovi", K, "KRAJ", KRAJ)

KAM = EA.kamera("EP28", [L100, L903, KAUC, ZAS], KRAJ, smjer=45.0, nagib=-0.2)
EA.spremi("EP28_Dnevni_Kauc", KAM)
