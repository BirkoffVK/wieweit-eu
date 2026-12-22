# EP26 Vuci, ne guraj! (fond priča 26, Gemini krug 2 EP25). Kafić iznutra: staklena ulazna vrata otvaraju se PREMA VAN
# (zato ih 100 izvana ne može izgurati). 100 udari u staklo (A177) i trgne se (A206), gura svom snagom - stopala
# proklizavaju (A177). Odstupi, stav za zalet (A45 zamah), namig u kameru. 104 ustaje (A190, A05b), priđe i iznutra
# gurne vrata van (A202); 100 projuri (A173) i sjedne na stolicu preko puta njezine (A05a, A191), panama nakrivljena -
# popravi je (A208) i kimne (A57). 104 se vrati, sjedne i sporo trepne u kameru (A189). Vrata se sama zatvore.
#   blender -b SC_06_Cafe_Interior.blend --python ep26_vuci_ne_guraj.py -- spremi
import bpy, sys, math
from mathutils import Vector, Matrix
sys.path.insert(0, r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/blender/oglas/kompleti/")
import ep_alati as EA
from ep_alati import AN, lik3_lice, s
scn, KRAJ = EA.pocetak(19.5)
INFO = lambda *a: print("EP26", *a)
O = EA.O

# ---------------- vrata (lokalno): šarka na y = -1,56, krilo prema -y, otvara se van (-x) ----------------
XV, YC, SIR, VIS = -3.43, -1.92, 0.72, 1.75
SARKA = Vector((XV, YC + SIR / 2, 0.0))
VR = EA.kutija("EP26_Vrata", (0.03, SIR, VIS), SARKA, EA.mat("EP26_Staklo", (0.75, 0.9, 0.95), 0.05, alfa=0.25), ishodiste=(0, 0.5, -0.5))
for i, (dim, loc) in enumerate((((0.05, 0.06, VIS), (0, -0.03, 0)), ((0.05, 0.06, VIS), (0, -SIR + 0.03, 0)),
                                ((0.05, SIR, 0.08), (0, -SIR / 2, 0)), ((0.05, SIR, 0.08), (0, -SIR / 2, VIS - 0.08)))):
    o = EA.kutija("EP26_Vrata_Okvir_%d" % i, dim, loc, (0.15, 0.45, 0.3), hrap=0.5); o.parent = VR
o = EA.kutija("EP26_Vrata_Rucka", (0.1, 0.03, 0.3), (-0.04, -SIR + 0.1, 0.85), (0.8, 0.8, 0.82), hrap=0.3); o.parent = VR
EA.kutija("EP26_Plocnik", (3.0, 3.0, 0.02), (XV - 1.5, YC, -0.02), (0.6, 0.6, 0.62))
VR.rotation_euler.z = 0.0; EA.kljuc(VR, 1, "rotation_euler")
staklo = lambda z=1.0: Vector((XV - 0.03, YC, z))

STOL = O["I_KU_Stol.003"]; ST100 = O["I_KU_Stolica.004"]; ST104 = O["I_KU_Stolica.005"]

# ---------------- likovi ----------------
L100, r100 = EA.lik(100, EA.tlo(XV - 0.95, YC), (XV, YC, 0))
L104, r104 = EA.lik(104, EA.tlo(-0.3, -1.3), (-1.0, -1.3, 0))
AN.A04_sjedni(L104, ST104, 1, noge="na_rubu")
KAPA = O.get("L3_100_panama"); KAPA["rot0"] = tuple(KAPA.rotation_euler) if KAPA else None
K = {}
kam = lambda: O["CAM_EP26_9x16"].matrix_world.translation.copy() if "CAM_EP26_9x16" in O else Vector((0.8, -3.6, 1.2))

# 100: do vrata, udari u staklo, odbije se
k = AN.A02_hoda(L100, [L100.matrix_world.translation.copy(), EA.tlo(XV - 0.42, YC)], 1, brzina=1.3)
k = AN.A177_gura_veliki_predmet(L100, staklo(0.95), k + 1, trajanje=0.6, napor=0.6); K["udar"] = k - AN._kadrovi(0.4)
k = AN.A206_trzne_se(L100, k + 1, trajanje=0.6, uzmak=0.3); K["odbije"] = k
k = AN.A02_hoda(L100, [L100.matrix_world.translation.copy(), EA.tlo(XV - 0.36, YC)], k + 2, brzina=1.0)
k = AN.A177_gura_veliki_predmet(L100, staklo(1.0), k + 1, trajanje=2.2, napor=1.6); K["gura"] = (K["odbije"] + 10, k)
EA.disi(L100, k, k + 8, seed=100)
# odstupi tri koraka i stav za zalet
P = L100.matrix_world.translation.copy(); ZAL = EA.tlo(XV - 1.45, YC)
k = AN.A02_hoda(L100, [P, ZAL], k + 9, brzina=1.0)
k = AN.A20_okreni_se(L100, staklo(), k + 1, trajanje=0.8); K["okrenut"] = k
k_n = k + 4; lik3_lice.namigni(r100, k_n, strana="L", trajanje=14, osmijeh=0.9); K["namig"] = k_n
k_z = AN.A45_skok_zamah(L100, k_n + 10, trajanje=0.8); K["zalet"] = k_n + 10

# 104: ustane, priđe vratima (strana šarke), gurne krilo van
EA.disi(L104, 1, s(4.5), seed=104)
k = AN.A190_odmakni_se_od_stola(L104, STOL, s(4.5)); k = AN.A05b_ustaje(L104, k + 1); K["104_ustala"] = k
NA_VRATIMA = EA.tlo(XV + 0.62, YC + 0.38)
k = AN.A02_hoda(L104, [L104.matrix_world.translation.copy(), NA_VRATIMA], k + 1, brzina=1.0)
k = AN.A20_okreni_se(L104, staklo(), k + 1, trajanje=0.6)
EA.disi(L104, k, k_z - 6, seed=105)
kd, k104 = AN.A202_gurne_rukom(L104, Vector((XV + 0.02, YC - 0.12, 0.95)), k_z - 6, trajanje=0.8, dubina=0.12, drzi=0.05); K["otvara"] = kd
# krilo: van do -100°, kasnije se samo zatvori
VR.keyframe_insert("rotation_euler", index=2, frame=kd)
VR.rotation_euler.z = math.radians(-100); VR.keyframe_insert("rotation_euler", index=2, frame=kd + AN._kadrovi(0.45))
# 100 projuri kroz vrata i sjedne
k = EA.sjedni(L100, ST100, kd - 2, trci=True, brzina=1.4, stol=STOL, sjedanje=0.6, okret=0.3); K["sjeo"] = k
if KAPA:
    KAPA.keyframe_insert("rotation_euler", frame=k - 12); r0 = KAPA.rotation_euler.copy()
    KAPA.rotation_euler = (r0.x + math.radians(14), r0.y + math.radians(20), r0.z); KAPA.keyframe_insert("rotation_euler", frame=k - 4)
EA.disi(L100, k, k + s(0.5), seed=101)
k = AN.A208_popravi_kapu(L100, k + s(0.5), trajanje=1.1, kapa=KAPA); K["kapa"] = k
k = AN.A57_kimni(L100, k + 4, trajanje=0.5); K["kimne"] = k
EA.disi(L100, k, KRAJ, seed=102)
VR.keyframe_insert("rotation_euler", index=2, frame=K["sjeo"] + s(0.3))
VR.rotation_euler.z = 0.0; VR.keyframe_insert("rotation_euler", index=2, frame=K["sjeo"] + s(1.8))
# 104 natrag na svoju stolicu, sporo trepne u kameru
k = EA.sjedni(L104, ST104, k104 + s(0.8), stol=STOL); K["104_sjela"] = k
EA.disi(L104, k, KRAJ, seed=106)
k_t = max(k + 6, K["kimne"] + 4); AN.A189_spori_treptaj(L104, k_t); K["treptaj"] = k_t

# ---------------- pogledi i emocije ----------------
EA.pogledi(L100, [(staklo, 1, K["okrenut"]), (kam, K["okrenut"] + 1, K["namig"] + 14), (staklo, K["namig"] + 15, K["otvara"] + 6),
                  (lambda: EA.oci(L104), K["sjeo"] + 2, K["kapa"] - 4), (lambda: EA.oci(L104), K["kapa"] + 1, K["kimne"] + 2),
                  (kam, K["kimne"] + 4, KRAJ)])
EA.pogledi(L104, [(lambda: EA.oci(L100), 1, K["104_ustala"] - 2), (staklo, K["104_ustala"] + 1, K["otvara"] + 4),
                  (lambda: EA.oci(L100), K["otvara"] + 5, K["treptaj"] - 1), (kam, K["treptaj"], KRAJ)], udio=0.6)
EA.emocije(L100, [("zadovoljan", 1), ("iznenadjen", K["udar"]), ("ljut", K["odbije"]), ("fokus", K["okrenut"]),
                  ("veseo", K["namig"]), ("fokus", K["namig"] + 14), ("iznenadjen", K["otvara"]), ("zadovoljan", K["kapa"])], KRAJ)
EA.emocije(L104, [("neutralan", 1), ("iznenadjen", K["udar"]), ("veseo", K["odbije"] + 10), ("znatizeljan", K["104_ustala"]),
                  ("veseo", K["otvara"]), ("zadovoljan", K["104_sjela"])], KRAJ)
EA.zagladi([L100, L104], KRAJ, glavni=L100)
INFO("kadrovi", K)

KAM = EA.kamera("EP26", [L100, L104, VR], KRAJ, smjer=70.0, nagib=-0.14)
EA.spremi("EP26_Kafic_Vrata", KAM)
