# FP011 Tablet na stalku + ekran (kit EK_Kit, EP13/14/20/24). JEDINA skripta koja gradi FP011_Tablet.blend.
# Ekran svijetli slikom oglas/ekrani/tablet.png (u filmu EP24 se mijenja klipovima).
# v1 (21. 12. 2026.): 1:1 iz kompleti/uredjaji.py tablet(stalak=True) + ekran_ploha.
# v2 (21. 12.): kućište sa zaobljenim kutovima, crno staklo sprijeda, kamera, tipke na boku; stalak s pločom,
# usnom za donji rub, zglobom i potpornjem. Položaj i veličina ekrana isti.
# v2b (Kresimir): tablet naslonjen - naslon paralelan s tabletom uz njegova leđa, niža usna, zaobljeni stalak.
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
def zaobljeno(g, c, size, m, r, seg=5, rot=None):
    """kvadar sa zaobljenim bridovima (zaobljenje u mreži)"""
    pe, pf = set(g.bm.edges), set(g.bm.faces)
    if rot is None: g.box(c, size, m)
    else: g.box(c, size, m, rot=rot)
    bmesh.ops.bevel(g.bm, geom=[e for e in g.bm.edges if e not in pe], offset=r, segments=seg, profile=0.5, affect="EDGES", clamp_overlap=True)
    i = g._mi(m)
    for f in g.bm.faces:
        if f not in pf: f.material_index = i; f.smooth = True

SREBRO = L.mat("FP011_KucisteSrebro", "#C8CCD1", 0.3, metal=0.7)
OKVIR = L.mat("FP011_OkvirEkrana", "#111316", 0.3)
TAMNO = L.mat("FP011_KucisteTamno", "#2B2E33", 0.35, metal=0.3)
W, LT, d = 0.18, 0.25, 0.007
g = Gradnja("FP011_Tablet", [SREBRO])
a = math.radians(20)                                                     # nagib od okomice
R = RX(-a); cz = 0.02 + LT / 2 * math.cos(a); cy = LT / 2 * math.sin(a); R3 = R.to_3x3()
C = V(0, cy, cz); na = lambda x, y, z: C + R3 @ V(x, y, z)
g.ploca(C, W, LT, 0.012, d, SREBRO, rot=R, seg=8)                        # kućište, zaobljeni kutovi
g.ploca(na(0, -d / 2 + 0.0004, 0), W - 0.004, LT - 0.004, 0.0105, 0.0012, OKVIR, rot=R, seg=8)   # crno staklo
g.cyl(na(0, -d / 2 - 0.0002, LT / 2 - 0.006), 0.0018, 0.0008, TAMNO, axis="y", rot=R, seg=12)    # kamera
for zz, dl in ((LT / 2 - 0.035, 0.022), (LT / 2 - 0.065, 0.012)):        # tipke na boku
    g.box(na(W / 2 + 0.0004, 0, zz), (0.002, 0.0035, dl), TAMNO, rot=R)
# stalak (v2b, Kresimir): ploča do donjeg ruba tableta, niska usna sprijeda, naslon paralelan s tabletom (20°)
# i priljubljen uz njegova leđa, zglob; svi dijelovi stalka zaobljeni u mreži (tablet ostaje kakav je)
zaobljeno(g, V(0, 0.02, 0.00925), (0.16, 0.13, 0.0185), TAMNO, 0.006, seg=4)            # ploča, vrh na 0,0185
zaobljeno(g, V(0, -0.0105, 0.0225), (0.14, 0.011, 0.012), TAMNO, 0.0045, seg=4)         # niska usna ispred ruba
hs, ts = 0.15, 0.008; ys = d / 2 + ts / 2 + 0.0003                                       # naslon uz leđa tableta
zl = (0.019 - cz + ys * math.sin(a)) / math.cos(a) + hs / 2
zaobljeno(g, na(0, ys, zl), (0.11, ts, hs), TAMNO, 0.0035, seg=4, rot=R)
zg = na(0, ys + ts / 2, zl - hs / 2)                                                     # zglob na dnu naslona
g.cyl(V(0, zg.y + 0.002, 0.0185 + 0.006), 0.006, 0.12, TAMNO, axis="x", seg=16)
tab = g.obj(None, None, bevel=0.002, segs=2)
c = C + (R3 @ V(0, -d / 2 - 0.0016, 0)); w = W - 0.016; h = w * 4 / 3   # ekran: ploha s UV-om, lice prema -y
me = bpy.data.meshes.new("FP011_Ekran"); bm = bmesh.new(); uv = bm.loops.layers.uv.new("UV")
pts = [(-w / 2, -h / 2, 0, 0), (w / 2, -h / 2, 1, 0), (w / 2, h / 2, 1, 1), (-w / 2, h / 2, 0, 1)]
f = bm.faces.new([bm.verts.new(c + R3 @ Vector((x, 0, z))) for x, z, _, _ in pts])
for lp, (_, _, u, v) in zip(f.loops, pts): lp[uv].uv = (u, v)
bm.normal_update()
if (R3 @ Vector((0, -1, 0))).dot(f.normal) < 0: f.normal_flip()
bm.to_mesh(me); bm.free()
m = bpy.data.materials.new("FP011_Ekran"); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
out = nt.nodes.new("ShaderNodeOutputMaterial"); em = nt.nodes.new("ShaderNodeEmission"); em.name = "EK_Svjetlo"
tex = nt.nodes.new("ShaderNodeTexImage"); tex.name = "EK_Slika"; tex.extension = "CLIP"
tex.image = bpy.data.images.load(os.path.join(L.FIN, "..", "ekrani", "tablet.png"), check_existing=True)
nt.links.new(tex.outputs["Color"], em.inputs["Color"]); nt.links.new(em.outputs[0], out.inputs["Surface"])
me.materials.append(m)
L.zapisi("FP011", [tab, L.objekt("FP011_Ekran", me)], opis="v2: tablet sa zaobljenim kutovima, staklom, kamerom i stalkom")
