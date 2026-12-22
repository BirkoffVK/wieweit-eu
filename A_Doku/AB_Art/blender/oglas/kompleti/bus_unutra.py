# KOMPLET - unutrašnjost gradskog autobusa (scena SC_02_Bus_Interior), proceduralno.
# Kolekcije u "BU_Kit" (stvarni metri, objekt skale MJ). Autobus ide uzduž x (naprijed +x), pod na z = 0,
# unutarnja širina 2.4 m (y od -1.2 do 1.2). Stjenka se gradi kao lijeva (y = +W2); desna je ista zakrenuta 180°.
# Svaki dio školjke je zaseban pa se može sakriti zbog kamere.
import bpy, bmesh, math, random, sys
from mathutils import Vector, Matrix
D = r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/blender/oglas/kompleti/"
if D not in sys.path: sys.path.insert(0, D)
import ulica as UL, kolodvor as K, priroda as P
from vozila_lib import mat, Gradnja
MJ = UL.MJ
V = lambda x, y, z: Vector((x, y, z))
RX, RY, RZ = K.RX, K.RY, K.RZ
M = lambda name, hexcol, rough=0.7, **kw: mat("BU_" + name, hexcol, rough, **kw)

W2, DUZ = 1.2, 11.0
ZP, ZG, ZZ, ZS = 0.95, 2.0, 2.12, 2.32          # prozor dolje/gore, vrh stjenke, strop
VRATA_X = (-3.0, 1.0)                           # vrata u lokalnim x stjenke s vratima (zakrenuta: x -> -x)
SIR_V = 1.25

T = dict(
    zid=M("Zid", "#E8D9BE", 0.8), zid_t=M("ZidDonji", "#DCCAA8", 0.8), okvir=M("Okvir", "#2E3238", 0.5),
    pod=M("Pod", "#62676F", 0.85), zuta=M("Zuta", "#F2C230", 0.35, metal=0.3), siva=M("Siva", "#8F969E", 0.45, metal=0.5),
    rucka=M("Rucka", "#D9D9D4", 0.5), strop=M("Strop", "#EFE4CF", 0.85), svjetlo=M("Svjetlo", "#FFF7E6", 0.4, emit=4.0),
    plava=M("Plava", "#2F56A8", 0.75), ljuska=M("Ljuska", "#E9DDC6", 0.6), crna=M("Crna", "#2A2D31", 0.5),
    ponist=M("Ponistavac", "#8A9098", 0.5), zaslon=M("Zaslon", "#1E2A36", 0.3, emit=0.0),
)
T["staklo"] = UL.staklo_prozirno()

def kit():
    k = bpy.data.collections.get("BU_Kit")
    if k is None:
        k = bpy.data.collections.new("BU_Kit"); bpy.context.scene.collection.children.link(k)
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
def pod(ime="BU_Pod"):
    g = Gradnja(ime, [T["pod"]])
    g.box(V(0, 0, -0.05), (DUZ, 2 * W2, 0.1), T["pod"])
    g.box(V(-DUZ / 2 + 0.8, 0, 0.151), (1.6, 2 * W2 - 0.004, 0.298), T["pod"])            # stražnja povišena platforma (19. 12.: dno 2 mm iznad poda)
    g.box(V(-DUZ / 2 + 1.6 + 0.005, 0, 0.2915), (0.03, 2 * W2 - 0.012, 0.02), T["zuta"])      # 1,5 mm iznad platforme
    return zavrsi(g, ime, bevel=0.0)

def oznake_poda(ime="BU_OznakePoda"):
    """žute oznake: prostor za kolica (pravokutnik) i rub ulaza; lokalno uz desnu stjenku (y < 0)"""
    g = Gradnja(ime, [T["zuta"]]); w = 0.04
    x0, x1, y0, y1 = -1.0, 1.0, -W2 + 0.05, -W2 + 1.05
    for (cx, cy, sx, sy) in (((x0 + x1) / 2, y0, x1 - x0, w), ((x0 + x1) / 2, y1, x1 - x0, w), (x0, (y0 + y1) / 2, w, y1 - y0), (x1, (y0 + y1) / 2, w, y1 - y0)):
        g.box(V(cx, cy, 0.002), (sx, sy, 0.004), T["zuta"])
    return zavrsi(g, ime, bevel=0.0)

def stjenka(ime="BU_Stjenka", vrata=()):
    """lijeva stjenka (y = +W2); 'vrata' = lokalni x središta dvokrilnih vrata"""
    g = Gradnja(ime, [T["zid"]]); y = W2 + 0.04
    otvori = [(x - SIR_V / 2 - 0.08, x + SIR_V / 2 + 0.08) for x in vrata]
    # odsječci stjenke između vrata
    reza = [-DUZ / 2]
    for a, b in sorted(otvori): reza += [a, b]
    reza.append(DUZ / 2)
    for a, b in zip(reza[0::2], reza[1::2]):
        L = b - a; xc = (a + b) / 2
        if L <= 0.05: continue
        g.box(V(xc, y, ZP / 2), (L, 0.08, ZP), T["zid_t"])
        g.box(V(xc, y, (ZG + ZZ) / 2), (L, 0.08, ZZ - ZG), T["zid"])
        n = max(1, round(L / 1.45))
        for i in range(n + 1):
            g.box(V(a + i * L / n, y - 0.006, (ZP + ZG) / 2), (0.1, 0.088, ZG - ZP), T["okvir"])   # 19. 12.: vanjsko lice 2 mm unutar zida
        g.box(V(xc, y - 0.006, ZP + 0.02), (L - 0.004, 0.088, 0.06), T["okvir"]); g.box(V(xc, y - 0.006, ZG - 0.02), (L - 0.004, 0.088, 0.06), T["okvir"])
        g.box(V(xc, y + 0.01, (ZP + ZG) / 2), (L - 0.008, 0.01, ZG - ZP - 0.006), T["staklo"])   # uvučeno u okvir
        g.box(V(xc, y - 0.07, ZP - 0.03), (L - 0.012, 0.06, 0.04), T["zid"])
        for zz in (ZP - 0.25, ZP - 0.45):                                                  # rukohvati uz stjenku na praznim dijelovima
            pass
    for x in vrata:                                                                         # dvokrilna vrata
        g.box(V(x, y, ZZ - 0.05), (SIR_V + 0.16, 0.08, 0.14), T["zid"])
        for s in (1, -1):
            xc = x + s * SIR_V / 4
            g.box(V(xc, y, 1.001), (SIR_V / 2 - 0.02, 0.05, 1.998), T["okvir"])                     # 2 mm iznad poda
            g.box(V(xc, y - 0.03, 1.15), (SIR_V / 2 - 0.16, 0.02, 1.55), T["staklo"])
            # žuti rukohvat na krilu (savijen)
            g.rod(V(xc - s * 0.12, y - 0.1, 0.55), V(xc - s * 0.12, y - 0.1, 1.45), 0.02, T["zuta"], seg=8)
            g.rod(V(xc - s * 0.12, y - 0.1, 1.45), V(xc - s * 0.04, y - 0.04, 1.55), 0.02, T["zuta"], seg=8)
            g.rod(V(xc - s * 0.12, y - 0.1, 0.55), V(xc - s * 0.04, y - 0.04, 0.45), 0.02, T["zuta"], seg=8)
            g.box(V(x + s * (SIR_V / 2 + 0.05), y - 0.02, 0.9995), (0.1, 0.06, 2.003), T["okvir"])   # dovratnik (dno ispod poda)
        g.box(V(x, y - 0.15, 0.003), (SIR_V, 0.3, 0.006), T["zuta"])                        # žuti rub ulaza
    # zaobljeni prijelaz u strop (ova polovica)
    for k in range(5):
        a0 = math.pi / 2 * k / 5; a1 = math.pi / 2 * (k + 1) / 5; R = 0.22
        p0 = V(0, W2 - R + R * math.cos(a0), ZZ + R * math.sin(a0) * 0.9); p1 = V(0, W2 - R + R * math.cos(a1), ZZ + R * math.sin(a1) * 0.9)
        c = (p0 + p1) / 2; d = p1 - p0
        g.box(c, (DUZ - 0.004, d.length + 0.01, 0.04), T["strop"], rot=RX(math.atan2(d.z, d.y)))
    g.box(V(0, (W2 - 0.22) / 2, ZS), (DUZ - 0.004, W2 - 0.22 + 0.02, 0.04), T["strop"])
    return zavrsi(g, ime, bevel=0.006)

def strop(ime="BU_StropOprema", korak=0.55):
    """svjetla po sredini, dvije žute uzdužne šipke (y = ±0.55); ručke su zasebne (BU_Rucka), da se mogu njihati"""
    g = Gradnja(ime, [T["zuta"]])
    for i in range(int(DUZ / 1.6)):
        x = -DUZ / 2 + 0.8 + i * 1.6
        g.box(V(x, 0, ZS - 0.03), (0.9, 0.36, 0.04), T["siva"]); g.box(V(x, 0, ZS - 0.055), (0.82, 0.28, 0.02), T["svjetlo"])
    for s in (1, -1):
        y = s * 0.55
        g.cyl(V(0, y, 2.02), 0.02, DUZ - 0.4, T["zuta"], axis="x", seg=10)
        for k in range(int((DUZ - 1.0) / 1.6) + 1):                                         # vješaljke šipke
            x = -DUZ / 2 + 0.6 + k * 1.6
            g.rod(V(x, y, 2.02), V(x, y, ZS - 0.02), 0.015, T["siva"], seg=6)
    return zavrsi(g, ime, bevel=0.0)

def celo(ime="BU_Celo", prozor=True):
    """poprečna stjenka na x = 0, lice prema -x"""
    g = Gradnja(ime, [T["zid"]])
    g.box(V(0, 0, ZP / 2 + 0.002), (0.08, 2 * W2 - 0.008, ZP - 0.004), T["zid_t"])          # 19. 12.: 4 mm od stjenki i poda
    g.box(V(0, 0, (ZG + ZS) / 2), (0.08, 2 * W2 - 0.008, ZS - ZG), T["zid"])
    if prozor:
        g.box(V(0.01, 0, (ZP + ZG) / 2), (0.01, 2 * W2 - 0.3, ZG - ZP - 0.006), T["staklo"])
        for s in (1, -1): g.box(V(-0.006, s * (W2 - 0.1), (ZP + ZG) / 2), (0.088, 0.2, ZG - ZP), T["okvir"])
        g.box(V(-0.006, 0, ZP + 0.03), (0.088, 2 * W2 - 0.012, 0.06), T["okvir"]); g.box(V(-0.006, 0, ZG - 0.03), (0.088, 2 * W2 - 0.012, 0.06), T["okvir"])
    else:
        g.box(V(0, 0, (ZP + ZG) / 2), (0.08, 2 * W2 - 0.008, ZG - ZP), T["zid"])
    return zavrsi(g, ime, bevel=0.005)

# =============== OPREMA ===============
def sjedalo(ime="BU_Sjedalo2", stup=True):
    """par sjedala okrenut prema +x, širina 0.9 (y od -0.45 do 0.45); na rubu prema hodniku (y = -0.45) žuti stup"""
    g = Gradnja(ime, [T["plava"]])
    g.box(V(-0.02, 0, 0.2), (0.4, 0.86, 0.4), T["ljuska"])
    for s in (1, -1):
        yc = s * 0.215
        g.box(V(0.02, yc, 0.46), (0.44, 0.41, 0.1), T["plava"])
        g.box(V(-0.2, yc, 0.8), (0.1, 0.41, 0.6), T["plava"], rot=RY(math.radians(-7)))
    g.box(V(-0.26, 0, 0.72), (0.05, 0.88, 0.78), T["ljuska"], rot=RY(math.radians(-7)))     # ljuska naslona
    g.box(V(-0.28, 0, 1.14), (0.1, 0.886, 0.07), T["crna"])                                     # rukohvat na vrhu
    if stup:
        g.cyl(V(-0.3, -0.47, 1.16), 0.02, 2.32, T["zuta"], seg=10)
    return zavrsi(g, ime, bevel=0.025, segs=3)

def klupa_straga(ime="BU_KlupaStraga"):
    """stražnja klupa s 4 sjedala preko cijele širine (na platformi z = 0.3), lice prema +x"""
    g = Gradnja(ime, [T["plava"]])
    g.box(V(-0.02, 0, 0.2), (0.45, 2 * W2 - 0.1, 0.4), T["ljuska"])
    for i in range(4):
        yc = -W2 + 0.3 + i * (2 * W2 - 0.6) / 3
        g.box(V(0.02, yc, 0.46), (0.44, 0.52, 0.1), T["plava"])
        g.box(V(-0.2, yc, 0.82), (0.1, 0.52, 0.62), T["plava"], rot=RY(math.radians(-6)))
    return zavrsi(g, ime, bevel=0.025, segs=3)

def rucka(ime="BU_Rucka"):
    """viseća ručka (remen + trokut); ishodište u osi šipke (z = 2.02), visi prema -z - okreće se oko šipke"""
    g = Gradnja(ime, [T["rucka"]])
    g.box(V(0, 0, -0.08), (0.035, 0.05, 0.13), T["crna"])                                         # remen
    a = V(-0.065, 0, -0.16); b = V(0.065, 0, -0.16); c = V(0, 0, -0.28)
    for p, q in ((a, b), (b, c), (c, a)): g.rod(p, q, 0.014, T["rucka"], seg=6)                  # trokutasta ručka
    return zavrsi(g, ime, bevel=0.0)

def njisi_rucke(rucke, seed=0):
    """ručke se lagano njišu u vožnji: naprijed-natrag (oko osi y) i malo u stranu (oko x). Krivulja Noise bez
    ključeva po kadrovima - njiše se u svakom kadru filma, svaka ručka u svom ritmu."""
    import random
    rnd = random.Random(seed)
    for o in rucke:
        o.rotation_euler = (0, 0, o.rotation_euler.z)
        o.keyframe_insert("rotation_euler", frame=1)
        ad = o.animation_data; a = ad.action
        fcs = [fc for ly in a.layers for st in ly.strips for fc in st.channelbag(ad.action_slot).fcurves] if hasattr(a, "layers") and len(a.layers) else list(a.fcurves)
        for fc in fcs:
            if fc.array_index == 2: continue
            m = fc.modifiers.new("NOISE")
            m.scale = rnd.uniform(55, 80)                                                          # oko 2,5-3 s
            m.strength = 0.22 if fc.array_index == 1 else 0.08                                     # naprijed-natrag do ~6°, u stranu ~2°
            m.phase = rnd.uniform(0, 100); m.offset = rnd.uniform(0, 500)

def stup(ime="BU_Stup"):
    g = Gradnja(ime, [T["zuta"]])
    g.cyl(V(0, 0, ZS / 2), 0.02, ZS - 0.006, T["zuta"], seg=10)                        # krajevi u kapicama
    g.cyl(V(0, 0, 0.02), 0.045, 0.04, T["siva"], seg=12); g.cyl(V(0, 0, ZS - 0.03), 0.04, 0.06, T["siva"], seg=12)
    return zavrsi(g, ime, bevel=0.0)

def rukohvat_zid(ime="BU_RukohvatZid", L=1.6):
    """dva vodoravna žuta rukohvata uz stjenku (lice prema -y), npr. u prostoru za kolica"""
    g = Gradnja(ime, [T["zuta"]])
    for z in (0.75, 0.95):
        g.cyl(V(0, -0.08, z), 0.02, L, T["zuta"], axis="x", seg=10)
        for x in (-L / 2 + 0.05, L / 2 - 0.05):
            g.rod(V(x, -0.08, z), V(x, 0.012, z), 0.018, T["siva"], seg=6)                     # kraj u stjenci
    return zavrsi(g, ime, bevel=0.0)

def ponistavac(ime="BU_Ponistavac"):
    g = Gradnja(ime, [T["ponist"]])
    g.box(V(0, -0.08, 1.2), (0.26, 0.16, 0.4), T["ponist"])
    g.box(V(0, -0.161, 1.28), (0.14, 0.004, 0.1), T["zaslon"])
    g.box(V(0, -0.161, 1.1), (0.12, 0.004, 0.02), T["crna"])
    return zavrsi(g, ime, bevel=0.02)

def izgradi_kit():
    pod(); oznake_poda(); stjenka("BU_Stjenka"); stjenka("BU_Stjenka_Vrata", VRATA_X); strop(); celo(); celo("BU_Celo_Puno", False)
    sjedalo(); sjedalo("BU_Sjedalo2_BezStupa", stup=False); klupa_straga(); stup(); rukohvat_zid(); ponistavac(); rucka()
    for lc in bpy.context.view_layer.layer_collection.children:
        if lc.name == "BU_Kit": lc.exclude = True

# =============== SCENA SC_02 ===============
def sc02():
    import scene_ulica as SU
    if "PR_Kit" not in bpy.data.collections: P.izgradi_kit()
    if "KO_Kit" not in bpy.data.collections: K.izgradi_kit()
    if "UL_Kit" not in bpy.data.collections: UL.izgradi_kit()
    if "BU_Kit" not in bpy.data.collections: izgradi_kit()
    scn = SU.nova_scena("SC_02_Bus_Interior")
    k = SU.kol(scn, "SC02_Autobus"); kp = SU.kol(scn, "SC02_Oprema"); kk = SU.kol(scn, "SC02_Kamere_Svjetlo"); ku = SU.kol(scn, "SC02_Ulica")
    I = SU.I
    SU.sunce(kk, rz=-55, rx=52, e=4.5)
    I(k, "BU_Pod", 0, 0); I(k, "BU_Stjenka", 0, 0); I(k, "BU_Stjenka_Vrata", 0, 0, 0, math.pi)
    I(k, "BU_Celo", -DUZ / 2, 0, 0, math.pi); I(k, "BU_Celo", DUZ / 2, 0)
    I(kp, "BU_StropOprema", 0, 0)
    # samo nekoliko visećih ručki (18. 12. 2026), lagano se njišu
    rucke = [I(kp, "BU_Rucka", x, y, 2.02) for y, xs in ((0.55, (-3.4, -0.6, 2.2)), (-0.55, (-4.4, -2.0, 4.6))) for x in xs]
    njisi_rucke(rucke)
    # vrata desno (y < 0) na x = 3.0 i -1.0 (zakrenuta stjenka)
    I(kp, "BU_OznakePoda", 1.0 - 0.0, 0, 0, 0) if False else I(kp, "BU_OznakePoda", 1.0, 0)
    I(kp, "BU_RukohvatZid", 1.0, -W2, 0, math.pi)                                         # 19. 12.: lice u autobus (bio u stjenci)
    I(kp, "BU_Ponistavac", 2.05, -W2, 0)
    I(kp, "BU_KlupaStraga", -DUZ / 2 + 0.35, 0, 0.3)
    YS = W2 - 0.5
    for x in (-4.4, -3.6, -2.8, -2.0, -1.2, -0.4, 2.0, 2.8, 4.4):                            # lijeva strana (y > 0)
        I(kp, "BU_Sjedalo2", x, YS, 0, 0.0) if False else None
    # stupovi (18. 12. 2026): svaki drugi maknut, a srednji red (stupovi na sjedalima uz hodnik) sasvim - bilo ih je previše
    # srednji dio (između vrata, x -1..3) je prostor za stajanje uz stupove - bez sjedala (18. 12. 2026)
    for x in (-4.4, -3.6, -2.8, -2.0):
        P.instanca("BU_Sjedalo2_BezStupa", kp, (x * MJ, YS * MJ, 0), 0.0, 1.0)                  # lice prema naprijed (+x)
    for i, x in enumerate((-4.4, -3.6, -2.8, 4.4)):                                            # desna strana
        P.instanca("BU_Sjedalo2_BezStupa", kp, (x * MJ, -YS * MJ, 0), 0.0, 1.0)
        if i % 2 == 0: I(kp, "BU_Stup", x - 0.3, -0.25, 0)
    for x in (-1.0 - SIR_V / 2 - 0.1, 3.0 - SIR_V / 2 - 0.1):                                   # jedan stup uz svaka vrata
        I(kp, "BU_Stup", x, -0.62, 0)
    for x in (-1.0, 3.0): I(kp, "BU_Stup", x, 0.62, 0)
    for x in (-4.0, 0.0, 4.0):
        ld = bpy.data.lights.new("SC02_Svjetlo_%d" % int(x), "AREA"); ld.energy = 35; ld.size = 1.0 * MJ; ld.color = (1.0, 0.96, 0.88)
        lo = bpy.data.objects.new(ld.name, ld); kk.objects.link(lo); lo.location = (x * MJ, 0, (ZS - 0.15) * MJ)
    # ulica vani: autobus vozi desnom trakom (os ceste na y = +1.75), cesta 0.35 m ispod poda; svijet ide prema -x
    pom = bpy.data.objects.new("SC02_Ulica_Pomak", None); ku.objects.link(pom)
    Z0 = -0.35; YA = 1.75
    P.tlo(ku, 800, "#7DB84A", ime="SC02_Tlo", loc=(0, 0, Z0 * MJ - 0.01))
    for i in range(-3, 18): I(ku, "UL_Cesta", i * 10.0, YA, Z0)
    for i in range(-2, 18):
        for s in (1, -1): I(ku, "UL_Plocnik", i * 10.0, YA + s * 12.7, Z0)
    kuce = ["UL_Kuca_Krem", "UL_Kuca_Roza", "UL_Kuca_Zuta", "UL_Kuca_Plava", "UL_Kuca_Kafic"]
    sir = {"UL_Kuca_Krem": 8.0, "UL_Kuca_Roza": 9.0, "UL_Kuca_Zuta": 8.0, "UL_Kuca_Plava": 8.5, "UL_Kuca_Kafic": 11.0}
    rnd = random.Random(5)
    for s in (1, -1):
        x = -25.0
        yf = YA + s * 7.75
        while x < 170:
            ime = rnd.choice(kuce); w = sir[ime]
            I(ku, ime, x + w / 2, yf, Z0 + 0.15, 0.0 if s > 0 else math.pi)
            x += w + rnd.choice((0.45, 0.45, 4.0))                                              # vijenci se ne preklapaju
        for xx in range(-20, 170, 14):
            I(ku, "KO_Svjetiljka", xx, YA + s * 4.4, Z0 + 0.15, 0.0 if s > 0 else math.pi)
            I(ku, "UL_OkvirStabla", xx + 7, YA + s * 5.4, Z0 + 0.15); I(ku, rnd.choice(["PR_Drvo_Okruglo_1", "PR_Drvo_Okruglo_2"]), xx + 7, YA + s * 5.4, Z0 + 0.3)
        for xx in range(-10, 170, 31):
            I(ku, "KO_Zardinjera", xx, YA + s * 6.6, Z0 + 0.15)
            I(ku, "KO_Klupa", xx + 3, YA + s * 6.6, Z0 + 0.15, 0.0 if s < 0 else math.pi)
    for i, (x, y, z) in enumerate(((10, 40, 20), (60, -45, 24), (110, 50, 22), (160, -40, 21))):
        P.instanca("PR_Oblak_%d" % (i % 3 + 1), ku, (x, y, z), 0.0, 1.5)
    for o in ku.objects:
        if o is not pom and o.parent is None: o.parent = pom
    scn.frame_start, scn.frame_end = 1, 250
    pom.location.x = 0.0; pom.keyframe_insert("location", index=0, frame=1)
    pom.location.x = -250 * 0.25; pom.keyframe_insert("location", index=0, frame=250)
    try:
        for l in pom.animation_data.action.layers:
            for st in l.strips:
                for cb in st.channelbags:
                    for fc in cb.fcurves:
                        for kp_ in fc.keyframe_points: kp_.interpolation = "LINEAR"
    except Exception:
        pass
    scn.frame_set(40)
    lk = SU.lik(kk, 101, (1.6, -0.2, 0.0), -math.pi / 2 - 0.4)
    SU.kamera(kk, "CAM_16x9_SC02_Hodnik", (5.2, -0.15, 1.55), (-DUZ / 2, 0.15, 1.0), 20, "16x9")
    SU.kamera(kk, "CAM_16x9_SC02_Vrata", (4.6, 0.7, 1.5), (1.0, -1.2, 0.9), 22, "16x9")
    SU.kamera(kk, "CAM_9x16_SC02_Hodnik", (5.2, 0.0, 1.45), (-DUZ / 2, 0.0, 1.15), 18, "9x16")
    SU.kamera(kk, "CAM_9x16_SC02_Prozor", (-0.4, -0.3, 1.35), (-0.4, 2.5, 1.2), 20, "9x16")
    scn.camera = bpy.data.objects["CAM_16x9_SC02_Hodnik"]
    return {"lik": str(lk)}
