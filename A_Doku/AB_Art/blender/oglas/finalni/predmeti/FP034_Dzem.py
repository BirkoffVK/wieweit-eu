# FP034 Džem (EP29 hladnjak). JEDINA skripta koja gradi FP034_Dzem.blend.
# v1 (21. 12. 2026.): staklenka džema od jagode: debelo staklo, tamnocrveni džem s komadićima, zlatni poklopac,
# kockasta tkanina (crveno-bijela) preko poklopca s vrpcom, papirnata naljepnica. r 0,036, visina 0,1 (s tkaninom
# 0,108); ishodište: sredina dna; naljepnica sprijeda (-y).
import bpy, bmesh, math, os, sys
from mathutils import Vector, Matrix
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import finalni_lib as L
from finalni_lib import Gradnja
L.pocni()
V = lambda x, y, z: Vector((x, y, z))
MS = L.staklo("FP034_Staklo", "#F2F7F6", 0.02, ior=1.5)
MD = L.postavi(L.mat("FP034_Dzem", "#7A0E1A", 0.15), Subsurface_Weight=0.3)
MZ = L.mat("FP034_Poklopac", "#C9A04A", 0.3, metal=1.0)
MT = L.tkanina(L.mat("FP034_Tkanina", "#D8343B", 0.8), 0.04, 700.0)
MB = L.tkanina(L.mat("FP034_TkaninaBijela", "#F7F2EA", 0.8), 0.04, 700.0)
MN = L.mat("FP034_Naljepnica", "#F4E8CC", 0.7)
MV = L.mat("FP034_Vrpca", "#F7F2EA", 0.7)
g = Gradnja("FP034_Dzem", [MS])
g.lathe(V(0, 0, 0), [(0, 0), (0.03, 0), (0.035, 0.004), (0.036, 0.012), (0.036, 0.07), (0.033, 0.078), (0.029, 0.082), (0.029, 0.09),
                     (0.026, 0.09), (0.026, 0.083), (0.031, 0.077), (0.0335, 0.07), (0.0335, 0.012), (0.03, 0.006), (0, 0.006)], MS, seg=48)
g.lathe(V(0, 0, 0), [(0, 0.0065), (0.0295, 0.0065), (0.033, 0.012), (0.033, 0.072), (0, 0.072)], MD, seg=40)
for i in range(9):
    a = 2.39 * i; r = 0.012 + 0.018 * ((i * 5) % 7) / 6
    g.sphere(V(math.cos(a) * min(r, 0.031), math.sin(a) * min(r, 0.031), 0.015 + 0.055 * ((i * 3) % 8) / 7), 0.0045, MD, seg=8)
g.lathe(V(0, 0, 0), [(0.0285, 0.083), (0.032, 0.083), (0.032, 0.095), (0.03, 0.096), (0, 0.096)], MZ, seg=48)
pf = set(g.bm.faces)                                                    # tkanina: krug preko poklopca, rub pada i valovi
bm2 = bmesh.new()
for i in range(13):
    r = 0.055 * i / 12
    for j in range(48 if i else 1):
        a = 2 * math.pi * j / 48; rr = r * (1 + (0.06 * math.sin(6 * a) if i > 8 else 0))
        z = 0.0985 if rr < 0.031 else 0.0985 - (rr - 0.031) * 0.95 - 0.004 * max(0, rr - 0.031) / 0.024
        bm2.verts.new((math.cos(a) * rr, math.sin(a) * rr, z if rr < 0.031 else z + 0.0))
bm2.verts.ensure_lookup_table()
idx = lambda i, j: 0 if i == 0 else 1 + (i - 1) * 48 + j % 48
for i in range(12):
    for j in range(48):
        if i == 0: bm2.faces.new((bm2.verts[0], bm2.verts[idx(1, j)], bm2.verts[idx(1, j + 1)]))
        else: bm2.faces.new((bm2.verts[idx(i, j)], bm2.verts[idx(i + 1, j)], bm2.verts[idx(i + 1, j + 1)], bm2.verts[idx(i, j + 1)]))
for f in bm2.faces:                                                     # kockice 8 mm
    c = f.calc_center_median(); f.material_index = (int((c.x + 1) / 0.008) + int((c.y + 1) / 0.008)) % 2
bmesh.ops.solidify(bm2, geom=bm2.faces[:], thickness=0.0012)
me = bpy.data.meshes.new("_t"); bm2.to_mesh(me); bm2.free()
g.bm.from_mesh(me); bpy.data.meshes.remove(me)
iT, iB = g._mi(MT), g._mi(MB)
for f in g.bm.faces:
    if f not in pf: f.material_index = iT if f.material_index == 0 else iB; f.smooth = True
g.torus(V(0, 0, 0.0885), 0.0405, 0.0019, MV, seg=40, rseg=6)
pf = set(g.bm.faces)                                                    # naljepnica uz staklo sprijeda
g.lathe(V(0, 0, 0), [(0.0364, 0.03), (0.0364, 0.058)], MN, seg=48)
ok = [f for f in g.bm.faces if f not in pf]
bmesh.ops.delete(g.bm, geom=[f for f in ok if f.calc_center_median().y > -0.012], context="FACES")
o = g.obj(None, None, bevel=0, segs=1)
L.zapisi("FP034", [o], opis="v1: staklenka džema s kockastom tkaninom i naljepnicom")
