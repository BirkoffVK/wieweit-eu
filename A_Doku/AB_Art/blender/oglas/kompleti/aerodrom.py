# SC_08_Airport - čekaonica zračne luke s pogledom na avion. Kit AE_Kit: niz od 3 sjedala, info zaslon, šalter,
# kolica za prtljagu, stupići s trakom, stup dvorane, rukav (most do aviona), čunj, kofer na kotačićima.
# Dvorana: x od -8 do 8, y od -5 (otvorena strana, kamera) do 5, H 4.2; stražnji zid je staklena stijena prema stajanci.
import bpy, math, random, sys
from mathutils import Vector
D = r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/blender/oglas/kompleti/"
if D not in sys.path: sys.path.insert(0, D)
import interijer as IN
from interijer import T, V, RX, RY, RZ, MJ, M, ico
from vozila_lib import Gradnja
KIT = IN.Kit("AE_Kit")
SX, SY, H = 16.0, 10.0, 4.2

U = dict(
    plava=M("AE_SjedaloPlavo", "#2F62B3", 0.6), teal=M("AE_SjedaloTeal", "#2E9C93", 0.6), okvir=M("AE_OkvirSjedala", "#C9CED3", 0.35, metal=0.6),
    zaslon=M("AE_Zaslon", "#2F6FD0", 0.3, emit=1.2), red=M("AE_RedZaslona", "#7FB2F2", 0.3, emit=1.5), plavi=M("AE_PlaviPult", "#4E86C7", 0.5),
    krem=M("AE_Krem", "#F3E6D2", 0.6), traka=M("AE_Traka", "#2D58B0", 0.6), asfalt=M("AE_Asfalt", "#A5A9AE", 0.9),
    crta=M("AE_Crta", "#F2D04A", 0.7), cunj=M("AE_Cunj", "#F07A2A", 0.6), bijela=M("AE_Bijela", "#F7F7F4", 0.4),
    staza=M("AE_PlavaStaza", "#5578C2", 0.8), rukav=M("AE_Rukav", "#DADDE0", 0.5), koferp=M("AE_KoferPlavi", "#2F5BA8", 0.5),
)

def sjedala3(ime="AE_Sjedala3", m=None):
    """tri sjedala na zajedničkoj gredi; lice prema -y"""
    m = m or U["plava"]; g = Gradnja(ime, [m])
    for s in (1, -1):
        g.box(V(s * 0.85, 0.0, 0.2), (0.06, 0.5, 0.04), U["okvir"])
        g.box(V(s * 0.85, 0.0, 0.11), (0.06, 0.06, 0.22), U["okvir"])
        for sy in (1, -1): g.box(V(s * 0.85, sy * 0.22, 0.02), (0.08, 0.08, 0.04), U["okvir"])
    g.box(V(0, 0.0, 0.3), (1.85, 0.08, 0.06), U["okvir"])
    for i in range(3):
        x = (i - 1) * 0.6
        g.box(V(x, -0.03, 0.42), (0.54, 0.5, 0.1), m)
        g.box(V(x, 0.24, 0.72), (0.54, 0.09, 0.52), m, rot=RX(math.radians(-8)))
    for i in range(4):
        x = -0.9 + i * 0.6
        g.box(V(x, 0.0, 0.62), (0.05, 0.42, 0.04), U["okvir"]); g.box(V(x, -0.18, 0.5), (0.04, 0.04, 0.22), U["okvir"])
    return KIT.zavrsi(g, ime, bevel=0.025, segs=2)

def zaslon(ime="AE_Zaslon"):
    """zidni info zaslon; zid na y = 0, lice prema -y; središte z = 0"""
    g = Gradnja(ime, [T["crna"]])
    g.box(V(0, -0.06, 0), (1.6, 0.1, 0.95), T["crna"]); g.box(V(0, -0.112, 0), (1.5, 0.01, 0.85), U["zaslon"])
    for k in range(5): g.box(V(0.05, -0.118, 0.3 - k * 0.15), (1.3, 0.005, 0.09), U["red"])
    return KIT.zavrsi(g, ime, bevel=0.01)

def salter(ime="AE_Salter"):
    """šalter za prijavu: pult 2.2 m, lice prema -y, monitor i tipkovnica straga"""
    g = Gradnja(ime, [U["plavi"]])
    g.box(V(0, 0, 0.5), (2.2, 0.7, 1.0), U["plavi"]); g.box(V(0, -0.05, 1.05), (2.3, 0.85, 0.08), U["krem"])
    g.box(V(0, -0.36, 0.55), (2.2, 0.02, 0.8), U["krem"]); g.box(V(0, -0.37, 0.62), (2.1, 0.02, 0.5), U["plavi"])
    g.box(V(0.4, 0.15, 1.12), (0.25, 0.18, 0.02), T["crna"]); g.box(V(0.4, 0.17, 1.2), (0.04, 0.04, 0.16), T["crna"])
    g.box(V(0.4, 0.15, 1.42), (0.55, 0.04, 0.36), T["crna"], rot=RX(math.radians(10))); g.box(V(0.4, 0.125, 1.42), (0.5, 0.01, 0.31), U["zaslon"], rot=RX(math.radians(10)))
    g.box(V(-0.5, 0.3, 0.6), (0.6, 0.4, 0.04), T["siva"])                                   # vaga za prtljagu (straga)
    return KIT.zavrsi(g, ime, bevel=0.01)

def kolica_prtljaga(ime="AE_KolicaNiz", n=3):
    """niz složenih kolica za prtljagu, uzduž x"""
    g = Gradnja(ime, [U["okvir"]])
    for i in range(n):
        x0 = i * 0.32
        for s in (1, -1):
            g.rod(V(x0 - 0.3, s * 0.25, 0.12), V(x0 + 0.35, s * 0.25, 0.12), 0.015, U["okvir"], seg=6)
            g.rod(V(x0 + 0.35, s * 0.25, 0.12), V(x0 + 0.42, s * 0.25, 0.95), 0.015, U["okvir"], seg=6)
            g.rod(V(x0 - 0.3, s * 0.25, 0.12), V(x0 - 0.3, s * 0.25, 0.4), 0.015, U["okvir"], seg=6)
            g.cyl(V(x0 - 0.25, s * 0.25, 0.06), 0.06, 0.04, T["crna"], axis="y", seg=10); g.cyl(V(x0 + 0.33, s * 0.25, 0.06), 0.06, 0.04, T["crna"], axis="y", seg=10)
        g.box(V(x0, 0, 0.14), (0.62, 0.52, 0.02), U["okvir"])
        g.rod(V(x0 + 0.42, -0.25, 0.95), V(x0 + 0.42, 0.25, 0.95), 0.02, U["plava"], seg=8)
    return KIT.zavrsi(g, ime, bevel=0.0)

def stupici(ime="AE_Stupici", L=4.0, n=4):
    """stupići s plavom trakom, uzduž x od 0 do L"""
    g = Gradnja(ime, [T["crna"]])
    for i in range(n):
        x = i * L / (n - 1)
        g.cyl(V(x, 0, 0.015), 0.16, 0.03, T["crna"], seg=16); g.cyl(V(x, 0, 0.48), 0.03, 0.95, T["crna"], seg=10); g.cyl(V(x, 0, 0.97), 0.045, 0.05, T["crna"], seg=10)
        if i < n - 1: g.box(V(x + L / (n - 1) / 2, 0, 0.9), (L / (n - 1) - 0.06, 0.01, 0.05), U["traka"])
    return KIT.zavrsi(g, ime, bevel=0.0)

def stup_dvorane(ime="AE_Stup", h=H):
    g = Gradnja(ime, [U["krem"]])
    g.box(V(0, 0, (h - 0.005) / 2), (0.59, 0.59, h - 0.001), U["krem"]); g.box(V(0, 0, 0.058), (0.66, 0.66, 0.124), T["smeda"])   # 19. 12.: ne u ravnini sa zidom/letvom
    return KIT.zavrsi(g, ime, bevel=0.01)

def rukav(ime="AE_Rukav", L=9.0):
    """zračni most: hodnik uzduž x od 0 do L (čelo do L + 0,1), na nosaču s kotačima; pod na z = 2,7 (19. 12.: = prag
    prednjih vrata aviona u SC_08, 1,85 m)"""
    g = Gradnja(ime, [U["rukav"]]); z = 2.7
    g.box(V(L / 2, 0, z + 1.2), (L, 2.4, 2.4), U["rukav"])
    for i in range(int(L / 1.2)):
        x = 0.6 + i * 1.2
        for s in (1, -1): g.box(V(x, s * 1.205, z + 1.5), (0.8, 0.01, 1.0), T["staklo"])
    g.box(V(L - 0.2, 0, z + 1.2), (0.6, 2.8, 2.8), T["siva"])
    g.box(V(L * 0.65, 0, z / 2), (0.35, 0.35, z), T["siva"]); g.box(V(L * 0.65, 0, 0.4), (1.6, 0.5, 0.3), T["siva"])
    for s in (1, -1): g.cyl(V(L * 0.65 + s * 0.6, 0, 0.25), 0.25, 0.35, T["crna"], axis="y", seg=14)
    return KIT.zavrsi(g, ime, bevel=0.02)

def cunj(ime="AE_Cunj"):
    g = Gradnja(ime, [U["cunj"]])
    g.box(V(0, 0, 0.015), (0.36, 0.36, 0.03), U["cunj"]); g.cyl(V(0, 0, 0.3), 0.14, 0.55, U["cunj"], seg=12, r2=0.025)
    g.cyl(V(0, 0, 0.32), 0.1, 0.08, U["bijela"], seg=12, r2=0.085)
    return KIT.zavrsi(g, ime, bevel=0.0)

def kofer_kotaci(ime="AE_KoferKotaci"):
    g = Gradnja(ime, [U["koferp"]])
    g.box(V(0, 0, 0.36), (0.4, 0.24, 0.6), U["koferp"])
    for s in (1, -1):
        g.rod(V(s * 0.12, 0.08, 0.66), V(s * 0.12, 0.08, 0.98), 0.012, U["okvir"], seg=6); g.cyl(V(s * 0.15, 0.08, 0.04), 0.035, 0.03, T["crna"], axis="x", seg=10)
    g.box(V(0, 0.08, 0.98), (0.28, 0.03, 0.03), T["crna"])
    return KIT.zavrsi(g, ime, bevel=0.02)

def izgradi_kit():
    sjedala3(); sjedala3("AE_Sjedala3_Teal", U["teal"]); zaslon(); salter(); kolica_prtljaga(); stupici(); stup_dvorane(); rukav(); cunj(); kofer_kotaci()
    IN.zid("AE_ZidStraga", SX, H, [dict(u=-1.3, w=12.2, z0=0.0, z1=H - 0.45, tip="prozor", nx=6, nz=1, okvir=T["staklo_okvir"], staklo=IN.staklo_cisto()),
                                   dict(u=6.2, w=1.8, z0=0.0, z1=2.6, tip="vrata", okvir=T["staklo_okvir"])], letva=T["smeda"])
    IN.zid("AE_ZidLijevo", SY, H, [], letva=T["smeda"]); IN.zid("AE_ZidDesno", SY, H, [], letva=T["smeda"])
    IN.pod_plocice("AE_Pod", SX, SY, 0.8)
    IN.strop("AE_Strop", SX, SY, H, [(x, y) for x in (-5.0, 0.0, 5.0) for y in (-3.0, 0.0, 3.0)], panel=(1.1, 0.5))
    g = Gradnja("AE_PlavaStaza", [U["staza"]]); g.box(V(0, 0, 0.004), (1.5, SY, 0.008), U["staza"]); KIT.zavrsi(g, "AE_PlavaStaza", bevel=0.0)
    KIT.iskljuci(); IN.KIT.iskljuci()

def sc08():
    import scene_ulica as SU, priroda as P, ulica as UL, kolodvor as K
    if "PR_Kit" not in bpy.data.collections: P.izgradi_kit()
    if "KO_Kit" not in bpy.data.collections: K.izgradi_kit()
    if "UL_Kit" not in bpy.data.collections: UL.izgradi_kit()
    if "IN_Kit" not in bpy.data.collections: IN.izgradi_kit()
    if "AE_Kit" not in bpy.data.collections: izgradi_kit()
    scn = SU.nova_scena("SC_08_Airport")
    k = SU.kol(scn, "SC08_Dvorana"); kp = SU.kol(scn, "SC08_Oprema"); kk = SU.kol(scn, "SC08_Kamere_Svjetlo"); kv = SU.kol(scn, "SC08_Stajanka")
    I = SU.I
    IN.prigusi_nebo(scn, 0.5)
    SU.sunce(kk, rz=160, rx=55, e=4.5)
    I(k, "AE_Pod", 0, 0); I(k, "AE_Strop", 0, 0)
    I(k, "AE_ZidStraga", 0, SY / 2); I(k, "AE_ZidLijevo", -SX / 2, 0, 0, math.pi / 2); I(k, "AE_ZidDesno", SX / 2, 0, 0, -math.pi / 2)
    for x in (-SX / 2 + 0.3, SX / 2 - 0.3): I(k, "AE_Stup", x, SY / 2 - 0.3)
    I(k, "AE_Stup", 4.8, SY / 2 - 0.3)
    I(k, "AE_PlavaStaza", 6.2, 0.0, 0.0)
    # sjedala: dvije skupine, redovi licem prema kameri; između redova biljke
    for xc, m in ((-2.6, None), (3.0, None)):
        for j, (y, ime) in enumerate(((-2.4, "AE_Sjedala3"), (-0.2, "AE_Sjedala3_Teal"), (1.3, "AE_Sjedala3"))):
            I(kp, ime, xc, y, 0, 0.0)
        I(kp, "IN_GrmKocka", xc - 1.35, -2.4, 0); I(kp, "IN_GrmKocka", xc + 1.35, -2.4, 0)
    I(kp, "AE_Zaslon", -SX / 2, 0.6, 2.4, math.pi / 2)
    I(kp, "AE_Salter", -SX / 2 + 0.9, -1.8, 0, math.pi / 2)
    I(kp, "IN_Lisnata_2", -SX / 2 + 0.95, -3.2, 1.09)
    I(kp, "IN_DrvceTegla_Malo", -SX / 2 + 0.6, -4.3, 0)
    I(kp, "AE_KolicaNiz", -5.6, 1.9, 0, 0.3)
    I(kp, "IN_DrvceTegla", -5.6, SY / 2 - 0.7, 0); I(kp, "IN_DrvceTegla", SX / 2 - 0.7, SY / 2 - 1.2, 0)
    I(kp, "AE_Stupici", 5.2, -1.0, 0, math.pi / 2); I(kp, "AE_Stupici", 7.2, -1.0, 0, math.pi / 2)
    I(kp, "AE_KoferKotaci", 5.5, -2.8, 0, 0.3)
    for x in (-5.0, 0.0, 5.0):
        for y in (-3.0, 0.0, 3.0): IN.svjetlo_area(kk, "SC08_Strop_%d_%d" % (x, y), (x, y, H - 0.08), 45, 1.0)
    # stajanka: asfalt, crte, avion, rukav, kolica, čunjevi, trava i kuće u daljini
    Y0 = SY / 2 + 0.2
    g = Gradnja("SC08_Asfalt", [U["asfalt"]]); g.box(V(0, 40, -0.02), (160, 80, 0.04), U["asfalt"])
    g.box(V(0, 22, 0.002), (60, 0.25, 0.004), U["crta"]); g.box(V(4, 14, 0.002), (0.25, 18, 0.004), U["crta"])
    o = g.obj(None, kv, bevel=0.0); o.name = "SC08_Asfalt"; o.location = (0, Y0 * MJ, 0); o.scale = (MJ, MJ, MJ)
    P.tlo(kv, 400, "#86C255", ime="SC08_Trava", loc=(0, (Y0 + 80) * MJ + 200, -0.03))
    av = SU.dodaj_vozilo(kv, "avion.blend", "Avion", "Avion", (-4.0, Y0 + 23.0, 0), 0.0, 5.5)
    bpy.context.view_layer.update()                                                     # 19. 12.: ishodište je u trupu - kotači na asfalt
    av.location.z += 0.003 - min((o.matrix_world @ Vector(c)).z for o in av.children_recursive if o.name.startswith("AV_Podvozje") for c in o.bound_box)
    tr = bpy.data.objects["AV_Trup"]; vr = tr.matrix_world @ Vector((1.12, 0, 0.02))         # prednja vrata (avion.py)
    y_bok = min((tr.matrix_world @ Vector(c)).y for c in tr.bound_box)                      # bok trupa prema terminalu
    I(kv, "AE_Rukav", vr.x / MJ, (y_bok - 0.04) / MJ - 9.1, 0, math.pi / 2)                 # čelo 4 cm od trupa, okomito
    I(kv, "KO_Kolica", -6.5, Y0 + 9.0, 0, 0.2); I(kv, "KO_Kolica", -4.2, Y0 + 9.5, 0, 0.2); I(kv, "KO_Koferi", -6.5, Y0 + 9.0, 0.5, 0.2)
    for x in (-2.0, -0.5, 1.0, 2.5): I(kv, "AE_Cunj", x, Y0 + 7.0 + (x % 2), 0)
    rnd = random.Random(5); x = -60.0
    while x < 60:
        I(kv, rnd.choice(["UL_Kuca_Krem", "UL_Kuca_Roza", "UL_Kuca_Zuta"]), x, Y0 + 95, 0, 0.0); x += 9.5 + rnd.choice((0, 0, 6, 15))
    P.rasprsi(["PR_Drvo_Okruglo_1", "PR_Drvo_Okruglo_2", "PR_Drvo_Cunj_1"], kv, (-80 * MJ, 80 * MJ, (Y0 + 84) * MJ, (Y0 + 120) * MJ), 50, 14, (0.9, 1.3), razmak=3.5)
    P.brijeg("SC08_Brijeg", kv, 260, 40, 14, "#A9D282", 91, loc=(0, (Y0 + 130) * MJ, -0.1))
    for i, (x, z) in enumerate(((-40, 30), (0, 34), (40, 29))): P.instanca("PR_Oblak_%d" % (i + 1), kv, (x, (Y0 + 140) * MJ, z), 0.0, 2.0)
    lk = SU.lik(kk, 107, (5.6, -2.4, 0.0), 0.0)
    SU.kamera(kk, "CAM_16x9_SC08_Cekaonica", (0.3, -SY / 2 - 1.0, 2.4), (0.0, 3.0, 1.4), 16, "16x9")
    SU.kamera(kk, "CAM_16x9_SC08_Avion", (-1.5, 1.5, 1.6), (-1.0, SY / 2 + 23, 2.5), 22, "16x9")
    SU.kamera(kk, "CAM_9x16_SC08_Cekaonica", (0.3, -SY / 2 + 0.2, 1.9), (0.3, 3.0, 1.25), 18, "9x16")
    SU.kamera(kk, "CAM_9x16_SC08_Salter", (-3.6, -3.6, 1.6), (-SX / 2 + 0.9, -1.2, 1.3), 22, "9x16")
    scn.camera = bpy.data.objects["CAM_16x9_SC08_Cekaonica"]
    return {"lik": str(lk), "avion": av.name}
