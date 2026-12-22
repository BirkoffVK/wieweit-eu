# FP010 Veliko zeleno dugme (play) na stalku (EP24). JEDINA skripta koja gradi FP010_Dugme.blend.
# v1: 1:1 iz ep24. v2 (21. 12.): arkadno dugme - stalak s pločom i kosim rubovima, kromirani prsten, dugme sa sjajnom
# kupolom, ispupčen zaobljeni trokut. Visine iste (vrh dugmeta 0,44 m; u filmu se pritisne 3 cm).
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

DZ = 0.42
MZ = L.postavi(L.mat_rgb("FP010_Dugme", (0.1, 0.75, 0.2), 0.12), Coat_Weight=1.0, Coat_Roughness=0.04,
               Subsurface_Weight=0.15, Subsurface_Scale=0.01)
MS = L.postavi(L.mat_rgb("FP010_Stalak", (0.25, 0.25, 0.28), 0.45, metal=0.25), Coat_Weight=0.2)
MK = L.mat_rgb("FP010_Krom", (0.8, 0.8, 0.82), 0.15, metal=1.0)
MB = L.postavi(L.mat_rgb("FP010_Play", (0.97, 0.97, 0.97), 0.2), Coat_Weight=0.6)
def dio(ime, prof, m, z0, zatvori=False):
    g = Gradnja(ime, [m]); g.lathe((0, 0, 0), prof + ([prof[0]] if zatvori else []), m, seg=64)
    return g.obj(None, None, bevel=0, loc=(0, 0, z0))
st = dio("FP010_Stalak", [(0, 0.0), (0.285, 0.0), (0.285, 0.02), (0.27, 0.03), (0.245, 0.034), (0.24, 0.05), (0.232, 0.3),
                          (0.245, 0.315), (0.245, 0.339), (0, 0.339)], MS, 0.0)
rub = dio("FP010_Rub", [(0.2, 0.0), (0.265, 0.0), (0.272, 0.008), (0.272, 0.022), (0.265, 0.03), (0.225, 0.03), (0.222, 0.026),
                        (0.2, 0.026)], MK, DZ - 0.08, zatvori=True)
dug = dio("FP010_Dugme", [(0, 0.0), (0.218, 0.0), (0.22, 0.004), (0.22, 0.045), (0.214, 0.058), (0.19, 0.066), (0.12, 0.072),
                          (0, 0.075)], MZ, DZ - 0.055)
me = bpy.data.meshes.new("FP010_Play"); bm = bmesh.new()
dolje = [bm.verts.new((x, y, -0.006)) for x, y in ((-0.05, 0.08), (-0.05, -0.08), (0.095, 0.0))]
gore = [bm.verts.new((x, y, 0.003)) for x, y in ((-0.05, 0.08), (-0.05, -0.08), (0.095, 0.0))]
bm.faces.new(list(reversed(dolje))); bm.faces.new(gore)
for i in range(3): bm.faces.new((dolje[i], dolje[(i + 1) % 3], gore[(i + 1) % 3], gore[i]))
bm.normal_update(); bm.to_mesh(me); bm.free(); me.materials.append(MB)
pz = L.objekt("FP010_Play", me); pz.parent = dug; pz.location = (0, 0, 0.0755); pz.rotation_euler = (0, 0, math.radians(90))
b = pz.modifiers.new("Rub", "BEVEL"); b.width = 0.0025; b.segments = 3
L.zapisi("FP010", [st, rub, dug, pz], opis="v2: arkadno dugme s kromiranim prstenom i sjajnom kupolom")
