# FP030 Mlijeko (EP29 hladnjak). JEDINA skripta koja gradi FP030_Mlijeko.blend.
# v1 (21. 12. 2026.): tetrapak 1 l: bijelo tijelo, plavi krov na dvije vode s preklopom, plavi čep, plava traka s
# bijelim valom i kapljicom. 0,07 x 0,07 x 0,235, ishodište: sredina dna; prednja strana -y.
import bpy, bmesh, math, os, sys
from mathutils import Vector, Matrix
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import finalni_lib as L
from finalni_lib import Gradnja
L.pocni()
V = lambda x, y, z: Vector((x, y, z))
MB = L.postavi(L.mat("FP030_Karton", "#F6F5F0", 0.4), Coat_Weight=0.3)
MP = L.postavi(L.mat("FP030_Plava", "#2F6DB5", 0.35), Coat_Weight=0.3)
MS = L.mat("FP030_Svijetloplava", "#9CC6EE", 0.4)
MC = L.mat("FP030_Cep", "#1F4E8C", 0.35)
g = Gradnja("FP030_Mlijeko", [MB])
A, HB = 0.07, 0.19
L.zaobljeno(g, V(0, 0, HB / 2), (A, A, HB), MB, 0.004, seg=3)
k = math.radians(35)
for s in (-1, 1):                                                       # krov na dvije vode (preklop po x)
    L.zaobljeno(g, V(0, s * A / 4, HB + A / 4 * math.tan(k) - 0.001), (A - 0.001, A / 2 / math.cos(k) + 0.002, 0.003), MP, 0.001, seg=1,
                rot=Matrix.Rotation(-s * k, 4, "X"))
for s in (-1, 1):                                                       # zatvoreni trokuti sa strane
    bm0 = set(g.bm.faces); zt = HB + A / 2 * math.tan(k)
    vs = [g.bm.verts.new(V(s * (A / 2 - 0.0012), y, z)) for y, z in ((-A / 2 + 0.001, HB), (A / 2 - 0.001, HB), (0, zt - 0.002))]
    g.bm.faces.new(vs if s > 0 else list(reversed(vs))); g._tag(bm0, MP, False)
L.zaobljeno(g, V(0, 0, HB + A / 2 * math.tan(k) + 0.008), (A, 0.006, 0.02), MP, 0.002, seg=2)          # preklop
g.cyl(V(0.012, -A / 4 - 0.002, HB + A / 4 * math.tan(k) + 0.006), 0.0125, 0.014, MC, seg=24, rot=Matrix.Rotation(k, 4, "X"))
L.zaobljeno(g, V(0, 0, 0.085), (A + 0.002, A + 0.002, 0.07), MP, 0.004, seg=3)                       # plava traka
for i in range(8):                                                      # bijeli val sprijeda
    g.sphere(V(-0.03 + i * 0.0086, -A / 2 - 0.0012, 0.118 + 0.004 * math.sin(i * 1.2)), 0.0055, MB, seg=10, scale=(1, 0.2, 1))
g.sphere(V(0, -A / 2 - 0.0016, 0.085), 0.011, MS, seg=14, scale=(0.75, 0.15, 1))                    # kapljica
o = g.obj(None, None, bevel=0, segs=1)
L.zapisi("FP030", [o], opis="v1: tetrapak mlijeka s plavim krovom i čepom")
