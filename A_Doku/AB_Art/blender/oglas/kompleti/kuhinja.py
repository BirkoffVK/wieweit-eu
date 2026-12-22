# SC_09_Kitchen - kuhinja (presjek, bez stropa). Kit KH_Kit: donji i gornji ormarić, otvorena polica, sudoper,
# štednjak, napa, hladnjak, radna ploča, kuhalo, toster, staklenke, posuda s kuhačama, stol s trkačem, stolica.
# Soba: x od -4 do 4, y od -3 (otvorena strana) do 3, H 2.8; lijevo lučni prolaz u hodnik.
import bpy, math, random, sys
from mathutils import Vector
D = r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/blender/oglas/kompleti/"
if D not in sys.path: sys.path.insert(0, D)
import interijer as IN
from interijer import T, V, RX, RY, RZ, MJ, M, ico
from vozila_lib import Gradnja
KIT = IN.Kit("KH_Kit")
SX, SY, H = 8.0, 6.0, 2.8
PROZOR_X = 1.1
PROLAZ_Y = -0.9

U = dict(
    zelena=M("KH_Ormar", "#5E8B5E", 0.55), zelena_t=M("KH_OrmarTamni", "#527C53", 0.55), krem=M("KH_Rucka", "#F4E6CC", 0.4),
    ploca=M("KH_Ploca", "#D4964F", 0.45), inox=M("KH_Inox", "#BFC4C8", 0.25, metal=0.85), inox_t=M("KH_InoxTamni", "#8D9399", 0.3, metal=0.8),
    hladnjak=M("KH_Hladnjak", "#F3EBD8", 0.35), kuhalo=M("KH_Kuhalo", "#6FA05B", 0.3), toster=M("KH_Toster", "#EDE4D2", 0.35),
    sud=M("KH_Sudoper", "#FAF7F1", 0.2), trkac=M("KH_Trkac", "#F4EAD5", 0.8), trkac2=M("KH_TrkacPruga", "#5E8B5E", 0.8),
    tepih=M("KH_Tepih", "#7FA89B", 0.95), tepih2=M("KH_TepihRub", "#F1E6CF", 0.95), sjedalo=M("KH_Sjedalo", "#5E8B5E", 0.8),
)

def _vrata(g, x, z, w, h, y=-0.3):
    """vrata ormarića s okvirom (shaker) i kvačicom"""
    g.box(V(x, y - 0.01, z), (w - 0.03, 0.02, h - 0.03), U["zelena"])
    for s in (1, -1):
        g.box(V(x + s * (w / 2 - 0.06), y - 0.025, z), (0.07, 0.012, h - 0.05), U["zelena_t"])
        g.box(V(x, y - 0.025, z + s * (h / 2 - 0.06)), (w - 0.05, 0.012, 0.07), U["zelena_t"])

def donji(ime="KH_Donji", w=0.6, ladica=True):
    g = Gradnja(ime, [U["zelena"]])
    g.box(V(0, 0, 0.06), (w - 0.02, 0.5, 0.12), U["zelena_t"])
    g.box(V(0, 0.02, 0.5), (w, 0.56, 0.76), U["zelena"])
    if ladica:
        _vrata(g, 0, 0.78, w, 0.18); _vrata(g, 0, 0.4, w, 0.56)
        g.sphere(V(0, -0.34, 0.78), 0.022, U["krem"], seg=8); g.sphere(V(w / 2 - 0.1, -0.34, 0.6), 0.022, U["krem"], seg=8)
    else:
        _vrata(g, 0, 0.5, w, 0.74); g.sphere(V(w / 2 - 0.1, -0.34, 0.75), 0.022, U["krem"], seg=8)
    return KIT.zavrsi(g, ime, bevel=0.006)

def gornji(ime="KH_Gornji", w=0.6, h=0.72):
    """gornji ormarić: dno na z = 0, leđa na y = 0.17"""
    g = Gradnja(ime, [U["zelena"]])
    g.box(V(0, 0, h / 2), (w, 0.34, h), U["zelena"]); g.box(V(0, -0.005, h + 0.02), (w + 0.03, 0.37, 0.04), U["zelena_t"])
    _vrata(g, 0, h / 2, w, h, y=-0.17); g.sphere(V(w / 2 - 0.1, -0.21, 0.1), 0.022, U["krem"], seg=8)
    return KIT.zavrsi(g, ime, bevel=0.006)

def polica_otvorena(ime="KH_PolicaOtvorena", w=0.8, h=0.72):
    g = Gradnja(ime, [U["ploca"]])
    g.box(V(0, 0.16, h / 2), (w, 0.02, h), U["ploca"])
    for s in (1, -1): g.box(V(s * (w / 2 - 0.015), 0, h / 2), (0.03, 0.34, h), U["ploca"])
    for z in (0.0, h / 2, h - 0.003): g.box(V(0, 0, z + 0.015), (w, 0.34, 0.03), U["ploca"])   # vrh ne u ravnini s gornjim ormarićem
    for i in range(3): g.lathe(V(-0.22 + i * 0.12, 0, 0.03), [(0.0, 0.0), (0.04, 0.0), (0.06, 0.07), (0.055, 0.075), (0.0, 0.02)], T["porculan"], seg=14)
    for k in range(5): g.cyl(V(0.2, 0, 0.04 + k * 0.012), 0.12, 0.01, T["porculan"], seg=18)
    for i in range(3):
        for k in range(2): g.lathe(V(-0.2 + i * 0.16, 0, h / 2 + 0.03 + k * 0.05), [(0.0, 0.0), (0.04, 0.0), (0.065, 0.05), (0.06, 0.055), (0.0, 0.02)], T["porculan"], seg=14)
    return KIT.zavrsi(g, ime, bevel=0.004)

def ploca(ime="KH_Ploca", L=1.0, d=0.64):
    g = Gradnja(ime, [U["ploca"]]); g.box(V(0, 0, 0.9), (L, d, 0.04), U["ploca"])
    return KIT.zavrsi(g, ime, bevel=0.008)

def sudoper(ime="KH_Sudoper", w=0.8):
    g = Gradnja(ime, [U["zelena"]])
    g.box(V(0, 0.02, 0.45), (w, 0.56, 0.78), U["zelena"]); g.box(V(0, 0, 0.06), (w - 0.02, 0.5, 0.12), U["zelena_t"])
    _vrata(g, 0, 0.35, w, 0.48)
    g.box(V(0, -0.08, 0.78), (w - 0.04, 0.5, 0.26), U["sud"]); g.box(V(0, -0.08, 0.882), (w - 0.16, 0.38, 0.06), T["siva"])   # 2 mm iznad (z-fight)
    g.cyl(V(0, 0.2, 1.0), 0.02, 0.2, U["inox"], seg=10)
    g.rod(V(0, 0.2, 1.1), V(0, 0.12, 1.2), 0.016, U["inox"], seg=8); g.rod(V(0, 0.12, 1.2), V(0, 0.0, 1.12), 0.016, U["inox"], seg=8)
    for s in (1, -1): g.cyl(V(s * 0.09, 0.2, 0.95), 0.022, 0.05, U["inox"], seg=8)
    return KIT.zavrsi(g, ime, bevel=0.006)

def stednjak(ime="KH_Stednjak", w=0.6):
    g = Gradnja(ime, [U["inox"]])
    g.box(V(0, 0.018, 0.46), (w, 0.596, 0.88), U["inox"]); g.box(V(0, 0.0, 0.905), (w + 0.006, 0.62, 0.02), T["crna"])   # ploča šira (z-fight)
    for sx in (1, -1):
        for sy in (1, -1): g.cyl(V(sx * 0.14, sy * 0.13, 0.92), 0.07 if sy > 0 else 0.06, 0.012, T["crna"], seg=16)
    g.box(V(0, -0.29, 0.42), (w - 0.08, 0.02, 0.5), U["inox_t"]); g.box(V(0, -0.30, 0.42), (w - 0.2, 0.01, 0.3), T["crna"])
    g.rod(V(-0.2, -0.33, 0.72), V(0.2, -0.33, 0.72), 0.012, U["inox"], seg=6)
    for i in range(4): g.cyl(V(-0.21 + i * 0.14, -0.31, 0.82), 0.025, 0.03, U["inox_t"], axis="y", seg=10)
    return KIT.zavrsi(g, ime, bevel=0.006)

def napa(ime="KH_Napa"):
    """kuhinjska napa: dno na z = 0, leđa na y = 0.25"""
    g = Gradnja(ime, [U["inox"]])
    g.lathe(V(0, 0, 0), [(0.0, 0.0), (0.38, 0.0), (0.38, 0.06), (0.16, 0.36), (0.0, 0.36)], U["inox"], seg=4, rot=RZ(math.pi / 4), smooth=False)
    g.box(V(0, 0.07, 0.75), (0.3, 0.24, 0.8), U["inox"])
    return KIT.zavrsi(g, ime, bevel=0.004)

def hladnjak(ime="KH_Hladnjak"):
    g = Gradnja(ime, [U["hladnjak"]])
    g.box(V(0, 0, 0.92), (0.74, 0.7, 1.84), U["hladnjak"])
    g.box(V(0, -0.355, 1.2), (0.72, 0.01, 0.012), U["inox_t"])
    for (z0, z1) in ((0.1, 1.18), (1.22, 1.8)):
        g.box(V(0.28, -0.39, (z0 + z1) / 2), (0.035, 0.05, (z1 - z0) * 0.55), U["inox"])
    return KIT.zavrsi(g, ime, bevel=0.06, segs=4)

def sitnice(ime="KH_Sitnice"):
    """kuhalo (x = 0), toster (x = -0.7), tri staklenke (x = 0.45..); stoje na z = 0"""
    g = Gradnja(ime, [U["kuhalo"]])
    g.lathe(V(0, 0, 0), [(0.0, 0.0), (0.1, 0.0), (0.11, 0.08), (0.08, 0.2), (0.05, 0.22), (0.0, 0.22)], U["kuhalo"], seg=18)
    g.cyl(V(0, 0, 0.235), 0.02, 0.03, T["crna"], seg=8)
    g.rod(V(-0.06, 0, 0.22), V(-0.1, 0, 0.27), 0.012, T["crna"], seg=6); g.rod(V(-0.1, 0, 0.27), V(-0.14, 0, 0.1), 0.012, T["crna"], seg=6)
    g.rod(V(0.08, 0, 0.12), V(0.17, 0, 0.18), 0.015, U["kuhalo"], seg=6)
    g.box(V(-0.7, 0, 0.09), (0.28, 0.17, 0.18), U["toster"]); g.box(V(-0.7, 0, 0.181), (0.2, 0.08, 0.004), T["crna"])
    for s in (1, -1): g.box(V(-0.7 + s * 0.05, 0, 0.183), (0.09, 0.025, 0.004), T["crna"])
    g.box(V(-0.56, 0, 0.12), (0.01, 0.02, 0.03), T["crna"])
    for i, h in enumerate((0.2, 0.17, 0.14)):
        x = 0.42 + i * 0.16
        g.cyl(V(x, 0, h / 2), 0.065, h, U["krem"], seg=14); g.cyl(V(x, 0, h + 0.012), 0.068, 0.025, T["drvo"], seg=14)
    return KIT.zavrsi(g, ime, bevel=0.004)

def kuhace(ime="KH_Kuhace"):
    g = Gradnja(ime, [U["krem"]])
    g.lathe(V(0, 0, 0), [(0.0, 0.0), (0.07, 0.0), (0.07, 0.16), (0.0, 0.16)], U["krem"], seg=14, smooth=False)
    for k, a in enumerate((-0.25, 0.0, 0.3)):
        top = V(math.sin(a) * 0.12, 0.02 * k - 0.02, 0.38)
        g.rod(V(0, 0, 0.1), top, 0.012, T["drvo"], seg=6)
        g.sphere(top + V(0, 0, 0.04), 0.035, T["drvo"], seg=6, scale=(1, 0.4, 1.6))
    return KIT.zavrsi(g, ime, bevel=0.0)

def hodnik(ime="KH_Hodnik", L=4.6, Dd=2.6):
    """hodnik iza lučnog prolaza: lokalno x od 0 (vanjska strana lijevog zida) do -Dd; y od -L/2 do L/2"""
    g = Gradnja(ime, [T["daska1"]])
    g.box(V(-Dd / 2, 0, -0.03), (Dd, L, 0.06), T["daska2"])
    for i in range(int(Dd / 0.22)): g.box(V(-0.11 - i * 0.22, 0, -0.004), (0.21, L - 0.004, 0.01), [T["daska1"], T["daska2"], T["daska3"]][i % 3])   # 1 mm iznad podloge (z-fight)
    for s in (1, -1): g.box(V(-Dd / 2, s * (L / 2 + 0.06), H / 2), (Dd, 0.12, H), T["zid"])
    return KIT.zavrsi(g, ime, bevel=0.0)

def izgradi_kit():
    donji(); donji("KH_Donji_Vrata", ladica=False); gornji(); polica_otvorena(); ploca("KH_PlocaStraga", 5.9); ploca("KH_PlocaDesno", 1.9)
    sudoper(); stednjak(); napa(); hladnjak(); sitnice(); kuhace(); hodnik()
    IN.zid("KH_ZidStraga", SX, H, [dict(u=PROZOR_X, w=1.3, z0=1.05, z1=2.25, tip="prozor", nx=2, nz=1, okvir=T["bijela"])])
    IN.zid("KH_ZidLijevo", SY, H, [dict(u=PROLAZ_Y, w=1.25, z0=0.0, z1=2.35, luk=True, tip="prolaz", okvir=T["zelena"])])
    IN.zid("KH_ZidDesno", SY, H, [])
    IN.zid("KH_ZidHodnik", 4.6, H, [dict(u=-0.3, w=0.95, z0=0.0, z1=2.15, tip="vrata", okvir=U["zelena"])])
    IN.pod_daske("KH_Pod", SX, SY, 0.2, seed=5)
    IN.stol_blagovaonski("KH_Stol", trkac=(U["trkac"], U["trkac2"]), kit=KIT)
    IN.stolica_drvena("KH_Stolica", sjedalo=U["sjedalo"], kit=KIT)
    IN.tepih("KH_Tepih", 2.8, 2.2, U["tepih"], U["tepih2"], kit=KIT, rub=0.14)
    IN.tepih("KH_TepihHodnik", 0.9, 1.8, U["tepih"], U["tepih2"], kit=KIT, rub=0.1)
    KIT.iskljuci(); IN.KIT.iskljuci()

def stol4(k, I, x, y, stol="KH_Stol", stolica="KH_Stolica", L=1.5):
    I(k, stol, x, y)
    for sx in (-0.38, 0.38):
        I(k, stolica, x + sx, y - 0.62, 0, math.pi); I(k, stolica, x + sx, y + 0.62, 0, 0.0)

def sc09():
    import scene_ulica as SU, priroda as P, ulica as UL, kolodvor as K
    if "PR_Kit" not in bpy.data.collections: P.izgradi_kit()
    if "KO_Kit" not in bpy.data.collections: K.izgradi_kit()
    if "UL_Kit" not in bpy.data.collections: UL.izgradi_kit()
    if "IN_Kit" not in bpy.data.collections: IN.izgradi_kit()
    if "KH_Kit" not in bpy.data.collections: izgradi_kit()
    scn = SU.nova_scena("SC_09_Kitchen")
    k = SU.kol(scn, "SC09_Soba"); kp = SU.kol(scn, "SC09_Kuhinja"); kk = SU.kol(scn, "SC09_Kamere_Svjetlo"); kv = SU.kol(scn, "SC09_Vani")
    I = SU.I
    IN.prigusi_nebo(scn, 0.5)
    SU.sunce(kk, rz=160, rx=50, e=4.0)
    I(k, "KH_Pod", 0, 0); I(k, "KH_ZidStraga", 0, SY / 2); I(k, "KH_ZidLijevo", -SX / 2, 0, 0, math.pi / 2); I(k, "KH_ZidDesno", SX / 2, 0, 0, -math.pi / 2)
    I(k, "KH_Hodnik", -SX / 2 - 0.15, PROLAZ_Y); I(k, "KH_ZidHodnik", -SX / 2 - 2.75, PROLAZ_Y, 0, math.pi / 2)
    I(kp, "KH_TepihHodnik", -SX / 2 - 1.3, PROLAZ_Y + 0.7, 0, math.pi / 2); I(kp, "IN_DrvceTegla_Malo", -SX / 2 - 2.3, PROLAZ_Y + 1.7, 0)
    # niz uz stražnji zid (y = 3), lice prema -y
    YB = SY / 2 - 0.32
    I(kp, "KH_Hladnjak", -2.35, SY / 2 - 0.38)
    for x in (-1.6, -1.0, -0.4, 0.2): I(kp, "KH_Donji" if x != -1.0 else "KH_Donji_Vrata", x, YB)
    I(kp, "KH_Sudoper", PROZOR_X, YB)
    for x in (1.8, 2.4): I(kp, "KH_Donji", x, YB)
    I(kp, "KH_Stednjak", 3.0, YB); I(kp, "KH_Donji_Vrata", 3.6, YB)
    I(kp, "KH_PlocaStraga", 0.95, YB)
    # niz uz desni zid (x = 4), lice prema -x
    XD = SX / 2 - 0.32
    for y in (2.08, 1.48, 0.88): I(kp, "KH_Donji", XD, y, 0, -math.pi / 2)
    I(kp, "KH_PlocaDesno", XD, 1.6, 0, -math.pi / 2)
    # gornji ormarići i napa
    for x in (-1.6, -1.0): I(kp, "KH_Gornji", x, SY / 2 - 0.17, 1.5)
    I(kp, "KH_PolicaOtvorena", -0.3, SY / 2 - 0.17, 1.5)
    I(kp, "KH_Gornji", 2.05, SY / 2 - 0.17, 1.5); I(kp, "KH_Napa", 3.0, SY / 2 - 0.25, 1.62); I(kp, "KH_Gornji", 3.65, SY / 2 - 0.17, 1.5)
    I(kp, "KH_Gornji", XD + 0.15, 1.2, 1.5, -math.pi / 2)
    I(kp, "IN_Visece", -1.6, SY / 2 - 0.2, 2.24)
    # sitnice
    I(kp, "KH_Sitnice", -0.55, YB - 0.05, 0.92); I(kp, "KH_Kuhace", XD, 2.4, 0.92); I(kp, "IN_Lisnata", XD - 0.05, 0.75, 0.92)
    I(kp, "KO_Zardinjera", PROZOR_X, SY / 2 - 0.02, 1.07)
    I(kp, "IN_Slika", -SX / 2, 1.6, 1.75, math.pi / 2)
    I(kp, "IN_DrvceTegla", -SX / 2 + 0.5, 0.6, 0)
    # stol i tepih
    I(kp, "KH_Tepih", 0.2, -0.7); stol4(kp, I, 0.2, -0.7)
    for x, y in ((-0.5, 0.5), (1.2, -1.8)): IN.svjetlo_area(kk, "SC09_Svjetlo_%d" % int(x * 10), (x, y, H + 0.6), 60, 2.0)
    IN.svjetlo_area(kk, "SC09_Hodnik", (-SX / 2 - 1.3, PROLAZ_Y, H + 0.5), 20, 1.5)
    # pogled kroz prozor
    IN.vani_ulica(SU, kv, SY / 2 + 12.0, -30, 30, seed=9)
    P.tlo(kv, 300, "#86C255", ime="SC09_TloOkolo", loc=(0, 0, -0.06))
    lk = SU.lik(kk, 108, (PROZOR_X + 0.4, 1.9, 0.0), 0.0)
    SU.kamera(kk, "CAM_16x9_SC09_Kuhinja", (5.6, -7.8, 5.6), (0.0, 0.8, 0.6), 26, "16x9")
    SU.kamera(kk, "CAM_16x9_SC09_Stol", (2.8, -3.6, 1.7), (0.2, -0.3, 0.9), 26, "16x9")
    SU.kamera(kk, "CAM_9x16_SC09_Kuhinja", (1.2, -6.2, 3.4), (0.6, 1.2, 0.9), 22, "9x16")
    SU.kamera(kk, "CAM_9x16_SC09_Sudoper", (0.9, -0.4, 1.65), (1.5, SY / 2, 1.15), 24, "9x16")
    scn.camera = bpy.data.objects["CAM_16x9_SC09_Kuhinja"]
    return {"lik": str(lk)}
