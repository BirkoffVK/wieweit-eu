# EP44 Tko poznaje susjede (22. 12. 2026., oglas; kontekst Video-Sprint/V-44-Tko-poznaje-susjede.md).
# Pult kao u kvizu: sprijeda nagnuta karta Europe (FK02) s tri staze, iza nje tri velika dugmeta i trojka.
# Srednji (100, Wie) namigne (A178) i pritisne plavo dugme (A201): autobus se jedva makne. Mali (903 -> 107, Little Q) pritisne zeleno,
# auto dođe do trećine, on poskakuje (A209). Cura (104 -> 127, Weit) mirno pritisne crveno: raketa zadrhti i preleti cijelu kartu u luku.
# Weit slavi (A14) i sporo trepne (A189), Wie se uhvati za glavu i ostane ljut do kraja.
# 408 sličica (17 s, 24 fps), jedan miran kadar, gornja trećina prazna. Finalni: FL100, FL107, FL127, FK02, FP010, FP014, FP015, FP050, FP051.
#   bash krug2.sh EP44 SC_05_Living_Room ep44_susjedi.py v1 "12 38 58 92 124 166 196 206 236 260 330 400"
import bpy, bmesh, sys, math, random
from mathutils import Vector, Matrix, Quaternion
sys.path.insert(0, r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/blender/oglas/kompleti/")
import ep_alati as EA, trup3, alati, finalni, oglas_kamera as OK
from ep_alati import AN, KT, lik3_lice
EA.OUT = r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/Video -2 krug/_rad/blender/"
scn, _ = EA.pocetak(17.0); scn.render.fps = 24; KRAJ = 408; scn.frame_start, scn.frame_end = 1, KRAJ
O = EA.O; MJ = KT.MJ; t = lambda a, b: (b - a) / 24.0; V = lambda x, y, z=0.0: Vector((x, y, z))
INFO = lambda *a: print("EP44", *a)
EA.sakrij(*[o.name for o in list(O) if o.name.startswith("I_")])

# ---------------- finalni modeli ----------------
def model(ime, sifra, objekt, sk, roditelj=None, loc=(0, 0, 0)):
    m, nema = finalni._ucitaj(finalni.put_modela(sifra), (objekt,)); assert not nema, nema
    o = bpy.data.objects.new(ime, m[objekt]); scn.collection.objects.link(o); o.scale = (sk,) * 3; o["fin"] = objekt; o.parent = roditelj; o.location = loc; return o
def prazan(ime, roditelj=None, loc=(0, 0, 0)):
    e = bpy.data.objects.new(ime, None); scn.collection.objects.link(e); e.parent = roditelj; e.location = loc; e.empty_display_size = 0.05; return e
lin = lambda h: tuple((c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4) for c in (int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)))
def vozilo(ime, sifra, sk, boja=None):
    """vozilo iz više dijelova pod jednim korijenom (karoserija, kotači ... povezane mreže)"""
    kor = prazan(ime, KARTA); kor.scale = (sk,) * 3; kor.rotation_mode = "QUATERNION"
    with bpy.data.libraries.load(finalni.put_modela(sifra), link=True) as (s, d): d.objects = list(s.objects)
    for u in [u for u in d.objects if u and u.type == "MESH"]:
        o = bpy.data.objects.new(ime + "_" + u.name, u.data); scn.collection.objects.link(o); o.parent = kor; o.location = u.location; o.rotation_euler = u.rotation_euler
        if "boja" in u.keys(): o["boja"] = list(lin(boja)) if boja else list(u["boja"]); INFO("boja", ime, u.name, [round(x, 2) for x in u["boja"]])
    return kor

# ---------------- pult i nagnuta karta (mjere iz FP051 / FK02, sve u KARTA u stvarnoj veličini) ----------------
KUT = math.radians(20); S_, ZP, ZS, POL = 1.85, 0.20, 0.67, 0.56; DUB = S_ * math.cos(KUT)
PULT = model("EP44_Pult", "FP051", "FP051_Pult", MJ)
KARTA = prazan("EP44_Karta", None, V(0, S_ / 2 * math.cos(KUT), ZP + S_ / 2 * math.sin(KUT) + 0.0005) * MJ); KARTA.rotation_euler = (KUT, 0, 0); KARTA.scale = (MJ,) * 3
for d in ("Ploca", "Zemlje", "Gore"): model("EP44_Karta_" + d, "FK02", "FK02_" + d, 1.0, KARTA)
AN._osvjezi(); ZV = 0.052
def geo(lat, lon, z=ZV):
    return V(((lon + 11.701) * math.cos(math.radians(52.99)) * 24.746 - 326) * 0.00259, -((72.387 - lat) * 24.746 - 610) * 0.00259, z)

# ---------------- staze ----------------
R_BUS = [geo(48.3, -1.4), geo(48.9, 2.6), geo(50.5, 7.4), geo(52.2, 13.2), geo(52.3, 21.0), geo(53.0, 27.0)]
R_AUTO = [geo(44.7, 0.6), geo(45.2, 4.8), geo(44.7, 8.0), geo(45.3, 11.0), geo(45.9, 15.0), geo(44.8, 20.4), geo(44.5, 26.2)]
S_RAK, G_RAK = geo(39.6, -7.6), geo(38.6, 23.3)
def gusto(P, n=160):
    """Catmull-Rom kroz točke, n jednako dugih koraka"""
    Q = [P[0] * 2 - P[1]] + P + [P[-1] * 2 - P[-2]]; G = []
    for i in range(1, len(Q) - 2):
        a, b, c, d = Q[i - 1:i + 3]
        for k in range(24):
            u = k / 24; G.append(0.5 * (2 * b + (c - a) * u + (2 * a - 5 * b + 4 * c - d) * u * u + (3 * b - a - 3 * c + d) * u ** 3))
    G.append(P[-1]); l = [0.0]
    for i in range(1, len(G)): l.append(l[-1] + (G[i] - G[i - 1]).length)
    out, j = [], 0
    for i in range(n + 1):
        x = l[-1] * i / n
        while j < len(l) - 2 and l[j + 1] < x: j += 1
        out.append(G[j].lerp(G[j + 1], (x - l[j]) / max(1e-9, l[j + 1] - l[j])))
    return out
def traka(ime, P, sirina, boja, z, korak=0, emisija=0.0):
    """ravna traka na karti; korak > 0: crtkano (korak odsječaka puno, korak prazno)"""
    bm = bmesh.new(); G = gusto(P)
    for i in range(len(G) - 1):
        if korak and (i // korak) % 2: continue
        a, b = G[i], G[i + 1]; da = G[min(i + 1, len(G) - 1)] - G[max(i - 1, 0)]; db = G[min(i + 2, len(G) - 1)] - G[i]
        na, nb = [Vector((-d.y, d.x, 0)).normalized() * sirina / 2 for d in (da, db)]; h = Vector((0, 0, z))
        bm.faces.new([bm.verts.new(p + h) for p in (a - na, b - nb, b + nb, a + na)])
    o = EA._obj(ime, bm, EA.mat(ime, boja, 0.6, emisija=emisija)); o.parent = KARTA; o.matrix_parent_inverse = Matrix.Identity(4); return o
SIVA, BIJ = lin("#3A3F4A"), (0.95, 0.95, 0.93)
for n, P in (("Bus", R_BUS), ("Auto", R_AUTO)):
    traka("EP44_Staza" + n, P, 0.062, SIVA, 0.0016); traka("EP44_Crta" + n, P, 0.007, BIJ, 0.0026, korak=3)
traka("EP44_StazaRaketa", [S_RAK, S_RAK.lerp(G_RAK, 0.5), G_RAK], 0.022, lin("#FFFFFF"), 0.0016, korak=4)
def krug(ime, p, r, boja, z, e=0.0):
    o = EA.valjak(ime, r, 0.004, (0, 0, 0), boja, emisija=e); o.parent = KARTA; o.matrix_parent_inverse = Matrix.Identity(4); o.location = p + Vector((0, 0, z)); return o
for n, p, r in (("Start", S_RAK, 0.092), ("Cilj", G_RAK, 0.105)): krug("EP44_%sVani" % n, p, r, (0.95, 0.95, 0.93), 0.003); krug("EP44_%sUnutra" % n, p, r * 0.72, lin("#D9383A"), 0.0045)

# ---------------- vozila ----------------
PLAVA, ZELENA, CRVENA = "#1F6FE0", "#17A05A", "#D9383A"
BUS = vozilo("EP44_Bus", "FP014", 0.070); AUTO = vozilo("EP44_Auto", "FP015", 0.120, ZELENA)
RAK = prazan("EP44_Raketa", KARTA); RAK.scale = (0.175,) * 3; RAK.rotation_mode = "QUATERNION"
model("EP44_Raketa_Tijelo", "FP050", "FP050_Raketa", 1.0, RAK); PLA = model("EP44_Raketa_Plamen", "FP050", "FP050_Plamen", 0.001, RAK)
def na_putu(o, G, u, f):
    x = max(0.0, min(1.0, u)) * (len(G) - 1); i = min(int(x), len(G) - 2); p = G[i].lerp(G[i + 1], x - i); d = G[min(i + 6, len(G) - 1)] - G[max(i - 5, 0)]
    o.location = p + Vector((0, 0, 0.003)); o.rotation_quaternion = Quaternion((0, 0, 1), math.atan2(d.y, d.x))
    o.keyframe_insert("location", frame=f); o.keyframe_insert("rotation_quaternion", frame=f)
GB, GA = gusto(R_BUS), gusto(R_AUTO)

# ---------------- dugmad na polici ----------------
BK = 0.55; Y_D = (DUB + POL / 2) * MJ; Z_D = ZS * MJ; X_D = (-0.41, 0.0, 0.41); DUGME = []
for n, x, h in zip(("Wie", "Q", "Weit"), X_D, (PLAVA, ZELENA, CRVENA)):
    k = prazan("EP44_Dugme" + n, None, (x, Y_D, Z_D)); k.scale = (BK,) * 3
    model("EP44_Dugme%s_Stalak" % n, "FP010", "FP010_Stalak", 1.0, k); model("EP44_Dugme%s_Rub" % n, "FP010", "FP010_Rub", 1.0, k, (0, 0, 0.34))
    kapa = model("EP44_Dugme%s_Kapa" % n, "FP010", "FP010_Dugme", 1.0, k, (0, 0, 0.365)); DUGME.append(kapa)
    m = kapa.data.materials[0].copy(); m.name = "EP44_Kapa" + n; m.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (*lin(h), 1); m.diffuse_color = (*lin(h), 1)
    kapa.material_slots[0].link = "OBJECT"; kapa.material_slots[0].material = m
    pz = model("EP44_Dugme%s_Znak" % n, "FP010", "FP010_Play", 1.0, kapa, (0, 0, 0.0755)); pz.rotation_euler = (0, 0, math.radians(90))
VRH_D = Z_D + 0.44 * BK; TOCKA = [V(x, Y_D + 0.015, VRH_D) for x in X_D]
def utisni(i, f, do):
    for ff, dz in ((1, 0), (f - 3, 0), (f, -0.05), (do, -0.05), (do + 4, 0)): DUGME[i].location.z = 0.365 + dz; DUGME[i].keyframe_insert("location", frame=ff)

# ---------------- likovi iza pulta ----------------
Y_L = (DUB + POL + 0.02) * MJ + 0.19; STEP = 0.285 * MJ
L1, r1 = EA.lik(100, V(X_D[0] - 0.03, Y_L), V(X_D[0] + 0.05, 0)); LQ, rq = EA.lik(903, V(0, Y_L), V(0, 0)); L2, r2 = EA.lik(104, V(X_D[2] + 0.03, Y_L), V(X_D[2] - 0.05, 0))
for L in (L1, LQ, L2): trup3.primijeni(L)
for L, z in ((L1, 0.0), (LQ, STEP), (L2, 0.0)): L.location.z = z
model("EP44_Stepenica", "FP051", "FP051_Stepenica", MJ, None, (0, Y_L + 0.02, 0)); AN._osvjezi()

# ---------------- radnja: Wie (bus), Little Q (auto), Weit (raketa) ----------------
poz = lambda o, dz=0.0: (lambda: o.matrix_world.translation + Vector((0, 0, dz)))
na_putu(BUS, GB, 0, 1); na_putu(AUTO, GA, 0, 1); RAK.location = S_RAK + Vector((0, 0, 0.02)); RAK.keyframe_insert("location", frame=1); RAK.keyframe_insert("rotation_quaternion", frame=1)
AN._osvjezi(); scn.frame_set(1)
AN.A178_odmjeri(L1, poz(BUS, 0.03)(), 4, trajanje=t(4, 24), ruka="R", namig=True)
p1, k1 = AN.A201_pritisni_dugme(L1, TOCKA[0], 26, trajanje=t(26, 45), ruka="R", drzi=0.25); utisni(0, p1, k1 - 8)
F_BUS = p1 + 1
for i in range(13): na_putu(BUS, GB, 0.13 * (i / 12) ** 1.6, F_BUS + i)                          # krene pa naglo stane
q0 = BUS.rotation_quaternion.copy()
for j, a in enumerate((7, -4, 2, 0)): BUS.rotation_quaternion = q0 @ Quaternion((0, 1, 0), math.radians(a)); BUS.keyframe_insert("rotation_quaternion", frame=F_BUS + 14 + j * 3)
k1b = AN.A13_razocaranje(L1, 60, trajanje=t(60, 90))
p2, k2 = AN.A201_pritisni_dugme(LQ, TOCKA[1], 76, trajanje=t(76, 94), ruka="R", drzi=0.2); utisni(1, p2, k2 - 7)
F_AUTO = p2 + 1
for i in range(37): u = i / 36; na_putu(AUTO, GA, 0.34 * (1 - (1 - u) ** 2.2), F_AUTO + i)
k2b = AN.A209_poskakuje(LQ, k2 + 2, puta=3, visina=0.14, ruke="prazno")
p3, k3 = AN.A201_pritisni_dugme(L2, TOCKA[2], 152, trajanje=t(152, 174), ruka="L", drzi=0.3); utisni(2, p3, k3 - 8)
D0 = p3 + 2; F0 = D0 + 11; NL = 43; FK = F0 + NL; VIS = 0.62; rnd = random.Random(44)
for i in range(11): RAK.location = S_RAK + Vector((rnd.uniform(-1, 1) * 0.007, rnd.uniform(-1, 1) * 0.007, 0.02)); RAK.keyframe_insert("location", frame=D0 + i)
def luk(u): p = S_RAK.lerp(G_RAK, u); p.z += 0.02 + 4 * VIS * u * (1 - u); return p
TRAG = []
for i in range(NL + 1):
    u = i / NL; e = u * u * (3 - 2 * u) * 0.5 + u * 0.5; d = luk(min(1, e + 0.01)) - luk(max(0, e - 0.01)); q = Vector((0, 0, 1)).rotation_difference(d.normalized())
    if e < 0.10: q = Quaternion().slerp(q, e / 0.10)
    if e > 0.86: w = (e - 0.86) / 0.14; q = q.slerp(Quaternion(), w * w * (3 - 2 * w))
    RAK.location = luk(e); RAK.rotation_quaternion = q; RAK.keyframe_insert("location", frame=F0 + i); RAK.keyframe_insert("rotation_quaternion", frame=F0 + i)
    if i and i % 1 == 0 and e < 0.96: TRAG.append((F0 + i, luk(max(0, e - 0.012))))
for f, s in ((1, 0.001), (D0 - 1, 0.001), (D0 + 2, 0.5), (F0, 0.8), (F0 + 6, 1.15), (FK - 8, 0.9), (FK, 0.25), (FK + 3, 0.001)): PLA.scale = (min(1, s),) * 2 + (s,); PLA.keyframe_insert("scale", frame=f)
MT = EA.mat("EP44_Trag", lin("#F5B731"), 0.4, emisija=1.6)
for j, (f, p) in enumerate(TRAG):                                        # zlatni trag: raste za raketom, stoji pa nestane od početka
    o = EA.kugla("EP44_Trag_%02d" % j, 0.021, (0, 0, 0), MT); o.parent = KARTA; o.matrix_parent_inverse = Matrix.Identity(4); o.location = p; g = FK + 18 + j // 2
    for ff, s in ((1, 0.0), (f, 0.0), (f + 1, 1.0), (g, 1.0), (g + 7, 0.0)): o.scale = (s,) * 3; o.keyframe_insert("scale", frame=ff)
INFO("kadrovi", dict(bus=F_BUS, wie=(k1, k1b), auto=F_AUTO, q=(k2, k2b), raketa=(D0, F0, FK), weit=k3))
k3b = AN.A14_pobjeda(L2, FK + 3, trajanje=1.7, intenzitet=0.6)
AN.A189_spori_treptaj(L2, 326)
kq = AN.A209_poskakuje(LQ, FK + 6, puta=2, visina=0.12, ruke="prazno")
for f_ in (300, 366): lik3_lice.mrdni_usima(rq, f_)
F_G = FK + 8
for f, a, b in ((F_G - 4, 0, 0), (F_G + 12, 8, 7), (336, 8, 7), (354, 11, 9), (KRAJ, 11, 9)): AN._savij_trup(L1, f, a, b)
n1 = AN._naprijed_lika(L1); sk1 = r1.matrix_world.to_scale().x
AN._sake_kod_glave(L1, F_G, 1.0, lambda k: AN._sredina_glave(k) + n1 * 0.15 * AN._glava_r(k) * sk1 + Vector((0, 0, 0.1 * AN._glava_r(k) * sk1)), 1.05, natrag=3, kim=-3, do=336)
for L, od, do, s in ((L1, k1b + 2, F_G - 6, 1), (L1, 352, KRAJ, 2), (LQ, 1, 74, 3), (LQ, k2b + 2, FK + 4, 4), (LQ, kq + 2, KRAJ, 5), (L2, 1, 150, 6), (L2, k3 + 2, FK + 1, 7), (L2, k3b + 2, KRAJ, 8)): EA.disi(L, od, do, seed=s)

# ---------------- kamera ----------------
T = [V(s * 0.93 * MJ, 0, z) for s in (-1, 1) for z in (0.02, ZP * MJ)] + [KARTA.matrix_world @ luk(0.5)]
for f in list(range(1, KRAJ, 8)) + [KRAJ]:
    scn.frame_set(f)
    for L in (L1, LQ, L2):
        for o in L.children_recursive:
            if o.type == "MESH" and not o.hide_render:
                for v in list(o.data.vertices)[::9]:
                    p = o.matrix_world @ v.co
                    if p.z > 0.6: T.append(p)
KAM = OK.slozi("EP44_9x16", T, smjer=0.0, nagib=-13.0, lens=70, rub=0.98)
OK.upisi(KAM, zid_y=(V(0, Y_L) - KAM.location).to_2d().length + 2.6, boja=(0.010, 0.070, 0.115))
kam = lambda: KAM.matrix_world.translation.copy()

# ---------------- pogledi i lice ----------------
oci = lambda L: (lambda: EA.oci(L)); bus, auto, rak = poz(BUS, 0.05), poz(AUTO, 0.04), poz(RAK, 0.1)
EA.pogledi(L1, [(bus, F_BUS, 62), (auto, F_AUTO + 2, 146), (oci(L2), 152, D0 - 2), (rak, D0, FK + 6), (oci(L2), 268, 300), (kam, 356, KRAJ)], udio=0.5)
EA.pogledi(LQ, [(oci(L1), 1, 24), (bus, F_BUS - 2, 66), (auto, F_AUTO, 146), (oci(L2), 152, D0 - 2), (rak, D0, FK + 6), (oci(L2), 256, 300), (kam, 308, KRAJ)], udio=0.5)
EA.pogledi(L2, [(kam, 1, 26), (bus, F_BUS - 2, 72), (auto, F_AUTO - 2, 140), (rak, D0, FK + 2), (kam, 268, KRAJ)], udio=0.5)
def drzi_lice(broj, od, do):
    """briše ključeve lica (usta, kapci, obrve) između od i do - izraz s ključa 'od' drži se do 'do'"""
    def krivulje(idb):
        ad = getattr(idb, "animation_data", None)
        if not ad or not ad.action: return []
        return [fc for l in ad.action.layers for st in l.strips for cb in st.channelbags for fc in cb.fcurves]
    for o in bpy.data.objects:
        if not o.name.startswith("L3_%d" % broj): continue
        sk_ = o.data.shape_keys if o.type == "MESH" and o.data.shape_keys else None
        for fc in (krivulje(sk_) if sk_ else []) + [fc for fc in krivulje(o) if any(b in fc.data_path for b in ('"kapak_', '"obrva_', '"usta"'))]:
            for k in [k for k in fc.keyframe_points if od < k.co.x < do][::-1]: fc.keyframe_points.remove(k)
            fc.update()
def izraz(L, ime, od, do):
    drzi_lice(int(L.name.split("_")[1]), od - 1, do + 1); EA.EM.emocija(L, ime, "jak", od=od, do=do, prijelaz=4, glava=False)
izraz(L1, "veseo", 26, F_BUS + 12); izraz(L1, "razocaran", 60, 100); izraz(L1, "ljut", 106, 176); izraz(L1, "iznenadjen", F0 - 4, FK + 3); izraz(L1, "ljut", FK + 9, KRAJ)
izraz(LQ, "znatizeljan", 1, F_BUS + 8); izraz(LQ, "veseo", 74, 146); izraz(LQ, "iznenadjen", F0 - 2, FK); izraz(LQ, "odusevljen", FK + 6, KRAJ)
izraz(L2, "neutralan", 1, 130); izraz(L2, "zadovoljan", 138, FK - 4); izraz(L2, "odusevljen", FK + 2, 316); izraz(L2, "zadovoljan", 336, KRAJ)
for L in (L1, LQ, L2): AN.zagladi_kost(L, "glava", FK + 6 if L is not L1 else 342, KRAJ, najvise=3.0)
for f in (F_G + 9, 262, 290, 336):                                        # šake na sljepoočnicama prema gotovoj pozi glave
    scn.frame_set(f); AN._osvjezi(); g = AN._glava_r(L1) * sk1; c = AN._sredina_glave(L1) + Vector((0, 0, 0.05 * g))
    for s, z in (("L", 0.95), ("R", -0.95)): AN._saka_svijet(L1, s, c + AN._lijevo_lika(L1) * z * g, f)
for L in (L1, LQ, L2): INFO("laktovi", L.name, alati.popravi_laktove(L, drzi=[], pomak=0.0))

# ---------------- svjetlo: studio kviza ----------------
w = bpy.data.worlds.new("EP44_Svijet"); w.use_nodes = True; scn.world = w; nt = w.node_tree
BG = nt.nodes.get("Background") or nt.nodes.new("ShaderNodeBackground"); BG.name = "Background"
if not BG.outputs[0].links:
    iz = next((n for n in nt.nodes if n.type == "OUTPUT_WORLD"), None) or nt.nodes.new("ShaderNodeOutputWorld"); nt.links.new(BG.outputs[0], iz.inputs[0])
for f in (1, KRAJ): BG.inputs["Strength"].default_value = 0.5; BG.inputs["Strength"].keyframe_insert("default_value", frame=f)
for o in [o for o in scn.objects if o.type == "LIGHT"]: bpy.data.objects.remove(o, do_unlink=True)
def povrsina(ime, loc, cilj, vel, boja, e):
    ld = bpy.data.lights.new(ime, "AREA"); ld.size = vel; ld.color = boja; ld.energy = e
    o = bpy.data.objects.new(ime, ld); scn.collection.objects.link(o); o.location = Vector(loc)
    o.rotation_euler = (Vector(cilj) - o.location).to_track_quat("-Z", "Y").to_euler(); return o
G = V(0, Y_L - 0.5, 0.7)
povrsina("EP44_SvjetloSprijeda", G + V(1.2, -2.2, 1.5), G, 1.8, (1.0, 0.96, 0.90), 52.0)
povrsina("EP44_SvjetloStraga", G + V(-1.3, 1.7, 1.5), G + V(0, 0.3, 0.3), 1.0, (1.0, 0.88, 0.68), 24.0)
EA.spremi("EP44_Karta_Susjedi", KAM)
