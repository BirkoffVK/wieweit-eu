# SC_07_Park - gradski park s fontanom. Kit PK_Kit: fontana, gredica s tulipanima, segment ograde s kamenim stupom,
# kameni stup, trg (popločeni krug). Staze su zasebni objekti scene (traka po zaobljenoj krivulji).
# Park: x od -18 do 18, y od -12 do 12 (stvarni metri), ograda okolo s ulazima; ceste i kuće oko parka.
import bpy, bmesh, math, random, sys
from mathutils import Vector
D = r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/blender/oglas/kompleti/"
if D not in sys.path: sys.path.insert(0, D)
import interijer as IN
from interijer import T, V, RX, RY, RZ, MJ, M, ico
from vozila_lib import Gradnja
KIT = IN.Kit("PK_Kit")
PX, PY = 18.0, 12.0

U = dict(
    kamen=M("PK_Kamen", "#EFE3CC", 0.8), kamen_t=M("PK_KamenTamni", "#DCCDB2", 0.8), zeljezo=M("PK_Zeljezo", "#3B4045", 0.5, metal=0.4),
    voda=M("PK_Voda", "#6FB7E0", 0.08, emit=0.25), voda_m=M("PK_VodaMlaz", "#BFE6FA", 0.05, emit=0.6), zemlja=M("PK_Zemlja", "#6B4A32", 0.9),
    staza=M("PK_Staza", "#E9D2A6", 0.9), staza_r=M("PK_StazaRub", "#D9BE8E", 0.9),
    t_n=M("PK_TulipanNar", "#F28A2E", 0.6), t_z=M("PK_TulipanZuti", "#F6C431", 0.6), t_c=M("PK_TulipanCrveni", "#E2493A", 0.6),
)

def fontana(ime="PK_Fontana"):
    g = Gradnja(ime, [U["kamen"]])
    g.lathe(V(0, 0, 0), [(0.0, 0.0), (2.5, 0.0), (2.5, 0.48), (2.62, 0.5), (2.62, 0.58), (2.2, 0.58), (2.2, 0.15), (0.0, 0.15)], U["kamen"], seg=40, smooth=False)
    g.cyl(V(0, 0, 0.4), 2.22, 0.02, U["voda"], seg=40)
    g.lathe(V(0, 0, 0.15), [(0.0, 0.0), (0.45, 0.0), (0.3, 0.2), (0.22, 0.9), (0.3, 1.0), (0.0, 1.0)], U["kamen_t"], seg=20, smooth=False)
    g.lathe(V(0, 0, 1.1), [(0.0, 0.0), (0.3, 0.0), (1.05, 0.22), (1.12, 0.3), (1.0, 0.3), (0.3, 0.12), (0.0, 0.12)], U["kamen"], seg=32, smooth=False)
    g.cyl(V(0, 0, 1.36), 1.0, 0.02, U["voda"], seg=32)
    g.lathe(V(0, 0, 1.36), [(0.0, 0.0), (0.16, 0.0), (0.11, 0.45), (0.16, 0.5), (0.0, 0.5)], U["kamen_t"], seg=16, smooth=False)
    g.lathe(V(0, 0, 1.85), [(0.0, 0.0), (0.12, 0.0), (0.45, 0.12), (0.47, 0.18), (0.4, 0.18), (0.1, 0.07), (0.0, 0.07)], U["kamen"], seg=24, smooth=False)
    g.cyl(V(0, 0, 2.1), 0.05, 0.3, U["voda_m"], seg=10)                                             # središnji mlaz
    for k in range(8):                                                                               # lukovi vode s gornje zdjelice u srednju
        a = k * math.pi / 4; c, s = math.cos(a), math.sin(a); pts = []
        for t in range(9):
            u = t / 8; r = 0.47 + 0.5 * u; z = 2.03 + 0.12 * math.sin(math.pi * u * 0.8) - 0.62 * u * u
            pts.append(V(c * r, s * r, z))
        for p, q in zip(pts, pts[1:]): g.rod(p, q, 0.025, U["voda_m"], seg=5)
    for k in range(12):                                                                              # i iz srednje u bazen
        a = k * math.pi / 6 + 0.13; c, s = math.cos(a), math.sin(a); pts = []
        for t in range(9):
            u = t / 8; r = 1.12 + 0.75 * u; z = 1.4 + 0.1 * math.sin(math.pi * u * 0.7) - 0.95 * u * u
            pts.append(V(c * r, s * r, z))
        for p, q in zip(pts, pts[1:]): g.rod(p, q, 0.022, U["voda_m"], seg=5)
    return KIT.zavrsi(g, ime, bevel=0.01)

def gredica(ime="PK_Gredica", L=2.4, W=0.9, seed=1, boje=("t_n", "t_z", "t_c")):
    g = Gradnja(ime, [U["kamen"]]); rnd = random.Random(seed)
    g.box(V(0, 0, 0.171), (L, W, 0.338), U["kamen"])   # dno 2 mm iznad trga (z-fight)
    g.box(V(0, 0, 0.35), (L + 0.08, W + 0.08, 0.04), U["kamen_t"])
    g.box(V(0, 0, 0.37), (L - 0.12, W - 0.12, 0.02), U["zemlja"])
    nx, ny = int(L / 0.17), int(W / 0.2)
    for i in range(nx):
        for j in range(ny):
            p = V(-L / 2 + 0.12 + i * (L - 0.24) / (nx - 1) + rnd.uniform(-0.03, 0.03), -W / 2 + 0.15 + j * (W - 0.3) / max(ny - 1, 1) + rnd.uniform(-0.03, 0.03), 0.38)
            h = rnd.uniform(0.2, 0.3)
            g.rod(p, p + V(0, 0, h), 0.008, T["list3"], seg=4)
            g.lathe(p + V(0, 0, h - 0.01), [(0.0, 0.0), (0.03, 0.01), (0.036, 0.045), (0.024, 0.075), (0.0, 0.06)], U[rnd.choice(boje)], seg=6, smooth=False)
            g.sphere(p + V(0.02, 0, 0.07), 0.028, T["list2"], seg=5, scale=(1, 0.5, 2.4), rot=RZ(rnd.uniform(0, 3)))
    return KIT.zavrsi(g, ime, bevel=0.01)

def ograda(ime="PK_Ograda", L=3.0, stup=True):
    """segment ograde uzduž x od 0 do L; kameni stup na x = 0"""
    g = Gradnja(ime, [U["kamen"]])
    g.box(V(L / 2, 0, 0.12), (L - 0.006, 0.3, 0.24), U["kamen"])   # kraći 3+3 mm (z-fight)
    g.box(V(L / 2, 0, 0.25), (L + 0.004, 0.34, 0.03), U["kamen_t"])   # kapa 2 mm dulja (z-fight)
    for z in (0.38, 0.95): g.box(V(L / 2, 0, z), (L, 0.04, 0.04), U["zeljezo"])
    n = int(L / 0.14)
    for i in range(1, n):
        x = i * L / n
        g.box(V(x, 0, 0.66), (0.025, 0.025, 0.72), U["zeljezo"])
        g.box(V(x, 0, 1.04), (0.03, 0.03, 0.06), U["zeljezo"], rot=RY(math.radians(45)))
    if stup:
        g.box(V(0, 0, 0.6), (0.46, 0.46, 1.2), U["kamen"]); g.box(V(0, 0, 1.24), (0.54, 0.54, 0.08), U["kamen_t"])
        g.box(V(0, 0, 1.32), (0.4, 0.4, 0.08), U["kamen"])
    return KIT.zavrsi(g, ime, bevel=0.012)

def stup(ime="PK_Stup"):
    g = Gradnja(ime, [U["kamen"]])
    g.box(V(0, 0, 0.6), (0.46, 0.46, 1.2), U["kamen"]); g.box(V(0, 0, 1.24), (0.54, 0.54, 0.08), U["kamen_t"]); g.box(V(0, 0, 1.32), (0.4, 0.4, 0.08), U["kamen"])
    return KIT.zavrsi(g, ime, bevel=0.012)

def trg(ime="PK_Trg", R=5.2):
    g = Gradnja(ime, [U["staza"]])
    g.cyl(V(0, 0, 0.03), R, 0.06, U["staza"], seg=48)
    for r in (R - 0.15, 3.6):
        g.torus(V(0, 0, 0.06), r, 0.05, U["staza_r"], axis="z", seg=48, rseg=4)
    for k in range(16):
        a = k * math.pi / 8
        g.box(V(math.cos(a) * 4.4, math.sin(a) * 4.4, 0.06), (1.5, 0.04, 0.01), U["staza_r"], rot=RZ(a))
    return KIT.zavrsi(g, ime, bevel=0.0)

def izgradi_kit():
    fontana(); gredica(); gredica("PK_Gredica_Mala", 1.6, 0.8, 3); ograda(); ograda("PK_Ograda_BezStupa", stup=False); stup(); trg()
    KIT.iskljuci()

# ---------------- staze ----------------
def _catmull(pts, n=10):
    P_ = [pts[0]] + pts + [pts[-1]]; out = []
    for i in range(1, len(P_) - 2):
        p0, p1, p2, p3 = P_[i - 1], P_[i], P_[i + 1], P_[i + 2]
        for k in range(n):
            t = k / n
            out.append(0.5 * ((2 * p1) + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t + (-p0 + 3 * p1 - 3 * p2 + p3) * t ** 3))
    out.append(pts[-1]); return out

def staza(k, ime, pts, w=2.2, z=0.025):
    pts = _catmull([Vector((x, y, 0)) for x, y in pts], 12)
    me = bpy.data.meshes.new(ime); bm = bmesh.new(); prev = None
    for i, p in enumerate(pts):
        d = (pts[min(i + 1, len(pts) - 1)] - pts[max(i - 1, 0)]).normalized(); nrm = Vector((-d.y, d.x, 0))
        a = bm.verts.new((p + nrm * w / 2) * MJ + Vector((0, 0, z * MJ))); b = bm.verts.new((p - nrm * w / 2) * MJ + Vector((0, 0, z * MJ)))
        if prev: bm.faces.new((prev[0], prev[1], b, a))
        prev = (a, b)
    bm.to_mesh(me); bm.free(); me.materials.append(U["staza"])
    o = bpy.data.objects.new(ime, me); k.objects.link(o)
    return o

# ---------------- scena ----------------
def sc07():
    import scene_ulica as SU, priroda as P, ulica as UL, kolodvor as K
    if "PR_Kit" not in bpy.data.collections: P.izgradi_kit()
    if "KO_Kit" not in bpy.data.collections: K.izgradi_kit()
    if "UL_Kit" not in bpy.data.collections: UL.izgradi_kit()
    if "IN_Kit" not in bpy.data.collections: IN.izgradi_kit()
    if "PK_Kit" not in bpy.data.collections: izgradi_kit()
    scn = SU.nova_scena("SC_07_Park")
    k = SU.kol(scn, "SC07_Park"); ku = SU.kol(scn, "SC07_Ulice"); kk = SU.kol(scn, "SC07_Kamere_Svjetlo")
    I = SU.I
    SU.sunce(kk, rz=-35, rx=50, e=4.2)
    P.tlo(k, 600, "#7DB84A", ime="SC07_Trava", loc=(0, 0, -0.005))
    # trg, fontana, staze
    I(k, "PK_Trg", 0, 0); I(k, "PK_Fontana", 0, 0, 0.06)
    staza(k, "SC07_Staza_Ulaz", [(0, -12.6), (0.6, -9), (-0.2, -6.5), (0, -5)])
    staza(k, "SC07_Staza_Lijevo", [(-4.6, 2.2), (-8, 4.5), (-12, 3), (-14, -2), (-12, -8), (-10, -12.6)])
    staza(k, "SC07_Staza_Desno", [(4.6, 2.2), (8, 6), (12, 7), (15, 4), (18.6, 4.5)])
    staza(k, "SC07_Staza_Straga", [(-1.5, 4.9), (-3, 8), (-1, 10.5), (0, 12.6)])
    # gredice oko trga i uz staze
    for (x, y, r, ime) in ((-3.0, -6.0, 0.4, "PK_Gredica"), (3.2, -6.0, -0.4, "PK_Gredica"), (-6.5, 1.0, 1.3, "PK_Gredica_Mala"),
                           (6.6, 0.0, -1.2, "PK_Gredica_Mala"), (-7.5, 7.5, 0.3, "PK_Gredica"), (10.5, -8.0, 0.2, "PK_Gredica"), (-13.5, -9.5, 0.0, "PK_Gredica_Mala")):
        I(k, ime, x, y, 0, r)
    # klupe, svjetiljke
    for (x, y, r) in ((0.0, 7.6, math.pi), (-11.6, 6.2, math.pi + 0.4), (12.5, 2.2, 0.2), (-2.6, -10.0, -math.pi / 2), (9.0, -4.5, 0.6)):
        I(k, "KO_Klupa", x, y, 0, r)
    for (x, y) in ((-2.2, -8.5), (2.4, -8.5), (-9.0, 0.5), (9.0, 3.0), (-14.5, 4.5), (15.0, 8.0), (-3.5, 11.0), (7.5, -10.5)):
        I(k, "KO_Svjetiljka", x, y, 0)
    # drveće, grmlje, kamenje
    for (x, y, ime) in ((-15, 9, "PR_Drvo_Okruglo_1"), (-6, 9.5, "PR_Drvo_Okruglo_2"), (5, 9.5, "PR_Drvo_Cunj_1"), (7, 8.5, "PR_Drvo_Cunj_2"),
                        (15.5, -1, "PR_Drvo_Okruglo_3"), (-16, -4, "PR_Drvo_Okruglo_2"), (-15.5, -9.5, "PR_Drvo_Cunj_1"), (-13.5, -10.5, "PR_Drvo_Cunj_2"),
                        (15, -9.5, "PR_Drvo_Cunj_1"), (5.5, -9.5, "PR_Drvo_Okruglo_1"), (-7.5, -4.0, "PR_Drvo_Okruglo_3"), (12.0, 10.5, "PR_Drvo_Okruglo_1")):
        I(k, ime, x, y, 0)
    for (x, y, ime) in ((-10, 9, "PR_Grm_1"), (11, -2, "PR_Grm_2"), (13.5, -6, "PR_Grm_1"), (-4.5, -11, "PR_Grm_2"), (3, 10.5, "PR_Grm_1"),
                        (-12.5, 0.5, "PR_Kamen_1"), (9, 9, "PR_Kamen_2"), (-5, 5, "PR_Kamen_3"), (6, -7.5, "PR_Kamen_1"), (16, 6, "PR_Kamen_2")):
        I(k, ime, x, y, 0)
    P.rasprsi(["PR_Trava_1", "PR_Trava_2", "PR_Trava_3"], k, (-17.5 * MJ, 17.5 * MJ, -11.5 * MJ, 11.5 * MJ), 160, 7)
    # ograda (ulazi: sprijeda x 0, x -10; straga x 0; desno y 4.5)
    def ograda_linija(p0, p1, ulazi):
        p0, p1 = Vector(p0), Vector(p1); d = p1 - p0; L = d.length; r = math.atan2(d.y, d.x); n = int(round(L / 3.0)); seg = L / n
        for i in range(n):
            a = p0 + d * (i / n); c = a + d * (0.5 / n)
            if any((c - Vector(u)).length < 1.6 for u in ulazi):
                I(k, "PK_Stup", a.x, a.y, 0); I(k, "PK_Stup", (a + d / n).x, (a + d / n).y, 0); continue
            I(k, "PK_Ograda", a.x, a.y, 0, r, 1.0)
        I(k, "PK_Stup", p1.x, p1.y, 0)
    ul = [(0, -12), (-10.5, -12), (0, 12), (18, 4.5)]
    ograda_linija((-PX, -PY), (PX, -PY), ul); ograda_linija((PX, -PY), (PX, PY), ul)
    ograda_linija((PX, PY), (-PX, PY), ul); ograda_linija((-PX, PY), (-PX, -PY), ul)
    # ceste i pločnici oko parka (os ceste 7.5 m od ograde), kuće iza
    for i in range(-4, 5):
        I(ku, "UL_Cesta", i * 10.0, -PY - 7.6); I(ku, "UL_Cesta", i * 10.0, PY + 7.6, 0, math.pi)
    for j in range(-3, 4):
        I(ku, "UL_Cesta", PX + 7.6, j * 10.0, 0, math.pi / 2); I(ku, "UL_Cesta", -PX - 7.6, j * 10.0, 0, -math.pi / 2)
    I(ku, "UL_Prijelaz", 14.0, -PY - 7.6, 0.01)
    rnd = random.Random(7); x = -38.0
    while x < 40:
        ime = rnd.choice(["UL_Kuca_Krem", "UL_Kuca_Roza", "UL_Kuca_Zuta", "UL_Kuca_Plava", "UL_Kuca_Kafic"]); w = IN.UL.SIRINE[ime]
        I(ku, ime, x + w / 2, PY + 7.6 + 9.0, 0.15); x += w + IN.UL.RAZMAK_KUCA + rnd.choice((0.0, 0.0, 2.3))   # bez preklapanja
    for i in range(-4, 5): I(ku, "UL_Plocnik", i * 10.0, PY + 7.6 + 12.5)
    for y in (-6.0, 6.0):
        I(ku, "UL_Kuca_Krem" if y < 0 else "UL_Kuca_Roza", -PX - 7.6 - 9.0, y, 0.15, math.pi / 2)
        I(ku, "UL_Kuca_Zuta" if y < 0 else "UL_Kuca_Plava", PX + 7.6 + 9.0, y, 0.15, -math.pi / 2)
    P.rasprsi(["PR_Drvo_Cunj_1", "PR_Drvo_Cunj_2", "PR_Drvo_Okruglo_2"], ku, (-60 * MJ, 60 * MJ, 42 * MJ, 80 * MJ), 40, 12, (0.9, 1.3), razmak=3.5)
    P.brijeg("SC07_Brijeg_A", ku, 160, 40, 10, "#8CC45A", 71, loc=(0, 75 * MJ, -0.1))
    P.brijeg("SC07_Brijeg_B", ku, 200, 50, 16, "#A9D282", 72, loc=(-10, 95 * MJ, -0.1))
    for i, (x, z) in enumerate(((-30, 26), (5, 30), (35, 27))):
        P.instanca("PR_Oblak_%d" % (i + 1), ku, (x, 90, z), 0.0, 1.8)
    lk = SU.lik(kk, 105, (0.4, -9.0, 0.03), -0.2)
    SU.kamera(kk, "CAM_16x9_SC07_Park", (5, -36, 15), (0, 1.5, 0), 28, "16x9")
    SU.kamera(kk, "CAM_16x9_SC07_Fontana", (-6.0, -11.0, 2.0), (0.3, 0, 1.3), 28, "16x9")
    SU.kamera(kk, "CAM_9x16_SC07_Staza", (1.5, -17.0, 2.0), (0, 0, 1.2), 24, "9x16")
    SU.kamera(kk, "CAM_9x16_SC07_Klupa", (-6.5, 11.0, 1.7), (-11.6, 6.2, 0.7), 24, "9x16")
    scn.camera = bpy.data.objects["CAM_16x9_SC07_Park"]
    return {"lik": str(lk)}
