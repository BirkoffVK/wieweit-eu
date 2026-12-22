# FP051 Pult za kartu i tri velika dugmeta (kao u kvizu). JEDINA skripta koja gradi FP051_Pult.blend.
# v1 (22. 12. 2026., EP44): klin s plohom nagnutom 20° prema gledatelju (na nju ide FK02), iza njega niža polica za 3 x FP010,
# FP051_Stepenica za malog lika. Stvarna veličina, u sceni scale 0,686. Ishodište: pod, sredina prednjeg ruba; dubina ide u +y.
# Gornja ploha klina: od (y 0, z ZP) do (y DUB, z ZP + VIS); polica: y DUB .. DUB + POL, z ZS.
import bpy, math, os, sys
from mathutils import Vector
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import finalni_lib as L
from finalni_lib import Gradnja
L.pocni()
V = lambda x, y, z: Vector((x, y, z))
KUT = math.radians(20); W, S = 1.86, 1.85
DUB, VIS, ZP, ZS, POL = S * math.cos(KUT), S * math.sin(KUT), 0.20, 0.67, 0.56
MT = L.mat("FP051_Tijelo", "#F2EEE4", 0.45, coat=0.2)
MZ = L.mat("FP051_Zlato", "#F5B731", 0.35, coat=0.4)
MP = L.mat("FP051_Podnozje", "#1C4E63", 0.5)
g = Gradnja("FP051_Pult", [MT])
def klin(prof, w, m):
    a = [g.bm.verts.new((-w / 2, y, z)) for y, z in prof]; b = [g.bm.verts.new((w / 2, y, z)) for y, z in prof]; n = len(prof); i = g._mi(m)
    for f in [g.bm.faces.new(a[::-1]), g.bm.faces.new(b)] + [g.bm.faces.new((a[k], a[(k + 1) % n], b[(k + 1) % n], b[k])) for k in range(n)]: f.material_index = i
klin([(0.0, 0.07), (DUB, 0.07), (DUB, ZP + VIS), (0.0, ZP)], W, MT)
g.box(V(0, DUB + POL / 2 + 0.01, (0.07 + ZS) / 2), (W, POL + 0.02, ZS - 0.07), MT)
g.box(V(0, (DUB + POL) / 2 + 0.01, 0.036), (W - 0.12, DUB + POL - 0.10, 0.072), MP)
L.zaobljeno(g, V(0, -0.004, 0.135), (W + 0.012, 0.024, 0.035), MZ, 0.01)      # zlatna letvica sprijeda
o = g.obj(None, None, bevel=0.012, segs=3)
s = Gradnja("FP051_Stepenica", [MT])
L.zaobljeno(s, V(0, 0, 0.13), (0.72, 0.52, 0.26), MP, 0.02)
L.zaobljeno(s, V(0, 0, 0.27), (0.76, 0.56, 0.03), MZ, 0.012)
st = s.obj(None, None, bevel=0)
L.zapisi("FP051", [o, st], opis="v1 (EP44): pult s nagnutom plohom za kartu, polica za dugmad, stepenica")
