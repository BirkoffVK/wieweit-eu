# FP009 Kofer + ručka (EP25). JEDINA skripta koja gradi FP009_Kofer.blend.
# Boja kofera = boja OBJEKTA (Object Info), pa jedna mreža služi za kofere svih boja.
# v1: 1:1 iz ep25. v2 (21. 12.): tvrdi kofer - rebra sprijeda i straga, patentni zatvarač okolo, četiri kotačića,
# izvlačna ručka straga, lučna ručka na vrhu, sjajni lak. v2b (Kresimir): tijelo jače zaobljeno (u mreži, r 3,5 cm),
# zaobljeni štitnici na svih 8 kutova. Mjere iste: 0,34 x 0,2 x 0,62, ishodište na prednjem donjem rubu.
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

W, DEP, H, ZK = 0.34, 0.2, 0.62, 0.035
m = bpy.data.materials.new("FP009_Kofer"); m.use_nodes = True; nt = m.node_tree
b = nt.nodes["Principled BSDF"]; b.inputs["Base Color"].default_value = (0.8, 0.8, 0.8, 1)
L.postavi(m, Roughness=0.28, Coat_Weight=0.55, Coat_Roughness=0.08)
oi = nt.nodes.new("ShaderNodeObjectInfo"); oi.location = (-300, 200); nt.links.new(oi.outputs["Color"], b.inputs["Base Color"])
MC = L.mat_rgb("FP009_Crno", (0.05, 0.05, 0.055), 0.5)
g = Gradnja("FP009_Kofer", [m])
zc, hz = ZK + (H - ZK) / 2, H - ZK
zaobljeno(g, V(0, DEP / 2, zc), (W, DEP, hz), m, 0.035, seg=6)           # tijelo
for x in (-0.09, -0.03, 0.03, 0.09):                                      # rebra
    g.box(V(x, 0.002, zc), (0.022, 0.008, hz - 0.1), m); g.box(V(x, DEP - 0.002, zc), (0.022, 0.008, hz - 0.1), m)
for s in (1, -1): g.box(V(s * W / 2, DEP / 2, zc), (0.004, 0.012, hz - 0.08), MC)   # zatvarač
g.box(V(0, DEP / 2, H), (W - 0.08, 0.012, 0.004), MC); g.box(V(0, DEP / 2, ZK), (W - 0.08, 0.012, 0.004), MC)
for sx in (1, -1):
    for sy in (1, -1):
        y = DEP / 2 + sy * (DEP / 2 - 0.02)
        for z in (ZK + 0.022, H - 0.022):                                 # štitnici na 8 kutova
            zaobljeno(g, V(sx * (W / 2 - 0.02), y, z), (0.048, 0.048, 0.05), MC, 0.014, seg=4)
for sx in (1, -1):
    for y in (0.035, DEP - 0.035):
        g.box(V(sx * (W / 2 - 0.035), y, ZK - 0.004), (0.04, 0.04, 0.012), MC)   # kućište kotačića
        g.cyl(V(sx * (W / 2 - 0.035), y, 0.017), 0.017, 0.014, MC, axis="x", seg=16)
for s in (1, -1): g.box(V(s * 0.1, DEP + 0.006, ZK + 0.3), (0.018, 0.012, 0.5), MC)   # izvlačna ručka
g.box(V(0, DEP + 0.006, 0.6), (0.22, 0.016, 0.022), MC)
kof = g.obj(None, None, bevel=0.003, segs=2); kof.color = (0.85, 0.2, 0.15, 1.0)
MR = L.mat_rgb("FP009_Rucka", (0.12, 0.12, 0.13), 0.45)
g = Gradnja("FP009_Rucka", [MR])                                          # lučna ručka (ishodište na vrhu kofera)
for s in (1, -1): g.box(V(s * 0.065, 0.02, 0.004), (0.03, 0.03, 0.014), MR)
g.rod((-0.065, 0.02, 0.008), (-0.05, 0.02, 0.032), 0.008, MR); g.rod((-0.05, 0.02, 0.032), (0.05, 0.02, 0.032), 0.009, MR)
g.rod((0.05, 0.02, 0.032), (0.065, 0.02, 0.008), 0.008, MR)
ruc = g.obj(None, None, bevel=0.002, segs=2)
ruc.parent = kof; ruc.location = (0, DEP / 2 - 0.02, H)
L.zapisi("FP009", [kof, ruc], opis="v2b: zaobljeni tvrdi kofer sa štitnicima na 8 kutova, zatvaračem, kotačićima i ručkama")
