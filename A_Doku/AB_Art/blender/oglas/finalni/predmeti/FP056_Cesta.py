# FP056 Cesta s pločnikom (umjesto UL_Cesta i UL_Plocnik). JEDINA skripta koja gradi FP056_Cesta.blend.
# v1 (22. 12. 2026., EP48): ravan komad duž x, 60 m: pločnik od ploča (y -4,2 do 0, vrh 0,12), rubnjak na y = 0 i kolnik (y 0,15 do 7,2)
# s isprekidanom i rubnom crtom. Stvarna veličina; u sceni MJ. Ishodište: sredina duljine, rub pločnika prema cesti, visina bijelog poda.
import bpy, math, os, sys
from mathutils import Vector, Matrix
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import finalni_lib as L
from finalni_lib import Gradnja
L.pocni()
V = lambda x, y, z: Vector((x, y, z))
RY = lambda a: Matrix.Rotation(a, 4, "Y")
RX = lambda a: Matrix.Rotation(a, 4, "X")
MP = L.tkanina(L.mat("FP056_Ploce", "#CFC8BB", 0.9), 0.04, 60.0); MF = L.mat("FP056_Fuga", "#A39C8F", 0.95)
MR = L.mat("FP056_Rubnjak", "#E9E5DB", 0.8); MA = L.tkanina(L.mat("FP056_Asfalt", "#4A5157", 0.95), 0.06, 200.0); MB = L.mat("FP056_Crta", "#F4F1E8", 0.7)
g = Gradnja("FP056_Cesta", [MP]); X = 60.0
g.box(V(0, -2.1, 0.055), (X, 4.2, 0.11), MF)
for i in range(60):
    for j in range(4): L.zaobljeno(g, V(-X / 2 + i + 0.5, -0.52 - j * 1.04, 0.108), (0.985, 1.025, 0.024), MP, 0.006, seg=2)
for i in range(30): L.zaobljeno(g, V(-X / 2 + 2 * i + 1, 0.075, 0.065), (1.99, 0.15, 0.13), MR, 0.02, seg=4)
g.box(V(0, 3.675, 0.008), (X, 7.05, 0.016), MA)
g.box(V(0, 0.42, 0.018), (X, 0.10, 0.006), MB)
for i in range(15): g.box(V(-X / 2 + 4 * i + 2, 3.7, 0.018), (2.0, 0.14, 0.006), MB)
o = g.obj(None, None, bevel=0.0)
L.zapisi("FP056", [o], opis="v1 (EP48): pločnik, rubnjak i kolnik, 60 m")
