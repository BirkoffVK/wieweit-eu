# FP006 Šank (EP14, kit KU_Kit). JEDINA skripta koja gradi FP006_Sank.blend - kit ga povezuje (kitovi.py gradi).
# v1: 1:1 iz kafic_unutra.sank(). v2 (21. 12.): radna ploča od 5 dasaka s fugama i zaobljenim prednjim rubom,
# pilastri između panela s kapom i bazom, letvice oko unutarnjih panela, traka ispod ploče, drvo s finim vlaknima (mat).
# Mjere iste: 4,6 m, lice prema -y (panel do y -0,338), ploča do 1,10 m.
import bpy, bmesh, math, os, sys, random
from mathutils import Vector, Matrix
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import finalni_lib as L
from finalni_lib import Gradnja
L.pocni()
V = lambda x, y, z: Vector((x, y, z))
RX = lambda a: Matrix.Rotation(a, 4, "X")
RY = lambda a: Matrix.Rotation(a, 4, "Y")
RZ = lambda a: Matrix.Rotation(a, 4, "Z")
def zaobljeno(g, c, size, m, r, seg=5):
    """kvadar sa zaobljenim bridovima (zaobljenje u mreži)"""
    pe, pf = set(g.bm.edges), set(g.bm.faces)
    g.box(c, size, m)
    bmesh.ops.bevel(g.bm, geom=[e for e in g.bm.edges if e not in pe], offset=r, segments=seg, profile=0.5, affect="EDGES", clamp_overlap=True)
    i = g._mi(m)
    for f in g.bm.faces:
        if f not in pf: f.material_index = i; f.smooth = True

PULT = L.drvo(L.postavi(L.mat("FP006_Pult", "#C48A55", 0.5), Coat_Weight=0.05), os="X")
TAMNI = L.drvo(L.postavi(L.mat("FP006_PultTamni", "#B07946", 0.45), Coat_Weight=0.08), os="X")
LS = 4.6
g = Gradnja("FP006_Sank", [PULT])
g.box(V(0, 0, 0.5175), (LS, 0.62, 1.035), PULT)                           # tijelo
n5 = 5; w = 0.8 / n5
for i in range(n5):                                                       # radna ploča: daske po duljini
    g.box(V(0, -0.43 + (i + 0.5) * w, 1.065), (LS + 0.12, w - 0.003, 0.07), TAMNI)
g.cyl(V(0, -0.416, 1.065), 0.034, LS + 0.12, TAMNI, axis="x", seg=24)     # zaobljeni prednji rub
g.box(V(0, -0.32, 1.0), (LS, 0.03, 0.05), TAMNI)                          # traka ispod ploče
n = int(LS / 0.75)
for i in range(n):
    x = -LS / 2 + (i + 0.5) * LS / n
    g.box(V(x, -0.315, 0.55), (LS / n - 0.12, 0.02, 0.72), TAMNI)
    g.box(V(x, -0.328, 0.55), (LS / n - 0.24, 0.02, 0.6), PULT)
    pw, ph = (LS / n - 0.24) / 2, 0.3                                     # letvice oko unutarnjeg panela
    for a, b in (((-pw, -ph), (pw, -ph)), ((pw, -ph), (pw, ph)), ((pw, ph), (-pw, ph)), ((-pw, ph), (-pw, -ph))):
        g.rod(V(x + a[0], -0.338, 0.55 + a[1]), V(x + b[0], -0.338, 0.55 + b[1]), 0.007, TAMNI, seg=8)
for i in range(n + 1):                                                    # pilastri
    xb = -LS / 2 + i * LS / n
    g.box(V(xb, -0.322, 0.55), (0.06, 0.03, 0.9), TAMNI)
    g.box(V(xb, -0.323, 0.975), (0.08, 0.028, 0.03), TAMNI); g.box(V(xb, -0.323, 0.13), (0.08, 0.028, 0.04), TAMNI)
g.box(V(0, -0.32, 0.052), (LS - 0.004, 0.04, 0.1), TAMNI)                 # podnožje
o = g.obj(None, None, bevel=0.006, segs=3)
L.zapisi("FP006", [o], opis="v2: drveni šank s pločom od dasaka, pilastrima i letvicama")
