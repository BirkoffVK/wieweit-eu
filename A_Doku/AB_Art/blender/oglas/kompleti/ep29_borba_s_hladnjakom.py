# EP29 Borba s hladnjakom (fond priča 29, Gemini krug 2 EP28, pojednostavljeno - Kresimir 20. 12.). Kuhinja: 903 otvori
# hladnjak (A202, povuče), na gornjoj polici torta. Propne se (A187) i posegne (A179) - previsoko (A13). Smisli:
# dovuče stolicu od stola (A147, A146, A148), popne se (A197) i dohvati tortu (A147), mrda ušima. 104 sjedi za stolom,
# prati ga, kimne (A57) i sporo trepne (A189). Vrata hladnjaka se sama ne zatvaraju.
# Hladnjak s vratima, policama i svjetlom te stolica su lokalni (KH_Hladnjak u kitu je puni kvadar).
#   blender -b SC_09_Kitchen.blend --python ep29_borba_s_hladnjakom.py -- spremi
import bpy, sys, math
from mathutils import Vector, Matrix
sys.path.insert(0, r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/blender/oglas/kompleti/")
import ep_alati as EA
from ep_alati import AN, lik3_lice, s
scn, KRAJ = EA.pocetak(27.5)
INFO = lambda *a: print("EP29", *a)
O = EA.O
EA.sakrij("I_KH_Hladnjak", "I_KH_Stolica.001")

# ---------------- hladnjak (otvoren sprijeda, -y), polica, torta, vrata na desnoj šarki, svjetlo ----------------
X0, X1, Y0, Y1, H, T = -1.87, -1.36, 1.51, 2.04, 1.26, 0.03
XC = (X0 + X1) / 2; W = X1 - X0; Dd = Y1 - Y0
HL = EA.slozi("EP29_Hladnjak", [((W, T, H), (0, Dd - T / 2, H / 2)), ((T, Dd, H), (-W / 2 + T / 2, Dd / 2, H / 2)), ((T, Dd, H), (W / 2 - T / 2, Dd / 2, H / 2)),
                                 ((W, Dd, T), (0, Dd / 2, H - T / 2)), ((W, Dd, 0.08), (0, Dd / 2, 0.04))], (XC, Y0, 0.0), (0.95, 0.93, 0.88), hrap=0.35)
EA.slozi("EP29_Police", [((W - 2 * T - 0.004, Dd - T - 0.01, 0.015), (0, (Dd - T) / 2, 0.45)), ((W - 2 * T - 0.004, Dd - T - 0.01, 0.015), (0, (Dd - T) / 2, 0.92))],
         (XC, Y0, 0.0), (0.8, 0.9, 0.95), hrap=0.2)
TORTA = EA.valjak("EP29_Torta", 0.11, 0.08, (XC, Y0 + 0.14, 0.93), (0.95, 0.55, 0.65), hrap=0.5)
for i, (r, h, b) in enumerate(((0.08, 0.05, (0.98, 0.95, 0.9)), (0.025, 0.04, (0.9, 0.1, 0.15)))):
    EA.valjak("EP29_Torta_Sloj_%d" % i, r, h, (0, 0, 0.08 + 0.05 * i), b, hrap=0.5).parent = TORTA
VR = EA.slozi("EP29_Vrata", [((W, 0.04, H), (-W / 2, -0.02, H / 2)), ((0.025, 0.03, 0.32), (-W + 0.05, -0.055, 0.62))], (X1, Y0, 0.0), (0.93, 0.92, 0.88), hrap=0.35)
VR.rotation_euler.z = 0.0; EA.kljuc(VR, 1, "rotation_euler")
ld = bpy.data.lights.new("EP29_Svjetlo", "POINT"); ld.energy = 0.0; ld.color = (1.0, 0.95, 0.8); ld.shadow_soft_size = 0.2
SV = bpy.data.objects.new("EP29_Svjetlo", ld); scn.collection.objects.link(SV); SV.location = (XC, Y0 + 0.25, 1.15)
ld.keyframe_insert("energy", frame=1)
RUCKA = lambda: VR.matrix_world @ Vector((-W + 0.05, -0.07, 0.62))
# stolica (lokalna kopija mjesta KH_Stolica.001), naslon na +x
ST = EA.slozi("EP29_Stolica", [((0.31, 0.31, 0.04), (0, 0, 0.43))] + [((0.03, 0.03, 0.41), (sx * 0.13, sy * 0.13, 0.205)) for sx in (-1, 1) for sy in (-1, 1)]
              + [((0.03, 0.31, 0.25), (0.14, 0, 0.575))], (-0.12, -0.05, 0.0), (0.62, 0.42, 0.25), hrap=0.6)
STOL = O["I_KH_Stol"]
CS = O["I_KH_Stolica.003"]; CS.location = Vector((0.55, 0.12, CS.location.z)); CS.rotation_euler.z = math.radians(-128); AN._osvjezi()

# ---------------- likovi ----------------
L903, r903 = EA.lik(903, EA.tlo(-1.1, 0.75), (-1.75, 1.3, 0))
L104, r104 = EA.lik(104, EA.tlo(0.9, 0.3), (-1.6, 1.6, 0))
AN.A04_sjedni(L104, CS, 1)
kam = lambda: O["CAM_EP29_9x16"].matrix_world.translation.copy() if "CAM_EP29_9x16" in O else Vector((-3.6, -0.6, 1.2))
torta = lambda: TORTA.matrix_world.translation + Vector((0, 0, 0.06))
K = {}
EA.disi(L903, 1, s(0.2), seed=903); EA.disi(L104, 1, KRAJ, seed=104)
# 1. otvori hladnjak
k = AN.A02_hoda(L903, [L903.matrix_world.translation.copy(), EA.tlo(-1.76, 1.08)], s(0.2), brzina=1.1)
k = AN.A20_okreni_se(L903, Vector((-1.76, 2.0, 0.6)), k + 1, trajanje=0.4)
kd, k = AN.A202_gurne_rukom(L903, RUCKA(), k + 1, trajanje=0.9, dubina=-0.12, drzi=0.1); K["otvori"] = kd
VR.keyframe_insert("rotation_euler", index=2, frame=kd); VR.rotation_euler.z = math.radians(105); VR.keyframe_insert("rotation_euler", index=2, frame=kd + AN._kadrovi(0.6))
ld.keyframe_insert("energy", frame=kd); ld.energy = 25.0; ld.keyframe_insert("energy", frame=kd + 4)
# 2. torta! propne se i posegne - previsoko
kp = k + AN._kadrovi(0.5); AN.A187_propni_se(L903, kp, trajanje=0.35, do=kp + AN._kadrovi(1.5)); K["propne"] = kp
k, fali = AN.A179_posegni(L903, torta(), kp + 3, trajanje=1.6); INFO("fali cm", round(fali, 1))
k = AN.A13_razocaranje(L903, max(k, kp + AN._kadrovi(1.9)) + 2, trajanje=1.2); K["razoc"] = k
EA.disi(L903, k, k + s(1.2), seed=904); K["smisli"] = k + 4
# 3. stolica od stola
k += s(1.2)
P = L903.matrix_world.translation.copy(); IZA = EA.tlo(-0.12, 0.38)
k = AN.A02_hoda(L903, [P, EA.tlo(-0.9, 0.55), IZA], k + 1, brzina=1.2)
k = AN.A20_okreni_se(L903, ST.location, k + 1, trajanje=0.5)
k = AN.A147_podigni_predmet(L903, ST, k + 1, trajanje=1.0); K["stolica"] = k
k0 = k
B = Vector((-1.62, 1.2, 0.0))
k = AN.A20_okreni_se(L903, B, k + 1, trajanje=0.9)
k = AN.A02_hoda(L903, [L903.matrix_world.translation.copy(), EA.tlo(-1.62, 0.76)], k + 1, brzina=0.9, njihanje_ruku=0.0)
k = AN.A20_okreni_se(L903, B + Vector((0, 1, 0)), k + 1, trajanje=0.4)
AN.A146_nosi_predmet(L903, ST, k0, k)
k = AN.A148_spusti_predmet(L903, ST, B, k + 1); K["spustio"] = k
k_u = k + 3; lik3_lice.mrdni_usima(r903, k_u); K["usi1"] = k_u
# 4. popne se i dohvati tortu
k = AN.A197_penji_se_s_okretom(L903, B + Vector((0, 0, 0.45)), k_u + 14, gleda=Vector((0, 1, 0)), trajanje=1.6); K["gore"] = k
k = AN.A147_podigni_predmet(L903, TORTA, k + 4, trajanje=1.1); K["torta"] = k
k2 = AN.A146_nosi_predmet(L903, TORTA, k, KRAJ)
k_u2 = k + 8; lik3_lice.mrdni_usima(r903, k_u2); lik3_lice.mrdni_usima(r903, k_u2 + s(1.2)); K["usi2"] = k_u2
EA.disi(L903, k + 1, KRAJ, seed=905)
k_kim = AN.A57_kimni(L104, K["torta"] - 4, trajanje=0.5, puta=2); K["kimne"] = K["torta"] - 4
k_t = k_u2 + s(1.6); AN.A189_spori_treptaj(L104, k_t); K["treptaj"] = k_t

# ---------------- pogledi i emocije ----------------
EA.pogledi(L903, [(lambda: RUCKA(), 1, K["otvori"] + 6), (torta, K["otvori"] + 7, K["razoc"]), (lambda: ST.matrix_world.translation, K["smisli"], K["smisli"] + 20),
                  (lambda: EA.oci(L104), K["smisli"] + 21, K["smisli"] + 40), (lambda: ST.matrix_world.translation + Vector((0, 0, 0.4)), K["smisli"] + 41, K["spustio"]),
                  (kam, K["usi1"] - 2, K["usi1"] + 12), (torta, K["gore"] - 10, K["torta"] + 2), (lambda: EA.oci(L104), K["torta"] + 3, K["usi2"] - 2), (kam, K["usi2"], KRAJ)])
EA.pogledi(L104, [(lambda: EA.oci(L903), 1, K["treptaj"] - 2), (kam, K["treptaj"], KRAJ)], udio=0.6)
EA.emocije(L903, [("znatizeljan", 1), ("odusevljen", K["otvori"] + 8), ("fokus", K["propne"]), ("razocaran", K["razoc"] - 14),
                  ("razmislja", K["smisli"]), ("veseo", K["smisli"] + 24), ("fokus", K["stolica"] - 20), ("veseo", K["usi1"] - 2),
                  ("fokus", K["usi1"] + 16), ("odusevljen", K["torta"] - 6)], KRAJ)
EA.emocije(L104, [("neutralan", 1), ("iznenadjen", K["otvori"]), ("veseo", K["razoc"] - 10), ("znatizeljan", K["smisli"]),
                  ("veseo", K["spustio"]), ("zadovoljan", K["torta"])], KRAJ)
EA.zagladi([L903, L104], KRAJ, glavni=L903)
INFO("kadrovi", K, "KRAJ", KRAJ)

KAM = EA.kamera("EP29", [L903, L104, VR, TORTA, ST, HL], KRAJ, smjer=-72.0, nagib=-0.12)
EA.spremi("EP29_Kuhinja_Hladnjak", KAM)
