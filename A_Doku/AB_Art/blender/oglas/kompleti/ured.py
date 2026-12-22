# SC_10_Office - ured (presjek, bez stropa). Kit UR_Kit: radni stol s ladicama, uredska stolica, monitor s tipkovnicom,
# komoda s aparatom za kavu, zidna polica s kutijama, vješalica s kaputom, zavjese, stol za sastanke i stolice.
# Soba: x od -5 do 5, y od -3.5 (otvorena strana) do 3.5, H 2.8; stražnji zid dva prozora, desno lučni prolaz.
import bpy, math, random, sys
from mathutils import Vector
D = r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/blender/oglas/kompleti/"
if D not in sys.path: sys.path.insert(0, D)
import interijer as IN
from interijer import T, V, RX, RY, RZ, MJ, M, ico
from vozila_lib import Gradnja
KIT = IN.Kit("UR_Kit")
SX, SY, H = 10.0, 7.0, 2.8
PROZORI = (-1.6, 1.9)
PROLAZ_Y = -0.6

U = dict(
    teal=M("UR_Teal", "#3E7F86", 0.55), teal_t=M("UR_TealTamni", "#336C72", 0.55), krem=M("UR_Krem", "#F4EBDA", 0.5),
    ploca=M("UR_Ploca", "#DDA866", 0.45), zav=M("UR_Zavjesa", "#4C8E90", 0.85), kaput=M("UR_Kaput", "#E9B53A", 0.8),
    karton=M("UR_Kutija", "#F3EEE4", 0.7), tepih=M("UR_Tepih", "#86B9AE", 0.95), tepih2=M("UR_TepihRub", "#F2E9D6", 0.95),
    trkac=M("UR_Trkac", "#F4EAD5", 0.8), knjiga1=M("UR_Knjiga1", "#3D6FB0", 0.7), knjiga2=M("UR_Knjiga2", "#E9C46A", 0.7),
)

def radni_stol(ime="UR_RadniStol", L=1.6, W=0.75):
    """radni stol s ladičarom desno; lice prema -y (radnik sjedi na -y strani)"""
    g = Gradnja(ime, [U["ploca"]])
    g.box(V(0, 0, 0.74), (L, W, 0.04), U["ploca"])
    g.box(V(-L / 2 + 0.03, 0, 0.36), (0.04, W - 0.04, 0.72), U["krem"])
    g.box(V(0, W / 2 - 0.05, 0.45), (L - 0.1, 0.02, 0.5), U["krem"])
    xd = L / 2 - 0.25
    g.box(V(xd, 0, 0.36), (0.48, W - 0.04, 0.72), U["krem"])
    for k in range(3):
        z = 0.14 + k * 0.22
        g.box(V(xd, -W / 2 + 0.015, z), (0.42, 0.02, 0.19), U["teal"])
        g.box(V(xd, -W / 2, z + 0.03), (0.14, 0.03, 0.025), U["krem"])
    return KIT.zavrsi(g, ime, bevel=0.008)

def stolica(ime="UR_Stolica"):
    """uredska stolica na kotačićima; lice prema -y"""
    g = Gradnja(ime, [U["teal"]])
    for k in range(5):
        a = k * 2 * math.pi / 5 + 0.3
        g.rod(V(0, 0, 0.1), V(0.28 * math.cos(a), 0.28 * math.sin(a), 0.07), 0.02, T["crna"], seg=6)
        g.sphere(V(0.28 * math.cos(a), 0.28 * math.sin(a), 0.035), 0.035, T["crna"], seg=8)
    g.cyl(V(0, 0, 0.27), 0.03, 0.36, T["siva"], seg=10)
    g.box(V(0, 0, 0.47), (0.48, 0.46, 0.08), U["teal"])
    g.box(V(0, 0.25, 0.8), (0.44, 0.07, 0.5), U["teal"], rot=RX(math.radians(-8)))
    g.box(V(0, 0.22, 0.52), (0.06, 0.05, 0.15), T["crna"])
    for s in (1, -1):
        g.box(V(s * 0.25, 0.02, 0.62), (0.04, 0.28, 0.04), T["crna"]); g.box(V(s * 0.25, 0.02, 0.55), (0.03, 0.04, 0.14), T["crna"])
    return KIT.zavrsi(g, ime, bevel=0.025, segs=2)

def racunalo(ime="UR_Racunalo"):
    """monitor, tipkovnica, miš (stoje na z = 0), ekran gleda prema -y"""
    g = Gradnja(ime, [T["crna"]])
    g.box(V(0, 0.1, 0.01), (0.22, 0.16, 0.02), T["crna"]); g.box(V(0, 0.12, 0.13), (0.05, 0.03, 0.22), T["crna"])
    g.box(V(0, 0.1, 0.33), (0.58, 0.04, 0.36), T["crna"]); g.box(V(0, 0.078, 0.34), (0.54, 0.01, 0.31), M("UR_Ekran", "#26394D", 0.3, emit=0.3))
    g.box(V(0, -0.15, 0.012), (0.44, 0.14, 0.02), T["crna"]); g.box(V(0, -0.15, 0.024), (0.4, 0.11, 0.006), T["siva"])
    g.sphere(V(0.32, -0.15, 0.015), 0.03, T["crna"], seg=8, scale=(0.7, 1.0, 0.5))
    return KIT.zavrsi(g, ime, bevel=0.006)

def sitnice_stol(ime="UR_SitniceStol"):
    """knjige (x = 0) i čaša s olovkama (x = 0.35)"""
    g = Gradnja(ime, [U["knjiga1"]])
    for k, m in enumerate((U["knjiga1"], U["knjiga2"], U["knjiga1"])):
        g.box(V(0, 0, 0.02 + k * 0.04), (0.28 - k * 0.02, 0.2, 0.038), m, rot=RZ(0.08 * k))
    g.cyl(V(0.35, 0, 0.06), 0.04, 0.12, T["porculan"], seg=12)
    for k, m in enumerate((T["tulipan_c"], U["teal"], T["tulipan_z"])):
        g.rod(V(0.35, 0, 0.05), V(0.33 + 0.02 * k, 0.01 * k - 0.01, 0.19), 0.006, m, seg=5)
    return KIT.zavrsi(g, ime, bevel=0.003)

def komoda(ime="UR_Komoda", L=1.4):
    """niska komoda s aparatom za kavu i šalicama; lice prema -y"""
    g = Gradnja(ime, [U["teal"]])
    g.box(V(0, 0, 0.42), (L, 0.48, 0.84), U["krem"]); g.box(V(0, -0.01, 0.86), (L + 0.04, 0.52, 0.04), U["krem"])
    for i in range(3):
        x = -L / 2 + (i + 0.5) * L / 3
        g.box(V(x, -0.245, 0.42), (L / 3 - 0.06, 0.02, 0.7), U["teal"]); g.sphere(V(x + 0.1, -0.265, 0.5), 0.022, U["krem"], seg=8)
    g.box(V(-0.35, 0.05, 1.08), (0.28, 0.3, 0.4), T["crna"]); g.box(V(-0.35, -0.1, 0.92), (0.22, 0.12, 0.03), T["siva"])
    g.lathe(V(-0.35, -0.08, 0.93), [(0.0, 0.0), (0.07, 0.0), (0.08, 0.12), (0.06, 0.15), (0.0, 0.15)], M("UR_Bokal", "#5A341E", 0.2), seg=14)
    g.cyl(V(0.0, 0.05, 0.98), 0.06, 0.2, U["ploca"], seg=14)
    for i in range(4): IN.salica(g, (0.25 + (i % 2) * 0.16, -0.05 + (i // 2) * 0.14, 0.88), kava=False, tanjuric=False)
    return KIT.zavrsi(g, ime, bevel=0.006)

def polica_zid(ime="UR_PolicaZid", L=1.0):
    """zidna polica s kutijama; zid na y = 0, lice prema -y; polica na z = 0"""
    g = Gradnja(ime, [U["ploca"]])
    g.box(V(0, -0.14, 0), (L, 0.28, 0.035), U["ploca"])
    for x in (-L / 2 + 0.1, L / 2 - 0.1): g.box(V(x, -0.03, -0.08), (0.03, 0.06, 0.16), U["ploca"])
    for x, w, h in ((0.05, 0.26, 0.18), (0.33, 0.24, 0.14)): g.box(V(x, -0.14, 0.02 + h / 2), (w, 0.22, h), U["karton"])
    g.box(V(0.33, -0.14, 0.17 + 0.05), (0.22, 0.2, 0.1), U["karton"])
    return KIT.zavrsi(g, ime, bevel=0.006)

def vjesalica(ime="UR_Vjesalica"):
    g = Gradnja(ime, [T["drvo"]])
    for k in range(4):
        a = k * math.pi / 2 + 0.4
        g.rod(V(0, 0, 0.2), V(0.25 * math.cos(a), 0.25 * math.sin(a), 0.0), 0.022, T["drvo"], seg=6)
    g.cyl(V(0, 0, 0.9), 0.025, 1.8, T["drvo"], seg=10); g.sphere(V(0, 0, 1.82), 0.04, T["drvo"], seg=8)
    for k in range(4):
        a = k * math.pi / 2
        g.rod(V(0, 0, 1.6), V(0.14 * math.cos(a), 0.14 * math.sin(a), 1.72), 0.014, T["drvo"], seg=6)
    for k in range(5):                                                                        # kaput (obješen)
        g.box(V(0.13, -0.02 + (k - 2) * 0.03, 1.33 - k * 0.0), (0.06, 0.05, 0.62 - abs(k - 2) * 0.05), U["kaput"], rot=RY(math.radians(4)))
    g.box(V(0.12, -0.02, 1.6), (0.08, 0.16, 0.1), U["kaput"])
    return KIT.zavrsi(g, ime, bevel=0.01)

def zavjese(ime="UR_Zavjese", sir=1.8, z1=2.3):
    """dvije zavjese s vezicom i šipka; zid na y = 0, lice prema -y; x = 0 je središte prozora"""
    g = Gradnja(ime, [U["zav"]])
    g.cyl(V(0, -0.12, z1 + 0.16), 0.018, sir + 0.8, T["drvo"], axis="x", seg=10)
    for s in (1, -1): g.sphere(V(s * (sir / 2 + 0.42), -0.12, z1 + 0.16), 0.045, T["drvo"], seg=10)
    for s in (1, -1):
        xc = s * (sir / 2 + 0.1)
        for k in range(4):
            x = xc + (k - 1.5) * 0.07
            g.cyl(V(x, -0.12, (z1 + 0.15 + 1.2) / 2), 0.045, z1 + 0.15 - 1.2, U["zav"], seg=8)
            g.cyl(V(xc + (k - 1.5) * 0.1, -0.12, 0.603), 0.05, 1.2, U["zav"], seg=8, r2=0.035)   # 3 mm iznad poda
        g.cyl(V(xc, -0.12, 1.18), 0.16, 0.05, T["bijela"], seg=12)
    return KIT.zavrsi(g, ime, bevel=0.0)

def izgradi_kit():
    radni_stol(); stolica(); racunalo(); sitnice_stol(); komoda(); polica_zid(); vjesalica(); zavjese()
    IN.zid("UR_ZidStraga", SX, H, [dict(u=x, w=1.8, z0=0.95, z1=2.3, tip="prozor", nx=3, nz=1, okvir=T["bijela"]) for x in PROZORI], letva=T["smeda"], letva_kraj=0.036)
    IN.zid("UR_ZidLijevo", SY, H, [], letva=T["teal"])
    IN.zid("UR_ZidDesno", SY, H, [dict(u=-PROLAZ_Y, w=1.15, z0=0.0, z1=2.35, luk=True, tip="prolaz", okvir=T["bijela"])], letva=T["teal"])
    IN.zid("UR_ZidHodnik", 4.0, H, [dict(u=0.2, w=0.95, z0=0.0, z1=2.15, tip="vrata", okvir=U["teal"])], letva=T["teal"])
    IN.pod_daske("UR_Pod", SX, SY, 0.24, seed=8)
    IN.pod_daske("UR_PodHodnik", 2.4, 4.0, 0.24, seed=9)
    IN.stol_blagovaonski("UR_StolSastanak", 1.4, 0.8, kit=KIT, trkac=(U["trkac"], U["teal"]), voce=False)
    IN.stolica_drvena("UR_StolicaDrv", sjedalo=U["teal"], kit=KIT)
    IN.tepih("UR_Tepih", 1.5, 3.0, U["tepih"], U["tepih2"], kit=KIT, rub=0.1)
    KIT.iskljuci(); IN.KIT.iskljuci()

def sc10():
    import scene_ulica as SU, priroda as P, ulica as UL, kolodvor as K, dnevni as DB
    if "PR_Kit" not in bpy.data.collections: P.izgradi_kit()
    if "KO_Kit" not in bpy.data.collections: K.izgradi_kit()
    if "UL_Kit" not in bpy.data.collections: UL.izgradi_kit()
    if "DB_Kit" not in bpy.data.collections: DB.izgradi_kit()
    if "IN_Kit" not in bpy.data.collections: IN.izgradi_kit()
    if "UR_Kit" not in bpy.data.collections: izgradi_kit()
    import uredjaji as UJ
    if "EK_Kit" not in bpy.data.collections: UJ.izgradi_kit()
    UJ.ekran_monitora()
    scn = SU.nova_scena("SC_10_Office")
    k = SU.kol(scn, "SC10_Soba"); kp = SU.kol(scn, "SC10_Namjestaj"); kk = SU.kol(scn, "SC10_Kamere_Svjetlo"); kv = SU.kol(scn, "SC10_Vani")
    I = SU.I
    IN.prigusi_nebo(scn, 0.5)
    SU.sunce(kk, rz=165, rx=50, e=4.0)
    I(k, "UR_Pod", 0, 0); I(k, "UR_ZidStraga", 0, SY / 2); I(k, "UR_ZidLijevo", -SX / 2, 0, 0, math.pi / 2); I(k, "UR_ZidDesno", SX / 2, 0, 0, -math.pi / 2)
    I(k, "UR_PodHodnik", SX / 2 + 1.35, PROLAZ_Y); I(k, "UR_ZidHodnik", SX / 2 + 2.55, PROLAZ_Y, 0, -math.pi / 2)
    for x in PROZORI:
        I(kp, "UR_Zavjese", x, SY / 2); I(kp, "KO_Zardinjera", x, SY / 2 - 0.02, 0.97)
    # radna mjesta
    for (x, y, r, lik_stol) in ((-1.6, 1.9, 0.0, 0), (2.2, 0.6, 0.0, 0), (-2.6, -1.6, -0.25, 1)):
        I(kp, "UR_RadniStol", x, y, 0, r)
        rr = RZ(r).to_3x3()
        def p(dx, dy): v = rr @ Vector((dx, dy, 0)); return x + v.x, y + v.y
        I(kp, "UR_Racunalo", *p(0.0, 0.05), 0.76, r)
        I(kp, "UR_Stolica", *p(-0.2, -0.75), 0, r + math.pi)
        I(kp, "IN_Lisnata", *p(0.6, 0.15), 0.76); I(kp, "UR_SitniceStol", *p(-0.65, 0.0), 0.76, r)
    # lijevo: polica s knjigama, lampa, drvce, slika
    I(kp, "DB_PolicaKnjige", -SX / 2 + 0.2, 1.6, 0, math.pi / 2)
    I(kp, "IN_Visece", -SX / 2 + 0.25, 1.85, 2.0)
    I(kp, "DB_Lampa", -SX / 2 + 0.5, 2.9, 0); I(kp, "IN_DrvceTegla", -SX / 2 + 0.55, -0.4, 0)
    I(kp, "IN_Slika_Dvorac", -SX / 2, -0.3, 1.8, math.pi / 2)
    # desno: komoda s kavom, polica, vješalica; stol za sastanke
    I(kp, "UR_Komoda", 3.4, SY / 2 - 0.26)
    I(kp, "UR_PolicaZid", 3.4, SY / 2, 1.75); I(kp, "IN_Visece", 3.0, SY / 2 - 0.15, 1.77)
    I(kp, "IN_Slika_Mala", 4.4, SY / 2, 1.85)
    I(kp, "UR_Vjesalica", SX / 2 - 0.5, 1.4, 0)
    I(kp, "UR_StolSastanak", 3.0, -2.0, 0, math.pi / 2)
    for (dx, dy, r) in ((-0.62, 0.35, -math.pi / 2), (-0.62, -0.35, -math.pi / 2), (0.62, 0.35, math.pi / 2), (0.62, -0.35, math.pi / 2)):
        I(kp, "UR_StolicaDrv", 3.0 + dx, -2.0 + dy, 0, r)
    I(kp, "IN_VazaTulipani_B", 3.0, -1.95, 0.78)
    I(kp, "EK_Laptop", 3.0, -2.45, 0.78); I(kp, "EK_Telefon", 2.72, -1.6, 0.78, 0.5); I(kp, "EK_Tablet", 3.22, -1.55, 0.78)
    I(kp, "UR_Tepih", 0.0, -0.6)
    for x, y in ((-2.5, 0.5), (2.5, 0.0)): IN.svjetlo_area(kk, "SC10_Svjetlo_%d" % int(x * 10), (x, y, H + 0.6), 60, 2.2)
    IN.vani_ulica(SU, kv, SY / 2 + 12.0, -30, 30, seed=11)
    P.tlo(kv, 300, "#86C255", ime="SC10_TloOkolo", loc=(0, 0, -0.06))
    lk = SU.lik(kk, 109, (3.3, SY / 2 - 0.95, 0.0), 0.3)
    SU.kamera(kk, "CAM_16x9_SC10_Ured", (2.0, -9.5, 5.2), (0.0, 0.4, 0.6), 26, "16x9")
    SU.kamera(kk, "CAM_16x9_SC10_Stol", (-0.2, -3.6, 1.6), (-2.4, -1.2, 0.9), 26, "16x9")
    SU.kamera(kk, "CAM_9x16_SC10_Ured", (0.0, -5.6, 3.6), (0.0, 0.8, 0.5), 20, "9x16")
    SU.kamera(kk, "CAM_9x16_SC10_Kava", (1.6, 0.6, 1.6), (3.4, SY / 2, 1.2), 24, "9x16")
    SU.kamera(kk, "CAM_16x9_SC10_Uredjaji", (3.0, -3.55, 1.3), (3.0, -2.05, 0.82), 32, "16x9")
    SU.kamera(kk, "CAM_9x16_SC10_Monitor", (-2.0, 0.2, 1.3), (-1.6, 2.0, 1.05), 30, "9x16")
    scn.camera = bpy.data.objects["CAM_16x9_SC10_Ured"]
    return {"lik": str(lk)}
