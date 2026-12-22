# EP25 Zadnji dodir (fond priča 25, Gemini krug 2 EP24). Aerodrom: četiri visoka kofera u redu u dubinu. 903 gurne
# prvi (A202), domino se sruši prema 100; 100 odskoči (A206), 903 ruke na usta (A203). Četvrti se zanjiše i ostane
# stajati. 100 slavi (A14), namigne u kameru, priđe i potapša četvrti (A207) - kofer padne. 100 se trzne (panama se
# nakrivi), razočaran (A13); 903 se veseli (A12) i mrda ušima.
#   blender -b SC_08_Airport.blend --python ep25_zadnji_dodir.py -- spremi
import bpy, sys, math
from mathutils import Vector
sys.path.insert(0, r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/blender/oglas/kompleti/")
import ep_alati as EA
from ep_alati import AN, lik3_lice, s
scn, KRAJ = EA.pocetak(14.0)
INFO = lambda *a: print("EP25", *a)

# ---------------- kofere (lokalno, ishodište na prednjem donjem rubu: pada prema -y) ----------------
W, DEP, H = 0.34, 0.2, 0.62
BOJE = [(0.85, 0.2, 0.15), (0.15, 0.45, 0.8), (0.95, 0.7, 0.1), (0.2, 0.65, 0.35)]
YF = [1.5, 1.5 - 0.28 - DEP, 1.5 - 2 * (0.28 + DEP)]
YF.append(YF[2] - H - DEP)                                                # četvrti dalje: treći legne do njegova dna
KOF = []
for i, yf in enumerate(YF):
    k = EA.kutija("EP25_Kofer_%d" % (i + 1), (W, DEP, H), (0.0, yf, 0.0), BOJE[i], ishodiste=(0, -0.5, -0.5), hrap=0.45)
    EA.kutija("EP25_Rucka_%d" % (i + 1), (0.16, 0.04, 0.05), (0, 0, H), (0.15, 0.15, 0.15), ishodiste=(0, -0.5, 0)).parent = k
    bpy.data.objects["EP25_Rucka_%d" % (i + 1)].location = (0, DEP / 2 - 0.02, H)
    k.rotation_euler.x = 0.0; EA.kljuc(k, 1, "rotation_euler"); KOF.append(k)

def pad(k, f0, f1, kut, od=0.0):
    k.rotation_euler.x = math.radians(od); k.keyframe_insert("rotation_euler", index=0, frame=f0)
    k.rotation_euler.x = math.radians(kut); k.keyframe_insert("rotation_euler", index=0, frame=f1)

# ---------------- likovi ----------------
L903, r903 = EA.lik(903, EA.tlo(0.0, YF[0] + DEP + 0.33), (0.0, 0.0, 0.5))
L100, r100 = EA.lik(100, EA.tlo(0.42, -0.2), (0.0, -3.0, 0.0))
KAPA = next((o for o in bpy.data.objects if o.name.startswith("L3_100_") and o.name.rsplit("_", 1)[-1] in ("kapa", "pletena", "sesir", "hat", "cap", "panama")), None)
INFO("panama", KAPA.name if KAPA else None)
K = {}
kam = lambda: EA.O["CAM_EP25_9x16"].matrix_world.translation.copy() if "CAM_EP25_9x16" in EA.O else Vector((1.0, -4.0, 1.0))
vrh = lambda i: KOF[i].matrix_world @ Vector((0, DEP / 2, H))

AN.A01_disi(L903, 1, 0.3, seed=903, treptanje=False); AN.A01_disi(L100, 1, 1.2, seed=100, treptanje=False)
# 903 gurne prvi kofer (stražnja ploha, visina 0,45)
kd, k = AN.A202_gurne_rukom(L903, Vector((0.0, YF[0] + DEP, 0.42)), s(0.3), trajanje=0.6, dubina=0.05); K["gurne"] = kd
TP = 0.3; CONT = 27.0
f = kd
for i in range(3):                                                          # 1-3: do dodira sljedećeg, pa legnu
    f1 = f + AN._kadrovi(TP)
    pad(KOF[i], f, f1, CONT)
    if i < 2: pad(KOF[i], f1, f1 + AN._kadrovi(0.45), 66.0, od=CONT)
    else: pad(KOF[i], f1, f1 + AN._kadrovi(0.25), 90.0, od=CONT)
    f = f1
K["udar4"] = f + AN._kadrovi(0.25)
fw = K["udar4"]
for j, a in enumerate((12, -9, 7, -5, 3, -1.5, 0)):                       # četvrti se njiše i smiri
    KOF[3].rotation_euler.x = math.radians(a); KOF[3].keyframe_insert("rotation_euler", index=0, frame=fw + 1 + j * AN._kadrovi(0.33))
K["miran4"] = fw + 1 + 6 * AN._kadrovi(0.33)
AN.A01_disi(L903, k, (s(2.0) - k) / AN._fps(), seed=904, treptanje=False)
k903 = AN.A203_ruke_na_usta(L903, s(2.0), trajanje=2.2, drzi=0.6); K["usta"] = s(2.0)
# 100 odskoči u stranu kad lanac krene prema njemu
k = AN.A206_trzne_se(L100, s(1.3), trajanje=0.7, uzmak=0.4, smjer=Vector((1, 0, 0))); K["trzaj"] = s(1.3)
AN.A01_disi(L100, k, (K["miran4"] + s(0.4) - k) / AN._fps(), seed=101, treptanje=False)
k = AN.A14_pobjeda(L100, K["miran4"] + s(0.4) - 1, trajanje=1.5); K["pobjeda"] = K["miran4"] + s(0.4)
k_n = k + 2; lik3_lice.namigni(r100, k_n, strana="L", trajanje=14, osmijeh=0.9); K["namig"] = k_n
P = L100.matrix_world.translation.copy(); cilj = EA.tlo(0.36, YF[3] + DEP / 2)
k = AN.A02_hoda(L100, [P, cilj], k_n + 10, brzina=1.2)
k = AN.A20_okreni_se(L100, vrh(3), k + 1, trajanje=0.5)
kt, k = AN.A207_potapsa(L100, vrh(3) + Vector((0.02, 0, 0.015)), k + 1, puta=2, trajanje=1.0); K["tapse"] = kt
pad(KOF[3], kt + 1, kt + 1 + AN._kadrovi(0.45), 90.0); K["pao4"] = kt + 1 + AN._kadrovi(0.45)
k = AN.A206_trzne_se(L100, kt + 3, trajanje=0.6, uzmak=0.15, smjer=Vector((1, 0.4, 0)))
if KAPA:
    KAPA.keyframe_insert("rotation_euler", frame=kt + 3); r0 = KAPA.rotation_euler.copy()
    KAPA.rotation_euler = (r0.x, r0.y + math.radians(18), r0.z); KAPA.keyframe_insert("rotation_euler", frame=kt + 8)
k = AN.A13_razocaranje(L100, k + 4, trajanje=1.6); K["razocaran"] = k
AN.A01_disi(L100, k, (KRAJ - k) / AN._fps(), seed=102, treptanje=False)
AN.A01_disi(L903, k903, (K["pao4"] + 4 - k903) / AN._fps(), seed=905, treptanje=False)
k = AN.A12_veselje(L903, K["pao4"] + 4, trajanje=1.2)
lik3_lice.mrdni_usima(r903, K["pobjeda"] + 6); lik3_lice.mrdni_usima(r903, k + 2); K["usi"] = k + 2
AN.A01_disi(L903, k, (KRAJ - k) / AN._fps(), seed=906, treptanje=False)

# ---------------- pogledi i emocije ----------------
lanac = lambda: (KOF[1].matrix_world.translation + KOF[3].matrix_world.translation) / 2 + Vector((0, 0, 0.3))
EA.pogledi(L100, [(lanac, 1, K["miran4"]), (kam, K["pobjeda"], K["namig"] + 12), (lambda: vrh(3), K["namig"] + 14, K["pao4"] + 6),
                  (lambda: KOF[3].matrix_world.translation, K["pao4"] + 7, K["razocaran"] + 6), (kam, K["razocaran"] + 8, KRAJ)])
EA.pogledi(L903, [(lambda: KOF[0].matrix_world.translation + Vector((0, 0, 0.4)), 1, K["gurne"] + 4), (lambda: vrh(3), K["gurne"] + 6, K["miran4"]),
                  (lambda: EA.oci(L100), K["miran4"] + 1, K["pao4"]), (lambda: KOF[3].matrix_world.translation, K["pao4"] + 1, K["pao4"] + 20),
                  (lambda: EA.oci(L100), K["pao4"] + 21, KRAJ - s(1.0)), (kam, KRAJ - s(1.0) + 1, KRAJ)], udio=0.6)
EA.emocije(L100, [("zadovoljan", 1), ("iznenadjen", K["trzaj"]), ("odusevljen", K["miran4"] + 2), ("veseo", K["namig"]),
                  ("iznenadjen", K["pao4"] - 4), ("ljut", K["pao4"] + 10), ("rezigniran", K["razocaran"] - 6)], KRAJ)
EA.emocije(L903, [("znatizeljan", 1), ("iznenadjen", K["gurne"] + 4), ("odusevljen", K["miran4"] + 2), ("iznenadjen", K["pao4"] - 3),
                  ("odusevljen", K["pao4"] + 6)], KRAJ)
EA.zagladi([L100, L903], KRAJ, glavni=L100)
INFO("kadrovi", K)

KAM = EA.kamera("EP25", [L100, L903] + KOF, KRAJ, smjer=15.0, nagib=-0.12)
EA.spremi("EP25_Aerodrom_Kofer", KAM)
