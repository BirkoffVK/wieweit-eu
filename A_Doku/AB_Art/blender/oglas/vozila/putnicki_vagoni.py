# Putnički vagoni za parnu lokomotivu + para iz dimnjaka (komplet C). Isto mjerilo kao parna_lokomotiva.py.
# Korijeni "Vagon_1..3" sa svojstvom "pomak" (m) - kotači se okreću kao na tenderu.
# Para: oblačići "PL_Para_*" vezani na "ParnaLok", animirani driverima po frameu (kad lokomotiva postoji u sceni).
import bpy, math, random, sys
from mathutils import Vector
sys.path.insert(0, r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/blender/oglas/vozila")
import importlib, vozila_lib; importlib.reload(vozila_lib)
from vozila_lib import mat, Gradnja, empty, drv, kolekcija

MT = dict(
    crn=mat("PV_Crna", "#232326", 0.45), crnsj=mat("PV_CrnaSjaj", "#1C1C20", 0.25, coat=0.5),
    mj=mat("PV_Mjed", "#E2B13C", 0.28, 1.0), cel=mat("PV_Celik", "#9AA0A6", 0.3, 1.0),
    krem=mat("PV_Krem", "#F3E6C8", 0.5), krov=mat("PV_Krov", "#4A4D52", 0.6),
    staklo=mat("PV_Staklo", "#2B3E4F", 0.08, coat=1.0), svj=mat("PV_SvjetloUnutra", "#FFE2A8", 0.4, emit=0.6),
    drvo=mat("PV_Drvo", "#8B5E3C", 0.7), para=mat("PV_Para", "#F4F4F2", 1.0),
)
L, W, Z0, Z1 = 2.3, 0.80, 0.40, 1.08          # sanduk: duljina, širina, dno, vrh stjenke
R, YW, XA = 0.13, 0.27, 0.78                  # kotač, lice kotača, osovine na ±XA
E = 0.17                                      # odbojnik viri iza sanduka

def vagon(ime, boja, boja2, x0, C, tekst_klasa="2"):
    root = empty(ime, C, size=0.4, loc=(x0, 0, 0))
    root["pomak"] = 0.0
    root.id_properties_ui("pomak").update(min=-1e6, max=1e6, description="prijeđeni put u metrima")
    mb = mat("PV_Boja_" + ime, boja, 0.35, coat=0.6); mb2 = mat("PV_Boja2_" + ime, boja2, 0.35, coat=0.6)
    g = Gradnja("PV_Sanduk_" + ime, [mb])
    g.box((0, 0, Z0 - 0.04), (L + 0.06, W - 0.04, 0.06), MT["crn"])                   # okvir (šasija)
    g.box((0, 0, (Z0 + Z1) / 2), (L, W, Z1 - Z0), mb)                                 # sanduk
    g.box((0, 0, Z0 + 0.12), (L + 0.004, W + 0.004, 0.2), mb2)                        # donji pojas druge boje
    for zz in (Z0 + 0.225, Z1 - 0.06):
        g.box((0, 0, zz), (L + 0.01, W + 0.012, 0.014), MT["mj"])                     # mjedene letvice (19. 12.: 1 mm ispred vrata, z-fight)
    # prozori: 6 po boku, između njih vrata na krajevima
    n = 6; xs = [-L / 2 + 0.42 + i * (L - 0.84) / (n - 1) for i in range(n)]
    for s in (1, -1):
        y = s * (W / 2 + 0.002)
        for x in xs:
            g.ploca((x, y, 0.80), 0.22, 0.27, 0.035, 0.006, MT["krem"], rot=None)
            g.ploca((x, y + s * 0.003, 0.80), 0.18, 0.23, 0.03, 0.006, MT["staklo"])
        for x in (-L / 2 + 0.15, L / 2 - 0.15):                                         # vrata
            g.ploca((x, y, 0.70), 0.2, 0.56, 0.02, 0.006, mb2)
            g.ploca((x, y + s * 0.003, 0.86), 0.13, 0.15, 0.02, 0.006, MT["staklo"])
            g.cyl((x + 0.06, y + s * 0.006, 0.68), 0.008, 0.012, MT["mj"], axis="y", seg=10)
            g.box((x, s * (W / 2 + 0.05), Z0 - 0.08), (0.16, 0.08, 0.015), MT["crn"])   # stuba
            g.rod((x - 0.11, s * (W / 2 + 0.012), 0.5), (x - 0.11, s * (W / 2 + 0.012), 0.92), 0.006, MT["mj"])
        g.ploca((0, y + s * 0.002, Z0 + 0.12), 0.12, 0.12, 0.06, 0.004, MT["krem"])     # oznaka razreda
    # zaobljeni krov
    Rr = 0.75
    ang = math.asin((W / 2 + 0.05) / Rr); cz = Z1 + 0.13 - Rr
    k = 10
    for i in range(k):
        a0 = -ang + 2 * ang * i / k; a1 = a0 + 2 * ang / k; am = (a0 + a1) / 2
        w = 2 * Rr * math.sin((a1 - a0) / 2) + 0.002
        from mathutils import Matrix
        g.box((0, Rr * math.sin(am), cz + Rr * math.cos(am)), (L + 0.12, w, 0.03), MT["krov"], rot=Matrix.Rotation(am, 4, "X").inverted() if False else Matrix.Rotation(-am, 4, "X"))
    for x in (-0.6, 0.0, 0.6):                                                         # ventilatori na krovu
        g.cyl((x, 0, Z1 + 0.14), 0.04, 0.05, MT["krov"], seg=12)
        g.cyl((x, 0, Z1 + 0.175), 0.055, 0.015, MT["crnsj"], seg=12)
    # čela: prozorčić, ograda platforme, odbojnici, kvaka
    for e in (1, -1):
        xe = e * L / 2
        g.ploca((xe + e * 0.002, 0, 0.84), 0.16, 0.2, 0.03, 0.006, MT["staklo"], rot=Matrix.Rotation(math.pi / 2, 4, "Z"))
        g.box((xe + e * 0.03, 0, Z0 - 0.02), (0.06, W - 0.06, 0.12), MT["crn"])
        for s in (1, -1):
            g.cyl((xe + e * 0.09, s * 0.30, 0.40), 0.035, 0.1, MT["crn"], axis="x")
            g.lathe((xe + e * (E - 0.01), s * 0.30, 0.40), [(0, -0.014), (0.065, -0.012), (0.07, 0.0), (0.065, 0.012), (0, 0.012)],
                    MT["cel"], axis="x", seg=24)
        g.box((xe + e * 0.12, 0, 0.40), (0.1, 0.05, 0.04), MT["crn"])
        g.rod((xe + e * 0.005, 0.0, Z1 - 0.02), (xe + e * 0.005, 0.0, Z1 - 0.02), 0.001, MT["crn"])
    # podvozje: dva okretna postolja
    for xa in (-XA, XA):
        for s in (1, -1):
            g.box((xa, s * 0.33, 0.20), (0.46, 0.035, 0.06), MT["crn"])
            for k_ in range(4):
                g.box((xa, s * 0.33, 0.25 + k_ * 0.02), (0.2 - k_ * 0.03, 0.04, 0.012), MT["crn"])
        g.box((xa, 0, 0.30), (0.12, W - 0.2, 0.06), MT["crn"])
    g.obj(root, C, bevel=0.004)
    # kotači
    for s in (1, -1):
        for xa in (-XA, XA):
            for dx in (-0.17, 0.17):
                gk = Gradnja("PV_Kotac_%s_%.2f_%s" % (ime, xa + dx, "L" if s > 0 else "D"), [MT["cel"]])
                prof = [(R - 0.03, -0.025), (R, -0.02), (R, 0.025), (R + 0.015, 0.027), (R + 0.015, 0.035), (R - 0.03, 0.035)]
                if s > 0: prof = [(r, -h) for r, h in prof]
                gk.lathe((0, 0, 0), prof, MT["cel"], axis="y", seg=32)
                gk.cyl((0, s * 0.005, 0), R - 0.028, 0.03, mb2, axis="y")
                gk.cyl((0, s * 0.024, 0), 0.04, 0.012, MT["mj"], axis="y")
                o = gk.obj(root, C, bevel=0.002, loc=(xa + dx, s * YW, R))
                drv(o, "rotation_euler", 1, "p/%f" % R, root)
    return root

def para(C, lok_ime="ParnaLok", n=9, period=48, visina=1.6, zanos=0.9):
    """niz oblačića iz dimnjaka (x 1.12, z 1.39 u koordinatama lokomotive); petlja traje 'period' frameova"""
    lok = bpy.data.objects.get(lok_ime)
    rnd = random.Random(7)
    for o in [o for o in bpy.data.objects if o.name.startswith("PL_Para_")]:
        bpy.data.objects.remove(o, do_unlink=True)
    out = []
    for i in range(n):
        g = Gradnja("PL_Para_%d" % i, [MT["para"]])
        import bmesh
        res = bmesh.ops.create_icosphere(g.bm, subdivisions=1, radius=1.0)
        for v in res["verts"]:
            v.co += Vector((rnd.uniform(-1, 1), rnd.uniform(-1, 1), rnd.uniform(-1, 1))) * 0.12
        o = g.obj(lok, C, bevel=0)
        for f in o.data.polygons: f.use_smooth = False
        o.visible_shadow = False
        faza = i / n; dx = rnd.uniform(-0.05, 0.05); dy = rnd.uniform(-0.08, 0.08)
        t = "((frame/%d + %f) %% 1.0)" % (period, faza)
        for ax, expr in ((0, "1.12 - %s*%f + %f" % (t, zanos, dx)), (1, "%s*%f" % (t, dy * 4)), (2, "1.39 + %s**0.7*%f" % (t, visina))):
            fc = o.driver_add("location", ax); fc.driver.type = "SCRIPTED"; fc.driver.expression = expr
        for ax in range(3):
            fc = o.driver_add("scale", ax); fc.driver.type = "SCRIPTED"
            fc.driver.expression = "(0.06 + %s*0.32) * (1.0 if %s < 0.8 else max(0.0, (1.0 - %s)*5))" % (t, t, t)
        out.append(o)
    return out

if __name__ == "__main__" or True:
    C = kolekcija("PutnickiVagoni")
    TEND_KRAJ = -1.27 - 0.92 / 2 - 0.155 - 0.012                                       # čelo odbojnika tendera
    boje = [("Vagon_1", "#C8402A", "#2F7D4A"), ("Vagon_2", "#2F7D4A", "#C8402A"), ("Vagon_3", "#E0B23C", "#2F7D4A")]
    x = TEND_KRAJ - L / 2 - E
    vag = []
    for ime, b1, b2 in boje:
        vag.append(vagon(ime, b1, b2, x, C))
        x -= L + 2 * E
    if bpy.data.objects.get("ParnaLok"):
        para(C)
    result = {"vagoni": [v.name for v in vag], "objekti": len(C.objects)}
