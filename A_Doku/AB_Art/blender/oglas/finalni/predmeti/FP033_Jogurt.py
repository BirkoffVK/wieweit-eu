# FP033 Jogurt (EP29 hladnjak). JEDINA skripta koja gradi FP033_Jogurt.blend.
# v1 (21. 12. 2026.): čašica jogurta od jagode: sužena prema dnu, ružičasta naljepnica s jagodom, rub i aluminijski
# poklopac s jezičkom. r 0,033 (vrh), visina 0,075; ishodište: sredina dna; jagoda sprijeda (-y).
import bpy, bmesh, math, os, sys
from mathutils import Vector, Matrix
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import finalni_lib as L
from finalni_lib import Gradnja
L.pocni()
V = lambda x, y, z: Vector((x, y, z))
MB = L.mat("FP033_Casica", "#FBFAF7", 0.3)
MN = L.postavi(L.mat("FP033_Naljepnica", "#F08AA8", 0.4), Coat_Weight=0.3)
MA = L.mat("FP033_Folija", "#D8DCE2", 0.25, metal=1.0)
MJ = L.mat("FP033_Jagoda", "#D02535", 0.35)
ML = L.mat("FP033_List", "#3E8E3A", 0.5)
g = Gradnja("FP033_Jogurt", [MB])
g.lathe(V(0, 0, 0), [(0, 0), (0.025, 0), (0.026, 0.003), (0.0262, 0.015)], MB, seg=40)
g.lathe(V(0, 0, 0), [(0.0262, 0.015), (0.0297, 0.06), (0.0303, 0.068)], MN, seg=40)
g.lathe(V(0, 0, 0), [(0.0303, 0.068), (0.031, 0.072), (0.0335, 0.0735), (0.0335, 0.0755), (0, 0.0755)], MB, seg=40)
g.cyl(V(0, 0, 0.0764), 0.0335, 0.0014, MA, seg=40)
g.box(V(0, -0.038, 0.0764), (0.012, 0.012, 0.0014), MA)
c = V(0, -0.0287, 0.038)
g.sphere(c, 0.009, MJ, seg=14, scale=(0.9, 0.25, 1.1)); g.box(c + V(0, -0.0006, 0.0105), (0.012, 0.004, 0.004), ML)
o = g.obj(None, None, bevel=0, segs=1)
L.zapisi("FP033", [o], opis="v1: čašica jogurta od jagode s folijom")
