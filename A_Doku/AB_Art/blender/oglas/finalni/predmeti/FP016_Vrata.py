# FP016 Staklena ulazna vrata kafića (EP26). JEDINA skripta koja gradi FP016_Vrata.blend.
# v1 (21. 12. 2026.): iz ep26 (EP26_Vrata + Okvir_0..3 + Rucka), dorađeno: tanko staklo u okviru, zaobljeni lakirani
# aluminijski profili (ne u istoj ravnini - bez z-fightinga), metalni štitnik na donjoj prečki s obje strane,
# cilindar brave, ručka-šipka na dva nosača (vani, -x). Svaki dio u svom koordinatnom sustavu kao u filmu:
# staklo = ishodište na šarki (y 0) dolje, krilo prema -y do 0,72, visina 1,75; okviri i ručka s ishodištem na dnu sredine.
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

SIR, VIS = 0.72, 1.75
MS = L.postavi(L.mat_rgb("FP016_Staklo", (0.75, 0.9, 0.95), 0.03), Alpha=0.22, Transmission_Weight=0.9, Coat_Weight=1.0, IOR=1.45)
try: MS.surface_render_method = "BLENDED"
except Exception: pass
MO = L.postavi(L.mat_rgb("FP016_Okvir", (0.15, 0.45, 0.3), 0.35, metal=0.3), Coat_Weight=0.35, Coat_Roughness=0.15)
MM = L.mat_rgb("FP016_Metal", (0.78, 0.78, 0.8), 0.22, metal=1.0)
MG = L.mat_rgb("FP016_Guma", (0.05, 0.05, 0.05), 0.7)
g = Gradnja("FP016_Vrata", [MS])                                          # staklo
g.box(V(0, -SIR / 2, VIS / 2), (0.01, SIR - 0.1, VIS - 0.1), MS)
vr = g.obj(None, None, bevel=0)
def dio(ime, loc, gradi):
    g = Gradnja(ime, [MO]); gradi(g); o = g.obj(None, None, bevel=0); o.parent = vr; o.location = loc; return o
def stup(g):                                                              # okomiti profil 5 x 6 cm, brtve uz staklo
    zaobljeno(g, V(0, 0, VIS / 2), (0.05, 0.06, VIS), MO, 0.008, seg=3)
    for s in (1, -1): g.box(V(s * 0.0085, 0, VIS / 2), (0.007, 0.064, VIS - 0.16), MG)
def precka(g):                                                            # vodoravni profil (uvučen 2 mm: ne u ravnini stupa)
    zaobljeno(g, V(0, 0, 0.04), (0.046, SIR - 0.004, 0.076), MO, 0.007, seg=3)
def precka_dolje(g):
    precka(g)
    for s in (1, -1): zaobljeno(g, V(s * 0.0245, 0, 0.04), (0.003, SIR - 0.14, 0.06), MM, 0.0012, seg=2)   # štitnik
o0 = dio("FP016_Okvir_0", (0, -0.03, 0), stup)
def stup_brava(g):
    stup(g)
    for s in (1, -1): g.cyl(V(s * 0.026, 0, 1.0), 0.011, 0.006, MM, axis="x", seg=20)
o1 = dio("FP016_Okvir_1", (0, -SIR + 0.03, 0), stup_brava)
o2 = dio("FP016_Okvir_2", (0, -SIR / 2, 0.002), precka_dolje)
o3 = dio("FP016_Okvir_3", (0, -SIR / 2, VIS - 0.08), precka)
gr = Gradnja("FP016_Rucka", [MM])                                         # ručka-šipka vani (-x) na dva nosača
gr.rod(V(-0.03, 0, 0.005), V(-0.03, 0, 0.295), 0.013, MM, seg=20)
for z in (0.05, 0.25): gr.rod(V(-0.03, 0, z), V(0.036, 0, z), 0.007, MM, seg=12)
for z in (0.005, 0.295): gr.sphere(V(-0.03, 0, z), 0.0135, MM, seg=12)
ru = gr.obj(None, None, bevel=0); ru.parent = vr; ru.location = (-0.04, -SIR + 0.1, 0.85)
L.zapisi("FP016", [vr, o0, o1, o2, o3, ru], opis="v1: staklena vrata s lakiranim profilima, štitnikom, bravom i ručkom-šipkom")
