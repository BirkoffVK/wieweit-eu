# FP053 Dvostruko sjedalo u autobusu (BU_Kit BU_Sjedalo2_BezStupa). JEDINA skripta koja gradi FP053_SjedaloBus.blend.
# v1 (22. 12. 2026., EP47): glavne mjere kitova sjedala (lice prema +x, sjedala na y -0,215 / 0,215, vrh 0,51, naslon na -x).
# Svijetla ljuska, plavi tapecirani jastuci s rubom, tamna ručka na vrhu, postolje. Stvarna veličina; u sceni MJ. Ishodište: pod.
import bpy, math, os, sys
from mathutils import Vector, Matrix
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import finalni_lib as L
from finalni_lib import Gradnja
L.pocni()
V = lambda x, y, z: Vector((x, y, z))
RY = lambda a: Matrix.Rotation(a, 4, "Y")
RX = lambda a: Matrix.Rotation(a, 4, "X")
ML = L.postavi(L.mat("FP053_Ljuska", "#E9E3D6", 0.4), Coat_Weight=0.3)
MT = L.tkanina(L.mat("FP053_Tkanina", "#2B5C9E", 0.85), 0.05, 600.0)
MR = L.tkanina(L.mat("FP053_Rub", "#F2B81E", 0.8), 0.05, 600.0)
MC = L.mat("FP053_Rucka", "#2A2D31", 0.5)
NAG = RY(math.radians(-7)); g = Gradnja("FP053_SjedaloBus", [MT])
L.zaobljeno(g, V(-0.02, 0, 0.19), (0.34, 0.78, 0.378), ML, 0.03, seg=4)
L.zaobljeno(g, V(0.01, 0, 0.395), (0.46, 0.87, 0.05), ML, 0.022, seg=4)
L.zaobljeno(g, V(-0.262, 0, 0.74), (0.05, 0.88, 0.74), ML, 0.022, seg=4, rot=NAG)
for s in (1, -1):
    y = s * 0.215
    L.zaobljeno(g, V(0.02, y, 0.463), (0.44, 0.40, 0.094), MT, 0.036, seg=6)
    L.zaobljeno(g, V(-0.2, y, 0.79), (0.09, 0.40, 0.58), MT, 0.036, seg=6, rot=NAG)
    L.zaobljeno(g, V(-0.158, y, 1.0), (0.02, 0.26, 0.05), MR, 0.009, seg=3, rot=NAG)
for s in (1, -1): g.rod(V(-0.292, s * 0.36, 1.08), V(-0.302, s * 0.36, 1.16), 0.012, MC, seg=14)
g.rod(V(-0.302, -0.39, 1.165), V(-0.302, 0.39, 1.165), 0.017, MC, seg=20)
o = g.obj(None, None, bevel=0.002, segs=2)
L.zapisi("FP053", [o], opis="v1 (EP47): dvostruko sjedalo u autobusu, tapecirano (mjere BU_Sjedalo2_BezStupa)")
