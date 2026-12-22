# KOMPLET F - unutrašnjost modernog vlaka (scena SC_04_Train_Interior), proceduralno.
# Kolekcije u "VL_Kit" (stvarni metri, objekt skale MJ). Vagon ide uzduž x, pod putničkog prostora na z = 0,
# os vagona y = 0, unutarnja širina 2.8 m. Školjka je u dijelovima (pod, stjenka, strop, čelo) pa se svaki dio
# može sakriti zbog kamere. Stjenka VL_Stjenka je lijeva (y = +1.4); desna je ista instanca zakrenuta za 180°.
import bpy, bmesh, math, random, sys
from mathutils import Vector, Matrix
D = r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/blender/oglas/kompleti/"
if D not in sys.path: sys.path.insert(0, D)
import importlib, ulica as UL, kolodvor as K, priroda as P
from vozila_lib import mat, Gradnja
MJ = UL.MJ
V = lambda x, y, z: Vector((x, y, z))
RX, RY, RZ = K.RX, K.RY, K.RZ
M = lambda name, hexcol, rough=0.7, **kw: mat("VL_" + name, hexcol, rough, **kw)

W2 = 1.4                     # pola unutarnje širine
DUZ = 16.0                   # duljina putničkog prostora
KORAK = 2.2                  # razmak prozora
ZP, ZG = 0.72, 1.78          # donji i gornji rub prozora
ZZ = 2.05                    # vrh stjenke (početak svoda)
ZS = 2.45                    # tjeme stropa

T = dict(
    zid=M("Zid", "#E8D3B0", 0.8), zid_t=M("ZidTamniji", "#DCC59F", 0.8), okvir=M("OkvirProzora", "#3A3F47", 0.5),
    pod=M("Pod", "#5E6878", 0.85), pod_rub=M("PodRub", "#4C5564", 0.85), strop=M("Strop", "#EBDCC2", 0.85),
    svjetlo=M("SvjetloStrop", "#FFF6E4", 0.4, emit=4.0), siva=M("Siva", "#9AA1A9", 0.4, metal=0.6),
    plava=M("SjedaloPlava", "#2F4F9A", 0.75), krem=M("Uzglavlje", "#F3E6CF", 0.8), baza=M("BazaSjedala", "#E6D6BC", 0.7),
    drvo=M("Naslon", "#D9B98A", 0.6), stol=M("Stolic", "#EAD3AA", 0.55), vrata=M("Vrata", "#353A42", 0.5),
    k_plava=M("KoferPlavi", "#2F5BA8", 0.5), k_smedi=M("KoferSmedi", "#9A6A43", 0.6), k_crveni=M("KoferCrveni", "#C8402F", 0.5),
    k_zeleni=M("KoferZeleni", "#4E8F3A", 0.5), k_kutija=M("Kutija", "#E8D7B4", 0.8), k_rucka=M("Rucka", "#2A2C30", 0.6),
)
T["staklo"] = UL.staklo_prozirno()

def kit():
    k = bpy.data.collections.get("VL_Kit")
    if k is None:
        k = bpy.data.collections.new("VL_Kit"); bpy.context.scene.collection.children.link(k)
    return k
def predmet(ime):
    k = bpy.data.collections.get(ime)
    if k:
        for o in list(k.objects): bpy.data.objects.remove(o, do_unlink=True)
    else:
        k = bpy.data.collections.new(ime); kit().children.link(k)
    return k
def zavrsi(g, ime, bevel=0.01, segs=2):
    k = predmet(ime); o = g.obj(None, k, bevel=bevel, segs=segs); o.name = ime; o.scale = (MJ, MJ, MJ)
    return o

# =============== ŠKOLJKA ===============
def pod(ime="VL_Pod"):
    g = Gradnja(ime, [T["pod"]])
    g.box(V(0, 0, -0.05), (DUZ, 2 * W2, 0.1), T["pod"])
    for s in (1, -1):
        g.box(V(0, s * (W2 - 0.06), 0.005), (DUZ, 0.116, 0.012), T["pod_rub"])               # 19. 12.: 2 mm od ruba (čelo)
    return zavrsi(g, ime, bevel=0.0)

def stjenka(ime="VL_Stjenka"):
    """lijeva stjenka (y = +W2) s prozorima, polica za prtljagu iznad prozora"""
    g = Gradnja(ime, [T["zid"]]); y = W2 + 0.04
    n = int(DUZ / KORAK); x0 = -n * KORAK / 2
    sir_p = 1.62
    g.box(V(0, y, ZP / 2), (DUZ, 0.08, ZP), T["zid"])                                     # ispod prozora
    g.box(V(0, y - 0.06, ZP - 0.03), (DUZ - 0.006, 0.12, 0.05), T["zid_t"])                       # klupčica
    g.box(V(0, y, (ZG + ZZ) / 2), (DUZ, 0.08, ZZ - ZG), T["zid"])                         # iznad prozora
    for i in range(n + 1):                                                                # stupići između prozora
        x = x0 + i * KORAK
        g.box(V(x, y, (ZP + ZG) / 2), (KORAK - sir_p, 0.08, ZG - ZP), T["zid"])
    for i in range(n):
        xc = x0 + (i + 0.5) * KORAK
        for (dx, dz, sx, sz) in ((0, ZP + 0.04, sir_p, 0.08), (0, ZG - 0.04, sir_p, 0.08),
                                 (-sir_p / 2 + 0.04, (ZP + ZG) / 2, 0.08, ZG - ZP), (sir_p / 2 - 0.04, (ZP + ZG) / 2, 0.08, ZG - ZP)):
            g.box(V(xc + dx, y - 0.045, dz), (sx, 0.03, sz), T["okvir"])
        g.box(V(xc, y - 0.045, ZP + (ZG - ZP) * 0.62), (sir_p, 0.025, 0.04), T["okvir"])   # prečka (gornji preklopni dio)
        g.box(V(xc, y + 0.01, (ZP + ZG) / 2), (sir_p, 0.01, ZG - ZP), T["staklo"])
        g.box(V(xc, y - 0.065, ZP + 0.15), (0.3, 0.04, 0.12), T["siva"]) if False else None
    # polica za prtljagu
    zpol = 1.98
    g.box(V(0, W2 - 0.24, zpol), (DUZ - 0.006, 0.48, 0.035), T["zid_t"], rot=RX(math.radians(-5)))
    g.box(V(0, W2 - 0.49, zpol + 0.04), (DUZ - 0.006, 0.03, 0.09), T["zid_t"])
    for i in range(n + 1):                                                                # nosači
        x = x0 + i * KORAK
        pts = [V(x, W2, zpol - 0.32)] + [V(x, W2 - 0.45 * math.sin(math.pi / 2 * k / 6), zpol - 0.32 * math.cos(math.pi / 2 * k / 6) - 0.02) for k in range(1, 7)]
        for p, q in zip(pts, pts[1:]): g.rod(p, q, 0.018, T["siva"], seg=6)
    # svod stropa (ova polovica)
    for k in range(8):
        a0 = math.pi / 2 * k / 8; a1 = math.pi / 2 * (k + 1) / 8
        p0 = V(0, W2 * math.cos(a0), ZZ + (ZS - ZZ) * math.sin(a0)); p1 = V(0, W2 * math.cos(a1), ZZ + (ZS - ZZ) * math.sin(a1))
        c = (p0 + p1) / 2; d = p1 - p0
        g.box(c + V(0, 0, 0.025), (DUZ, d.length + 0.01, 0.05), T["strop"], rot=RX(math.atan2(d.z, d.y) - math.pi))
    for i in range(n + 1):                                                                # rebra svoda
        x = x0 + i * KORAK
        for k in range(8):
            a0 = math.pi / 2 * k / 8; a1 = math.pi / 2 * (k + 1) / 8
            g.rod(V(x, (W2 - 0.03) * math.cos(a0), ZZ - 0.01 + (ZS - ZZ) * math.sin(a0)),
                  V(x, (W2 - 0.03) * math.cos(a1), ZZ - 0.01 + (ZS - ZZ) * math.sin(a1)), 0.025, T["zid_t"], seg=6)
    return zavrsi(g, ime, bevel=0.006)

def strop_svjetla(ime="VL_StropSvjetla"):
    g = Gradnja(ime, [T["svjetlo"]])
    n = int(DUZ / KORAK)
    for i in range(n):
        x = -n * KORAK / 2 + (i + 0.5) * KORAK
        g.box(V(x, 0, ZS - 0.03), (0.9, 0.3, 0.05), T["siva"])
        g.box(V(x, 0, ZS - 0.06), (0.8, 0.22, 0.02), T["svjetlo"])
    return zavrsi(g, ime, bevel=0.004)

def celo(ime="VL_Celo", vrata=True):
    """poprečna stjenka na x = 0 (lice prema -x), s vratima u sredini"""
    g = Gradnja(ime, [T["zid"]])
    wv = 0.9; hv = 2.0
    for s in (1, -1):
        g.box(V(0, s * (wv / 2 + (W2 - wv / 2) / 2), ZS / 2), (0.1, W2 - wv / 2, ZS), T["zid"])
    g.box(V(0, 0, (hv + ZS) / 2), (0.1, wv, ZS - hv), T["zid"])
    if not vrata:
        g.box(V(0, 0, hv / 2), (0.1, wv, hv), T["zid"])
    if vrata:
        g.box(V(-0.02, 0, hv / 2 + 0.002), (0.05, wv - 0.012, hv - 0.008), T["vrata"])        # krilo 6 mm uže od otvora, odignuto od poda
        g.box(V(-0.049, 0, 1.35), (0.01, 0.4, 0.55), T["staklo"])                          # staklo utone 1 mm u krilo (ne u ravnini)
        g.box(V(-0.06, 0, 1.35), (0.012, 0.46, 0.04), T["okvir"]) if False else None
        g.box(V(-0.064, 0.3, 1.0), (0.04, 0.03, 0.22), T["siva"])                          # kvaka utone 1 mm u krilo
        for s in (1, -1):                                                                  # okvir 3 mm ispred zida, ne u njemu
            g.box(V(-0.083, s * (wv / 2 + 0.027), hv / 2 + 0.031), (0.06, 0.066, hv + 0.054), T["okvir"])
        g.box(V(-0.083, 0, hv + 0.03), (0.06, wv + 0.13, 0.06), T["okvir"])
    return zavrsi(g, ime, bevel=0.006)

# =============== SJEDALA I OPREMA ===============
def sjedalo(ime="VL_Sjedalo2", stol_rucka=False):
    """par sjedala okrenut prema +x (naslon na -x); širina 1.0 (y od -0.5 do 0.5)"""
    g = Gradnja(ime, [T["plava"]])
    g.box(V(0.0, 0, 0.2), (0.42, 0.9, 0.4), T["baza"])                                   # postolje
    for s in (1, -1):
        yc = s * 0.24
        g.box(V(0.02, yc, 0.47), (0.5, 0.46, 0.13), T["plava"])                          # jastuk
        g.box(V(-0.22, yc, 0.92), (0.15, 0.46, 0.84), T["plava"], rot=RY(math.radians(-8)))   # naslon
        g.box(V(-0.17, yc, 1.25), (0.08, 0.36, 0.2), T["krem"], rot=RY(math.radians(-8)))     # navlaka uzglavlja
    for y in (-0.5, 0.0, 0.5):                                                           # naslonjači za ruke
        g.box(V(0.0, y, 0.66), (0.42, 0.07, 0.05), T["drvo"] if y else T["baza"])
        g.box(V(-0.12, y, 0.57), (0.12, 0.06, 0.14), T["baza"])
    g.box(V(-0.33, 0, 0.6), (0.06, 0.9, 1.05), T["baza"], rot=RY(math.radians(-8)))      # stražnja ljuska naslona
    return zavrsi(g, ime, bevel=0.03, segs=3)

def stolic(ime="VL_Stolic"):
    """stolić uz prozor između dva para sjedala; uz zid na y = +W2, ploča prema hodniku"""
    g = Gradnja(ime, [T["stol"]])
    g.box(V(0, W2 - 0.4, 0.74), (0.7, 0.72, 0.04), T["stol"])
    g.box(V(0, W2 - 0.4, 0.715), (0.66, 0.68, 0.02), T["baza"])
    g.cyl(V(0, W2 - 0.55, 0.36), 0.035, 0.72, T["siva"], seg=12)
    g.cyl(V(0, W2 - 0.55, 0.01), 0.18, 0.02, T["siva"], seg=20)
    return zavrsi(g, ime, bevel=0.015)

def kofer(g, c, w, d, h, m, rot=0.0, rucka=True):
    R_ = RZ(rot); r3 = R_.to_3x3()
    g.box(V(*c) + V(0, 0, h / 2), (w, d, h), m, rot=R_)
    g.box(V(*c) + r3 @ V(0, 0, h / 2), (w + 0.006, d * 0.25, h + 0.006), T["k_rucka"], rot=R_) if False else None
    for s in (1, -1):
        g.box(V(*c) + r3 @ V(s * w * 0.35, d / 2 + 0.003, h / 2), (0.05, 0.01, h * 0.8), T["k_rucka"], rot=R_)
    if rucka:
        g.box(V(*c) + r3 @ V(0, 0, h + 0.02), (w * 0.35, 0.04, 0.04), T["k_rucka"], rot=R_)

def koferi_polica(ime="VL_KoferiPolica", seed=1):
    """2-3 kofera/kutije za policu (stoje na z = 0, uzduž x)"""
    g = Gradnja(ime, [T["k_plava"]]); rnd = random.Random(seed)
    x = 0.0
    izbor = [T["k_plava"], T["k_smedi"], T["k_crveni"], T["k_zeleni"], T["k_kutija"]]
    for i in range(rnd.randint(2, 3)):
        w = rnd.uniform(0.45, 0.7); h = rnd.uniform(0.22, 0.32); d = rnd.uniform(0.32, 0.4)
        m = rnd.choice(izbor)
        kofer(g, (x + w / 2, 0, 0), w, d, h, m, rucka=(m is not T["k_kutija"]))
        x += w + rnd.uniform(0.05, 0.4)
    return zavrsi(g, ime, bevel=0.02, segs=3)

def stup(ime="VL_Stup"):
    """okomiti rukohvat od poda do stropa (os na x = y = 0); prirubnice utonu u pod i strop (bez plohe u istoj ravnini)"""
    g = Gradnja(ime, [T["siva"]])
    g.cyl(V(0, 0, ZS / 2), 0.02, ZS + 0.02, T["siva"], seg=12)
    g.cyl(V(0, 0, 0.015), 0.045, 0.05, T["siva"], seg=12); g.cyl(V(0, 0, ZS - 0.02), 0.04, 0.06, T["siva"], seg=12)
    return zavrsi(g, ime, bevel=0.0)

def stalak_prtljaga(ime="VL_StalakPrtljaga"):
    """metalni regal za veliku prtljagu (uz čelo), 3 razine s koferima"""
    g = Gradnja(ime, [T["siva"]])
    for x in (-0.22, 0.22):
        for y in (-0.35, 0.35):
            g.box(V(x, y, 0.9), (0.035, 0.035, 1.8), T["siva"])
    boje = [T["k_zeleni"], T["k_crveni"], T["k_plava"]]
    for k, z in enumerate((0.05, 0.65, 1.25)):
        g.box(V(0, 0, z), (0.46, 0.72, 0.025), T["siva"])
        kofer(g, (0, 0, z + 0.015), 0.38, 0.6, 0.28, boje[k], rot=math.pi / 2)
    g.box(V(0, 0, 1.79), (0.46, 0.72, 0.025), T["siva"])
    return zavrsi(g, ime, bevel=0.006)

def izgradi_kit():
    pod(); stjenka(); strop_svjetla(); celo(); celo("VL_Celo_Puno", vrata=False)
    sjedalo(); stolic(); stalak_prtljaga(); stup()
    for s in range(1, 5): koferi_polica("VL_KoferiPolica_%d" % s, s)
    for lc in bpy.context.view_layer.layer_collection.children:
        if lc.name == "VL_Kit": lc.exclude = True

# =============== SCENA SC_04 ===============
def sc04():
    import scene_ulica as SU
    if "PR_Kit" not in bpy.data.collections: P.izgradi_kit()
    if "UL_Kit" not in bpy.data.collections: UL.izgradi_kit()
    if "VL_Kit" not in bpy.data.collections: izgradi_kit()
    import uredjaji as UJ
    if "EK_Kit" not in bpy.data.collections: UJ.izgradi_kit()
    scn = SU.nova_scena("SC_04_Train_Interior")
    k = SU.kol(scn, "SC04_Vagon"); kp = SU.kol(scn, "SC04_Putnici_Prtljaga"); kk = SU.kol(scn, "SC04_Kamere_Svjetlo")
    kr = SU.kol(scn, "SC04_Krajolik")
    I = SU.I
    SU.sunce(kk, rz=-60, rx=55, e=4.5)
    I(k, "VL_Pod", 0, 0); I(k, "VL_Stjenka", 0, 0); I(k, "VL_Stjenka", 0, 0, 0, math.pi)
    I(k, "VL_StropSvjetla", 0, 0); I(k, "VL_Celo", DUZ / 2, 0); I(k, "VL_Celo_Puno", -DUZ / 2, 0, 0, math.pi)
    # sjedala: kod kamere (x < -3) odjeljci sa stolićem, dalje redovi okrenuti prema kameri (-x)
    YS = 0.82
    for s in (1, -1):
        for xc in (-5.9, -3.7):                                                          # odjeljak: dva para licem u lice + stolić
            I(kp, "VL_Sjedalo2", xc - 0.62, s * YS, 0, 0.0)
            I(kp, "VL_Sjedalo2", xc + 0.62, s * YS, 0, math.pi)
            I(kp, "VL_Stolic", xc, 0, 0, 0.0 if s > 0 else math.pi)
        for i in range(7):
            I(kp, "VL_Sjedalo2", -1.9 + i * 0.95, s * YS, 0, math.pi)
    I(kp, "EK_Telefon", -3.55, 0.95, 0.76, 0.3); I(kp, "EK_Tablet", -5.9, 1.0, 0.76, math.pi / 2)
    I(kp, "EK_Laptop", -5.9, -0.95, 0.76, -math.pi / 2)
    I(kp, "VL_StalakPrtljaga", DUZ / 2 - 0.35, -0.95, 0, 0)
    for x, y in ((5.0, -0.35), (6.3, 0.45)): I(k, "VL_Stup", x, y, 0, 0)                         # stupovi za stajanje (A16), prostor kod vrata
    # koferi na policama
    n = int(DUZ / KORAK)
    rnd = random.Random(3)
    for s in (1, -1):
        for i in range(n):
            if rnd.random() < 0.6:
                x = -n * KORAK / 2 + i * KORAK + rnd.uniform(0.2, 0.9)
                I(kp, "VL_KoferiPolica_%d" % rnd.randint(1, 4), x, s * (W2 - 0.25), 2.02, 0.0 if s > 0 else math.pi)
    # unutarnja rasvjeta
    for x in (-5.0, 0.0, 5.0):
        ld = bpy.data.lights.new("SC04_Svjetlo_%d" % int(x), "AREA"); ld.energy = 35; ld.size = 1.2 * MJ; ld.color = (1.0, 0.95, 0.86)
        lo = bpy.data.objects.new(ld.name, ld); kk.objects.link(lo); lo.location = (x * MJ, 0, (ZS - 0.15) * MJ)
    # krajolik vani (pod vagona 1.2 m iznad tla), pomiče se prema -x
    pom = bpy.data.objects.new("SC04_Krajolik_Pomak", None); kr.objects.link(pom)
    def tk(ime): return ime
    Z0 = -1.2 * MJ
    tl = P.tlo(kr, 1200, "#86C255", ime="SC04_Tlo", loc=(0, 0, Z0)); tl.parent = pom
    zona = []
    for s in (1, -1):
        y0, y1 = (4 * MJ, 60 * MJ) if s > 0 else (-60 * MJ, -4 * MJ)
        n0 = len(kr.objects)
        P.rasprsi(["PR_Drvo_Okruglo_1", "PR_Drvo_Okruglo_2", "PR_Drvo_Okruglo_3", "PR_Drvo_Cunj_1", "PR_Drvo_Cunj_2", "PR_Drvo_Cunj_1"], kr,
                  (-30, 300, y0 + 4 * s * 0, y1), 160, 10 + (s > 0), (0.8, 1.3), z=Z0, razmak=3.2)
        P.rasprsi(["PR_Kamen_1", "PR_Kamen_2", "PR_Grm_1", "PR_Grm_2", "PR_Kamen_3"], kr, (-30, 300, min(y0, y1), max(y0, y1)), 160, 20 + (s > 0), z=Z0)
        P.rasprsi(["PR_Trava_1", "PR_Trava_3"], kr, (-30, 300, min(y0, y1), max(y0, y1) * 0.5 + min(y0, y1) * 0.5), 400, 30 + (s > 0), z=Z0)
    for i, x in enumerate((20, 75, 140, 210)):                                           # selo u daljini
        for j, ime in enumerate(("UL_Kuca_Krem", "UL_Kuca_Roza", "UL_Kuca_Zuta")):
            P.instanca(ime, kr, (x + j * 7, (48 if i % 2 else -50) * MJ + j * 1.5, Z0), math.pi if i % 2 else 0.0, 1.0)
    for i in range(3):
        P.brijeg("SC04_Brijeg_L%d" % i, kr, 400, 40, 10 + 4 * i, ["#8CC45A", "#A9D282", "#BCDB9C"][i], 60 + i, loc=(130, (55 + i * 20), Z0 - 0.1))
        b = P.brijeg("SC04_Brijeg_D%d" % i, kr, 400, 40, 10 + 4 * i, ["#8CC45A", "#A9D282", "#BCDB9C"][i], 70 + i, loc=(130, -(55 + i * 20), Z0 - 0.1))
        b.rotation_euler.z = math.pi
    for i, (x, y, z) in enumerate(((10, 60, 22), (60, -70, 26), (110, 80, 24), (170, -60, 21), (230, 70, 25))):
        P.instanca("PR_Oblak_%d" % (i % 3 + 1), kr, (x, y, z), 0.0, 1.6)
    for o in kr.objects:
        if o is not pom and o.parent is None: o.parent = pom
    scn.frame_start, scn.frame_end = 1, 250
    pom.location.x = 0.0; pom.keyframe_insert("location", index=0, frame=1)
    pom.location.x = -250 * 0.45; pom.keyframe_insert("location", index=0, frame=250)       # ~0.45 m/kadar ≈ 40 km/h u svijetu likova
    try:
        for l in pom.animation_data.action.layers:
            for st in l.strips:
                for cb in st.channelbags:
                    for fc in cb.fcurves:
                        for kp_ in fc.keyframe_points: kp_.interpolation = "LINEAR"
    except Exception:
        pass
    scn.frame_set(60)
    lk = SU.lik(kk, 100, (-1.0, 0.0, 0.0), math.pi / 2 + 0.3)
    SU.kamera(kk, "CAM_16x9_SC04_Hodnik", (-7.6, 0.0, 1.55), (DUZ / 2, 0.0, 1.05), 20, "16x9")
    SU.kamera(kk, "CAM_16x9_SC04_Odjeljak", (-1.6, -0.25, 1.55), (-5.0, 0.8, 0.85), 22, "16x9")
    SU.kamera(kk, "CAM_9x16_SC04_Hodnik", (-7.6, 0.0, 1.45), (DUZ / 2, 0.0, 1.15), 18, "9x16")
    SU.kamera(kk, "CAM_9x16_SC04_Prozor", (-3.7, -0.3, 1.25), (-3.7, 2.5, 1.1), 22, "9x16")
    scn.camera = bpy.data.objects["CAM_16x9_SC04_Hodnik"]
    return {"lik": str(lk)}
