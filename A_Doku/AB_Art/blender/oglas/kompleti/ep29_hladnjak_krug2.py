# EP29 v2 (Video -2 krug, 21. 12. 2026.): Borba s hladnjakom. Mali (903) otvori pun hladnjak (A202), na gornjoj
# polici torta. Propne se (A187) i posegne (A179) - previsoko (A13), pogleda u kameru. Dovuče stolicu od stola (A147,
# A146, A148), popne se (A197), dohvati tortu (A147), siđe (A198), odnese je na stol (A148) i gleda u kameru. Cura je izbačena (Kresimir 21. 12.).
# 22. 12. (Kresimir: "može 1"): OBRAT - dok mali ponosno gleda u kameru, srednji (100) mu iza leđa uzme tortu, namigne i ode
# iz kadra; mali se okrene, stol prazan - šok (A203), rezigniran pogled u kameru.
# Rekviziti su finalni (povezuju se u _clean): FP026 hladnjak (tijelo + vrata), FP027 torta, FP028 stolica, FP029 stol
# (i kitove stolice za stolom), namirnice FP030-FP039 (svaka posebno; u vratima idu s vratima).
# Međudatoteke u "Video -2 krug/_rad/".
#   blender -b SC_09_Kitchen.blend --python ep29_hladnjak_krug2.py -- spremi
import bpy, sys, math
from mathutils import Vector, Matrix
sys.path.insert(0, r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/blender/oglas/kompleti/")
import ep_alati as EA
from ep_alati import AN, KT, lik3_lice, s
EA.OUT = r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/Video -2 krug/_rad/blender/"
scn, KRAJ = EA.pocetak(45.0)                                              # pravi kraj se izračuna iz radnje
INFO = lambda *a: print("EP29", *a)
O = EA.O
EA.sakrij("I_KH_Hladnjak", "I_KH_Stolica.001")

# ---------------- hladnjak FP026 (ishodište: pod, sredina prednje ravnine), vrata na desnoj šarki, svjetlo ----------------
X0, X1, Y0, Y1, H = -1.87, -1.36, 1.51, 2.04, 1.26
XC = (X0 + X1) / 2; W = X1 - X0
MJ = KT.MJ                                                       # 21. 12.: finalni modeli su stvarne veličine, scena ih smanji
HL = EA.kutija("EP29_Hladnjak", (W / MJ, (Y1 - Y0) / MJ, H / MJ), (XC, Y0, 0.0), (0.95, 0.93, 0.88), ishodiste=(0, -0.5, -0.5))  # -> FP026_Hladnjak
HL.scale = (MJ,) * 3
VR = EA.kutija("EP29_Vrata", (W / MJ, 0.045 / MJ, (H - 0.07) / MJ), (X1, Y0, 0.065), (0.93, 0.92, 0.88), ishodiste=(0.5, 0.5, -0.5))  # -> FP026_Vrata
VR.scale = (MJ,) * 3
VR.location = (X1, Y0, 0.0); VR.rotation_euler.z = 0.0; EA.kljuc(VR, 1, "rotation_euler")
ld = bpy.data.lights.new("EP29_Svjetlo", "POINT"); ld.energy = 0.0; ld.color = (1.0, 0.95, 0.8); ld.shadow_soft_size = 0.2
SV = bpy.data.objects.new("EP29_Svjetlo", ld); scn.collection.objects.link(SV); SV.location = (XC, Y0 + 0.25, 1.15)
ld.keyframe_insert("energy", frame=1)
RUCKA = lambda: VR.matrix_world @ (Vector((-W + 0.05, -0.07, 0.62)) / MJ)      # točka na vratima (mjerilo scene / MJ)
POLICA_G, POLICA_S, LADICA = 0.924, 0.454, 0.103                 # vrh gornje i srednje police, dno ladice (FP026)
U = lambda x, y, z: Vector((XC + x, Y0 + y, z))                     # unutrašnjost hladnjaka -> svijet
TORTA = EA.kutija("EP29_Torta", (0.25 / MJ, 0.25 / MJ, 0.13 / MJ), U(0.0, 0.23, POLICA_G), (0.95, 0.55, 0.65))  # -> FP027_Torta
TORTA.scale = (MJ,) * 3
def namirnica(ime, x, y, z, rz=0.0, roditelj=None, dim=(0.06, 0.06, 0.08)):
    o = EA.kutija(ime, dim, Vector((x, y, z)) if roditelj else U(x, y, z), (0.9, 0.9, 0.9))
    o.rotation_euler.z = rz; o.scale = (MJ,) * 3
    if roditelj:                                                   # vrata imaju scale MJ: lokalno = scena / MJ, bez vlastitog mjerila
        o.parent = roditelj; o.matrix_parent_inverse = Matrix.Identity(4); o.location = Vector((x, y, z)) / MJ; o.scale = (1, 1, 1)
    return o
for ime, x, y, z, rz in (("EP29_Jogurt", -0.17, 0.40, POLICA_G, 0.3), ("EP29_Jogurt.001", -0.165, 0.32, POLICA_G, -0.2),
                         ("EP29_Dzem", 0.165, 0.40, POLICA_G, 0.4),
                         ("EP29_Mlijeko", -0.16, 0.30, POLICA_S, 0.15), ("EP29_Jaja", 0.06, 0.34, POLICA_S, 0.05),
                         ("EP29_Sir", 0.13, 0.16, POLICA_S, -0.25), ("EP29_Sok", 0.17, 0.42, POLICA_S, 0.0),
                         ("EP29_Salata", 0.10, 0.30, LADICA, 0.7), ("EP29_Rajcica", -0.12, 0.20, LADICA, 0.0),
                         ("EP29_Rajcica.001", -0.06, 0.26, LADICA, 1.1), ("EP29_Paprika", -0.15, 0.37, LADICA, 0.4)):
    namirnica(ime, x, y, z, rz)
namirnica("EP29_Kecap", -0.32, 0.056, 0.574, 0.0, roditelj=VR)                # u vratima (idu s vratima)
namirnica("EP29_Jogurt.002", -0.17, 0.057, 0.944, 0.5, roditelj=VR)
# stolica od stola (FP028, naslon na +y; zakrenuta da je naslon na +x kao prije), stol FP029 i kitove stolice
# 21. 12. (Kresimir): stol i stolice bliže hladnjaku (pomak d), izvan zamaha vrata (kraj vrata ~(-1,23, 1,02))
D_STOL = Vector((-0.887, 0.68, 0.0))
ST = EA.kutija("EP29_Stolica", (0.316 / KT.MJ, 0.334 / KT.MJ, 0.659 / KT.MJ), Vector((-0.12, -0.05, 0.0)) + D_STOL, (0.62, 0.42, 0.25))   # -> FP028
ST.scale = (KT.MJ,) * 3                                     # 21. 12.: FP028 je u metrima kita (kao kitove stolice)
ST.rotation_euler.z = 0.0                                   # licem prema stolu (naslon +y); kod hladnjaka naslon u stranu
STOL = O["I_KH_Stol"]; STOLICE = [O["I_KH_Stolica"], O["I_KH_Stolica.002"], O["I_KH_Stolica.003"]]
for o in [STOL] + STOLICE: o.location = o.location + D_STOL
STOLICE[2].location = Vector((-0.155, 0.2, STOLICE[2].location.z)); STOLICE[2].rotation_euler.z = math.radians(-90)   # 22. 12.: na čelo stola - srednjem slobodan pristup torti
AN._osvjezi()

# ---------------- lik ----------------
L903, r903 = EA.lik(903, EA.tlo(-1.1, 0.75), (-1.75, 1.3, 0))
PUT100 = [EA.tlo(*q) for q in ((0.65, -1.1), (0.38, 0.3), (0.3, 1.0), (-0.55, 1.08), (-0.837, 0.79))]     # izvan kadra desno -> oko čela stola -> torta
L100, r100 = EA.lik(100, PUT100[0], PUT100[1])
# 21. 12.: kamera iz Kresimirova pogleda u Blenderu (viewport 50 mm, širina kadra ista -> 9:16 objektiv 28 mm)
KAM_M = Matrix(((0.77175, 0.10805, -0.62668, -3.37544), (-0.63592, 0.13113, -0.76053, -2.33344),
                (0.0, 0.98546, 0.16991, 1.21126), (0.0, 0.0, 0.0, 1.0)))
# 22. 12. (Gemini): mali je 10 s bio leđima - isti pogled (visina, nagib, udaljenost, objektiv) obiđe 20,5° ulijevo oko
# sredine radnje: lice u profilu / 3/4, stolica više ne zaklanja tortu na stolu
_p = Vector((-0.974, 0.581, 0.0))
KAM_M = Matrix.Translation(_p) @ Matrix.Rotation(math.radians(-20.5), 4, "Z") @ Matrix.Translation(-_p) @ KAM_M
_d = KAM_M.to_3x3() @ Vector((0, 0, 1)); _d.z = 0; _d.normalize(); _k = KAM_M.translation.copy()
KAM_M = Matrix.Translation(_k + _d * 0.35) @ Matrix.Rotation(math.radians(6.5), 4, "Z") @ Matrix.Translation(-_k) @ KAM_M   # v3: cijeli hladnjak u kadru
kam = lambda: KAM_M.translation.copy()
torta = lambda: TORTA.matrix_world.translation + Vector((0, 0, 0.09))
K = {}
EA.disi(L903, 1, s(0.2), seed=903)
# 1. otvori hladnjak
k = AN.A02_hoda(L903, [L903.matrix_world.translation.copy(), EA.tlo(-1.76, 1.08)], s(0.2), brzina=1.1)
k = AN.A20_okreni_se(L903, Vector((-1.76, 2.0, 0.6)), k + 1, trajanje=0.4)
kd, k = AN.A202_gurne_rukom(L903, RUCKA(), k + 1, trajanje=0.9, dubina=-0.12, drzi=0.1); K["otvori"] = kd
VR.keyframe_insert("rotation_euler", index=2, frame=kd); VR.rotation_euler.z = math.radians(105); VR.keyframe_insert("rotation_euler", index=2, frame=kd + AN._kadrovi(0.6))
ld.keyframe_insert("energy", frame=kd); ld.energy = 25.0; ld.keyframe_insert("energy", frame=kd + 4)
# 2. torta! propne se i posegne - previsoko
kp = k + AN._kadrovi(0.5); AN.A187_propni_se(L903, kp, trajanje=0.35, do=kp + AN._kadrovi(1.5)); K["propne"] = kp
k, fali = AN.A179_posegni(L903, torta(), kp + 3, trajanje=1.6); INFO("fali cm", round(fali, 1))
k = AN.A13_razocaranje(L903, max(k, kp + AN._kadrovi(1.9)) + 2, trajanje=1.2)
k = AN.A20_okreni_se(L903, Vector((kam().x, kam().y, 0.0)), k + 1, trajanje=0.4); K["razoc"] = k   # v3: razočaran se okrene kameri (i ideja sa stolicom je licem u kameru)
EA.disi(L903, k, k + s(1.2), seed=904); K["smisli"] = k + 4
scn.frame_set(k + s(1.2)); AN.kljuc(L903, k + s(1.2))                      # stoji mirno do polaska (prije se polako vrtio na mjestu)
# 3. stolica od stola
k += s(1.2)
P = L903.matrix_world.translation.copy(); IZA = EA.tlo(ST.location.x - 0.4, ST.location.y)       # uz bok stolice (kraći put)
k = AN.A02_hoda(L903, [P, IZA], k + 1, brzina=1.3)
k = AN.A20_okreni_se(L903, ST.location, k + 1, trajanje=0.5)
k = AN.A147_podigni_predmet(L903, ST, k + 1, trajanje=1.0); K["stolica"] = k
k0 = k
B = Vector((-1.62, 1.2, 0.0))
k = AN.A20_okreni_se(L903, B, k + 1, trajanje=0.9)
k = AN.A02_hoda(L903, [L903.matrix_world.translation.copy(), EA.tlo(-1.62, 0.76)], k + 1, brzina=0.9, njihanje_ruku=0.0)
k = AN.A20_okreni_se(L903, B + Vector((0, 1, 0)), k + 1, trajanje=0.4)
AN.A146_nosi_predmet(L903, ST, k0, k)
k = AN.A148_spusti_predmet(L903, ST, B, k + 1, zakret=math.radians(-90)); K["spustio"] = k
k_u = k + 3; lik3_lice.mrdni_usima(r903, k_u); K["usi1"] = k_u
# 4. popne se i dohvati tortu
k = AN.A197_penji_se_s_okretom(L903, B + Vector((-0.05, 0, 0.35)),   # 22. 12. (Gemini): 5 cm od naslona (naslon +x), noga ga ne siječe
                               k_u + 14, gleda=Vector((0, 1, 0)), trajanje=1.6); K["gore"] = k
k = AN.A147_podigni_predmet(L903, TORTA, k + 4, trajanje=1.1); K["torta"] = k
# 5. siđe sa stolice, odnese tortu na stol, spusti je i pogleda u kameru (Kresimir 21. 12.)
k_u2 = k + 4; lik3_lice.mrdni_usima(r903, k_u2); K["usi2"] = k_u2
k_n = k
k = AN.A198_sidji_s_okretom(L903, EA.tlo(-1.67, 0.82), k + 10, gleda=Vector((1.0, -1.0, 0.0)).normalized(), trajanje=1.4); K["sisao"] = k
NA_STOL = Vector((0.05, -0.27, 0.533)) + D_STOL                         # vrh stola FP029 (0,532), 8 cm od ruba
k = AN.A02_hoda(L903, [L903.matrix_world.translation.copy(), EA.tlo(0.05, 0.02) + D_STOL], k + 1, brzina=1.2, njihanje_ruku=0.0)
k = AN.A20_okreni_se(L903, NA_STOL, k + 1, trajanje=0.5)
AN.A146_nosi_predmet(L903, TORTA, k_n, k)
k = AN.A148_spusti_predmet(L903, TORTA, NA_STOL, k + 1); K["na_stolu"] = k
# 6. obrat: mali se odmakne ulijevo i ponosno stane pred kameru, torta mu je iza leđa
T = AN._kadrovi
prema_kam = lambda: Vector((kam().x, kam().y, 0.0))
k = AN.A20_okreni_se(L903, EA.tlo(-1.45, 0.74), k + 2, trajanje=0.4)
k = AN.A02_hoda(L903, [L903.matrix_world.translation.copy(), EA.tlo(-1.45, 0.74), EA.tlo(-1.75, 0.6)], k + 1, brzina=1.5)
k = AN.A20_okreni_se(L903, prema_kam(), k + 1, trajanje=0.4); K["ponosan"] = k
# srednji: dođe, uzme tortu, namigne u kameru i ode
EA.disi(L100, 1, K["na_stolu"], seed=100)
q = AN.A02_hoda(L100, PUT100, K["na_stolu"] + 2, brzina=2.2)
q = AN.A20_okreni_se(L100, NA_STOL, q + 1, trajanje=0.3); K["100_dosao"] = q
q0 = max(q, K["ponosan"]) + 4
EA.disi(L100, q, q0, seed=101)
q = AN.A147_podigni_predmet(L100, TORTA, q0, trajanje=1.0); K["uzeo"] = q
lik3_lice.namigni(r100, q + 3, strana="L", trajanje=12, osmijeh=1.0); K["namig100"] = q + 3
EA.disi(L100, q, q + 18, seed=102)
qk = q; q = AN.A20_okreni_se(L100, PUT100[3], q + 18, trajanje=0.4); K["100_ide"] = q
q = AN.A02_hoda(L100, PUT100[::-1], q + 1, brzina=2.6, njihanje_ruku=0.0); K["100_otisao"] = q
AN.A146_nosi_predmet(L100, TORTA, qk, q)
# mali se okrene prema stolu - prazan; šok, pa rezigniran pogled u kameru
for i_ in range(3): lik3_lice.mrdni_usima(r903, K["ponosan"] + 4 + i_ * T(1.2))
k_ot = q - T(0.7); EA.disi(L903, K["ponosan"], k_ot, seed=905)
k = AN.A20_okreni_se(L903, L903.matrix_world.translation + Vector((0.35, -0.94, 0)), k_ot, trajanje=0.4); K["otkrije"] = k
k = AN.A203_ruke_na_usta(L903, k + 4, trajanje=1.4, drzi=0.5); K["sok"] = k
k = AN.A20_okreni_se(L903, prema_kam(), k + 2, trajanje=0.4); K["rezigniran"] = k
KRAJ = k + T(1.8); scn.frame_end = KRAJ
EA.disi(L903, k, KRAJ, seed=906)

# ---------------- pogledi i emocije ----------------
EA.pogledi(L903, [(lambda: RUCKA(), 1, K["otvori"] + 6), (torta, K["otvori"] + 1, K["otvori"] + 9), (kam, K["otvori"] + 10, K["otvori"] + 26),   # v3: vidi tortu -> oduševljen pogled u kameru
                  (torta, K["otvori"] + 27, K["razoc"] - 16),
                  (kam, K["razoc"] - 15, K["smisli"] - 1),                         # 22. 12.: razočarano lice u kameru
                  (lambda: ST.matrix_world.translation, K["smisli"], K["smisli"] + 20),
                  (kam, K["smisli"] + 21, K["smisli"] + 40), (lambda: ST.matrix_world.translation + Vector((0, 0, 0.4)), K["smisli"] + 41, K["spustio"]),
                  (kam, K["usi1"] - 2, K["usi1"] + 12), (torta, K["gore"] - 10, K["torta"] + 2), (kam, K["torta"] + 3, K["usi2"] + 14),
                  (lambda: NA_STOL, K["usi2"] + 15, K["na_stolu"]), (kam, K["na_stolu"] + 1, K["otkrije"] - 8),
                  (lambda: NA_STOL, K["otkrije"] - 7, K["sok"] - 2), (kam, K["sok"] - 1, KRAJ)])
EA.pogledi(L100, [(lambda: NA_STOL, 1, K["100_dosao"] - 14), (lambda: EA.oci(L903), K["100_dosao"] - 13, q0 + 2), (torta, q0 + 3, K["uzeo"] - 4),
                  (kam, K["uzeo"] - 3, K["namig100"] + 14)])
EA.emocije(L903, [("znatizeljan", 1), ("odusevljen", K["otvori"] + 8), ("fokus", K["propne"]), ("razocaran", K["razoc"] - 14),
                  ("razmislja", K["smisli"]), ("veseo", K["smisli"] + 24), ("fokus", K["stolica"] - 20), ("veseo", K["usi1"] - 2),
                  ("fokus", K["usi1"] + 16), ("odusevljen", K["torta"] - 6), ("fokus", K["sisao"] - 20), ("odusevljen", K["na_stolu"] - 4),
                  ("iznenadjen", K["otkrije"] - 4), ("rezigniran", K["sok"] - 6)], KRAJ)
EA.emocije(L100, [("fokus", 1), ("znatizeljan", K["100_dosao"] - 13), ("veseo", K["uzeo"] - 8)], KRAJ)
EA.zagladi([L903, L100], KRAJ, glavni=L903)

def drzi_lice(broj, od, do):
    """briše ključeve lica (usta, kapci, obrve) lika L3_<broj> između od i do - izraz s ključa 'od' drži se do 'do'
    (animacije na svom kraju vraćaju lice u osnovno pa se lik usred ljutnje nasmiješi)"""
    def krivulje(idb):
        ad = getattr(idb, "animation_data", None)
        if not ad or not ad.action: return []
        try: return list(ad.action.fcurves)
        except Exception: return [fc for l in ad.action.layers for st in l.strips for cb in st.channelbags for fc in cb.fcurves]
    for o in bpy.data.objects:
        if not o.name.startswith("L3_%d" % broj): continue
        sk_ = o.data.shape_keys if o.type == "MESH" and o.data.shape_keys else None
        fcs = krivulje(sk_) if sk_ else []
        fcs += [fc for fc in krivulje(o) if any(b in fc.data_path for b in ('"kapak_', '"obrva_', '"usta"'))]
        for fc in fcs:
            for k in [k for k in fc.keyframe_points if od < k.co.x < do][::-1]: fc.keyframe_points.remove(k)
            fc.update()
drzi_lice(107, K["otkrije"] + 2, K["sok"] - 7); drzi_lice(107, K["sok"] + 1, KRAJ)      # šok i rezignacija bez prekida

INFO("kadrovi", K, "KRAJ", KRAJ)

# ---------------- 21. 12. (Kresimir): cijela scena puno brža - svi ključevi epizode sažeti. 22. 12.: donošenje stolice još kraće, obrat sporije (cijeli film 19,5 s) ----------------
BRZE, STOLICA_ = 0.6, 0.35
S0, S1_, S2_ = K["smisli"] + 41, K["spustio"], K["na_stolu"]
_do = 1 + (S2_ - 1) * BRZE - (S1_ - S0) * (BRZE - STOLICA_)                   # kadar "torta na stolu" nakon sažimanja
OBRAT = max(0.6, min(1.0, (s(19.5) - _do) / (KRAJ - S2_)))
def vrijeme(x):
    return 1 + (x - 1) * BRZE - (BRZE - STOLICA_) * max(0.0, min(x, S1_) - S0) + (OBRAT - BRZE) * max(0.0, x - S2_)
def _krivulje(act):
    if hasattr(act, "layers"):
        for ly in act.layers:
            for st in ly.strips:
                for cb in getattr(st, "channelbags", []):
                    for fc in cb.fcurves: yield fc
    elif hasattr(act, "fcurves"):
        for fc in act.fcurves: yield fc
for act in [a for a in bpy.data.actions if a.library is None]:
    for fc in _krivulje(act):
        for kp in fc.keyframe_points:
            for p in (kp.co, kp.handle_left, kp.handle_right): p.x = vrijeme(p.x)
        fc.update()
KRAJ = int(round(vrijeme(KRAJ))); scn.frame_end = KRAJ
INFO("ubrzano x%.2f, obrat x%.2f" % (1 / BRZE, 1 / OBRAT), "torta na stolu", round(_do), "KRAJ", KRAJ, "s", round(KRAJ / scn.render.fps, 1))

KAM = EA.kamera("EP29", [L903, VR, TORTA, ST, HL], KRAJ, smjer=-72.0, nagib=-0.12)
if KAM.animation_data: KAM.animation_data_clear()
KAM.rotation_mode = "XYZ"; KAM.matrix_world = KAM_M; KAM.data.lens = 28.0                    # Kresimirov pogled
EA.spremi("EP29_Kuhinja_Hladnjak", KAM)
