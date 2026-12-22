# FP007 Kapa, velika (šuplja, za lika 107) i mala (EP20). JEDINA skripta koja gradi FP007_Kapa.blend.
# v1: 1:1 iz ep20 kapa(). v2 (21. 12.): kruna s udubinom na vrhu, obod blago podignut prema rubu, traka s mašnom,
# filc s reljefom. Unutarnji promjer velike isti (staje preko ušiju lika 107), ishodište na dnu oboda.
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

def kapa(ime, r, boja, suzenje=0.88, obod=1.45, supalj=False, t=0.01):
    MM = L.tkanina(L.postavi(L.mat_rgb(ime + "_Mat", boja, 0.85), Sheen_Weight=0.6, Sheen_Roughness=0.35), jakost=0.15, mjerilo=400.0)
    MT = L.postavi(L.mat_rgb(ime + "_Traka", (0.08, 0.08, 0.08), 0.35), Sheen_Weight=0.3)
    MU = L.tkanina(L.mat_rgb(ime + "_Unutra", tuple(c * 0.55 for c in boja), 0.9), jakost=0.1, mjerilo=400.0)
    g = Gradnja(ime, [MM, MT, MU])
    hb, hc = r * 0.06, r * 1.1                                            # obod, kruna
    O = [(r, 0.0), (r * 0.997, hb + hc * 0.3), (r * suzenje, hb + hc * 0.85), (r * suzenje * 0.86, hb + hc),
         (r * 0.55, hb + hc * 1.01), (r * 0.3, hb + hc * 0.97), (r * 0.12, hb + hc * 0.9), (0, hb + hc * 0.88)]
    if supalj:
        g.lathe((0, 0, 0), O, MM, seg=48)
        g.lathe((0, 0, 0), [(max(0.0, a - t), max(0.0, b - t) if a < r * 0.6 else b) for a, b in O], MU, seg=48)
        ri = r - t
    else:
        g.lathe((0, 0, 0), [(0, 0.0005)] + O, MM, seg=48)
        ri = r * 0.9
    ro, up, tb = r * obod, r * 0.08, r * 0.06                             # obod s podignutim rubom
    g.lathe((0, 0, 0), [(ri, 0.0), (r * 1.05, 0.0), (ro * 0.97, up * 0.6), (ro, up + tb * 0.5), (ro * 0.985, up + tb),
                        (r * 1.05, tb), (ri, tb), (ri, 0.0)], MM, seg=48)
    z0 = hb + 0.001                                                       # traka
    g.lathe((0, 0, 0), [(r * 0.99, z0), (r * 1.008, z0 + 0.002), (r * 1.006, z0 + r * 0.18 - 0.002), (r * 0.99, z0 + r * 0.18),
                        (r * 0.99, z0)], MT, seg=48)
    zm = z0 + r * 0.09                                                    # mašna na boku
    for s in (1, -1):
        g.sphere(V(r * 1.01, s * r * 0.09, zm), r * 0.07, MT, seg=12, scale=(0.35, 1.0, 0.6))
    g.sphere(V(r * 1.02, 0, zm), r * 0.04, MT, seg=10, scale=(0.6, 1.0, 1.0))
    return g.obj(None, None, bevel=0)
VEL = kapa("FP007_Kapa_Velika", 0.24, (0.75, 0.2, 0.15), suzenje=0.97, obod=1.25, supalj=True)
MAL = kapa("FP007_Kapa_Mala", 0.035, (0.02, 0.17, 0.78))      # v3 (21. 12.): jače plava (Gemini: blijeda na svijetloj pozadini); MAL.location.x = 0.5
L.zapisi("FP007", [VEL, MAL], opis="v3: mala kapa jače plava; kape od filca s udubljenom krunom, podignutim obodom i mašnom")
