# EP32 Odbjegla kolica (fond priča 32, Gemini krug 2 EP31). Peron: 100 gleda u mobitel (A06), njegova kolica s
# koferima krenu prema rubu perona. 903 se trgne (A206), ruke na glavu (A204), potrči (A173) i zgrabi ručku - prelagan
# je, kolica ga vuku s nogama u zraku (A212). Pred žutom crtom skoči na bok kolica, pokrije oči (A205) pa ih gurne u
# stranu (A177): kolica skrenu i guraju 100 da sjedne na klupu (A05a) i stanu. 100 kimne (A57) i namigne, 903 slavi
# (A14) i mrda ušima.
# Kulisa se slaže u skripti iz SC_07 (park se briše, ostaju svjetla - kao EP16): tlo, kolosijek, peron, klupa, kolica
# i koferi iz kitovi/KO_Kit.blend (dodano, ne povezano); stražnji dio perona i žuta crta lokalno.
#   blender -b SC_07_Park.blend --python ep32_odbjegla_kolica.py -- spremi
import bpy, sys, math
from mathutils import Vector, Matrix
sys.path.insert(0, r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/blender/oglas/kompleti/")
D = r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/blender/oglas/kompleti/"
import ep_alati as EA
from ep_alati import AN, KT, lik3_lice, s
scn = bpy.context.scene
for o in list(scn.objects):
    if o.type != "LIGHT": bpy.data.objects.remove(o, do_unlink=True)
with bpy.data.libraries.load(D + "kitovi/KO_Kit.blend", link=False) as (a, b):
    b.collections = ["KO_Peron", "KO_Kolosijek", "KO_Klupa", "KO_Kolica", "KO_Koferi"]
KIT = {c.name: c for c in b.collections}
with bpy.data.libraries.load(D + "kitovi/EK_Kit.blend", link=False) as (a, b2):
    b2.collections = ["EK_Telefon"]                                    # mobitel za A06 (park nema EK kit)
def inst(ime, kol, loc, rot=0.0):
    e = bpy.data.objects.new(ime, None); scn.collection.objects.link(e)
    e.instance_type = "COLLECTION"; e.instance_collection = KIT[kol]; e.location = Vector(loc); e.rotation_euler.z = rot; return e
scn, KRAJ = EA.pocetak(14.5)
INFO = lambda *a: print("EP32", *a)
O = EA.O
T = lambda x, y: EA.tlo(x, y, iznad=1.6)

# ---------------- kulisa ----------------
ZP = 0.895                                                              # vrh perona (KO_Peron, x ±3,43, y 0..2,47)
EA.kutija("EP32_Tlo", (60, 30, 0.1), (0, 3.0, -0.102), (0.55, 0.52, 0.48))
inst("EP32_Peron", "KO_Peron", (0, 0, 0))
EA.kutija("EP32_Peron_Straga", (6.8, 2.3, ZP - 0.003), (0, 3.45, 0.001), (0.62, 0.6, 0.57))   # 2 mm niže od perona, bez z-fightinga
for i in range(-5, 6):
    inst("EP32_Kolosijek_%02d" % (i + 5), "KO_Kolosijek", (i * 6.86, -1.37, 0))
ZUTA = EA.mat("EP32_Zuta", (0.95, 0.78, 0.05), 0.5)
EA.kutija("EP32_ZutaCrta", (6.8, 0.08, 0.008), (0, 0.45, ZP - 0.005), ZUTA)              # ploha prolazi kroz vrh perona
KLUPA = inst("EP32_Klupa", "KO_Klupa", (-2.1, 1.25, ZP), -math.pi / 2)
AN._osvjezi()

# ---------------- likovi ----------------
L100, r100 = EA.lik(100, T(-1.9, 1.25), (0, 1.25, 0))
PRED, KUT = AN.tocka_pred(L100, KLUPA, 1)
if PRED.x < KLUPA.location.x:
    KLUPA.rotation_euler.z = math.pi / 2; AN._osvjezi(); PRED, KUT = AN.tocka_pred(L100, KLUPA, 1)
INFO("klupa pred", [round(v, 2) for v in PRED])
L100.matrix_world = Matrix.Translation(T(PRED.x, PRED.y)) @ Matrix.Rotation(KUT, 4, "Z"); AN._osvjezi()
L903, r903 = EA.lik(903, T(1.6, 3.8), (0, 3.0, 0))
MOB = AN.A06_drzi_mobitel(L100, kadar=1)

# ---------------- kolica: kotrljaju se prema rubu (-y), pa skrenu prema 100 (-x) ----------------
KOL = inst("EP32_Kolica", "KO_Kolica", (0.6, 3.2, ZP), -math.pi / 2)
KOF = inst("EP32_Koferi", "KO_Koferi", (0, 0, 0)); KOF.parent = KOL; KOF.location = (-0.05, 0.0, 0.245); KOF.scale = (0.55, 0.55, 0.55)
RU = bpy.data.objects.new("EP32_Rucka", None); scn.collection.objects.link(RU); RU.parent = KOL; RU.location = (-0.85, 0.0, 0.64)
K = {}
K0, K1 = s(1.5), s(8.0); Y0, Y1 = 3.2, 1.15
def kol_y(f):
    u = min(1.0, max(0.0, (f - K0) / (K1 - K0))); return Y0 - (Y0 - Y1) * u * u * (3 - 2 * u)
for f in range(1, K1 + 1, 2):
    KOL.location = (0.6, kol_y(f), ZP); KOL.keyframe_insert("location", frame=f)
KOL.rotation_euler.z = -math.pi / 2; KOL.keyframe_insert("rotation_euler", index=2, frame=1)
K["krene"] = K0
# 100 tipka po mobitelu
AN.A07_tipkaj(L100, 1, trajanje=7.0, seed=100)
EA.disi(L100, 1, s(8.0), seed=101)
# 903 primijeti, uhvati se za ručku
EA.disi(L903, 1, s(2.0), seed=903)
k = AN.A206_trzne_se(L903, s(2.0), trajanje=0.6); K["trzaj"] = s(2.0)
k = AN.A204_ruke_na_glavu(L903, k + 1, trajanje=0.8); K["uzas"] = k
k_tr = k + 2; P = L903.matrix_world.translation.copy()
hv = (P.to_2d() - Vector((0.6, kol_y(k_tr + 12) + 0.85))).length         # cilj: iza ručke kad stigne (procjena, ~2 m/s)
k_dol = k_tr + int(hv / 2.0 * 24) + 8
scn.frame_set(k_dol); AN._osvjezi(); H = RU.matrix_world.translation.copy()
k = AN.A173_trci(L903, [P, T(H.x, H.y + 0.45)], k_tr, brzina=1.0); K["trci"] = k_tr
INFO("903 stigao", k, "procjena", k_dol)
K_SKOK = s(6.6)
AN.A212_visi_na_rucki(L903, RU, k + 1, K_SKOK); K["visi"] = k + 1
# skok na bok kolica, pokrije oči, gura u stranu
scn.frame_set(K_SKOK); AN._osvjezi(); C = KOL.matrix_world.translation.copy()
BOK = T(C.x + 0.62, C.y - 0.1)
k = AN.A173_trci(L903, [L903.matrix_world.translation.copy(), BOK], K_SKOK + 1, brzina=1.0); K["skok"] = K_SKOK
k = AN.A20_okreni_se(L903, Vector((C.x - 2.0, C.y - 0.1, 0)), k + 1, trajanje=0.3)
k = AN.A205_pokrije_oci(L903, k + 1, trajanje=0.9); K["oci"] = k - 20
# guranje: kolica skreću s -y na -x i stanu pred 100
X_STOP = PRED.x + 0.3 + 0.55; Y_STOP = PRED.y
P0 = Vector((0.6, Y1)); P1 = Vector((0.6, Y1 - 0.35)); P2 = Vector((X_STOP, Y_STOP))
kp = k + 2; TR = 2.0
k_g = AN.A177_gura_veliki_predmet(L903, Vector((C.x + 0.3, C.y - 0.1, ZP + 0.55)), kp, trajanje=TR, pomak=Vector((P2.x - P0.x, P2.y - P0.y, 0)) * 0.9, napor=1.6)
K["gura"] = kp
f0 = kp + AN._kadrovi(0.25); f1 = kp + AN._kadrovi(TR - 0.25); K["stane"] = f1
KOL.keyframe_insert("location", frame=f0); KOL.keyframe_insert("rotation_euler", index=2, frame=f0)
kut_prije = -math.pi / 2
for i in range(1, 13):
    u = i / 12; e = u * u * (3 - 2 * u)
    Q = (1 - e) ** 2 * P0 + 2 * (1 - e) * e * P1 + e * e * P2
    dQ = 2 * (1 - e) * (P1 - P0) + 2 * e * (P2 - P1)
    kut = math.atan2(dQ.y, dQ.x)
    while kut - kut_prije > math.pi: kut -= 2 * math.pi
    while kut - kut_prije < -math.pi: kut += 2 * math.pi
    kut_prije = kut; f = round(f0 + u * (f1 - f0))
    KOL.location = (Q.x, Q.y, ZP); KOL.rotation_euler.z = kut
    KOL.keyframe_insert("location", frame=f); KOL.keyframe_insert("rotation_euler", index=2, frame=f)
# 100 sjedne od udarca
k_sj = f1 - AN._kadrovi(0.35)
AN._postavi_stanje(L100, L="prazno", R="prazno")
k1 = AN.A05a_sjeda(L100, KLUPA, mjesto=1, kadar=k_sj, trajanje=0.6); K["sjeo"] = k1
EA.disi(L100, k1, KRAJ, seed=102)
k1 = AN.A57_kimni(L100, k1 + 8, trajanje=0.5, puta=2); K["kimne"] = k1 - 12
k_n = k1 + 6; lik3_lice.namigni(r100, k_n, strana="L", trajanje=14, osmijeh=1.0); K["namig"] = k_n
k = AN.A14_pobjeda(L903, max(k_g, K["kimne"]) + 2, trajanje=1.6); K["pobjeda"] = max(k_g, K["kimne"]) + 2
k_u = k + 4; lik3_lice.mrdni_usima(r903, k_u); lik3_lice.mrdni_usima(r903, k_u + s(1.0)); K["usi"] = k_u
EA.disi(L903, k, KRAJ, seed=904)

# ---------------- pogledi i emocije ----------------
kam = lambda: O["CAM_EP32_9x16"].matrix_world.translation.copy() if "CAM_EP32_9x16" in O else Vector((1.0, -5.0, 1.8))
kol = lambda: KOL.matrix_world.translation + Vector((0, 0, 0.6))
EA.pogledi(L100, [(lambda: MOB.matrix_world.translation, 1, K["sjeo"] - 12), (kol, K["sjeo"] - 11, K["sjeo"] + 6), (lambda: EA.oci(L903), K["sjeo"] + 7, K["namig"] - 2),
                  (kam, K["namig"], K["namig"] + 16), (lambda: EA.oci(L903), K["namig"] + 17, KRAJ)])
EA.pogledi(L903, [(lambda: EA.oci(L100), 1, K["trzaj"] - 6), (kol, K["trzaj"] - 5, K["gura"] - 1), (kol, K["gura"], K["pobjeda"] - 4),
                  (lambda: EA.oci(L100), K["pobjeda"] - 3, K["usi"] - 2), (kam, K["usi"], KRAJ)])
EA.emocije(L100, [("fokus", 1), ("iznenadjen", K["sjeo"] - 8), ("zadovoljan", K["kimne"]), ("veseo", K["namig"])], KRAJ)
EA.emocije(L903, [("veseo", 1), ("iznenadjen", K["trzaj"]), ("iznenadjen", K["uzas"] - 14), ("fokus", K["trci"]), ("iznenadjen", K["visi"] + 4),
                  ("fokus", K["gura"]), ("odusevljen", K["pobjeda"])], KRAJ)
EA.zagladi([L100, L903], KRAJ, glavni=L903)
INFO("kadrovi", K, "KRAJ", KRAJ)

KAM = EA.kamera("EP32", [L100, L903, KOL, KLUPA], KRAJ, smjer=15.0, nagib=-0.12, lens=26)
EA.spremi("EP32_Peron_Kolica", KAM)
