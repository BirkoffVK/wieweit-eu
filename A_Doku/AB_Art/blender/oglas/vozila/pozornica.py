# Pozornica za renderiranje vozila: tlo, kolosijek s tucanikom, svjetlo, kamera, EEVEE 1080x1080.
import bpy, math, random, sys
from mathutils import Vector
sys.path.insert(0, r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/blender/oglas/vozila")
import importlib, vozila_lib; importlib.reload(vozila_lib)
from vozila_lib import mat, Gradnja, kolekcija

random.seed(11)
C = kolekcija("Pozornica")
M = dict(tlo=mat("P_Tlo", "#E9D3AE", 0.9), tuc=mat("P_Tucanik", "#A39A90", 0.95), tuc2=mat("P_Tucanik2", "#8C8379", 0.95),
         prag=mat("P_Prag", "#7A5236", 0.8), tr=mat("P_Tracnica", "#6B6E73", 0.35, 0.9), trv=mat("P_TracnicaVrh", "#C9CDD2", 0.25, 1.0))
L = 24.0
g = Gradnja("P_Kolosijek", [M["tuc"]])
# nasip tucanika (trapez)
g.lathe((0, 0, 0), [(0, 0)], M["tuc"]) if False else None
import bmesh
from mathutils import Matrix
prof = [(-0.75, -0.16), (-0.55, -0.02), (0.55, -0.02), (0.75, -0.16)]
bm = g.bm
before = set(bm.faces)
vs0 = [bm.verts.new((-L / 2, y, z)) for y, z in prof]
vs1 = [bm.verts.new((L / 2, y, z)) for y, z in prof]
for i in range(3): bm.faces.new((vs0[i], vs0[i + 1], vs1[i + 1], vs1[i]))
bm.faces.new(list(reversed(vs0))); bm.faces.new(vs1)
g._tag(before, M["tuc"], False)
# kamenčići na vrhu
for i in range(int(110 * L)):
    x = random.uniform(-L / 2, L / 2); y = random.uniform(-0.6, 0.6)
    z = -0.02 if abs(y) < 0.55 else -0.02 - (abs(y) - 0.55) * 0.7
    m_ = random.choice([M["tuc"], M["tuc2"]])
    if abs(abs(y) - 0.27) < 0.035: continue                                             # ne uz tračnicu (z-fight s nosačem)                                         # 19. 12.: vrhovi ispod pragova, dvije boje na različitim mm-ravninama (z-fight)
    vrh = round((z + random.uniform(0.002, 0.010)) * 1000) / 1000 + (0.0001 if m_ is M["tuc"] else 0.0006); h_ = random.randint(12, 20) / 1000
    g.box((x, y, vrh - h_ / 2), (random.uniform(0.02, 0.04),) * 2 + (h_,), m_,
          rot=Matrix.Rotation(random.uniform(0, 3), 4, "Z"))
# pragovi
n = int(L / 0.18)
for i in range(n):
    x = -L / 2 + (i + 0.5) * L / n
    g.box((x, 0, -0.03), (0.09, 0.80, 0.05), M["prag"])                               # vrh 5 mm ispod tračnice
    for s in (1, -1):
        g.box((x, s * 0.27, -0.0), (0.06, 0.05, 0.012), M["tr"])
# tračnice
for s in (1, -1):
    y = s * 0.27
    g.box((0, y, -0.003), (L - 0.002, 0.05, 0.007), M["tr"])                          # 19. 12.: ravnine razmaknute (z-fight)
    g.box((0, y, -0.0255), (L - 0.006, 0.012, 0.039), M["tr"])                        # vrh 1 mm ispod vrha praga
    g.box((0, y, 0.0), (L - 0.010, 0.026, 0.006), M["trv"])
g.obj(None, C, bevel=0.003)
# tlo
bpy.ops.mesh.primitive_plane_add(size=400, location=(0, 0, -0.16))
t = bpy.context.object; t.name = "P_Tlo"
for c in t.users_collection: c.objects.unlink(t)
C.objects.link(t); t.data.materials.append(M["tlo"])

# svjetla
for nm in ("P_Sunce", "P_Puna", "P_Kontra"):
    o = bpy.data.objects.get(nm)
    if o: bpy.data.objects.remove(o, do_unlink=True)
sd = bpy.data.lights.new("P_Sunce", "SUN"); sd.energy = 3.5; sd.angle = math.radians(6); sd.color = (1, 0.95, 0.86)
s = bpy.data.objects.new("P_Sunce", sd); C.objects.link(s); s.rotation_euler = (math.radians(50), 0, math.radians(-40))
ad = bpy.data.lights.new("P_Kontra", "AREA"); ad.energy = 120; ad.size = 3; ad.color = (0.85, 0.92, 1)
a = bpy.data.objects.new("P_Kontra", ad); C.objects.link(a); a.location = (-3, 3, 3)
a.rotation_euler = (Vector((0, 0, 0.7)) - a.location).to_track_quat("-Z", "Y").to_euler()

scn = bpy.context.scene
w = scn.world or bpy.data.worlds.new("World"); scn.world = w; w.use_nodes = True
N = w.node_tree.nodes; bg = N["Background"]
bg.inputs[0].default_value = (0.92, 0.86, 0.76, 1); bg.inputs[1].default_value = 0.7
if "NeboKamera" not in N:
    sky = N.new("ShaderNodeBackground"); sky.name = "NeboKamera"
    sky.inputs[0].default_value = (0.98, 0.91, 0.76, 1); sky.inputs[1].default_value = 1.0
    lp = N.new("ShaderNodeLightPath"); mx = N.new("ShaderNodeMixShader")
    w.node_tree.links.new(lp.outputs["Is Camera Ray"], mx.inputs[0])
    w.node_tree.links.new(bg.outputs[0], mx.inputs[1]); w.node_tree.links.new(sky.outputs[0], mx.inputs[2])
    w.node_tree.links.new(mx.outputs[0], N["World Output"].inputs["Surface"])

cd = bpy.data.cameras.get("P_Kamera") or bpy.data.cameras.new("P_Kamera")
cam = bpy.data.objects.get("P_Kamera") or bpy.data.objects.new("P_Kamera", cd)
if cam.name not in C.objects: C.objects.link(cam)
scn.camera = cam
r = scn.render
r.engine = "BLENDER_EEVEE"; r.resolution_x = r.resolution_y = 1080; r.resolution_percentage = 100
scn.view_settings.view_transform = "Standard"
try:
    scn.eevee.use_raytracing = True
except Exception:
    pass
result = {"ok": 1}
