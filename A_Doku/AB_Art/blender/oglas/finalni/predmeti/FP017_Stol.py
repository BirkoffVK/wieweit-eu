# FP017 Okrugli-noga stol za kavu u kafiću (KU_Kit KU_Stol, EP26). JEDINA skripta koja gradi FP017_Stol.blend.
# v1 (21. 12. 2026.): iz kafic_unutra.stol(), dorađeno: ploča sa zaobljenim kutovima i drvom (fina vlakna, mat),
# križni nosač pod pločom, tokareni stup, zaobljeno postolje s gumenim prstenom. Mjere iste: ploča 0,75 x 0,75,
# vrh ploče na 0,775 m (likovi sjedaju i primiču se po njoj), ishodište na podu u sredini.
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
def zaobljeno(g, c, size, m, r, seg=5, rot=None):
    """kvadar sa zaobljenim bridovima (zaobljenje u mreži)"""
    pe, pf = set(g.bm.edges), set(g.bm.faces)
    if rot is None: g.box(c, size, m)
    else: g.box(c, size, m, rot=rot)
    bmesh.ops.bevel(g.bm, geom=[e for e in g.bm.edges if e not in pe], offset=r, segments=seg, profile=0.5, affect="EDGES", clamp_overlap=True)
    i = g._mi(m)
    for f in g.bm.faces:
        if f not in pf: f.material_index = i; f.smooth = True

MP = L.drvo(L.postavi(L.mat("FP017_Ploca", "#C48A55", 0.5), Coat_Weight=0.08), os="X")
MC = L.postavi(L.mat("FP017_Metal", "#2C2F33", 0.35, metal=0.6), Coat_Weight=0.3)
MG = L.mat_rgb("FP017_Guma", (0.03, 0.03, 0.03), 0.8)
g = Gradnja("FP017_Stol", [MP])
g.ploca(V(0, 0, 0.75), 0.75, 0.75, 0.05, 0.05, MP, rot=RX(math.radians(90)), seg=8)
g.box(V(0, 0, 0.708), (0.5, 0.05, 0.03), MC); g.box(V(0, 0, 0.708), (0.05, 0.5, 0.03), MC)
g.lathe((0, 0, 0), [(0, 0.04), (0.06, 0.04), (0.045, 0.07), (0.034, 0.1), (0.032, 0.64), (0.05, 0.67), (0.06, 0.7), (0, 0.7)], MC, seg=32)
g.lathe((0, 0, 0), [(0, 0.006), (0.24, 0.006), (0.25, 0.012), (0.246, 0.024), (0.2, 0.036), (0.09, 0.046), (0, 0.047)], MC, seg=48)
g.torus((0, 0, 0.007), 0.235, 0.0065, MG, seg=48, rseg=8)
o = g.obj(None, None, bevel=0.004, segs=2)
L.zapisi("FP017", [o], opis="v1: stol s drvenom pločom, križnim nosačem, tokarenim stupom i postoljem")
