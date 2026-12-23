# EP28 v2 (Video -2 krug, 21. 12. 2026.): Cijeli kauč je moj. Srednji (100) leži na kauču (A216, ruke iza glave,
# noge prekrižene na naslonjaču) i gleda TV na kojem se vrti logo wieweit. Mali (903 -> 107) dođe, gurne ga (A202) -
# nema mjesta, slegne ramenima (A36). Uzme daljinski sa stolića (A147), namigne, ispruži ruku i klikne (A211):
# na daljinskom bljesne lampica, slika se sažme u crtu i nestane, na TV-u ostane crno i crvena lampica stanja.
# TV stoji u produžetku kauča iza nogu srednjeg (21. 12.). Srednji se ljut ustane iz ležanja (A217) i krene prema TV-u - u tom trenutku mali skoči na kauč i legne (A218).
# Srednji se okrene i klone (A13), mali namigne. Rekviziti: finalni FP021 kauč, FP022 TV komoda, FP023 stolić,
# FP024 daljinski (povezuju se u _clean). Međudatoteke u "Video -2 krug/_rad/".
#   blender -b SC_05_Living_Room.blend --python ep28_kauc_krug2.py -- spremi
import bpy, sys, math, bmesh
from mathutils import Vector, Matrix
sys.path.insert(0, r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/blender/oglas/kompleti/")
import ep_alati as EA
from ep_alati import AN, KT, lik3_lice, s
EA.OUT = r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/Video -2 krug/_rad/blender/"
scn, KRAJ = EA.pocetak(18.5)                                              # 21. 12. (Gemini): +1 s za ponovno paljenje TV-a
INFO = lambda *a: print("EP28", *a)
O = EA.O
KAUC = O["I_DB_Kauc"]; TV = O["I_DB_TVKomoda"]; STOLIC = O["I_DB_Stolic"]
EA.sakrij("I_EK_Telefon", "I_EK_Tablet_Lezi", "I_UL_Salica", "I_UL_Salica.001", "I_DB_Lampa", "I_DB_PolicaKnjige")
MJ = KT.MJ
# 21. 12. (Kresimir): TV u produžetku kauča iza nogu srednjeg (uz stražnji zid), zaslonom prema kauču - gleda ga ležeći
TV.location = (-2.1 * MJ, 2.05 * MJ, TV.location.z); TV.rotation_euler = (0.0, 0.0, 0.0); bpy.context.view_layer.update()
EK = KT.kt(TV, "Ekran"); EKRAN = EK.translation.copy(); B = EK.to_3x3().normalized()
VAN = B @ Vector((0, -1, 0)); DESNO = B @ Vector((1, 0, 0)); GORE = Vector((0, 0, 1))
ZW, ZH = 1.19 * MJ, 0.66 * MJ                                             # zaslon (svijet)

# ---------------- slika na TV-u: pozadina, logo koji se vrti, natpis ----------------
def emisija_mat(ime):
    m = bpy.data.materials.new(ime); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    izl = nt.nodes.new("ShaderNodeOutputMaterial"); return m, nt, izl

def ploha(ime, w, h, m, pomak):
    bm = bmesh.new(); uv = bm.loops.layers.uv.new("UV")
    vs = [bm.verts.new((x * w / 2, 0, z * h / 2)) for x, z in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    f = bm.faces.new(vs)
    for l in f.loops: l[uv].uv = (l.vert.co.x / w + 0.5, l.vert.co.z / h + 0.5)
    me = bpy.data.meshes.new(ime); bm.to_mesh(me); bm.free(); me.materials.append(m)
    o = bpy.data.objects.new(ime, me); scn.collection.objects.link(o)
    o.matrix_world = Matrix.Translation(EKRAN + VAN * pomak) @ B.to_4x4(); return o

m, nt, izl = emisija_mat("EP28_TVPozadina")
tc = nt.nodes.new("ShaderNodeTexCoord"); mp = nt.nodes.new("ShaderNodeMapping"); mp.inputs["Location"].default_value = (-0.5, 0, -0.5)
mp.inputs["Scale"].default_value = (1.0, 1.0, 1.6)
gr = nt.nodes.new("ShaderNodeTexGradient"); gr.gradient_type = "SPHERICAL"
cr = nt.nodes.new("ShaderNodeValToRGB"); cr.color_ramp.elements[0].color = (0.004, 0.02, 0.04, 1); cr.color_ramp.elements[1].color = (0.05, 0.22, 0.32, 1)
em = nt.nodes.new("ShaderNodeEmission"); em.inputs["Strength"].default_value = 2.0
nt.links.new(tc.outputs["UV"], mp.inputs["Vector"]); nt.links.new(mp.outputs["Vector"], gr.inputs["Vector"])
nt.links.new(gr.outputs["Fac"], cr.inputs["Fac"]); nt.links.new(cr.outputs["Color"], em.inputs["Color"]); nt.links.new(em.outputs[0], izl.inputs[0])
POZ = ploha("EP28_TVSlika", ZW - 0.004, ZH - 0.004, m, 0.0025)

img = bpy.data.images.load(r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/blender/render/logo/logo-3d.png", check_existing=True); img.pack()
m, nt, izl = emisija_mat("EP28_TVLogo")
it = nt.nodes.new("ShaderNodeTexImage"); it.image = img; it.interpolation = "Cubic"
bw = nt.nodes.new("ShaderNodeRGBToBW"); mr = nt.nodes.new("ShaderNodeMapRange")
mr.inputs["From Min"].default_value = 0.02; mr.inputs["From Max"].default_value = 0.1
mu = nt.nodes.new("ShaderNodeMath"); mu.operation = "MULTIPLY"
em = nt.nodes.new("ShaderNodeEmission"); em.inputs["Strength"].default_value = 2.6
tr = nt.nodes.new("ShaderNodeBsdfTransparent"); mx = nt.nodes.new("ShaderNodeMixShader")
nt.links.new(it.outputs["Color"], bw.inputs[0]); nt.links.new(bw.outputs[0], mr.inputs["Value"])
nt.links.new(mr.outputs["Result"], mu.inputs[0]); nt.links.new(it.outputs["Alpha"], mu.inputs[1])
nt.links.new(it.outputs["Color"], em.inputs["Color"]); nt.links.new(mu.outputs[0], mx.inputs[0])
nt.links.new(tr.outputs[0], mx.inputs[1]); nt.links.new(em.outputs[0], mx.inputs[2]); nt.links.new(mx.outputs[0], izl.inputs[0])
LH = ZH * 0.62; LW = LH * 1024 / 1280
LOGO = ploha("EP28_TVLogo", LW, LH, m, 0.0045)
LOGO.location += GORE * ZH * 0.08

cu = bpy.data.curves.new("EP28_TVNatpis", "FONT"); cu.body = "wieweit"; cu.align_x = "CENTER"; cu.align_y = "CENTER"; cu.size = ZH * 0.13
cu.extrude = 0.0; t = bpy.data.objects.new("_natpis", cu); scn.collection.objects.link(t); AN._osvjezi()
me = bpy.data.meshes.new_from_object(t.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(t); bpy.data.curves.remove(cu)
m, nt, izl = emisija_mat("EP28_TVNatpis"); em = nt.nodes.new("ShaderNodeEmission"); em.inputs["Color"].default_value = (0.95, 0.97, 1.0, 1)
em.inputs["Strength"].default_value = 3.0; nt.links.new(em.outputs[0], izl.inputs[0]); me.materials.append(m)
NATPIS = bpy.data.objects.new("EP28_TVNatpis", me); scn.collection.objects.link(NATPIS)
NATPIS.matrix_world = Matrix.Translation(EKRAN + VAN * 0.0045 - GORE * ZH * 0.34) @ B.to_4x4() @ Matrix.Rotation(math.pi / 2, 4, "X")

ld = bpy.data.lights.new("EP28_TVSvjetlo", "AREA"); ld.energy = 90.0; ld.size = 0.6; ld.color = (0.6, 0.8, 1.0)
SV = bpy.data.objects.new("EP28_TVSvjetlo", ld); scn.collection.objects.link(SV)
SV.matrix_world = Matrix.Translation(EKRAN + VAN * 0.3) @ (B @ Matrix.Rotation(math.pi / 2, 3, "X")).to_4x4()   # svijetli prema van
LED_TV = EA.kugla("EP28_TVLed", 0.006, EKRAN + VAN * 0.006 - GORE * (ZH / 2 + 0.018) + DESNO * ZW * 0.42, EA.mat("EP28_LedCrvena", (1.0, 0.05, 0.03), 0.3, emisija=8.0)) \
    if hasattr(EA, "kugla") else None

def vidljiv(o, f, da):
    o.hide_render = not da; o.hide_viewport = not da
    o.keyframe_insert("hide_render", frame=f); o.keyframe_insert("hide_viewport", frame=f)

# ---------------- daljinski na stoliću (lokalno x -0,015, y 0,175), vrh prema TV-u ----------------
SR = STOLIC.matrix_world.to_3x3().normalized()
DP = STOLIC.matrix_world.translation + SR @ Vector((-0.015 * MJ, 0.175 * MJ, 0)) + Vector((0, 0, 0.445 * MJ + 0.011))
DALJ = EA.kutija("EP28_Daljinski", (0.045, 0.16, 0.022), DP, (0.17, 0.18, 0.2), ishodiste=(0, 0, 0), hrap=0.4)
DALJ.rotation_euler.z = math.atan2(-VAN.x, VAN.y) + math.pi                     # +y daljinskog prema TV-u
LED_D = EA.kugla("EP28_DaljLed", 0.0045, DP, EA.mat("EP28_LedDalj", (1.0, 0.1, 0.05), 0.3, emisija=25.0)) if hasattr(EA, "kugla") else None
if LED_D:
    LED_D.parent = DALJ; LED_D.matrix_parent_inverse = Matrix.Identity(4); LED_D.location = (0, 0.081, 0.0)

# ---------------- kauč: točke ----------------
scn.frame_set(1); AN._osvjezi()
W = [KT.kt(KAUC, "Sjedalo_%d" % i) for i in (1, 2, 3)]
RUB = KT.kt_svojstvo(KAUC, "Sjedalo_1", "rub", 0.4)
NAPR = (W[0].to_3x3().normalized() @ Vector((0, -1, 0))); NAPR.z = 0; NAPR.normalize()
SRED = [w.translation + NAPR * RUB * 0.5 for w in W]
UZD = (SRED[0] - SRED[1]); UZD.z = 0; UZD.normalize()                            # prema kraju s glavom
GLAVA_DO = SRED[0] + (SRED[0] - SRED[1]) * 0.5 + UZD * 0.05
# 21. 12. v2: poluležeći - leđa na naslonjaču (s jastukom), stopala na jastucima sjedala, gleda TV niz tijelo
OSLONAC = SRED[0] + (SRED[0] - SRED[1]) * 0.5; OSLONAC.z = KAUC.matrix_world.translation.z + 0.66 * MJ + 0.03
NOGE_Z = KAUC.matrix_world.translation.z + 0.5 * MJ + 0.06
OSLONAC = OSLONAC - UZD * 0.11                                                  # jastuk FP025 iza leđa (debljina 0,14)
LEZI = dict(oslonac=OSLONAC, nagib=-86.0, savij=(22.0, 32.0), ruke="trbuh", noge_z=NOGE_Z)   # srednji: savitljivi trup (trup3)
LEZI_KRUT = dict(oslonac=OSLONAC, nagib=-62.0, ruke="trbuh", noge_z=NOGE_Z)                     # mali još bez trup3
PREMA = SRED[2] + (SRED[2] - SRED[1]) * 3

# ---------------- likovi ----------------
L100, r100 = EA.lik(100, EA.tlo(-1.0, 0.0), (1.0, 0.0, 0))
import trup3; trup3.primijeni(L100)                                              # 21. 12.: savitljivi trup (recept)
AN.A216_lezi(L100, KAUC, PREMA, 1, mjesto=2, prekrizene=True, **LEZI)             # prvo tu - po njoj stoji jastuk
L903, r903 = EA.lik(903, EA.tlo(0.45, -1.45), (-1.2, -0.4, 0))
trup3.primijeni(L903)
# jastuk iza leđa srednjeg (uz prsa, os z jastuka = naprijed kosti prsa); ostaje na kauču i za malog
scn.frame_set(1); AN._osvjezi()
MP_ = r100.matrix_world @ r100.pose.bones["prsa"].matrix
JAS = EA.kutija("EP28_Jastuk", (0.42, 0.38, 0.14), Vector((0, 0, 0)), (0.56, 0.73, 0.59), ishodiste=(0, 0, 0))
JAS.matrix_world = Matrix.Translation(MP_ @ Vector((0, 0.04, -(L100["m_straga"] + 0.075)))) @ MP_.to_3x3().normalized().to_4x4()
# 21. 12.: srednji 9 cm lijevo (prema glavi) - legne na jastuk; ruke šire i dalje od trupa (deblji je od malog)
AN.A216_lezi(L100, KAUC, PREMA, 1, mjesto=2, prekrizene=True, **dict(LEZI, oslonac=OSLONAC + UZD * 0.09, ruke_sirina=0.15, ruke_razmak=0.03))
scn.frame_set(1); AN._osvjezi()
# 21. 12.: kamera iz Kresimirova pogleda u Blenderu (viewport 50 mm, širina kadra ista -> 9:16 objektiv 28 mm)
KAM_M = Matrix(((0.15257, -0.20671, 0.96643, 3.17006), (0.98829, 0.03191, -0.1492, -0.46008),
                (0.0, 0.97788, 0.20916, 1.39346), (0.0, 0.0, 0.0, 1.0)))
# 23. 12. (Kresimir: "ne vidi se televizor"): dalje i 15° ulijevo oko scene, cijeli TV i zaslon u kadru; stari pogled iznad ostaje kao zapis
from mathutils import Euler
KAM_M = Matrix.Translation((3.883, -1.761, 1.543)) @ Euler((1.3788, 0.0, 1.1995)).to_matrix().to_4x4()
kam = lambda: KAM_M.translation.copy()
ekr = lambda: EKRAN.copy()
oci100 = lambda: EA.oci(L100); oci903 = lambda: EA.oci(L903)
K = {}
# mali dođe do kauča, gurne srednjeg - nema mjesta, slegne ramenima
P = L903.matrix_world.translation.copy(); PRED_K = EA.tlo(-0.92, -0.36)       # 21. 12. (Gemini): 10 cm dalje od kauča - noge malog prolazile kroz noge srednjeg
k = AN.A02_hoda(L903, [P, EA.tlo(-0.45, -0.95), PRED_K], s(0.3), brzina=1.2); K["stigao"] = k
scn.frame_set(1); AN._osvjezi()
pt = r100.pose.bones["tijelo"]; PRSA = r100.matrix_world @ ((pt.head + pt.tail) * 0.5) + Vector((0, 0, 0.06))
k = AN.A20_okreni_se(L903, PRSA, k + 1, trajanje=0.4)
# 21. 12. (Gemini 2): mali gurne rub jastuka (ne prsa) - ruka i tijelo ne prolaze kroz srednjeg
GURNI = PRSA + (Vector((PRED_K.x - PRSA.x, PRED_K.y - PRSA.y, 0)).normalized() * 0.16) - Vector((0, 0, 0.05))
fd, k = AN.A202_gurne_rukom(L903, GURNI, k + 2, trajanje=0.9, dubina=0.04, drzi=0.3); K["gura"] = fd
k = AN.A36_slegne_ramenima(L903, k + 2, trajanje=1.0); K["slegne"] = k
# daljinski
k = AN.A02_hoda(L903, [L903.matrix_world.translation.copy(), EA.tlo(-0.9, -0.16)], k + 4, brzina=1.1)
k = AN.A20_okreni_se(L903, DALJ.location, k + 1, trajanje=0.5)
K["vidi_dalj"] = k - s(1.0)
k = AN.A147_podigni_predmet(L903, DALJ, k + 1, trajanje=0.9); K["daljinski"] = k
k = AN.A20_okreni_se(L903, ekr(), k + 1, trajanje=0.4)
k_n9 = k + 2; lik3_lice.namigni(r903, k_n9, strana="L", trajanje=12, osmijeh=1.0); K["namig903"] = k_n9
fk, k = AN.A211_klikne(L903, DALJ, ekr(), k_n9 + 12, trajanje=0.8); K["ugasi"] = fk

# TV: vrti se logo do gašenja; pri gašenju slika se sažme u crtu i nestane
FO = fk + 2
for f in range(1, FO + 1):
    LOGO.scale.x = math.cos(2 * math.pi * f / s(2.6)); LOGO.keyframe_insert("scale", frame=f)
for o in (LOGO, NATPIS): vidljiv(o, 1, True); vidljiv(o, FO + 1, False)
for o in (POZ,):
    o.scale = (1, 1, 1); o.keyframe_insert("scale", frame=FO)
    o.scale = (1, 1, 0.015); o.keyframe_insert("scale", frame=FO + 3)
    o.scale = (0.0, 1, 0.01); o.keyframe_insert("scale", frame=FO + 6)
    vidljiv(o, 1, True); vidljiv(o, FO + 6, False)
E_LD = ld.energy; ld.keyframe_insert("energy", frame=FO); ld.energy = 0.0; ld.keyframe_insert("energy", frame=FO + 4)
if LED_TV: vidljiv(LED_TV, 1, False); vidljiv(LED_TV, FO + 8, True)
if LED_D:
    vidljiv(LED_D, 1, False); vidljiv(LED_D, fk - 1, True); vidljiv(LED_D, fk + 4, False)

# srednji: ljut se ustane i krene prema TV-u; mali u tom trenutku skoči na kauč i legne
EA.disi(L100, 2, fk + 10, seed=100)
k1 = AN.A217_ustane_iz_lezanja(L100, fk + 14, trajanje=1.6, mjesto=3); K["100_stoji"] = k1
PRED_TV = EA.tlo(EKRAN.x + VAN.x * 0.5 + 0.12, EKRAN.y + VAN.y * 0.5)            # pred TV-om, uz kraj kauča s nogama
k1 = AN.A02_hoda(L100, [L100.matrix_world.translation.copy(), EA.tlo(-1.1, 0.62), PRED_TV], k1 + 1, brzina=1.3)
K["100_kod_tv"] = k1
k = AN.A218_skoci_i_legne(L903, KAUC, PREMA, K["100_stoji"] + 3, trajanje=1.0, mjesto=2, **LEZI); K["mali_lezi"] = k
# 21. 12. (Gemini): mali iz ležanja opet klikne daljinskim - TV se upali srednjem pred nosom
fk2, _ = AN.A211_klikne(L903, DALJ, ekr(), max(K["mali_lezi"] + 2, K["100_kod_tv"] - 12), trajanje=0.7); K["upali"] = fk2
FO2 = fk2 + 2
POZ.scale = (0.0, 1, 0.01); POZ.keyframe_insert("scale", frame=FO2); POZ.scale = (1, 1, 0.015); POZ.keyframe_insert("scale", frame=FO2 + 3)
POZ.scale = (1, 1, 1); POZ.keyframe_insert("scale", frame=FO2 + 6); vidljiv(POZ, FO2, True)
for o in (LOGO, NATPIS): vidljiv(o, FO2 + 6, True)
for f in range(FO2 + 6, KRAJ + 1):
    LOGO.scale.x = math.cos(2 * math.pi * (f - FO2 - 6) / s(2.6)); LOGO.keyframe_insert("scale", frame=f)
ld.energy = 0.0; ld.keyframe_insert("energy", frame=FO2); ld.energy = E_LD; ld.keyframe_insert("energy", frame=FO2 + 4)
if LED_TV: vidljiv(LED_TV, FO2, False)
if LED_D: vidljiv(LED_D, fk2 - 1, True); vidljiv(LED_D, fk2 + 4, False)
k1 = AN.A20_okreni_se(L100, oci903(), max(k1 + 2, FO2 + 10), trajanje=0.7); K["100_okrenut"] = k1
k1 = AN.A13_razocaranje(L100, k1 + 3, trajanje=1.5)
EA.disi(L100, k1, KRAJ, seed=101)
k_n = max(k + 6, K["100_okrenut"] + 4); lik3_lice.namigni(r903, k_n, strana="L", trajanje=14, osmijeh=1.0); K["namig_kraj"] = k_n
lik3_lice.mrdni_usima(r903, k_n + 18)
AN.A182b_u_saci(L903, DALJ, K["daljinski"], KRAJ, ruka="R")                      # na kraju: daljinski prati ruku i u ležanju

# daljinski se okreće s likom (vrh naprijed, kao u ruci)
for f in range(K["daljinski"], KRAJ + 1):
    scn.frame_set(f); DALJ.rotation_euler = (0.0, 0.0, L903.matrix_world.to_euler().z + math.pi); DALJ.keyframe_insert("rotation_euler", frame=f)

# ---------------- pogledi i emocije ----------------
def pogledi_lezi(L, plan, udio=0.9):
    """ležeći: glava smije više naprijed (brada prema prsima), bez granice od 12° za kapu/šešir iz EA.pogledi"""
    rig = AN.rig_od(L)
    for cilj, od, do in plan:
        if do <= od: continue
        AN._ocisti(rig, ("glava",), od - 1, do + 1)
        for f_ in list(range(od, do, 3)) + [do]:
            scn.frame_set(f_); c = cilj() if callable(cilj) else Vector(cilj)
            AN.A174_gledaj(L, c, glava=udio, najvise=85.0, kadar=f_); rig.pose.bones["glava"].keyframe_insert("rotation_euler", frame=f_)
            if f_ % 6 == 0: lik3_lice.pogled_u(rig, c, kadar=f_)
pogledi_lezi(L100, [(ekr, 1, K["gura"] - 3), (oci903, K["gura"] - 2, K["slegne"] + 6), (ekr, K["slegne"] + 7, K["ugasi"] + 1),
                    (oci903, K["ugasi"] + 2, K["ugasi"] + 13)])
EA.pogledi(L100, [(oci903, K["ugasi"] + 14, K["100_stoji"] - 2), (ekr, K["100_stoji"] - 1, max(K["100_kod_tv"], FO2 + 8)),
                  (oci903, max(K["100_kod_tv"], FO2 + 8) + 1, K["100_okrenut"] + 2), (kam, K["100_okrenut"] + 3, KRAJ)])   # vidi malog -> u kameru
EA.pogledi(L903, [(oci100, K["stigao"] - 10, K["slegne"]), (lambda: DALJ.matrix_world.translation, K["slegne"] + 1, K["daljinski"]),
                  (kam, K["namig903"] - 2, K["namig903"] + 11), (ekr, K["namig903"] + 12, K["ugasi"] + 8),
                  (oci100, K["ugasi"] + 9, K["mali_lezi"] - 12)], udio=0.6)
pogledi_lezi(L903, [(oci100, K["mali_lezi"], K["namig_kraj"] - 3), (kam, K["namig_kraj"] - 2, KRAJ)], udio=0.7)
EA.emocije(L100, [("zadovoljan", 1), ("ljut", K["gura"] - 2), ("neutralan", K["slegne"] + 8), ("iznenadjen", K["ugasi"] + 2),
                  ("ljut", K["ugasi"] + 10), ("iznenadjen", FO2 + 1), ("ljut", K["100_okrenut"] - 2)], KRAJ)   # 21. 12. (Gemini): ostaje ljut, u kameru
EA.emocije(L903, [("znatizeljan", 1), ("fokus", K["gura"] - 8), ("razocaran", K["gura"] + 8), ("razmislja", K["slegne"] + 2),
                  ("veseo", K["namig903"]), ("odusevljen", K["ugasi"] + 6), ("veseo", K["mali_lezi"])], KRAJ)
EA.zagladi([L100, L903], KRAJ, glavni=L903)

def drzi_lice(broj, od, do):
    """v3: izraz iz kadra 'do' vrijedi već od 'od' (na 'od' je znao ostati osnovni osmijeh pa se lice polako mijenjalo).
    briše ključeve lica (usta, kapci, obrve) lika L3_<broj> između od i do - izraz s ključa 'od' drži se do 'do'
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
            v_ = fc.evaluate(do)
            for k in [k for k in fc.keyframe_points if od < k.co.x < do][::-1]: fc.keyframe_points.remove(k)
            fc.keyframe_points.insert(od, v_); fc.update()
drzi_lice(100, K["100_okrenut"] + 2, KRAJ)                                   # 21. 12. (Gemini 2): ljut bez prekida do kraja
AN.A219_odmahne_glavom(L100, K["gura"] + 2, trajanje=1.0, puta=3, kut=20.0)      # "ne" malome, namrgođen
INFO("kadrovi", K, "KRAJ", KRAJ)

KAM = EA.kamera("EP28", [L100, L903, KAUC, POZ], KRAJ, smjer=45.0, nagib=-0.2)
# 21. 12.: kamera = Kresimirov pogled (KAM_M gore)
if KAM.animation_data: KAM.animation_data_clear()
KAM.rotation_mode = "XYZ"; KAM.matrix_world = KAM_M   # v3: 2,5° ulijevo, srednjem je glava bila odrezana
KAM.data.lens = 40.0  # v3: 44 je bilo preblizu (likovi od ruba do ruba); 40 = najbliže da oba stanu
#                                                              # 21. 12. (Gemini 2): još ~20 % bliže (bilo 35)
# KAM.data.lens = 35.0                                                               # 21. 12. (Gemini): 25 % bliže (bilo 28); KAM.data.sensor_width = 36.0; KAM.data.sensor_fit = "AUTO"; KAM.data.shift_x = KAM.data.shift_y = 0.0
EA.spremi("EP28_Dnevni_Kauc", KAM)
