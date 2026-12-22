# FP029 Kuhinjski stol (KH_Kit KH_Stol). JEDINA skripta koja gradi FP029_KuhinjskiStol.blend.
# v1 (21. 12. 2026.): hrastov stol mjera kitovog KH_Stol: ploča 1,03 x 0,584, vrh 0,532, zaobljeni kutovi (r 0,05),
# okvir ispod ploče, četiri sužene i lagano raširene noge s mjedenim kapicama. Ishodište: pod, sredina stola.
# (Ukrasi kitovog stola - trkač, zdjela, tulipani - nisu dio stola.)
# v2 (21. 12.): mreža u metrima KITA (objekt u kitu i u epizodi ima mjerilo MJ = 0,686, kompleti/kontakti.py) -
# mjere gore su u svijetu, na kraju se geometrija poveća za 1/MJ.
import bpy, bmesh, math, os, sys
from mathutils import Vector, Matrix
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import finalni_lib as L
from finalni_lib import Gradnja
L.pocni()
V = lambda x, y, z: Vector((x, y, z))
MD = L.drvo(L.postavi(L.mat("FP029_Hrast", "#B98A5A", 0.38), Coat_Weight=0.3), os="X", tamnije=0.8, gustoca=50.0)
MN = L.drvo(L.postavi(L.mat("FP029_HrastNoge", "#B07F50", 0.42), Coat_Weight=0.25), os="Z", tamnije=0.8, gustoca=55.0)
MM = L.mat("FP029_Mjed", "#C9A05A", 0.25, metal=1.0)
g = Gradnja("FP029_KuhinjskiStol", [MD])
WX, WY, ZT, TT = 1.03, 0.584, 0.532, 0.032
g.ploca(V(0, 0, ZT - TT / 2), WX, WY, 0.05, TT, MD, rot=Matrix.Rotation(math.pi / 2, 4, "X"), seg=10)
AX, AY, AH = WX / 2 - 0.075, WY / 2 - 0.075, 0.07                                    # okvir
for sy in (-1, 1):
    g.box(V(0, sy * AY, ZT - TT - AH / 2 + 0.002), (2 * AX - 0.03, 0.022, AH), MD)
for sx in (-1, 1):
    g.box(V(sx * AX, 0, ZT - TT - AH / 2 + 0.004), (0.022, 2 * AY - 0.03, AH), MD)
for sx in (-1, 1):
    for sy in (-1, 1):
        top = V(sx * AX, sy * AY, ZT - TT + 0.006); bot = V(sx * (AX + 0.025), sy * (AY + 0.02), 0.012)
        d = top - bot; rot = d.to_track_quat("Z", "Y").to_matrix().to_4x4()
        L.zaobljeno(g, (top + bot) / 2, (0.042, 0.042, d.length), MN, 0.008, seg=3, rot=rot)
        g.cyl(bot - V(0, 0, 0.006), 0.016, 0.014, MM, seg=20)
bmesh.ops.scale(g.bm, vec=(1 / 0.686,) * 3, verts=g.bm.verts[:])                  # metri kita
o = g.obj(None, None, bevel=0.003 / 0.686, segs=3)
L.zapisi("FP029", [o], opis="v2 (metri kita): hrastov kuhinjski stol zaobljenih kutova s raširenim nogama (mjere KH_Stol)")
