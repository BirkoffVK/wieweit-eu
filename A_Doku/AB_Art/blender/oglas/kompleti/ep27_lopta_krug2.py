# EP27 KRUG 2 (21. 12., Geminijev pregled MP4): likovi razmaknuti (mali bliže kući, cura bliže rubniku - ne zaklanjaju se),
# kamera 30° prema njima (smjer 85), češer dalje od drveta, bacanje s duljim zamahom (1,2 s) i vidljivim letom pokraj
# lopte, autobus 2 s kasnije; kraj: mali ruke gore + dva poskoka s loptom + uši, cura za autobusom, spori treptaj, veselo.
# Izvorna ep27_autobus_pomaze.py ostaje. Izlaz Video -2 krug/_rad/blender.
# EP27 Autobus pomaže (fond priča 27, Gemini krug 2 EP26). Ulica: 903 baci loptu, zapne u grani drveta nad cestom
# (Gemini: balon - balon s helijem ne pada, pa je lopta; 20. 12.). 903 uzalud poskakuje (A209). 104 se propne (A187) i
# posegne (A179) - prekratko; digne češer (A147), namigne i baci ga (A182) - promašaj. Autobus u prolazu krovom očeše
# vrh grane, grana se strese, lopta padne 903 u ruke; 903 slavi (A14) i mrda ušima, 104 pogleda za autobusom i sporo
# trepne u kameru (A189).
# 21. 12. (Kresimir, Video -2 krug): finalno drvo FP019 i lopta FP020 (r 0,18); 903 na početku drži loptu objema
# rukama (A146), baci je visoko lukom (let 1 s), lopta lagano odskoči u lišću i zapne.
#   blender -b SC_01_City_Bus_Stop.blend --python ep27_autobus_pomaze.py -- spremi
import bpy, sys, math
from mathutils import Vector, Matrix, Quaternion
sys.path.insert(0, r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/blender/oglas/kompleti/")
import ep_alati as EA
from ep_alati import AN, lik3_lice, s
EA.OUT = r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/Video -2 krug/_rad/blender/"
BRZE = 30                                                                 # 29. 12. (Kresimir): hod po kamen bio je usporen (2,5 s za 1 m); dvaput brži, sve iza njega i autobus 30 sličica ranije
scn, KRAJ = EA.pocetak(18.5 - BRZE / 24.0)
INFO = lambda *a: print("EP27", *a)
O = EA.O
X0 = 14.0
Z0 = EA.tlo(X0, -0.6).z
INFO("tlo", round(Z0, 3), "rub", round(EA.tlo(X0, -1.2).z, 3))

# ---------------- drvo s granom nad cestom, lopta, češer (lokalno) ----------------
EA.valjak("EP27_Deblo", 0.14, 3.0, (X0 + 0.3, 0.2, Z0), (0.45, 0.3, 0.18), r2=0.1)
EA.kugla("EP27_Krosnja", 1.5, (X0 + 0.3, 0.2, Z0 + 4.1), (0.3, 0.6, 0.25), skala=(1, 1, 0.8))
KORIJEN_GRANE = Vector((X0 + 0.3, -0.2, Z0 + 3.2)); VRH_GRANE = Vector((X0, -4.3, Z0 + 2.35))
d = VRH_GRANE - KORIJEN_GRANE
GR = EA.valjak("EP27_Grana", 0.07, d.length, KORIJEN_GRANE, (0.45, 0.3, 0.18), r2=0.03, os="Y")
GR.rotation_mode = "QUATERNION"; GR.rotation_quaternion = Vector((0, 1, 0)).rotation_difference(d.normalized())
GR.rotation_mode = "XYZ"; R0 = GR.rotation_euler.copy(); EA.kljuc(GR, 1, "rotation_euler")
for i, t in enumerate((0.35, 0.6, 0.85)):
    EA.kugla("EP27_Lisce_%d" % i, 0.32, (0, t * d.length, 0.12), (0.3, 0.62, 0.25), skala=(1, 1.3, 0.6)).parent = GR
T_LOPTA = 0.78; R_L = 0.18                                                # lopta zapne nad rubnikom (FP020, r 0,18)
na_grani = lambda: GR.matrix_world @ Vector((0, T_LOPTA * d.length, 0.05 + R_L))
LOPTA = EA.kugla("EP27_Lopta", R_L, (0, 0, 0), (0.9, 0.12, 0.1), hrap=0.35)
CES = EA.kugla("EP27_Ceser", 0.06, EA.tlo(X0 + 0.75, -1.25) + Vector((0, 0, 0.06)), (0.4, 0.25, 0.12), skala=(1, 1, 1.4))   # 21. 12. (Gemini 2): češer ispred cure (prema kameri) - ne okreće leđa dok ga diže

# ---------------- autobus: dolazi iz dubine (-x) i prođe (8 m/s) ----------------
BUS = O["Autobus"]; BUS.location.z += Z0 + 0.004                          # 29. 12.: čista scena ima jednu plohu na visini pločnika (Z0), pa i autobus vozi po njoj
KOT = [o for o in O if o.name.startswith("AB_Kotac")]; r_kot = 0.17 * BUS.scale.x
K_DODIR = s(14.0) - BRZE; V = 8.0 / AN._fps(); X_DOD = X0 - 3.87
x_bus = lambda f: X_DOD + V * (f - K_DODIR)
for f in range(1, KRAJ + 1, 2):
    BUS.location.x = x_bus(f); BUS.keyframe_insert("location", index=0, frame=f)
    for k in KOT: k.rotation_euler.y = (x_bus(f) - x_bus(1)) / r_kot; k.keyframe_insert("rotation_euler", index=1, frame=f)
for j, a in enumerate((0, -7, 5, -3, 2, 0)):                               # grana se strese
    GR.rotation_euler = (R0.x + math.radians(a), R0.y, R0.z); GR.keyframe_insert("rotation_euler", frame=K_DODIR + j * 4)

# ---------------- likovi ----------------
L903, r903 = EA.lik(903, EA.tlo(X0 + 0.15, -0.2), (X0 + 0.15, -2.0, Z0 + 1.0))
L104, r104 = EA.lik(104, EA.tlo(X0 - 1.0, -0.2), (X0, -1.0, 0))
kam = lambda: O["CAM_EP27_9x16"].matrix_world.translation.copy() if "CAM_EP27_9x16" in O else Vector((X0 + 5.0, 2.5, 1.4))
bus = lambda: BUS.matrix_world.translation + Vector((0, 0, 1.5))
K = {}
# 903 baci loptu - zapne
K_B = s(1.0)                                                              # 21. 12.: drži loptu objema rukama, pa baci
AN.A146_nosi_predmet(L903, LOPTA, 1, K_B, gore=0.05)                      # 29. 12.: lopta je bila 4 cm ispod poda
scn.frame_set(K_B); AN._osvjezi(); P_B = LOPTA.location.copy()
fo, fp_, k = AN.A182_baci(L903, LOPTA, na_grani(), K_B, trajanje=0.9, odskok=0.0, kotrljanje=0.0)
AN._sake_mirno(L903, k); AN._postavi_stanje(L903, L="prazno", R="prazno"); L903.pop("drzi", None)
scn.frame_set(K_B + 4); AN._osvjezi(); P4 = LOPTA.location.copy()
for j in range(4):                                                        # iz obje ruke u desnu (bez skoka)
    LOPTA.location = P_B.lerp(P4, j / 4); LOPTA.keyframe_insert("location", frame=K_B + j)
for f in range(fo + 1, fp_ + 30):                                         # A182 let zamijeni: visoki luk 1 s
    for put in ("location", "rotation_quaternion"):
        try: LOPTA.keyframe_delete(put, frame=f)
        except Exception: pass
scn.frame_set(fo); AN._osvjezi(); P0 = LOPTA.location.copy(); C = na_grani()
N = AN._kadrovi(1.0); Tt = N / AN._fps(); g = Vector((0, 0, -9.81)); v0 = (C - P0 - 0.5 * g * Tt * Tt) / Tt
q = LOPTA.rotation_quaternion.copy(); os_ = Vector((1, 0.3, 0.2)).normalized()
for i in range(1, N + 1):
    tt = i / AN._fps(); LOPTA.location = P0 + v0 * tt + 0.5 * g * tt * tt; LOPTA.keyframe_insert("location", frame=fo + i)
    q = Quaternion(os_, 0.3) @ q; LOPTA.rotation_quaternion = q; LOPTA.keyframe_insert("rotation_quaternion", frame=fo + i)
fz = fo + N
for j, dz in enumerate((0.07, 0.1, 0.06, 0.0, 0.025, 0.0)):              # lagano odskoči u lišću i zapne
    LOPTA.location = C + Vector((0, 0, dz)); LOPTA.keyframe_insert("location", frame=fz + 2 + j * 2)
fp = fz + 12; K["zapela"] = fp
LOPTA.location = C; LOPTA.keyframe_insert("location", frame=fp)
k = AN.A209_poskakuje(L903, fp + 2, puta=3, visina=0.2, skok=0.42, ruke="gore"); K["poskoci"] = k
K13 = max(s(4.0), k + 3)
EA.disi(L903, k, K13, seed=904)
k = AN.A13_razocaranje(L903, K13, trajanje=1.3); K["903_tuzan"] = k
EA.disi(L903, k, K_DODIR + 2, seed=905)
# 104: pokušaj 1 - propne se i posegne
P = L104.matrix_world.translation.copy()
k = AN.A02_hoda(L104, [P, EA.tlo(X0 - 0.4, -0.85)], s(1.3), brzina=1.2)
k = AN.A20_okreni_se(L104, na_grani(), k + 1, trajanje=0.5)
kp = k + 2; AN.A187_propni_se(L104, kp, trajanje=0.35, do=kp + AN._kadrovi(1.4)); K["propne"] = kp
k, fali = AN.A179_posegni(L104, na_grani(), kp + 3, trajanje=1.5); INFO("fali cm", fali)
k = AN.A13_razocaranje(L104, max(k, kp + AN._kadrovi(1.8)) + 2, trajanje=1.2); K["104_razoc"] = k
# pokušaj 2 - češer
k = AN.A20_okreni_se(L104, CES.location, k + 2, trajanje=0.6)
cilj = CES.location - (CES.location - L104.matrix_world.translation).normalized() * 0.32; cilj.z = Z0      # 29. 12.: na tlo, ne na visinu kamena
k = AN.A02_hoda(L104, [L104.matrix_world.translation.copy(), cilj], k + 1, brzina=2.0)
k = AN.A20_okreni_se(L104, CES.location, k + 1, trajanje=0.3)
k = AN.A147_podigni_predmet(L104, CES, k + 1, trajanje=1.0); K["ceser"] = k
k = AN.A20_okreni_se(L104, na_grani(), k + 1, trajanje=0.5)
k_n = k + 3; lik3_lice.namigni(r104, k_n, strana="L", trajanje=12, osmijeh=0.8); K["namig"] = k_n
fo, fp, k = AN.A182_baci(L104, CES, EA.tlo(X0 + 0.9, 1.4), k_n + 12, trajanje=1.2, odskok=0.0, kotrljanje=0.0); K["baci"] = fo   # dulji zamah
for f in range(fo + 1, k + 60):                                           # let zamijeni: visoko, tik pokraj lopte (promašaj), pa na tlo
    for put in ("location", "rotation_euler", "rotation_quaternion"):
        try: CES.keyframe_delete(put, frame=f)
        except Exception: pass
scn.frame_set(fo); AN._osvjezi(); P0 = CES.location.copy()
M = na_grani() + Vector((0.45, 0.2, -0.1)); t1 = 0.7; g = Vector((0, 0, -9.81)); v0 = (M - P0 - 0.5 * g * t1 * t1) / t1
i = 1
while i < 200:
    tt = i / AN._fps(); pc = P0 + v0 * tt + 0.5 * g * tt * tt
    if tt > t1:
        zt = max(Z0, EA.tlo(pc.x, pc.y).z) + 0.06
        if pc.z <= zt: pc.z = zt; CES.location = pc; CES.keyframe_insert("location", frame=fo + i); break
    CES.location = pc; CES.keyframe_insert("location", frame=fo + i); i += 1
K["kamen_pao"] = fo + i; k = max(k, fo + i)
AN._postavi_stanje(L104, L="prazno", R="prazno"); L104.pop("drzi", None)
k = AN.A13_razocaranje(L104, k + 2, trajanje=1.2); K["104_promasaj"] = k
EA.disi(L104, k, KRAJ, seed=104)
# autobus strese granu: lopta padne 903 u ruke
k_pad = K_DODIR + 3
scn.frame_set(k_pad); AN._osvjezi(); L0 = na_grani()
scn.frame_set(k_pad + 10); AN._osvjezi(); ruke = EA.oci(L903) - AN._naprijed_lika(L903) * -0.18 - Vector((0, 0, 0.12))
for f in range(k_pad, k_pad + 13):
    u = (f - k_pad) / 12.0; LOPTA.location = L0.lerp(Vector((ruke.x, ruke.y, L0.z)), u) - Vector((0, 0, (L0.z - ruke.z) * u * u)) \
        + Vector((0, 0, 0.6 * 6.75 * u * u * (1 - u)))                    # v3: vrh luka je tek iza cure (prije je lopta padala uz njezin potiljak)
    LOPTA.keyframe_insert("location", frame=f)
K["uhvati"] = k_pad + 12
k = AN.A14_pobjeda(L903, K["uhvati"] + 1, trajanje=1.6)
k = AN.A209_poskakuje(L903, k + 1, puta=2, visina=0.18, skok=0.42, ruke="gore"); K["poskoci_kraj"] = k   # jača završnica
AN.A182b_u_saci(L903, LOPTA, K["uhvati"] + 1, KRAJ, ruka="R")
lik3_lice.mrdni_usima(r903, K["uhvati"] + 8); lik3_lice.mrdni_usima(r903, k + 4); K["usi"] = k + 4
EA.disi(L903, k, KRAJ, seed=906)
k_t = K["uhvati"] + s(1.6); AN.A189_spori_treptaj(L104, k_t); K["treptaj"] = k_t

# ---------------- pogledi i emocije ----------------
lop = lambda: LOPTA.matrix_world.translation.copy()
EA.pogledi(L903, [(lop, 1, K["903_tuzan"] - 2), (lambda: EA.oci(L104), K["903_tuzan"] + 2, K["baci"] - 4), (lop, K["baci"] - 3, K_DODIR - 10),
                  (bus, K_DODIR - 9, k_pad - 1), (lop, k_pad, K["uhvati"] + 6), (lambda: EA.oci(L104), K["uhvati"] + 8, K["usi"] - 2), (kam, K["usi"], KRAJ)])
EA.pogledi(L104, [(lop, 1, K["104_razoc"] - 4), (lambda: EA.oci(L903), K["104_razoc"] - 3, K["104_razoc"] + 6), (lambda: CES.matrix_world.translation, K["104_razoc"] + 8, K["ceser"]),
                  (lop, K["ceser"] + 2, K["namig"] - 1), (kam, K["namig"], K["namig"] + 10), (lop, K["namig"] + 11, K_DODIR - 10),
                  (bus, K_DODIR - 9, K["uhvati"] + 2), (lambda: EA.oci(L903), K["uhvati"] + 3, K["treptaj"] - 8), (bus, K["treptaj"] - 7, K["treptaj"] - 1), (kam, K["treptaj"], KRAJ)], udio=0.6)
EA.emocije(L104, [("iznenadjen", 1), ("fokus", K["propne"] - 6), ("razocaran", K["104_razoc"] - 10), ("fokus", K["ceser"] - 10),
                  ("veseo", K["namig"]), ("razocaran", K["baci"] + 6), ("iznenadjen", K_DODIR), ("zadovoljan", K["treptaj"] - 6), ("veseo", K["treptaj"] + 14)], KRAJ)
EA.emocije(L903, [("iznenadjen", 1), ("razocaran", K["zapela"] + 4), ("znatizeljan", K["ceser"]), ("razocaran", K["baci"] + 8),
                  ("iznenadjen", K_DODIR), ("odusevljen", K["uhvati"])], KRAJ)
EA.zagladi([L104, L903], KRAJ, glavni=L104)
INFO("kadrovi", K, "KRAJ", KRAJ)

KAM = EA.kamera("EP27", [L104, L903, LOPTA], KRAJ, smjer=85.0, nagib=-0.05)        # 21. 12. (Gemini): 30° prema likovima (bilo 115)
import finalni; finalni.povezi()                                         # 21. 12.: finalni modeli (KATALOG_FINALNIH.md)
EA.spremi("EP27_Ulica_Lopta", KAM)
