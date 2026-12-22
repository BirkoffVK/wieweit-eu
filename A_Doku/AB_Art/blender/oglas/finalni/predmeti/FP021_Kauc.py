# FP021 Kauč u dnevnom boravku (DB_Kit DB_Kauc, EP28). JEDINA skripta koja gradi FP021_Kauc.blend.
# v1 (21. 12. 2026.): iz dnevni.kauc(), dorađeno: drveno postolje s kosim tokarenim nogama i mjedenim kapicama,
# mekani zaobljeni jastuci sjedala s rubom (paspul), naslon s gumbima, zaobljeni naslonjači, dva ukrasna jastuka
# u kutovima, složena deka sa resama na desnom naslonjaču. Mjere iste kao kit (kontakti DB_Kauc): sjedalo gore na 0,50,
# crta naslona y 0,22, prednji rub y -0,38, unutarnji rub naslonjača x ±0,90, vrh naslonjača 0,66. Lice prema -y,
# ishodište na podu u sredini. Mjere u metrima kita (objekt u kitu ima mjerilo MJ).
import bpy, bmesh, math, os, sys
from mathutils import Vector, Matrix
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import finalni_lib as L
from finalni_lib import Gradnja
L.pocni()
V = lambda x, y, z: Vector((x, y, z))
RX = lambda a: Matrix.Rotation(a, 4, "X")
RY = lambda a: Matrix.Rotation(a, 4, "Y")
RZ = lambda a: Matrix.Rotation(a, 4, "Z")
def zaobljeno(g, c, size, m, r, seg=5, rot=None):
    """kvadar sa zaobljenim bridovima (zaobljenje u mreži)"""
    pe, pf = set(g.bm.edges), set(g.bm.faces)
    if rot is None: g.box(c, size, m)
    else: g.box(c, size, m, rot=rot)
    bmesh.ops.bevel(g.bm, geom=[e for e in g.bm.edges if e not in pe], offset=r, segments=seg, profile=0.5, affect="EDGES", clamp_overlap=True)
    i = g._mi(m)
    for f in g.bm.faces:
        if f not in pf: f.material_index = i; f.smooth = True

def tkanina(ime, hexcol, rough=0.85, sheen=0.5):
    return L.tkanina(L.postavi(L.mat(ime, hexcol, rough), Sheen_Weight=sheen, Sheen_Roughness=0.45), 0.05, 700.0)

MK = tkanina("FP021_Tkanina", "#5B7FA8")                 # plavi baršun (boja kita)
MT = tkanina("FP021_TkaninaTamna", "#46668C")            # postolje sjedala, naslon, paspul
MD = L.drvo(L.postavi(L.mat("FP021_Drvo", "#6E4529", 0.5), Coat_Weight=0.15), os="Z")
MDX = L.drvo(L.postavi(L.mat("FP021_DrvoOkvir", "#6E4529", 0.5), Coat_Weight=0.15), os="X")
MM = L.mat("FP021_Mesing", "#C9A24A", 0.3, metal=0.9)
MGU = L.mat("FP021_Gumb", "#3A587C", 0.6)
MJ1 = tkanina("FP021_Jastuk1", "#F2C14E", 0.8, 0.3)      # senf
MJ2 = tkanina("FP021_Jastuk2", "#E07A5F", 0.8, 0.3)      # terakota
MDK = tkanina("FP021_Deka", "#F4EBDD", 0.9, 0.2)         # deka krem
MDP = tkanina("FP021_DekaPruga", "#C8553D", 0.9, 0.2)    # pruge deke

g = Gradnja("FP021_Kauc", [MK])
LL = 2.2
# drveni okvir postolja (vidi se ispod tapeciranog dijela) i kose tokarene noge s mjedenim kapicama
zaobljeno(g, V(0, 0.04, 0.155), (2.12, 0.8, 0.05), MDX, 0.012, seg=3)
for sx in (1, -1):
    for yy in (-0.3, 0.38):
        top = V(sx * 0.98, yy, 0.135); bot = V(sx * 1.03, yy + (-0.04 if yy < 0 else 0.04), 0.0)
        d = top - bot; rot = d.to_track_quat("Z", "Y").to_matrix().to_4x4()
        g.lathe(bot, [(0.0, 0.0), (0.018, 0.0), (0.018, 0.03), (0.02, 0.032), (0.027, d.length), (0.0, d.length)], MD, seg=20, rot=rot)
        g.lathe(bot, [(0.0, -0.001), (0.0195, -0.001), (0.0195, 0.03), (0.0, 0.03)], MM, seg=20, rot=rot)
# tapecirano postolje sjedala
zaobljeno(g, V(0, 0.03, 0.27), (1.84, 0.84, 0.2), MT, 0.035, seg=4)
# naslon (okvir) i naslonjači
zaobljeno(g, V(0, 0.415, 0.5), (2.2, 0.15, 0.64), MT, 0.06, seg=5)
for s in (1, -1):
    zaobljeno(g, V(s * 1.0, 0.03, 0.42), (0.2, 0.88, 0.48), MK, 0.07, seg=6)
    g.rod(V(s * 1.0, -0.405, 0.6), V(s * 1.0, -0.405, 0.24), 0.008, MT, seg=10)        # paspul na licu naslonjača
# jastuci sjedala (3), mekani, s paspulom na prednjem gornjem rubu
w = (1.8 - 0.02) / 3
for i in range(3):
    x = -0.9 + 0.01 + w / 2 + i * (w + 0.0)
    zaobljeno(g, V(x, -0.03, 0.43), (w - 0.012, 0.7, 0.14), MK, 0.055, seg=6)
    g.rod(V(x - w / 2 + 0.05, -0.367, 0.478), V(x + w / 2 - 0.05, -0.367, 0.478), 0.0075, MT, seg=8)
    # naslonski jastuci, nagnuti, s dva gumba
    R = RX(math.radians(-12))
    c = V(x, 0.27, 0.735)
    zaobljeno(g, c, (w - 0.012, 0.2, 0.44), MK, 0.075, seg=6, rot=R)
    for dz in (0.08, -0.06):
        for dx in ((-0.12, 0.12) if dz > 0 else (0.0,)):
            p = c + (R.to_3x3() @ V(dx, -0.1 - 0.004, dz))
            g.sphere(p, 0.016, MGU, seg=10, scale=(1, 0.5, 1), rot=R)
# ukrasni jastuci u kutovima (uz naslonjač i naslon)
zaobljeno(g, V(-0.7, 0.19, 0.69), (0.36, 0.12, 0.34), MJ1, 0.055, seg=6, rot=RX(math.radians(-16)) @ RY(math.radians(8)))
zaobljeno(g, V(0.7, 0.19, 0.69), (0.34, 0.12, 0.32), MJ2, 0.055, seg=6, rot=RX(math.radians(-16)) @ RY(math.radians(-10)))
for sx, m in ((-0.7, MJ2), (0.7, MJ1)):                   # sredina jastuka - gumb u boji drugog jastuka
    R = RX(math.radians(-16)); p = V(sx, 0.19, 0.69) + R.to_3x3() @ V(0, -0.062, 0)
    g.sphere(p, 0.018, m, seg=10, scale=(1, 0.45, 1), rot=R)
# složena deka preko desnog naslonjača (gore i niz vanjsku stranu), tri pruge i rese
g.box(V(1.0, -0.02, 0.676), (0.24, 0.5, 0.03), MDK)
g.box(V(1.112, -0.02, 0.5), (0.03, 0.5, 0.36), MDK)
for yy in (-0.17, -0.02, 0.13):
    g.box(V(1.0, yy, 0.676), (0.242, 0.04, 0.032), MDP)
    g.box(V(1.112, yy, 0.5), (0.032, 0.04, 0.362), MDP)
for k in range(17):
    yy = -0.26 + k * 0.03
    g.cyl(V(1.112, yy, 0.305), 0.005, 0.035, MDK, seg=6)
o = g.obj(None, None, bevel=0.006, segs=2)
L.zapisi("FP021", [o], opis="v1: kauč s drvenim postoljem, mekanim jastucima, gumbima, ukrasnim jastucima i dekom")
