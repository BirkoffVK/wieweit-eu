# EP26 KRUG 2 (22. 12., Geminijev pregled MP4): bijesan zalet i trk, 104 otvori u zadnji tren, 100 proleti i prokliže u
# kafić (A220); 104 stoji sjeverno od otvora, licem u profilu (prije leđima, tijelo u okviru); stropno svjetlo iznad stola slabije.
#   blender -b SC_06_Cafe_Interior.blend --python ep26_vrata_krug2.py -- spremi
# EP26 Vuci, ne guraj! (fond priča 26, Gemini krug 2 EP25). Kafić iznutra: staklena ulazna vrata otvaraju se PREMA VAN
# (zato ih 100 izvana ne može izgurati). 100 udari u staklo (A177) i trgne se (A206), gura svom snagom - stopala
# proklizavaju (A177). Odstupi, stav za zalet (A45 zamah), namig u kameru. 104 ustaje (A190, A05b), obiđe stol, stane
# uz vrata (izvan njegova puta) i iznutra gurne krilo van (A202); 100 projuri (A173), izvuče svoju stolicu (A214),
# sjedne preko puta nje (A05a, A191), panama nakrivljena - popravi je (A208) i kimne (A57). 104 se vrati oko stola,
# sjedne (A191) i sporo trepne u kameru (A189). Vrata se sama zatvore.
# 21. 12. (Kresimir, pregled _clean): likovi su prolazili jedan kroz drugoga i kroz stol, 100 je sjeo u stol (stolica se
# nije izvukla), film prespor -> putevi oko stola, 104 uz vrata sa strane, A214, korijen_pod_noge / korijen_na_sjedalo,
# sve kraće (~13 s umjesto 19,5 s).
# 21. 12. (Kresimir): 127 (uloga 104) okrenuta za 90° - ne sjede preko puta nego jedno kraj drugog (kut stola), da se
# obama vidi lice: njezina stolica sa sjeverne strane stola, licem prema jugu (kamera je jugoistočno). Do vrata ide
# zapadno između stolice 100 i susjednog stola, natrag istočno oko stola (na zapadu je tada 100 sa svojom stolicom).
#   blender -b SC_06_Cafe_Interior.blend --python ep26_vuci_ne_guraj.py -- spremi
import bpy, sys, math
from mathutils import Vector, Matrix
sys.path.insert(0, r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/blender/oglas/kompleti/")
import ep_alati as EA
from ep_alati import AN, lik3_lice, s
EA.OUT = r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/Video -2 krug/_rad/blender/"
scn, _ = EA.pocetak(40.0)                                                 # kraj se postavi na kraju (iz radnje)
INFO = lambda *a: print("EP26", *a)
O = EA.O
T = AN._kadrovi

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
staklo = lambda z=1.0: Vector((XV - 0.07, YC, z))                       # dlanovi pred vanjskom plohom stakla (x -3,445), ne u njemu

STOL = O["I_KU_Stol.003"]; ST100 = O["I_KU_Stolica.004"]; ST104 = O["I_KU_Stolica.005"]
# 21. 12.: tegla s grmom u kutu južno od vrata (x -3,31..-2,90, y -2,66..-2,29, 0,33 m) stoji točno gdje 104 gura krilo;
# tlo() je vraćao njezin vrh pa se 104 "popela" i istom visinom vozila natrag -> tegla van iz ove epizode
EA.sakrij("I_IN_GrmTegla.001")
# ploča stola x -1,35..-0,84, y -1,56..-1,05; stolica 100 zapadno (naslon x -1,70), stolica 104 sjeverno (licem na jug)
SC = STOL.matrix_world.translation
ST104.location = (SC.x, SC.y + (SC.x - ST100.location.x) + 0.08, ST104.location.z); ST104.rotation_euler.z = 0.0
Y104 = ST104.location.y                                                   # tu stolica 127 stoji i na kraju (primak samo do tu, ne u stol)
YTRK = YC - 0.08                                                          # staza trka: malo južnije od sredine otvora (104 je sjeverno)
for n_, e_ in (("SC06_Strop_-12", 14.0), ("SC06_Strop_7", 14.0), ("SC06_Strop_26", 14.0), ("SC06_Visilica_-10", 10.0)):
    sv = O[n_]; sv.data = sv.data.copy(); sv.data.energy = e_                 # v3: pod ispred stola bio je spaljen (stropna 70 W)
JUG = -2.08                                                               # staza 104 južno od stola (rub ploče -1,56)
ISTOK = -0.42                                                             # staza 104 istočno od stola (rub ploče -0,84, susjedna stolica x 0,29)
PROLAZ = ((-1.45, -0.72), (-1.95, -0.95), (-2.15, -1.20))                    # sjeverno od stola, između stolice 100 (x >= -1,79, y <= -1,15) i susjedne stolice, pa zapadno od stolice 100
O.get("I_KU_Stolica").location.y += 0.22                                      # susjedna stolica (ukras) malo sjevernije: prolaz 31 -> 53 cm

# ---------------- likovi ----------------
L100, r100 = EA.lik(100, EA.tlo(XV - 0.95, YC), (XV, YC, 0))
L104, r104 = EA.lik(104, EA.tlo(-0.3, -1.3), (-1.0, -1.3, 0))
AN.A04_sjedni(L104, ST104, 1, noge="na_rubu")
KAPA = O.get("L3_100_panama")
K = {}
kam = lambda: O["CAM_EP26_9x16"].matrix_world.translation.copy() if "CAM_EP26_9x16" in O else Vector((0.8, -3.6, 1.2))

# ---------------- 100: do vrata, udari u staklo, odbije se, gura ----------------
k = AN.A02_hoda(L100, [L100.matrix_world.translation.copy(), EA.tlo(XV - 0.64, YC)], 1, brzina=1.6)
k = AN.A177_gura_veliki_predmet(L100, staklo(0.95), k + 1, trajanje=0.45, napor=1.0); K["udar"] = k - T(0.3)
if KAPA:                                                                  # obod panama udari u staklo: kapa se zabaci i nakrivi
    KAPA["rot0"] = tuple(KAPA.rotation_euler)                             # (ostane tako do A208; obod više ne ulazi u staklo)
    KAPA.keyframe_insert("rotation_euler", frame=K["udar"] - 3); r0 = KAPA.rotation_euler.copy()
    KAPA.rotation_euler = (r0.x - math.radians(5), r0.y + math.radians(10), r0.z)   # blago nakrivljena (32° unatrag izgledalo je naopako)
    KAPA.keyframe_insert("rotation_euler", frame=K["udar"] + 1); AN._kapa_oko_glave(L100, KAPA, K["udar"] - 3, K["udar"] + 1)   # 23. 12.: oko središta kugle glave
    # v3: ključ je bio u komentaru, pa kapa nikad nije bila nakrivljena
k = AN.A206_trzne_se(L100, k + 1, trajanje=0.45, uzmak=0.3); K["odbije"] = k
k = AN.A02_hoda(L100, [L100.matrix_world.translation.copy(), EA.tlo(XV - 0.62, YC)], k + 1, brzina=1.6)
k = AN.A177_gura_veliki_predmet(L100, staklo(1.0), k + 1, trajanje=1.2, napor=1.3); K["gura"] = (K["odbije"] + 6, k)
EA.disi(L100, k, k + 4, seed=100)
# odstupi i stav za zalet
ZAL = EA.tlo(XV - 2.3, YTRK)                                              # dulji zalet
k = AN.A02_hoda(L100, [L100.matrix_world.translation.copy(), ZAL], k + 3, brzina=3.0)
k = AN.A20_okreni_se(L100, staklo(), k + 1, trajanje=0.5); K["okrenut"] = k

# ---------------- 104: čim se on odbije - odmakne se, ustane, obiđe stol s juga, stane uz vrata ----------------
k = K["udar"] + T(0.3)                                                     # reagira već na udar
EA.disi(L104, 1, k, seed=104)
k = AN.A190_odmakni_se_od_stola(L104, STOL, k, trajanje=0.4, dodatno=0.12)   # ruke ne ostanu pod pločom kad ustane
k = AN.A05b_ustaje(L104, k + 1, trajanje=0.7); K["104_ustala"] = k
k = AN.korijen_pod_noge(L104, k + 1)
scn.frame_set(k); P = L104.matrix_world.translation.copy()
k = AN.A20_okreni_se(L104, EA.tlo(*PROLAZ[0]), k + 1, trajanje=0.35)
NA_VRATIMA = EA.tlo(XV + 0.23, YC + 0.36)                                 # 22. 12.: sjeverno od otvora (klupa pod prozorom počinje na y -1,41)
#            prije: EA.tlo(XV + 0.22, YC - 0.53)                                 # južno od otvora, blizu krila (bez nagiba glavom u staklo); 100 prolazi y -1,92, ruke do -2,23
scn.frame_set(k); P = L104.matrix_world.translation.copy()
k = AN.A02_hoda(L104, [P] + [EA.tlo(*q) for q in PROLAZ] + [EA.tlo(-2.65, -1.56), NA_VRATIMA], k + 1, brzina=2.3, seed=104)
INFO("104 uz vrata z", round(NA_VRATIMA.z, 3))
GURNI = Vector((XV + 0.02, YC + 0.04, 1.15))                    # krilo između ručke i ruba, u visini prsa (rame 104 je 1,31 m: niže = sagne se glavom u staklo)
k = AN.A20_okreni_se(L104, GURNI, k + 1, trajanje=0.35); K["104_kod_vrata"] = k

# ---------------- zalet: bijesan trk; 104 otvori u zadnji tren, 100 proleti i prokliže u kafić (22. 12., Gemini) ----------------
k_z = max(K["okrenut"] + 3 + T(0.5), K["104_kod_vrata"] + 4 - T(0.45))
k_n = k_z - T(0.5); K["namig"] = k_n; K["zalet"] = k_z
EA.disi(L100, K["okrenut"], k_n, seed=103)
lik3_lice.namigni(r100, k_n, strana="L", trajanje=10, osmijeh=0.9)
k_z_kraj = AN.A45_skok_zamah(L100, k_z, trajanje=0.45)
AN.A173_trci(L100, [L100.matrix_world.translation.copy(), EA.tlo(XV + 0.5, YTRK), EA.tlo(XV + 2.0, YTRK)], k_z_kraj, brzina=2.4)
def kad_x(x, f):
    """prvi kadar na kojem je 100 prošao x"""
    while f < k_z_kraj + T(6.0):
        scn.frame_set(f)
        if L100.matrix_world.translation.x >= x: return f
        f += 1
    raise RuntimeError("100 ne dođe do x %.2f" % x)
kd_ = kad_x(XV - 1.6, k_z_kraj)                                            # krilo zamahne prije nego on dođe u njegov luk (0,72 m)
k_g = kd_ - int(T(0.8) * 0.45)
EA.disi(L104, K["104_kod_vrata"], k_g, seed=105)
kd, k104 = AN.A202_gurne_rukom(L104, GURNI, k_g, trajanje=0.8, dubina=0.05, drzi=0.0); K["otvara"] = kd
VR.keyframe_insert("rotation_euler", index=2, frame=kd - 2)               # krilo kreće pod šakom (dodir), pa van do -100°
VR.rotation_euler.z = math.radians(-8); VR.keyframe_insert("rotation_euler", index=2, frame=kd)
VR.rotation_euler.z = math.radians(-100); VR.keyframe_insert("rotation_euler", index=2, frame=kd + T(0.22))
K["klize"] = kad_x(XV + 0.25, kd)
K["klize_kraj"], k = AN.A220_proklizi(L100, K["klize"], duljina=0.95)

# ---------------- 100 projuri do svoje stolice, izvuče je, obiđe i sjedne ----------------
STR = ST100.matrix_world.translation                                      # stolica 100: naslon prema -x, stol prema +x
IZA = EA.tlo(STR.x - 0.40, STR.y - 0.34)                                  # iza stolice, sa strane vrata (jug)
scn.frame_set(k)
k = AN.A02_hoda(L100, [L100.matrix_world.translation.copy(), IZA], k + 2, brzina=2.0); K["kod_stolice"] = k
k = AN.A20_okreni_se(L100, STR, k + 1, trajanje=0.3)
kiz, k = AN.A214_izvuci_stolicu(L100, ST100, STOL, k + 1, trajanje=0.6); K["izvukao"] = kiz
INFO("100 izvukao stolicu (m)", L100["izvukao"])
scn.frame_set(k); PRED, _ = AN.tocka_pred(L100, ST100)
k = EA.sjedni(L100, ST100, k, brzina=2.0, stol=STOL, sjedanje=0.6, okret=0.4, preko=((PRED.x, IZA.y),), primakni=0.4)
K["sjeo"] = k
INFO("100 primak stolu (m)", L100["primak"])
VR.keyframe_insert("rotation_euler", index=2, frame=kd + T(1.2))          # vrata se sama zatvore kad je prošao
VR.rotation_euler.z = 0.0; VR.keyframe_insert("rotation_euler", index=2, frame=kd + T(2.4))

# ---------------- 104 natrag oko stola (jug, pa istok) na svoju stolicu sa sjeverne strane ----------------
k = max(k104 + 2, K["kod_stolice"])                                        # pusti ga da prokliže i skloni se s puta
EA.disi(L104, k104, k, seed=107)
k = AN.A20_okreni_se(L104, EA.tlo(-2.6, JUG - 0.15), k, trajanje=0.4)
scn.frame_set(k); PRED4, _ = AN.tocka_pred(L104, ST104)
k = EA.sjedni(L104, ST104, k, brzina=3.2, stol=None, sjedanje=0.7, okret=0.4, noge="na_rubu",
              preko=((-2.45, JUG - 0.27), (ISTOK - 0.33, JUG - 0.26), (ISTOK - 0.03, JUG - 0.02), (ISTOK, PRED4.y - 0.25), (ISTOK - 0.18, PRED4.y)), primakni=0.4)   # kutovi odrezani: okret 45° u dva koraka; K["104_sjela"] = k   # južnije: 100 tada izvlači stolicu (y -1,64)
scn.frame_set(k + 1); k = AN.A191_primakni_se_stolu(L104, STOL, k + 1, trajanje=0.4, najvise=max(0.0, ST104.location.y - Y104)); K["104_sjela"] = k
INFO("104 primak stolu (m)", L104["primak"])

# ---------------- 100 popravi kapu i kimne; 104 sporo trepne; kraj ----------------
k = K["sjeo"]
EA.disi(L100, k, k + T(0.25), seed=101)
k = AN.A208_popravi_kapu(L100, k + T(0.25), trajanje=0.8, kapa=KAPA); K["kapa"] = k
k = AN.A57_kimni(L100, k + 2, trajanje=0.4); K["kimne"] = k
k_t = max(K["104_sjela"] + 4, K["kimne"] + 3); K["treptaj"] = k_t
KRAJ = k_t + 30 + T(0.5)
scn.frame_end = KRAJ
EA.disi(L100, K["kimne"], KRAJ, seed=102)
EA.disi(L104, K["104_sjela"], KRAJ, seed=106)
AN.A189_spori_treptaj(L104, k_t)

# ---------------- pogledi i emocije ----------------
EA.pogledi(L100, [(staklo, 1, K["okrenut"]), (kam, K["okrenut"] + 1, K["namig"] + 12), (staklo, K["namig"] + 13, K["otvara"] + 6),
                  (lambda: STOL.matrix_world.translation + Vector((0, 0, 0.6)), K["klize"], K["klize_kraj"]),
                  (lambda: EA.oci(L104), K["sjeo"] + 2, K["kapa"] - 4), (lambda: EA.oci(L104), K["kapa"] + 1, K["kimne"] + 2),
                  (kam, K["kimne"] + 4, KRAJ)])
EA.pogledi(L104, [(lambda: EA.oci(L100), 1, K["104_ustala"] - 2), (staklo, K["104_ustala"] + 1, K["104_kod_vrata"] - 8),
                  (lambda: EA.oci(L100), K["104_kod_vrata"] - 7, K["otvara"] + 4),   # uz vrata gleda njega kroz staklo (glava ne ide u staklo)
                  (lambda: EA.oci(L100), K["otvara"] + 5, K["treptaj"] - 1), (kam, K["treptaj"], KRAJ)], udio=0.6)
EA.pogledi(L104, [(kam, K["104_kod_vrata"] - 26, K["104_kod_vrata"] + 8)], udio=1.0)   # v3: na putu do vrata okrene se kameri ("vidi ti njega"), ne samo potiljak
EA.emocije(L100, [("zadovoljan", 1), ("iznenadjen", K["udar"]), ("ljut", K["odbije"]), ("ljut", K["okrenut"]),
                  ("veseo", K["namig"]), ("ljut", K["namig"] + 11), ("iznenadjen", K["klize"] - 3), ("zadovoljan", K["kapa"])], KRAJ)
EA.emocije(L104, [("neutralan", 1), ("iznenadjen", K["udar"]), ("veseo", K["odbije"] + 6), ("znatizeljan", K["104_ustala"]),
                  ("veseo", K["otvara"]), ("zadovoljan", K["104_sjela"])], KRAJ)
EA.zagladi([L100, L104], KRAJ, glavni=L100)
INFO("kadrovi", K, "KRAJ", KRAJ, "s", round(KRAJ / AN._fps(), 1))

KAM = EA.kamera("EP26", [L100, L104, VR], KRAJ, smjer=70.0, nagib=-0.14)
EA.spremi("EP26_Kafic_Vrata", KAM)
