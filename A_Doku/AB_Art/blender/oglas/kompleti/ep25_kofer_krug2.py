# EP25 KRUG 2 (21. 12., Geminijev pregled MP4): vraćen izvorni kraj - četvrti stoji, srednji digne ruke (A14), namigne u
# kameru, ode do kofera, ponosno ga potapša (A207) i baš taj dodir ga sruši; srednji u šoku (A203) i ljut, mali poskakuje
# (A209) i mrda ušima. Izvorna ep25_zadnji_dodir.py ostaje. Izlaz Video -2 krug/_rad/blender.
# EP25 Zadnji dodir (fond priča 25, Gemini krug 2 EP24). Aerodrom: četiri visoka kofera u redu u dubinu. 903 gurne
# prvi (A202), domino se sruši prema 100; 100 odskoči (A206), 903 ruke na usta (A203). Četvrti se zanjiše i ostane
# stajati. 100 samo pogleda u kameru - kraj (Kresimir 20. 12.: bez proslave, bez tapšanja i pada četvrtog).
# Šešir: 100 glavu dolje nagne najviše 12° (pogledi, šešir ne smije stršati), ostatak pogleda rade oči.
# 21. 12. (Kresimir, Video -2 krug): mali (903 -> lik 107) odmaknut od kofera; čim prvi kofer udari, podigne pogled i
# preplašen (ruke na usta) gleda u srednjeg (100) dok se ruše; ruka nakon guranja odmah natrag; kad četvrti (veliki) ostane stajati, digne ruke sretan (A14). Kofer = FP009,
# boja kofera u boji objekta. Mali na kraju polako maše rukama na prstima (A215); srednji gleda malog kad gurne, svoj
# kofer dok padaju (nervozno mrda rukama, A215), pa malog i namigne mu.
# Kamera po Kresimirovoj slici 20. 12. (s lijeve strane, lanac dijagonalno prema 903, 100 desno).
#   blender -b SC_08_Airport.blend --python ep25_zadnji_dodir.py -- spremi
import bpy, sys, math
from mathutils import Vector
sys.path.insert(0, r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/blender/oglas/kompleti/")
import ep_alati as EA
from ep_alati import AN, lik3_lice, s
EA.OUT = r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/Video -2 krug/_rad/blender/"
scn, KRAJ = EA.pocetak(14.0)                                              # kraj se skrati na kraju (iz radnje)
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
    k.color = BOJE[i] + (1.0,)                                            # FP009: boja iz objekta (Object Info)
    k.rotation_euler.x = 0.0; EA.kljuc(k, 1, "rotation_euler"); KOF.append(k)

def pad(k, f0, f1, kut, od=0.0):
    k.rotation_euler.x = math.radians(od); k.keyframe_insert("rotation_euler", index=0, frame=f0)
    k.rotation_euler.x = math.radians(kut); k.keyframe_insert("rotation_euler", index=0, frame=f1)

# bijeli zid iza 903 (Kresimir 20. 12.): 0,5 m iza njegovih leđa, dno 20 cm u tlu (bez z-fightinga, _clean ploha ostaje na tlu)
ODMAK = 0.46                                                             # 21. 12.: mali dalje od kofera (bilo 0,33)
EA.kutija("EP25_Zid", (9.0, 0.12, 5.0), (1.2, YF[0] + DEP + ODMAK + 0.55, -0.2), (0.95, 0.95, 0.95), ishodiste=(0, -0.5, 0.0), hrap=0.8)

# ---------------- likovi ----------------
L903, r903 = EA.lik(903, EA.tlo(0.0, YF[0] + DEP + ODMAK), (0.0, 0.0, 0.5))
L100, r100 = EA.lik(100, EA.tlo(0.42, -0.2), (0.0, -3.0, 0.0))
KAPA = next((o for o in bpy.data.objects if o.name.startswith("L3_100_") and o.name.rsplit("_", 1)[-1] in ("kapa", "pletena", "sesir", "hat", "cap", "panama")), None)
INFO("panama", KAPA.name if KAPA else None)
K = {}
kam = lambda: EA.O["CAM_EP25_9x16"].matrix_world.translation.copy() if "CAM_EP25_9x16" in EA.O else Vector((1.0, -4.0, 1.0))
vrh = lambda i: KOF[i].matrix_world @ Vector((0, DEP / 2, H))

AN.A01_disi(L903, 1, 0.3, seed=903, treptanje=False)
# 903 gurne prvi kofer (stražnja ploha, visina 0,45)
kd, k = AN.A202_gurne_rukom(L903, Vector((0.0, YF[0] + DEP, 0.48)), s(0.3), trajanje=0.6, dubina=0.05, drzi=0.0); K["gurne"] = kd   # 21. 12.: ruka se odmah vraća
TP = 0.3; CONT = 27.0
f = kd
UDAR = []
for i in range(3):                                                          # 1-3: do dodira sljedećeg, pa legnu
    f1 = f + AN._kadrovi(TP)
    pad(KOF[i], f, f1, CONT)
    if i < 2: pad(KOF[i], f1, f1 + AN._kadrovi(0.45), 66.0, od=CONT)
    else: pad(KOF[i], f1, f1 + AN._kadrovi(0.25), 90.0, od=CONT)
    f = f1; UDAR.append(f1)
K["udar4"] = f + AN._kadrovi(0.25)
fw = K["udar4"]
for j, a in enumerate((12, -9, 7, -5, 3, -1.5, 0)):                       # četvrti se njiše i smiri
    KOF[3].rotation_euler.x = math.radians(a); KOF[3].keyframe_insert("rotation_euler", index=0, frame=fw + 1 + j * AN._kadrovi(0.33))
K["miran4"] = fw + 1 + 6 * AN._kadrovi(0.33)
K["prvi"] = max(k, UDAR[0])                                              # prvi udari drugog: preplašen prati rušenje
scn.frame_set(k)                                                         # 21. 12.: disanje iz uspravne poze (kraj guranja), ne iz nagiba
AN.A01_disi(L903, k, (K["prvi"] - k) / AN._fps(), seed=904, treptanje=False)
k903 = AN.A203_ruke_na_usta(L903, K["prvi"], trajanje=(K["miran4"] - K["prvi"]) / AN._fps(), drzi=0.75)
K["sretan"] = max(k903, K["miran4"]) + 1                                  # četvrti stoji: ruke gore, sretan
k903 = AN.A215_mase_rukama(L903, K["sretan"], trajanje=2.6, mahova=2, visina=0.85, propni=True)   # 21. 12.: polako, na prste, gleda kraj
T_ = AN._kadrovi
# 100: diše dok mali ne gurne, nervozno mrda rukama dok padaju koferi, odskoči u stranu, opet mrda dok se njegov njiše
AN.A01_disi(L100, 1, (K["prvi"] - 2) / AN._fps(), seed=100, treptanje=False)
K["trzaj"] = s(1.3)
k = AN.A215_mase_rukama(L100, K["prvi"], trajanje=(K["trzaj"] - 1 - K["prvi"]) / AN._fps(), mahova=1, visina=0.35, sirina=0.1)
k = AN.A206_trzne_se(L100, K["trzaj"], trajanje=0.7, uzmak=0.4, smjer=Vector((1, 0, 0)))
k = AN.A215_mase_rukama(L100, k + 1, trajanje=(K["miran4"] - k - 1) / AN._fps(), mahova=4, visina=0.35, sirina=0.1)
# ---------------- 21. 12. (Gemini): izvorni kraj ----------------
K["pobjeda"] = max(k, K["miran4"]) + 3
k = AN.A14_pobjeda(L100, K["pobjeda"], trajanje=1.2)                       # ruke gore
K["namig"] = k + 2; lik3_lice.namigni(r100, K["namig"], strana="L", trajanje=12, osmijeh=0.9)   # bahato u kameru
k = AN.A02_hoda(L100, [L100.matrix_world.translation.copy(), EA.tlo(0.30, YF[3] + DEP / 2)], K["namig"] + 14, brzina=1.0); K["do_kofera"] = k
TAP = Vector((0.06, YF[3] + DEP / 2, H))                                  # vrh četvrtog, bliži rub
k = AN.A20_okreni_se(L100, TAP, k + 1, trajanje=0.4)
kz, k = AN.A207_potapsa(L100, TAP, k + 1, puta=2, trajanje=1.0, ruka="R"); K["tap"] = kz
K["pad4"] = kz + T_(0.3)                                                  # kratka stanka - pa ga baš taj dodir sruši
pad(KOF[3], K["pad4"], K["pad4"] + T_(0.25), 7.0)
pad(KOF[3], K["pad4"] + T_(0.25), K["pad4"] + T_(0.7), 90.0, od=7.0)
K["sok"] = K["pad4"] + T_(0.3)
AN.A01_disi(L100, k, (K["sok"] - k) / AN._fps(), seed=101, treptanje=False)
k = AN.A203_ruke_na_usta(L100, K["sok"], trajanje=1.8, drzi=1.0)           # šok
KRAJ = K["pad4"] + T_(2.8); scn.frame_end = KRAJ
AN.A01_disi(L100, k, (KRAJ - k) / AN._fps(), seed=102, treptanje=False)
scn.frame_set(k903); AN.A01_disi(L903, k903, (K["pad4"] - k903) / AN._fps(), seed=905, treptanje=False)
k = AN.A209_poskakuje(L903, K["pad4"] + 6, puta=3, visina=0.15, skok=0.42, ruke="gore"); K["posk"] = K["pad4"] + 6   # mali slavi
lik3_lice.mrdni_usima(r903, k + 2); lik3_lice.mrdni_usima(r903, k + 2 + s(1.0))
AN.A01_disi(L903, k, max(0.1, (KRAJ - k) / AN._fps()), seed=906, treptanje=False)

# ---------------- pogledi i emocije ----------------
lanac = lambda: (KOF[1].matrix_world.translation + KOF[3].matrix_world.translation) / 2 + Vector((0, 0, 0.3))
EA.pogledi(L100, [(lanac, 1, K["gurne"] - 7), (lambda: EA.oci(L903), K["gurne"] - 6, K["prvi"]),   # 21. 12.: u malog kad gurne,
                  (lambda: vrh(3), K["prvi"] + 1, K["miran4"] + 2), (lambda: EA.oci(L903), K["miran4"] + 3, K["namig"] - 7),
                  (kam, K["namig"] - 6, K["namig"] + 13), (lambda: TAP, K["namig"] + 14, K["sok"] + 6),
                  (lambda: KOF[3].matrix_world @ Vector((0, DEP / 2, H / 2)), K["sok"] + 7, K["sok"] + T_(0.9)), (kam, K["sok"] + T_(0.9) + 1, KRAJ)])
EA.pogledi(L903, [(lambda: KOF[0].matrix_world.translation + Vector((0, 0, 0.4)), 1, K["gurne"] + 4),
                  (lambda: EA.oci(L100), K["gurne"] + 5, K["sretan"] - 1), (lambda: vrh(3) + Vector((0, 0, 0.3)), K["sretan"], K["namig"] - 5),
                  (lambda: EA.oci(L100), K["namig"] - 4, K["posk"] - 2), (kam, K["posk"] + T_(0.8), KRAJ)], udio=0.6)   # na prstima gleda kraj, pa srednji namigne   # 21. 12. (Kresimir): nakon guranja gleda u srednjeg
EA.emocije(L100, [("zadovoljan", 1), ("iznenadjen", K["prvi"]), ("zadovoljan", K["miran4"] + 2), ("odusevljen", K["pobjeda"]),
                  ("zadovoljan", K["do_kofera"]), ("iznenadjen", K["pad4"]), ("ljut", K["sok"] + T_(1.0))], KRAJ)
EA.emocije(L903, [("znatizeljan", 1), ("iznenadjen", K["prvi"]), ("odusevljen", K["sretan"]), ("veseo", K["sretan"] + AN._kadrovi(0.8)),
                  ("odusevljen", K["namig"] + 4), ("zadovoljan", K["namig"] + AN._kadrovi(1.0)), ("iznenadjen", K["pad4"]), ("odusevljen", K["posk"])], KRAJ)   # 21. 12.: lice se mijenja
EA.zagladi([L100, L903], KRAJ, glavni=L100)
INFO("kadrovi", K, "KRAJ", KRAJ)

KAM = EA.kamera("EP25", [L100, L903] + KOF, KRAJ, smjer=-27.1, nagib=-0.39)   # smjer i nagib sa slike (20. 12.), udaljenost: svi u kadru
import finalni; finalni.povezi()                                         # 21. 12.: finalni modeli (KATALOG_FINALNIH.md)
EA.spremi("EP25_Aerodrom_Kofer", KAM)
