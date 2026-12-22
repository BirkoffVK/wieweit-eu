# EP31 Pojačanje za stolom (fond priča 31, Gemini krug 2 EP30). Terasa: 104 i 903 za stolom, pred 104 kroasan. Golub
# sleti na stol i bulji u 104; na zidiću sjede još tri. 104 ga otjera mahom (A18), golub odleti i vrati se. 104 poklopi
# kroasan staklenim zvonom (A213) - zadovoljna (umjesto namiga, napomena u fondu). Golub se okrene zidiću i kimne: sva
# tri slete na stol. 104 digne zvono (A213) i preda kroasan, golubovi kljucaju. 903 se smije (A12), 104 sporo trepne u
# kameru (A189). Golubovi, zvono i kroasan su lokalni.
#   blender -b SC_03_Cafe_Terrace.blend --python ep31_pojacanje_za_stolom.py -- spremi
import bpy, sys, math
from mathutils import Vector, Matrix
sys.path.insert(0, r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/blender/oglas/kompleti/")
import ep_alati as EA
from ep_alati import AN, lik3_lice, s
scn, KRAJ = EA.pocetak(16.5)
INFO = lambda *a: print("EP31", *a)
O = EA.O
STOL = O["I_UL_StolCetvrtasti.001"]; ZT = 0.93
TERASA = O["I_UL_Terasa"]                                                # zidić s golubovima (ostaje u _clean)
EA.sakrij("I_EK_Telefon")

# ---------------- kroasan, stakleno zvono ----------------
KR = EA.kugla("EP31_Kroasan", 0.045, (0.97, -3.1, ZT + 0.03), (0.85, 0.55, 0.22), skala=(1.0, 2.0, 0.7), hrap=0.5)
for i, sy in enumerate((-1, 1)):
    v = EA.kugla("EP31_Kroasan_Rog_%d" % i, 0.03, (0.025, sy * 0.075, -0.008), (0.8, 0.5, 0.2), skala=(1.0, 1.3, 0.8), hrap=0.5); v.parent = KR
STAKLO = EA.mat("EP31_Staklo", (0.85, 0.93, 1.0), 0.05, alfa=0.25)
ZV = EA.kugla("EP31_Zvono", 0.11, (0.0, 0.0, 0.0), STAKLO, skala=(1.0, 1.0, 1.25))
ZV.data.transform(Matrix.Translation((0, 0, 0)))
import bmesh
bm = bmesh.new(); bm.from_mesh(ZV.data); bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.z < -0.002], context="VERTS")
bm.to_mesh(ZV.data); bm.free()
ZV.location = (1.0, -2.87, ZT + 0.003)
EA.kugla("EP31_Zvono_Rucka", 0.018, (0, 0, 0.145), (0.75, 0.82, 0.88), hrap=0.2).parent = ZV
ZV0 = ZV.location.copy(); EA.kljuc(ZV, 1, "location")

# ---------------- golubovi ----------------
SIVA, PLAVA, ZELENA = (0.48, 0.5, 0.56), (0.36, 0.4, 0.5), (0.3, 0.5, 0.42)
def golub(ime, loc, kut):
    G = EA.kugla(ime, 0.065, loc, SIVA, skala=(0.85, 1.45, 0.85), hrap=0.7)
    G.data.transform(Matrix.Translation((0, 0, 0.075)))
    vrat = EA.kugla(ime + "_Vrat", 0.04, (0, 0.06, 0.12), ZELENA, hrap=0.4); vrat.parent = G
    gl = EA.kugla(ime + "_Glava", 0.036, (0, 0.085, 0.165), PLAVA, hrap=0.6); gl.parent = G
    EA.valjak(ime + "_Kljun", 0.008, 0.03, (0, 0.03, 0.0), (0.9, 0.75, 0.45), r2=0.002, os="Y").parent = gl
    for sx in (-1, 1):
        EA.kugla(ime + "_Oko_%d" % sx, 0.007, (sx * 0.025, 0.018, 0.012), (0.95, 0.45, 0.1), hrap=0.3).parent = gl
        k = EA.kugla(ime + "_Krilo_%d" % sx, 0.05, (sx * 0.05, -0.01, 0.1), PLAVA, skala=(0.3, 1.4, 0.6), hrap=0.7); k.parent = G
        EA.valjak(ime + "_Noga_%d" % sx, 0.006, 0.03, (sx * 0.025, 0.01, 0.0), (0.85, 0.35, 0.35)).parent = G
    EA.kugla(ime + "_Rep", 0.04, (0, -0.12, 0.07), PLAVA, skala=(1.0, 1.4, 0.25), hrap=0.7).parent = G
    G.rotation_euler.z = kut; EA.kljuc(G, 1, "location", "rotation_euler")
    gl.rotation_euler.x = 0.0; EA.kljuc(gl, 1, "rotation_euler")
    for sx in (-1, 1):
        kr = O[ime + "_Krilo_%d" % sx]; kr.rotation_euler.y = 0.0; EA.kljuc(kr, 1, "rotation_euler")
    return G
kut_do = lambda a, b: math.atan2(-(b.x - a.x), (b.y - a.y))
def okreni(G, cilj, f, traj=6):
    G.keyframe_insert("rotation_euler", index=2, frame=f)
    G.rotation_euler.z = kut_do(G.location, Vector(cilj)); G.keyframe_insert("rotation_euler", index=2, frame=f + traj)
def mahni_krilima(G, k0, k1, korak=3):
    for f in range(k0, k1 + 1, korak):
        a = 1.1 if ((f - k0) // korak) % 2 == 0 else -0.2
        for sx in (-1, 1):
            kr = O[G.name + "_Krilo_%d" % sx]; kr.rotation_euler.y = sx * a; kr.keyframe_insert("rotation_euler", index=1, frame=f)
    for sx in (-1, 1):
        kr = O[G.name + "_Krilo_%d" % sx]; kr.rotation_euler.y = 0.0; kr.keyframe_insert("rotation_euler", index=1, frame=k1 + 2)
def leti(G, cilj, k0, k1, visina=0.6, gleda=None):
    A = G.location.copy(); B = Vector(cilj)
    okreni(G, B, k0 - 3, 3); G.keyframe_insert("location", frame=k0)
    for i in range(1, 9):
        u = i / 8; G.location = A.lerp(B, u) + Vector((0, 0, visina * math.sin(math.pi * u))); G.keyframe_insert("location", frame=round(k0 + u * (k1 - k0)))
    mahni_krilima(G, k0, k1)
    if gleda is not None: okreni(G, gleda, k1 + 2, 5)
    return k1
def kimni(G, f, puta=2, kut=0.5, korak=5):
    gl = O[G.name + "_Glava"]; gl.keyframe_insert("rotation_euler", index=0, frame=f)
    for i in range(puta):
        gl.rotation_euler.x = -kut; gl.keyframe_insert("rotation_euler", index=0, frame=f + korak * (2 * i + 1))
        gl.rotation_euler.x = 0.0; gl.keyframe_insert("rotation_euler", index=0, frame=f + korak * (2 * i + 2))
    return f + korak * 2 * puta

# ---------------- likovi ----------------
L104, r104 = EA.lik(104, EA.tlo(0.3, -3.02), (1.1, -3.02, 0))
AN.A04_sjedni(L104, O["I_UL_Stolica.005"], 1)
L903, r903 = EA.lik(903, EA.tlo(1.9, -3.02), (1.1, -3.02, 0))
AN.A04_sjedni(L903, O["I_UL_Stolica.004"], 1)
SAL = O["I_UL_Salica.003"]
P104 = EA.oci(L104)
G1 = golub("EP31_Golub_1", (3.6, -6.5, 2.4), 0.0)
ZID = [Vector((0.75, -4.02, 0.926)), Vector((1.05, -4.0, 0.926)), Vector((1.35, -4.03, 0.926))]
GZ = [golub("EP31_Golub_%d" % (i + 2), p, kut_do(p, Vector((1.0, -3.0, 0)))) for i, p in enumerate(ZID)]
NA_STOLU = [Vector((1.13, -2.84, ZT)), Vector((1.3, -2.87, ZT)), Vector((1.3, -3.19, ZT))]
G1_STOL = Vector((1.15, -3.13, ZT))
kam = lambda: O["CAM_EP31_9x16"].matrix_world.translation.copy() if "CAM_EP31_9x16" in O else Vector((2.2, -7.5, 1.5))
K = {}
EA.disi(L104, 1, s(2.6), seed=104); EA.disi(L903, 1, KRAJ, seed=903)
# 1. golub sleti i bulji
K["sleti"] = leti(G1, G1_STOL, s(0.4), s(1.6), visina=0.3, gleda=P104)
kimni(G1, K["sleti"] + 8, puta=1, kut=-0.25, korak=6)
# 2. 104 ga otjera, golub se vrati
k = AN.A18_mase(L104, s(2.7), trajanje=1.1, ruka="L", broj=3, mah=1.2); K["mase"] = s(2.7)
EA.disi(L104, k, s(6.2), seed=105)
K["odleti"] = leti(G1, (1.6, -4.7, 1.6), s(3.0), s(3.9), visina=0.4)
K["vrati"] = leti(G1, G1_STOL, s(4.6), s(5.6), visina=0.35, gleda=P104)
# 3. zvono preko kroasana
fu, fp, k = AN.A213_premjesti_rukom(L104, ZV, KR.location - Vector((0, 0, 0.03 - 0.003)), s(6.3), trajanje=1.8, ruka="L", hvat=0.15, podigni=0.12); K["poklopi"] = fp
EA.disi(L104, k, s(10.6), seed=106)
kimni(G1, fp + 4, puta=1, kut=-0.3, korak=6)
# 4. golub se okrene zidiću i kimne, tri slete
okreni(G1, ZID[1], s(8.6), 6); K["kimne"] = s(8.9); kimni(G1, K["kimne"], puta=2, kut=0.45, korak=5)
okreni(G1, P104, s(9.6), 6)
for i, G in enumerate(GZ):
    leti(G, NA_STOLU[i], s(9.4) + i * 5, s(10.3) + i * 5, visina=0.35, gleda=P104)
K["sletjeli"] = s(10.3) + 10
# 5. 104 digne zvono - preda kroasan
fu2, fp2, k = AN.A213_premjesti_rukom(L104, ZV, Vector((0.9, -2.86, ZT + 0.003)), s(11.0), trajanje=1.8, ruka="L", hvat=0.15, podigni=0.12); K["preda"] = fp2
EA.disi(L104, k, KRAJ, seed=107)
for i, G in enumerate([G1] + GZ):
    okreni(G, KR.location, fp2 + 4 + i * 2, 5)
    for j in range(3): kimni(G, fp2 + 12 + i * 3 + j * 14, puta=1, kut=0.7, korak=4)
KR.scale = (1, 1, 1); KR.keyframe_insert("scale", frame=fp2 + 12)
KR.scale = (0.45, 0.45, 0.6); KR.keyframe_insert("scale", frame=fp2 + s(2.2))
k9 = AN.A12_veselje(L903, fp2 + 10, trajanje=2.0); K["smije"] = fp2 + 10
k_t = fp2 + s(2.4); AN.A189_spori_treptaj(L104, k_t); K["treptaj"] = k_t

# ---------------- pogledi i emocije ----------------
g1 = lambda: G1.matrix_world.translation + Vector((0, 0, 0.15))
EA.pogledi(L104, [(lambda: KR.matrix_world.translation, 1, K["sleti"] - 20), (g1, K["sleti"] - 19, K["odleti"]), (g1, K["vrati"] - 10, K["poklopi"] - 30),
                  (lambda: ZV.matrix_world.translation, K["poklopi"] - 29, K["poklopi"] + 4), (g1, K["poklopi"] + 5, K["kimne"] + 20),
                  (lambda: GZ[1].matrix_world.translation, K["kimne"] + 21, K["sletjeli"]), (g1, K["sletjeli"] + 1, K["preda"] - 2),
                  (lambda: EA.oci(L903), K["preda"] + 10, K["treptaj"] - 4), (kam, K["treptaj"] - 2, KRAJ)])
EA.pogledi(L903, [(lambda: EA.oci(L104), 1, K["sleti"] - 10), (g1, K["sleti"] - 9, K["kimne"] + 10), (lambda: GZ[1].matrix_world.translation, K["kimne"] + 11, K["sletjeli"]),
                  (lambda: EA.oci(L104), K["sletjeli"] + 1, K["smije"] + s(1.4)), (kam, K["smije"] + s(1.5), KRAJ)], udio=0.6)
EA.emocije(L104, [("zadovoljan", 1), ("iznenadjen", K["sleti"] - 6), ("ljut", K["mase"] - 6), ("ljut", K["vrati"]), ("zadovoljan", K["poklopi"] + 2),
                  ("iznenadjen", K["kimne"] + 4), ("razocaran", K["sletjeli"] + 6), ("zadovoljan", K["treptaj"] - 8)], KRAJ)
EA.emocije(L903, [("veseo", 1), ("znatizeljan", K["sleti"]), ("veseo", K["mase"] + 6), ("iznenadjen", K["sletjeli"] - 14), ("odusevljen", K["smije"] - 4)], KRAJ)
EA.zagladi([L104, L903], KRAJ, glavni=L104)
INFO("kadrovi", K, "KRAJ", KRAJ)

KAM = EA.kamera("EP31", [L104, L903, STOL, GZ[0], GZ[2]], KRAJ, smjer=15.0, nagib=-0.1)
EA.spremi("EP31_Terasa_Golubovi", KAM)
