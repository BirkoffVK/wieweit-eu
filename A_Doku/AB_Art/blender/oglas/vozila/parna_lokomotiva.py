# Parna lokomotiva + tender, proceduralno. Korijeni: "ParnaLok" i "ParnaTender" sa svojstvom "pomak" (m).
import bpy, math, random, sys
from mathutils import Matrix, Vector
sys.path.insert(0, r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/blender/oglas/vozila")
import importlib, vozila_lib; importlib.reload(vozila_lib)
from vozila_lib import mat, Gradnja, empty, drv, kolekcija

random.seed(3)
MT = dict(
    zel=mat("PL_Zelena", "#2F7D4A", 0.35, coat=0.6), cr=mat("PL_Crvena", "#C8402A", 0.35, coat=0.6),
    crn=mat("PL_Crna", "#232326", 0.45), crnsj=mat("PL_CrnaSjaj", "#1C1C20", 0.25, coat=0.5),
    mj=mat("PL_Mjed", "#E2B13C", 0.28, 1.0), bak=mat("PL_Bakar", "#C8763F", 0.3, 1.0),
    cel=mat("PL_Celik", "#9AA0A6", 0.3, 1.0), krem=mat("PL_Krem", "#F3E6C8", 0.5),
    staklo=mat("PL_Staklo", "#CFEAF0", 0.05), svj=mat("PL_Svjetlo", "#FFE6A3", 0.3, emit=4.0),
    ugljen=mat("PL_Ugljen", "#2A2A2E", 0.8), drvo=mat("PL_Drvo", "#8B5E3C", 0.7),
    unut=mat("PL_Unutra", "#3A2A22", 0.8),
)
C = kolekcija("ParnaLokomotiva")

# ---------------- mjere ----------------
RD, RC, LC = 0.20, 0.075, 0.40          # pogonski kotač, ručica, klipnjača
XD = [-0.38, 0.06, 0.50]                # pogonski kotači
XP, RP = 1.12, 0.11                     # prednji (pony) kotač
YW, YR = 0.27, 0.335                    # lice kotača / spojna motka
BZ, BR = 0.80, 0.28                     # os kotla, polumjer
XF = XD[2]

lok = empty("ParnaLok", C, size=0.5)
lok["pomak"] = 0.0
lok.id_properties_ui("pomak").update(min=-1e6, max=1e6, description="prijeđeni put u metrima")

# ---------------- okvir, platforma, odbojnici ----------------
g = Gradnja("PL_Okvir", [MT["crn"]])
g.box((0.28, 0, 0.48), (2.02, 0.80, 0.04), MT["crn"])                    # hodna ploča
g.box((0.28, 0.40, 0.48), (2.016, 0.012, 0.05), MT["cr"])                 # rub (19. 12.: kraći od ploče, z-fight)
g.box((0.28, -0.40, 0.48), (2.016, 0.012, 0.05), MT["cr"])
g.box((0.28, 0.4065, 0.48), (2.0, 0.004, 0.012), MT["mj"])                 # mjedena linija
g.box((0.28, -0.4065, 0.48), (2.0, 0.004, 0.012), MT["mj"])
for s in (1, -1):
    g.box((0.35, s * 0.19, 0.33), (1.9, 0.03, 0.26), MT["crn"])           # bočne ploče okvira
g.box((1.31, 0, 0.38), (0.06, 0.86, 0.18), MT["cr"])                      # prednja greda
g.box((-0.74, 0, 0.40), (0.06, 0.82, 0.14), MT["cr"])                     # stražnja greda
for x0, dirx in ((1.34, 1), (-0.77, -1)):
    for s in (1, -1):
        g.cyl((x0 + dirx * 0.04, s * 0.30, 0.38), 0.035, 0.08, MT["crn"], axis="x")
        g.cyl((x0 + dirx * 0.09, s * 0.30, 0.38), 0.022, 0.06, MT["cel"], axis="x")
        g.lathe((x0 + dirx * 0.125, s * 0.30, 0.38), [(0, -0.012), (0.065, -0.012), (0.07, 0.0), (0.065, 0.012), (0, 0.014)],
                MT["crnsj"], axis="x")
# kuka
g.box((1.37, 0, 0.36), (0.08, 0.04, 0.025), MT["cel"])
g.torus((1.42, 0, 0.36), 0.025, 0.006, MT["cel"], axis="y")
# zaštitna rešetka (pilot)
for i in range(9):
    y = -0.32 + i * 0.08
    g.rod((1.34, y, 0.30), (1.50, y * 0.85, 0.04), 0.012, MT["cr"])
g.box((1.36, 0, 0.29), (0.05, 0.72, 0.03), MT["cr"])
g.box((1.49, 0, 0.045), (0.03, 0.58, 0.025), MT["cr"])
# stepenice ispod kabine
for s in (1, -1):
    g.box((-0.55, s * 0.405, 0.38), (0.012, 0.012, 0.18), MT["crn"])
    g.box((-0.45, s * 0.405, 0.38), (0.012, 0.012, 0.18), MT["crn"])
    g.box((-0.50, s * 0.41, 0.30), (0.14, 0.06, 0.012), MT["cel"])
    g.box((-0.50, s * 0.41, 0.40), (0.14, 0.06, 0.012), MT["cel"])
okvir = g.obj(lok, C, bevel=0.005)

# ---------------- kotao, dimnjača, kupole ----------------
g = Gradnja("PL_Kotao", [MT["zel"]])
g.cyl((0.44, 0, BZ), BR, 1.02, MT["zel"], axis="x", seg=48)
for x in (0.0, 0.30, 0.62, 0.90):
    g.torus((x, 0, BZ), BR + 0.002, 0.011, MT["mj"], axis="x", seg=48)
# dimnjača
g.cyl((1.10, 0, BZ), BR + 0.02, 0.32, MT["crnsj"], axis="x", seg=48)
g.torus((0.945, 0, BZ), BR + 0.022, 0.012, MT["crnsj"], axis="x", seg=48)
g.lathe((1.26, 0, BZ), [(0, 0.0), (0.27, 0.0), (0.28, 0.01), (0.275, 0.025), (0.25, 0.04), (0.0, 0.05)], MT["crnsj"], axis="x", seg=48)
g.torus((1.27, 0, BZ), 0.27, 0.01, MT["cel"], axis="x", seg=48)
# vrata dimnjače: šarke i ručka
for dz in (0.09, -0.09):
    g.box((1.315, 0.07, BZ + dz), (0.012, 0.22, 0.025), MT["mj"])
g.cyl((1.32, 0, BZ), 0.035, 0.03, MT["mj"], axis="x")
g.rod((1.335, -0.05, BZ), (1.335, 0.05, BZ), 0.008, MT["mj"])
# zakovice na prstenu dimnjače
for i in range(28):
    a = 2 * math.pi * i / 28
    g.sphere((1.268, math.cos(a) * 0.235, BZ + math.sin(a) * 0.235), 0.009, MT["crnsj"], seg=8)
# dimnjak (lathe)
g.lathe((1.12, 0, BZ + BR + 0.01), [(0.14, -0.06), (0.12, -0.02), (0.075, 0.03), (0.07, 0.14), (0.075, 0.22), (0.10, 0.27),
                                     (0.105, 0.29), (0.085, 0.30), (0.06, 0.29), (0.06, 0.10)], MT["crnsj"], seg=40)
g.torus((1.12, 0, BZ + BR + 0.28), 0.10, 0.012, MT["bak"], seg=40)
# parna kupola
g.lathe((0.55, 0, BZ + BR - 0.05), [(0.16, -0.04), (0.14, 0.02), (0.10, 0.06), (0.095, 0.15), (0.09, 0.19), (0.06, 0.23), (0.0, 0.24)],
        MT["mj"], seg=40)
# pješčanik
g.lathe((0.22, 0, BZ + BR - 0.05), [(0.13, -0.04), (0.11, 0.02), (0.08, 0.05), (0.075, 0.11), (0.05, 0.14), (0.0, 0.145)],
        MT["zel"], seg=40)
g.torus((0.22, 0, BZ + BR + 0.06), 0.077, 0.01, MT["mj"], seg=40)
# sigurnosni ventili i zviždaljka
for dy in (-0.04, 0.04):
    g.lathe((0.02, dy, BZ + BR - 0.02), [(0.025, 0), (0.022, 0.07), (0.03, 0.08), (0.0, 0.09)], MT["mj"], seg=16)
g.lathe((-0.02, 0.10, BZ + BR - 0.03), [(0.012, 0), (0.012, 0.10), (0.03, 0.12), (0.028, 0.19), (0.032, 0.20), (0.0, 0.21)], MT["mj"], seg=16)
# rukohvati uz kotao
for s in (1, -1):
    y = s * (BR + 0.045)
    g.rod((0.02, y, BZ + 0.10), (1.05, y, BZ + 0.10), 0.008, MT["mj"])
    for x in (0.06, 0.40, 0.75, 1.02):
        g.rod((x, s * (BR - 0.01), BZ + 0.10), (x, y, BZ + 0.10), 0.006, MT["mj"])
# prednja svjetiljka
g.cyl((1.30, 0, BZ + BR + 0.07), 0.065, 0.12, MT["crnsj"], axis="x")
g.cyl((1.362, 0, BZ + BR + 0.07), 0.05, 0.01, MT["svj"], axis="x")
g.torus((1.362, 0, BZ + BR + 0.07), 0.055, 0.008, MT["mj"], axis="x")
g.cyl((1.30, 0, BZ + BR + 0.14), 0.03, 0.03, MT["crnsj"])
# cijevi pare od kupole prema cilindrima
for s in (1, -1):
    # vanjska parna cijev: iz boka dimnjače luk prema razvodniku cilindra
    pts = []
    for k in range(9):
        t = k / 8
        a = math.radians(-20) - t * math.radians(55)
        pts.append(Vector((1.04 + 0.08 * t, s * (BR + 0.035) * math.cos(a * 0.0) - s * 0.0, BZ - 0.02 - t * 0.36)))
        pts[-1].y = s * (BR + 0.03 - 0.01 * t)
    for p, q in zip(pts, pts[1:]):
        g.rod(p, q, 0.022, MT["crnsj"])
    g.torus((1.04, s * (BR + 0.03), BZ - 0.02), 0.03, 0.008, MT["mj"], axis="z")
kotao = g.obj(lok, C, bevel=0.003)

# ---------------- kabina ----------------
g = Gradnja("PL_Kabina", [MT["cr"]])
X0, X1, YW2, ZB, ZT = -0.72, -0.04, 0.40, 0.50, 1.24
g.box(((X0 + X1) / 2, YW2 - 0.02, 0.69), (X1 - X0, 0.04, 0.38), MT["cr"])          # donje stranice
g.box(((X0 + X1) / 2, -YW2 + 0.02, 0.69), (X1 - X0, 0.04, 0.38), MT["cr"])
for s in (1, -1):
    g.box((X1 - 0.04, s * (YW2 - 0.02), 1.05), (0.08, 0.04, 0.38), MT["cr"])         # prednji stup
    g.box((X0 + 0.05, s * (YW2 - 0.02), 1.05), (0.10, 0.04, 0.38), MT["cr"])         # stražnji stup
    g.box(((X0 + X1) / 2, s * (YW2 - 0.02), ZT - 0.02), (X1 - X0, 0.04, 0.05), MT["cr"])
    # mjedeni okvir prozora i obloga
    g.box(((X0 + X1) / 2 + 0.005, s * YW2, 0.885), (0.50, 0.008, 0.012), MT["mj"])
    for zz, hh in ((0.69, 0.30),):
        g.box(((X0 + X1) / 2, s * (YW2 + 0.002), zz), (0.56, 0.006, hh), MT["cr"])
        for a, b, w, h in ((((X0 + X1) / 2), zz + hh / 2 - 0.03, 0.50, 0.01), (((X0 + X1) / 2), zz - hh / 2 + 0.03, 0.50, 0.01)):
            g.box((a, s * (YW2 + 0.006), b), (w, 0.004, h), MT["mj"])
        for a in ((X0 + X1) / 2 - 0.245, (X0 + X1) / 2 + 0.245):
            g.box((a, s * (YW2 + 0.006), zz), (0.01, 0.004, hh - 0.05), MT["mj"])
    # rukohvati uz vrata
    g.rod((X0 + 0.11, s * (YW2 + 0.03), 0.55), (X0 + 0.11, s * (YW2 + 0.03), 1.0), 0.008, MT["mj"])
    g.rod((X1 - 0.09, s * (YW2 + 0.03), 0.55), (X1 - 0.09, s * (YW2 + 0.03), 1.0), 0.008, MT["mj"])
# prednji zid s okruglim prozorima
g.box((X1, 0, (ZB + ZT) / 2), (0.04, 2 * YW2, ZT - ZB), MT["cr"])
for s in (1, -1):
    g.torus((X1 + 0.022, s * 0.22, 1.08), 0.07, 0.014, MT["mj"], axis="x")
    g.cyl((X1 + 0.021, s * 0.22, 1.08), 0.068, 0.006, MT["staklo"], axis="x")
# krov (luk)
R_ROOF = 0.75
import bmesh as _bm
roof_steps = 24
ang = math.asin((YW2 + 0.06) / R_ROOF)
cz = ZT + 0.12 - R_ROOF
for i in range(roof_steps):
    a0 = -ang + 2 * ang * i / roof_steps; a1 = -ang + 2 * ang * (i + 1) / roof_steps
    am = (a0 + a1) / 2
    w = 2 * R_ROOF * math.sin((a1 - a0) / 2) + 0.002
    rot = Matrix.Rotation(-am, 4, "X")
    g.box((X0 + (X1 - X0) / 2 - 0.0, R_ROOF * math.sin(am), cz + R_ROOF * math.cos(am)), (X1 - X0 + 0.14, w, 0.035), MT["krem"], rot=rot)
g.box(((X0 + X1) / 2, 0, cz + R_ROOF + 0.025), (0.5, 0.12, 0.03), MT["krem"])            # krovni otvor
# unutrašnjost: zid kotla s manometrima
g.cyl((X1 - 0.03, 0, BZ), BR - 0.02, 0.02, MT["unut"], axis="x")
for dy in (-0.09, 0.09):
    g.cyl((X1 - 0.045, dy, BZ + 0.13), 0.04, 0.02, MT["mj"], axis="x")
    g.cyl((X1 - 0.056, dy, BZ + 0.13), 0.032, 0.004, MT["krem"], axis="x")
g.box(((X0 + X1) / 2, 0, ZB + 0.006), (X1 - X0, 2 * YW2 - 0.08, 0.008), MT["drvo"])   # dno 2 mm iznad (z-fight)
kabina = g.obj(lok, C, bevel=0.006)

# ---------------- cilindri i klizne vodilice ----------------
g = Gradnja("PL_Cilindri", [MT["zel"]])
for s in (1, -1):
    y = s * 0.36
    g.cyl((1.13, y, RD + 0.02), 0.095, 0.24, MT["zel"], axis="x")
    g.cyl((1.255, y, RD + 0.02), 0.1, 0.012, MT["mj"], axis="x")
    g.cyl((1.005, y, RD + 0.02), 0.1, 0.012, MT["mj"], axis="x")
    g.box((1.13, s * 0.30, RD + 0.12), (0.20, 0.10, 0.04), MT["zel"])                 # razvodnik
    for dz in (0.03, -0.03):
        g.box((0.86, y, RD + 0.02 + dz), (0.30, 0.02, 0.012), MT["cel"])             # vodilice
    g.box((1.13, s * 0.30, 0.32), (0.08, 0.06, 0.20), MT["crn"])                      # nosač
cil = g.obj(lok, C, bevel=0.003)

# ---------------- kotači ----------------
def kotac(name, R, parent, loc, side, spokes=12, crank=True):
    g = Gradnja(name, [MT["cr"]])
    w = 0.05
    # guma + vijenac (u lokalnim koord.: os y, lice prema +y*side)
    prof = [(R - 0.035, -w / 2), (R - 0.004, -w / 2), (R, -w / 2 + 0.006), (R, w / 2), (R + 0.018, w / 2 + 0.002),
            (R + 0.018, w / 2 + 0.012), (R - 0.035, w / 2 + 0.012)]
    if side > 0: prof = [(r, -h) for r, h in prof]          # vijenac (flange) uvijek prema unutra
    g.lathe((0, 0, 0), prof, MT["cel"], axis="y", seg=48)
    g.torus((0, side * (w / 2 - 0.006), 0), R - 0.035, 0.012, MT["cr"], axis="y", seg=40)
    # glavčina i žbice (vanjsko lice = +side)
    g.cyl((0, side * 0.01, 0), 0.06, 0.05, MT["cr"], axis="y")
    g.cyl((0, side * (w / 2 + 0.008), 0), 0.035, 0.012, MT["mj"], axis="y")
    for i in range(spokes):
        a = 2 * math.pi * i / spokes
        p = Vector((math.cos(a) * 0.05, side * 0.012, math.sin(a) * 0.05))
        q = Vector((math.cos(a) * (R - 0.035), side * 0.012, math.sin(a) * (R - 0.035)))
        g.rod(p, q, 0.011 if R > 0.15 else 0.008, MT["cr"], seg=8)
    if crank:
        # protuuteg (suprotno ručici) i ručica
        for k in range(7):
            a = math.pi + (k - 3) * 0.16
            g.box((math.cos(a) * (R - 0.07), side * 0.016, -math.sin(a) * (R - 0.07)), (0.05, 0.03, 0.05), MT["cr"],
                  rot=Matrix.Rotation(-a, 4, "Y"))
        g.box((RC / 2, side * 0.038, 0), (RC + 0.04, 0.02, 0.05), MT["cr"])
        g.cyl((RC, side * 0.055, 0), 0.02, 0.04, MT["cel"], axis="y")
    o = g.obj(parent, C, bevel=0.002, loc=loc)
    drv(o, "rotation_euler", 1, "p/%f" % R, lok)
    return o

for s in (1, -1):
    for i, x in enumerate(XD):
        kotac("PL_Kotac_%d_%s" % (i, "L" if s > 0 else "D"), RD, lok, (x, s * YW, RD), s)
    kotac("PL_KotacPrednji_%s" % ("L" if s > 0 else "D"), RP, lok, (XP, s * YW, RP), s, spokes=8, crank=False)

# ---------------- spojna motka, klipnjača, križna glava ----------------
th = "(p/%f)" % RD
for s in (1, -1):
    sd = "L" if s > 0 else "D"
    g = Gradnja("PL_SpojnaMotka_" + sd, [MT["cel"]])
    L = XD[2] - XD[0]
    g.box((0, 0, 0), (L + 0.06, 0.018, 0.035), MT["cel"])
    for x in XD:
        g.cyl((x - (XD[0] + XD[2]) / 2, 0, 0), 0.028, 0.024, MT["cel"], axis="y")
    o = g.obj(lok, C, bevel=0.003, loc=((XD[0] + XD[2]) / 2, s * YR, RD))
    drv(o, "location", 0, "%f + %f*cos(%s)" % ((XD[0] + XD[2]) / 2, RC, th), lok)
    drv(o, "location", 2, "%f - %f*sin(%s)" % (RD, RC, th), lok)
    # klipnjača: ishodište u ručici prednjeg kotača, gleda prema križnoj glavi
    g = Gradnja("PL_Klipnjaca_" + sd, [MT["cel"]])
    g.box((LC / 2, 0, 0), (LC, 0.016, 0.03), MT["cel"])
    g.cyl((0, 0, 0), 0.026, 0.02, MT["cel"], axis="y")
    g.cyl((LC, 0, 0), 0.022, 0.02, MT["cel"], axis="y")
    o = g.obj(lok, C, bevel=0.003, loc=(XF + RC, s * (YR + 0.02), RD))
    drv(o, "location", 0, "%f + %f*cos(%s)" % (XF, RC, th), lok)
    drv(o, "location", 2, "%f - %f*sin(%s)" % (RD, RC, th), lok)
    drv(o, "rotation_euler", 1, "-asin(%f*sin(%s)/%f)" % (RC, th, LC), lok)
    # križna glava + klipna poluga
    g = Gradnja("PL_KriznaGlava_" + sd, [MT["cel"]])
    g.box((0, 0, 0), (0.07, 0.03, 0.05), MT["cel"])
    g.cyl((0.16, 0, 0), 0.012, 0.32, MT["cel"], axis="x")
    o = g.obj(lok, C, bevel=0.003, loc=(XF + LC, s * (YR + 0.025), RD + 0.02))
    drv(o, "location", 0, "%f + %f*cos(%s) + sqrt(%f - (%f*sin(%s))**2)" % (XF, RC, th, LC * LC, RC, th), lok)

# ---------------- tender ----------------
ten = empty("ParnaTender", C, size=0.4, loc=(-1.27, 0, 0))
ten["pomak"] = 0.0
ten.id_properties_ui("pomak").update(min=-1e6, max=1e6)
g = Gradnja("PT_Tijelo", [MT["cr"]])
TX = 0.92
g.box((0, 0, 0.34), (TX + 0.04, 0.78, 0.04), MT["crn"])
for s in (1, -1):
    g.box((0, s * 0.19, 0.24), (TX - 0.04, 0.03, 0.18), MT["crn"])
g.box((0, 0, 0.70), (TX, 0.80, 0.68), MT["cr"])
g.box((0, 0, 1.05), (TX + 0.03, 0.83, 0.03), MT["crnsj"])
for s in (1, -1):
    for xc in (-TX / 4, TX / 4):
        g.box((xc, s * 0.402, 0.70), (TX / 2 - 0.08, 0.006, 0.5), MT["zel"])
        for zz in (0.70 + 0.25, 0.70 - 0.25):
            g.box((xc, s * 0.406, zz), (TX / 2 - 0.06, 0.004, 0.01), MT["mj"])
        for xx in (xc - (TX / 4 - 0.03), xc + (TX / 4 - 0.03)):
            g.box((xx, s * 0.406, 0.70), (0.01, 0.004, 0.51), MT["mj"])
    for i in range(14):
        g.sphere((-TX / 2 + 0.03 + i * (TX - 0.06) / 13, s * 0.402, 1.0), 0.008, MT["cr"], seg=8)
        g.sphere((-TX / 2 + 0.03 + i * (TX - 0.06) / 13, s * 0.402, 0.40), 0.008, MT["cr"], seg=8)
    g.rod((-TX / 2 + 0.04, s * 0.43, 0.5), (-TX / 2 + 0.04, s * 0.43, 0.98), 0.008, MT["mj"])
    g.rod((TX / 2 - 0.04, s * 0.43, 0.5), (TX / 2 - 0.04, s * 0.43, 0.98), 0.008, MT["mj"])
g.box((-TX / 2 - 0.03, 0, 0.40), (0.06, 0.82, 0.14), MT["cr"])
for s in (1, -1):
    g.cyl((-TX / 2 - 0.10, s * 0.30, 0.40), 0.035, 0.08, MT["crn"], axis="x")
    g.lathe((-TX / 2 - 0.155, s * 0.30, 0.40), [(0, -0.014), (0.065, -0.012), (0.07, 0.0), (0.065, 0.012), (0, 0.012)],
            MT["crnsj"], axis="x")
# spremnik vode (poklopac) straga
g.cyl((-TX / 2 + 0.14, 0, 1.08), 0.07, 0.04, MT["crnsj"])
g.torus((-TX / 2 + 0.14, 0, 1.10), 0.07, 0.008, MT["mj"])
tijelo = g.obj(ten, C, bevel=0.005)
# ugljen
import bmesh
bm = bmesh.new()
bmesh.ops.create_icosphere(bm, subdivisions=3, radius=1.0)
for v in bm.verts:
    v.co *= 1 + random.uniform(-0.08, 0.08)
    if v.co.z < 0: v.co.z = -0.05
me = bpy.data.meshes.new("PT_Ugljen"); bm.to_mesh(me); bm.free()
for p in me.polygons: p.use_smooth = False
ug = bpy.data.objects.new("PT_Ugljen", me); C.objects.link(ug); ug.parent = ten
ug.location = (0.08, 0, 1.04); ug.scale = (0.36, 0.37, 0.16); me.materials.append(MT["ugljen"])
# kotači tendera
for s in (1, -1):
    for i, x in enumerate((-0.30, 0.0, 0.30)):
        g = Gradnja("PT_Kotac_%d_%s" % (i, "L" if s > 0 else "D"), [MT["cr"]])
        R = 0.13
        prof = [(R - 0.03, -0.025), (R, -0.02), (R, 0.025), (R + 0.015, 0.027), (R + 0.015, 0.035), (R - 0.03, 0.035)]
        if s > 0: prof = [(r, -h) for r, h in prof]
        g.lathe((0, 0, 0), prof, MT["cel"], axis="y", seg=40)
        g.cyl((0, s * 0.005, 0), R - 0.028, 0.03, MT["cr"], axis="y")
        g.cyl((0, s * 0.024, 0), 0.04, 0.012, MT["mj"], axis="y")
        for k in range(6):
            a = 2 * math.pi * k / 6
            g.sphere((math.cos(a) * 0.07, s * 0.022, math.sin(a) * 0.07), 0.012, MT["crn"], seg=8)
        o = g.obj(ten, C, bevel=0.002, loc=(x, s * YW, R))
        drv(o, "rotation_euler", 1, "p/%f" % R, ten)
    # okretno postolje / opruge
    g = Gradnja("PT_Opruge_" + ("L" if s > 0 else "D"), [MT["crn"]])
    for x in (-0.30, 0.0, 0.30):
        g.box((x, s * 0.33, 0.16), (0.08, 0.05, 0.03), MT["cel"])
        for k in range(4):
            g.box((x, s * 0.33, 0.20 + k * 0.022), (0.16 - k * 0.03, 0.04, 0.012), MT["crn"])
    g.box((0, s * 0.33, 0.30), (0.8, 0.03, 0.04), MT["crn"])
    g.obj(ten, C, bevel=0.002)

result = {"objekti": len(C.objects)}
