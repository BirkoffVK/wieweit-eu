# EP33 Tajmer od tri sekunde (fond priča 33, Gemini krug 2 EP32). Park: 903 sam. Mobitel stoji na kamenu, zaslon
# (prednja kamera) okrenut prema klupi. 903 pritisne zaslon (A202) - tajmer 3 s (crvena lampica treperi). Krene prema
# klupi (A02), bljesak opali na pola puta (A37, A13). Drugi put trči (A173), posrne i padne (A176) točno na bljesak.
# Spazi dugu granu uz klupu, sjedne (A05a), mrda ušima u kameru (umjesto namiga - napomena u fondu), uzme granu
# (A179) i iz daljine pritisne zaslon (A202) - savršena fotka, pobjeda (A14) i mrdanje ušima.
# Kamen, mobitel, lampica, bljesak i grana su lokalni.
#   blender -b SC_07_Park.blend --python ep33_tajmer.py -- spremi
import bpy, sys, math
from mathutils import Vector, Matrix
sys.path.insert(0, r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/blender/oglas/kompleti/")
import ep_alati as EA
from ep_alati import AN, KT, lik3_lice, s
scn, KRAJ = EA.pocetak(31.0)
INFO = lambda *a: print("EP33", *a)
O = EA.O
KLUPA = O["I_KO_Klupa"]; KLUPA.rotation_euler.z = 0.0                # klupa okrenuta prema fontani i kamenu (u parku gleda van)

# ---------------- kamen, mobitel, lampica, bljesak ----------------
KX, KY = 1.45, 3.05; ZK = EA.tlo(KX, KY).z
EA.kugla("EP33_Kamen", 0.3, (KX, KY, ZK + 0.065), (0.55, 0.54, 0.5), skala=(1.3, 1.0, 0.75), hrap=0.9)
ZTOP = ZK + 0.065 + 0.3 * 0.75                                          # dno kamena 16 cm u tlu (_clean ploha ostaje na tlu)
L903, r903 = EA.lik(903, EA.tlo(KX, KY + 0.5), (KX, KY, 0))
PRED, KUT = AN.tocka_pred(L903, KLUPA, 1); PRED2, KUT2 = AN.tocka_pred(L903, KLUPA, 2)
MJ = 1 if (PRED - Vector((KX, KY, 0))).to_2d().length < (PRED2 - Vector((KX, KY, 0))).to_2d().length else 2
if MJ == 2: PRED, KUT = PRED2, KUT2
SJ = Vector((PRED.x, PRED.y + 0.15, ZK + 0.95))                         # približno glava na klupi
d = (SJ - Vector((KX, KY, ZTOP))); d.z = 0; d.normalize()
MOB = EA.kutija("EP33_Mobitel", (0.075, 0.012, 0.15), (KX, KY, ZTOP - 0.012), (0.08, 0.08, 0.1), hrap=0.3)
MOB.rotation_euler = (math.radians(-8), 0, math.atan2(d.x, -d.y))     # zaslon (lokalno -y) prema klupi
ZAS = EA.mat("EP33_Zaslon", (0.5, 0.75, 1.0), 0.3, emisija=1.5)
z = EA.kutija("EP33_Zaslon", (0.065, 0.004, 0.13), (0, -0.0075, 0.01), ZAS); z.parent = MOB
LAMP = EA.mat("EP33_Lampica", (1.0, 0.05, 0.05), 0.3, emisija=0.0)
EA.kugla("EP33_Lampica", 0.006, (0.025, -0.008, 0.138), LAMP).parent = MOB
BLJ = EA.mat("EP33_Bljesak", (1.0, 1.0, 1.0), 0.3, emisija=0.0)
EA.kugla("EP33_Bljeskalica", 0.008, (-0.022, -0.008, 0.138), BLJ).parent = MOB
ld = bpy.data.lights.new("EP33_Bljesak", "POINT"); ld.energy = 0.0; ld.shadow_soft_size = 0.05
SV = bpy.data.objects.new("EP33_Bljesak", ld); scn.collection.objects.link(SV); SV.parent = MOB; SV.location = (0, -0.15, 0.13)
ld.keyframe_insert("energy", frame=1)
em = lambda m: m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
em(LAMP).keyframe_insert("default_value", frame=1); em(BLJ).keyframe_insert("default_value", frame=1)
def tajmer(p):
    """lampica 3 puta (svake sekunde), bljesak na p + 3 s; vrati kadar bljeska"""
    for i in range(3):
        f = p + s(i) - 1
        em(LAMP).default_value = 0.0; em(LAMP).keyframe_insert("default_value", frame=f)
        em(LAMP).default_value = 8.0; em(LAMP).keyframe_insert("default_value", frame=f + 1)
        em(LAMP).default_value = 8.0; em(LAMP).keyframe_insert("default_value", frame=f + 6)
        em(LAMP).default_value = 0.0; em(LAMP).keyframe_insert("default_value", frame=f + 7)
    fb = p + s(3.0) - 1
    for f, e, l in ((fb - 1, 0.0, 0.0), (fb, 60.0, 600.0), (fb + 2, 60.0, 600.0), (fb + 5, 0.0, 0.0)):
        em(BLJ).default_value = e; em(BLJ).keyframe_insert("default_value", frame=f); ld.energy = l; ld.keyframe_insert("energy", frame=f)
    return fb

MOBT = lambda: MOB.matrix_world @ Vector((0, -0.006, 0.075))
kam = lambda: O["CAM_EP33_9x16"].matrix_world.translation.copy() if "CAM_EP33_9x16" in O else Vector((0.5, -1.5, 1.4))
K = {}
STOJ = EA.tlo(KX + d.x * 0.42, KY + d.y * 0.42)
L903.matrix_world = Matrix.Translation(STOJ) @ Matrix.Rotation(math.atan2(-d.x, d.y), 4, "Z"); AN._osvjezi()
EA.disi(L903, 1, s(0.4), seed=903)
# 1. pritisne, popravi, krene - bljesak na pola puta
p1, k = AN.A202_gurne_rukom(L903, MOBT(), s(0.4), trajanje=0.8, dubina=0.01, drzi=0.1); K["tipka1"] = p1
fb1 = tajmer(p1); K["blj1"] = fb1
_, k = AN.A202_gurne_rukom(L903, MOBT() + Vector((0, 0, 0.05)), k + 2, trajanje=0.7, dubina=0.0, drzi=0.15)
k = AN.A20_okreni_se(L903, PRED, k + 1, trajanje=0.5)
P = L903.matrix_world.translation.copy(); M = P.lerp(PRED, 0.5); M = EA.tlo(M.x, M.y)
w0 = max(k + 1, fb1 - int((M - P).length / 1.1 * 24))
k = AN.A02_hoda(L903, [P, M], w0, brzina=1.1)
k = AN.A37_zaustavi_se(L903, max(k, fb1) + 1, trajanje=0.5)
k = AN.A13_razocaranje(L903, k + 2, trajanje=1.3); K["razoc1"] = k
k = AN.A20_okreni_se(L903, STOJ, k + 2, trajanje=0.5)
k = AN.A02_hoda(L903, [L903.matrix_world.translation.copy(), STOJ], k + 1, brzina=1.3)
k = AN.A20_okreni_se(L903, MOBT(), k + 1, trajanje=0.4)
# 2. pritisne, trči, padne na bljesak
p2, k = AN.A202_gurne_rukom(L903, MOBT(), k + 2, trajanje=0.6, dubina=0.01, drzi=0.05); K["tipka2"] = p2
fb2 = tajmer(p2); K["blj2"] = fb2
k = AN.A20_okreni_se(L903, PRED, k + 1, trajanje=0.3)
P = L903.matrix_world.translation.copy(); M2 = EA.tlo(*P.lerp(PRED, 0.6).to_2d())
k = AN.A173_trci(L903, [P, M2], k + 1, brzina=1.0); K["trci"] = k
lezi = max(0.9, (fb2 - (k + 12)) / 24.0 + 0.5)
k = AN.A176_padne(L903, k, trajanje=0.5, lezi=lezi, ustaje=0.9); K["pao"] = k
k = AN.A13_razocaranje(L903, k + 2, trajanje=1.6); K["razoc2"] = k
# 3. grana uz klupu: sjedne, mrda ušima, uzme granu, pritisne iz daljine
AN.A19_pogledaj_okolo(L903, k + 1, trajanje=1.4, seed=3); K["gleda"] = k + 1; k += s(1.4)
k = EA.sjedni(L903, KLUPA, k + 2, mjesto=MJ, brzina=1.1); K["sjeo"] = k
k_u = k + 6; lik3_lice.mrdni_usima(r903, k_u); K["usi1"] = k_u
EA.disi(L903, k, KRAJ, seed=904)
rig = AN.rig_od(L903); pbs = rig.pose.bones
scn.frame_set(k); AN._osvjezi(); RAME = rig.matrix_world @ pbs["nadlaktica_L"].head                 # mobitel je lijevo-naprijed
D_PH = (MOBT() - RAME).normalized()
strana = Vector((KX - KLUPA.location.x, 0, 0)).normalized()
E0 = RAME + strana * 0.34 + Vector((0, 0.1, -0.1))                     # gornji kraj grane naslonjen na panj uz klupu
EA.valjak("EP33_Panj", 0.11, E0.z - ZK - 0.025, (E0.x + 0.04, E0.y + 0.02, ZK - 0.01), (0.45, 0.32, 0.2), r2=0.1, hrap=0.9)
kg0 = k_u + 16; kr, fali = AN.A179_posegni(L903, E0, kg0, trajanje=1.4, ruka="L"); INFO("grana fali cm", round(fali, 1))
kg = kg0 + int(AN._kadrovi(1.4) * 0.45); K["uzme"] = kg
kp = max(kr, kg + 12) + s(0.6)
pd, kp_k = AN.A202_gurne_rukom(L903, RAME + D_PH * 0.42, kp, trajanje=1.4, ruka="L", dubina=0.12, drzi=0.4); K["pritisne"] = pd
fb3 = tajmer(pd); K["blj3"] = fb3
scn.frame_set(pd); AN._osvjezi(); Lg = ((MOBT() - rig.matrix_world @ pbs["IK_saka_L"].head).length + 0.07)   # vrh grane na zaslon u kadru pritiska
# grana: drži se za kraj E0 (ishodište), proteže se po lokalnom +Z
GR = EA.valjak("EP33_Grana", 0.022, Lg, (0, 0, 0), (0.42, 0.28, 0.15), r2=0.012, hrap=0.9)
EA.kugla("EP33_Grana_List", 0.05, (0.03, 0, Lg * 0.8), (0.35, 0.55, 0.22), skala=(1, 0.5, 1.4)).parent = GR
hz = Vector((strana.x * 0.9, 0.3, 0)).normalized(); dz_ = (E0.z - ZK - 0.02) / Lg; dole = (hz * math.sqrt(max(0.0, 1 - dz_ * dz_)) + Vector((0, 0, -dz_))).normalized()
def postavi_granu(f, E, smjer):
    GR.rotation_mode = "QUATERNION"; GR.location = E; GR.rotation_quaternion = Vector((0, 0, 1)).rotation_difference(smjer)
    GR.keyframe_insert("location", frame=f); GR.keyframe_insert("rotation_quaternion", frame=f)
postavi_granu(1, E0, dole)
postavi_granu(kg, E0, dole)
k = AN.A14_pobjeda(L903, fb3 + 4, trajanje=1.8); K["pobjeda"] = fb3 + 4
k_u2 = k + 3; lik3_lice.mrdni_usima(r903, k_u2); lik3_lice.mrdni_usima(r903, k_u2 + s(0.9)); K["usi2"] = k_u2
DRZI = (D_PH + Vector((0, 0, 1.6))).normalized()
f_p0 = kp; f_p1 = pd; f_p2 = kp_k - int(AN._kadrovi(1.4) * 0.45); f_p3 = kp_k
for f in range(kg + 1, KRAJ + 1):
    scn.frame_set(f); AN._osvjezi(); H = rig.matrix_world @ pbs["IK_saka_L"].head
    u_uzmi = min(1.0, (f - kg) / 10.0)
    if f <= f_p0: w = 0.0
    elif f <= f_p1: w = (f - f_p0) / max(1, f_p1 - f_p0)
    elif f <= f_p2: w = 1.0
    elif f <= f_p3: w = 1.0 - (f - f_p2) / max(1, f_p3 - f_p2)
    else: w = 0.0
    smjer = dole.lerp(DRZI, u_uzmi).normalized().lerp((MOBT() - H).normalized(), w).normalized()
    postavi_granu(f, H - smjer * 0.05, smjer)
scn.frame_set(pd); AN._osvjezi(); INFO("vrh grane do zaslona cm", round(((GR.matrix_world @ Vector((0, 0, Lg))) - MOBT()).length * 100, 1))

# ---------------- pogledi i emocije ----------------
EA.pogledi(L903, [(MOBT, 1, K["blj1"] - 30), (lambda: EA.oci(L903) + (PRED - EA.oci(L903)) * 0.5 + Vector((0, 0, 0)), K["blj1"] - 29, K["blj1"] - 2),
                  (MOBT, K["blj1"] - 1, K["razoc1"]), (MOBT, K["razoc1"] + 10, K["trci"] - 20), (MOBT, K["pao"] - 10, K["razoc2"]),
                  (lambda: E0, K["gleda"], K["sjeo"] - 30), (kam, K["usi1"] - 2, K["usi1"] + 12), (lambda: E0, K["usi1"] + 13, K["uzme"]),
                  (MOBT, K["uzme"] + 6, K["blj3"] + 2), (kam, K["blj3"] + 3, KRAJ)])
EA.emocije(L903, [("veseo", 1), ("fokus", K["tipka1"] - 8), ("iznenadjen", K["blj1"]), ("razocaran", K["blj1"] + 8), ("fokus", K["tipka2"] - 10),
                  ("iznenadjen", K["pao"] - s(1.2)), ("ljut", K["pao"] - 6), ("razmislja", K["gleda"]), ("veseo", K["sjeo"]), ("fokus", K["uzme"] + 6),
                  ("odusevljen", K["blj3"] - 4)], KRAJ)
EA.zagladi([L903], KRAJ, glavni=L903)
INFO("kadrovi", K, "KRAJ", KRAJ)

KAM = EA.kamera("EP33", [L903, KLUPA, O["EP33_Kamen"]], KRAJ, smjer=45.0, nagib=-0.12)
EA.spremi("EP33_Park_Tajmer", KAM)
