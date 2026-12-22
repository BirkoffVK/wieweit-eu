# FP047 Mobitel (kit EK_Kit EK_Telefon; svi filmovi u kojima lik drži mobitel). JEDINA skripta koja gradi FP047_Telefon.blend.
# v1 (22. 12. 2026.): mobitel 7,2 x 15,5 x 0,8 cm, leži ekranom gore, vrh slike prema +y, ishodište: sredina, dno na z = 0
# (iste mjere i ishodište kao kit EK_Telefon - o njima ovise A06, A07, A26, A27). Petrolejska maska (boja igre), crno
# staklo, tipke na boku, otok s kamerama i žuta točka iz loga na poleđini (poleđinu kamera vidi dok lik tipka).
# Ekran svijetli slikom oglas/ekrani/telefon.png.
import bpy, bmesh, math, os, sys
from mathutils import Vector, Matrix
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import finalni_lib as L
from finalni_lib import Gradnja
L.pocni()
V = lambda x, y, z: Vector((x, y, z))
RX = lambda a: Matrix.Rotation(a, 4, "X")
MASKA = L.postavi(L.mat("FP047_Maska", "#1C6E8C", 0.45), Coat_Weight=0.2)
STAKLO = L.postavi(L.mat("FP047_Staklo", "#101316", 0.12), Coat_Weight=0.8)
TAMNO = L.mat("FP047_Tamno", "#22272B", 0.35, metal=0.3)
LECA = L.postavi(L.mat("FP047_Leca", "#0A0D12", 0.05), Coat_Weight=1.0)
ZUTA = L.mat("FP047_Zuta", "#F4B41E", 0.4)
W, LT, d = 0.072, 0.155, 0.008
RAVNO = RX(math.radians(-90))                                            # ploca je u xz; položi je (vrh slike = +y)
g = Gradnja("FP047_Telefon", [MASKA])
g.ploca(V(0, 0, 0.0012 + 0.0062 / 2), W, LT, 0.011, 0.0062, MASKA, rot=RAVNO, seg=8)      # maska z 0,0012-0,0074
g.ploca(V(0, 0, 0.0079), W - 0.003, LT - 0.003, 0.0098, 0.0014, STAKLO, rot=RAVNO, seg=8)  # staklo z 0,0072-0,0086
for y, h in ((0.032, 0.02), (0.008, 0.012)): g.box(V(W / 2 + 0.0003, y, 0.0043), (0.0016, h, 0.0026), TAMNO)
g.ploca(V(-0.017, 0.053, 0.0011), 0.026, 0.030, 0.007, 0.0014, TAMNO, rot=RAVNO, seg=6)    # otok s kamerama z 0,0004-0,0018
for y in (0.0595, 0.0465): g.cyl(V(-0.0205, y, 0.0006), 0.0046, 0.0012, LECA, seg=24)
g.cyl(V(-0.0105, 0.053, 0.0007), 0.0018, 0.0010, ZUTA, seg=16)
g.cyl(V(0, -0.012, 0.0012), 0.0085, 0.0014, ZUTA, seg=32)                                 # žuta točka iz loga
tel = g.obj(None, None, bevel=0.0008, segs=2)
w, h = W - 0.006, LT - 0.012; ze = 0.0094
me = bpy.data.meshes.new("FP047_Ekran"); bm = bmesh.new(); uv = bm.loops.layers.uv.new("UV")
pts = [(-w / 2, -h / 2, 0, 0), (w / 2, -h / 2, 1, 0), (w / 2, h / 2, 1, 1), (-w / 2, h / 2, 0, 1)]
f = bm.faces.new([bm.verts.new((x, y, ze)) for x, y, _, _ in pts])
for lp, (_, _, u, v) in zip(f.loops, pts): lp[uv].uv = (u, v)
bm.normal_update()
if f.normal.z < 0: f.normal_flip()
bm.to_mesh(me); bm.free()
m = bpy.data.materials.new("FP047_Ekran"); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
out = nt.nodes.new("ShaderNodeOutputMaterial"); em = nt.nodes.new("ShaderNodeEmission"); em.name = "EK_Svjetlo"
tex = nt.nodes.new("ShaderNodeTexImage"); tex.name = "EK_Slika"; tex.extension = "CLIP"
tex.image = bpy.data.images.load(os.path.join(L.FIN, "..", "ekrani", "telefon.png"), check_existing=True)
nt.links.new(tex.outputs["Color"], em.inputs["Color"]); nt.links.new(em.outputs[0], out.inputs["Surface"])
me.materials.append(m)
L.zapisi("FP047", [tel, L.objekt("FP047_Ekran", me)], opis="v1: mobitel s petrolejskom maskom, kamerama i žutom točkom")
