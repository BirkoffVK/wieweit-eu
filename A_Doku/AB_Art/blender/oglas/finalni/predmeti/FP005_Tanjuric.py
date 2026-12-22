# FP005 Tanjurić (EP14). JEDINA skripta koja gradi FP005_Tanjuric.blend.
# v1: 1:1 iz ep14 valjak. v2 (21. 12.): pravi profil (nožica, udubina, podignut zaobljen rub), plava linija na rubu,
# sjajni porculan. r 0,0765, visina 0,013, udubina na 0,0098 (muffin FP004 stoji u njoj), ishodište na dnu.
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

MP = L.postavi(L.mat_rgb("FP005_Porculan", (0.95, 0.95, 0.93), 0.1), Coat_Weight=0.8, Coat_Roughness=0.05,
               Subsurface_Weight=0.05, Subsurface_Scale=0.002)
MB = L.mat_rgb("FP005_Linija", (0.12, 0.25, 0.6), 0.2)
g = Gradnja("FP005_Tanjuric", [MP])
g.lathe((0, 0, 0), [(0, 0.0025), (0.036, 0.0025), (0.038, 0.0), (0.045, 0.0), (0.047, 0.002), (0.068, 0.008),
                    (0.075, 0.0115), (0.0765, 0.0128), (0.0748, 0.0134), (0.0705, 0.0118), (0.05, 0.0108),
                    (0.046, 0.0098), (0, 0.0098)], MP, seg=64)
g.torus((0, 0, 0.0128), 0.0758, 0.001, MB, seg=64, rseg=6)
o = g.obj(None, None, bevel=0)
L.zapisi("FP005", [o], opis="v2: porculanski tanjurić s nožicom, udubinom i plavom linijom")
